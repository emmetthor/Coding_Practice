"""Behavioral tests: deterministic clock, real on-disk state and CLI boundaries."""
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import training as training
import update_stats_filtered as legacy


class TrainingTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.base = datetime(2026, 12, 10, 15, 59, tzinfo=timezone.utc)
        for kind in ("attempts", "contests"):
            (self.root / "docs/training" / kind).mkdir(parents=True)

    def run_cli(self, *args, seconds=0, expected=0):
        stdout, stderr = StringIO(), StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            status = training.main(["--root", str(self.root), *args], now=self.base + timedelta(seconds=seconds))
        self.assertEqual(status, expected, stderr.getvalue())
        return stdout.getvalue() + stderr.getvalue()

    def state(self):
        return json.loads((self.root / ".training/session.json").read_text())

    def records(self):
        return sorted((self.root / "docs/training/attempts").glob("*.md"))

    def finish(self, *args, seconds=60):
        self.run_cli("finish", "--yes", "--result", "no_solution", *args, seconds=seconds)
        return training.read_record(self.records()[-1])

    def test_codeless_attempt_unknown_metadata_and_unsolved_result(self):
        self.run_cli("start", "沒有程式碼的題目", "--mode", "thinking", "--phase", "thinking")
        data, _ = self.finish()
        self.assertEqual(data["result"], "no_solution")
        self.assertEqual(data["thinking"], 1)
        self.assertIsNone(data["coding"])
        self.assertIsNone(data["rating"])
        self.assertIsNone(data["assistance"])
        self.assertEqual(data["tags"], [])
        self.assertFalse(list(self.root.rglob("*.cpp")))
        self.run_cli("validate")

    def test_same_problem_has_distinct_attempt_ids(self):
        for seconds in (0, 120):
            self.run_cli("start", "same-problem", seconds=seconds)
            self.finish(seconds=seconds + 60)
        records = [training.read_record(path)[0] for path in self.records()]
        self.assertEqual(len(records), 2)
        self.assertEqual({r["problem"] for r in records}, {"same-problem"})
        self.assertEqual(len({r["id"] for r in records}), 2)
        self.run_cli("validate")

    def test_zero_is_different_from_unvisited_null(self):
        self.run_cli("start", "P")
        self.run_cli("phase", "thinking")
        data, _ = self.finish()
        self.assertEqual(data["reading"], 0)
        self.assertEqual(data["thinking"], 1)
        self.assertIsNone(data["verification"])

    def test_reenter_phase_and_status_do_not_double_count(self):
        self.run_cli("start", "P")
        self.run_cli("phase", "thinking", seconds=60)
        self.run_cli("phase", "reading", seconds=180)
        before = (self.root / ".training/session.json").read_bytes()
        self.run_cli("status", seconds=210)
        self.run_cli("status", seconds=220)
        self.assertEqual(before, (self.root / ".training/session.json").read_bytes())
        self.run_cli("phase", "thinking", seconds=240)
        self.run_cli("phase", "thinking", seconds=270)
        data, _ = self.finish(seconds=300)
        self.assertEqual(data["reading"], 2)
        self.assertEqual(data["thinking"], 3)

    def test_repeated_pause_resume_excludes_breaks(self):
        self.run_cli("start", "P")
        self.run_cli("pause", seconds=60)
        self.run_cli("pause", seconds=120)
        self.run_cli("resume", seconds=600)
        self.run_cli("resume", seconds=630)
        data, _ = self.finish(seconds=660)
        self.assertEqual(data["reading"], 2)

    def test_phase_switch_while_paused_stays_paused(self):
        self.run_cli("start", "P")
        self.run_cli("pause", seconds=60)
        self.run_cli("phase", "thinking", seconds=120)
        data, _ = self.finish(seconds=600)
        self.assertEqual(data["reading"], 1)
        self.assertEqual(data["thinking"], 0)

    def test_persisted_timer_across_processes(self):
        self.run_cli("start", "P")
        self.run_cli("pause", seconds=60)
        status_program = (
            "import sys; from datetime import datetime; "
            f"sys.path.insert(0, {str(REPO / 'scripts')!r}); import training; "
            f"sys.exit(training.main(['--root', {str(self.root)!r}, 'status'], "
            "now=datetime.fromisoformat('2026-12-10T16:00:00+00:00')))"
        )
        result = subprocess.run(
            [sys.executable, "-c", status_program],
            cwd=self.directory.name, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("paused", result.stdout)
        self.assertIn("1.000 min", result.stdout)
        # Read a running state in a separate process with a deterministic later clock.
        self.run_cli("resume", seconds=120)
        program = (
            "import sys; from datetime import datetime; "
            f"sys.path.insert(0, {str(REPO / 'scripts')!r}); import training; "
            f"sys.exit(training.main(['--root', {str(self.root)!r}, 'pause'], "
            "now=datetime.fromisoformat('2026-12-10T16:02:00+00:00')))"
        )
        result = subprocess.run([sys.executable, "-c", program], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.state()["seconds"]["reading"], 120)

    def test_real_cli_entrypoint_from_another_working_directory(self):
        for command in (("start", "real-cli-problem", "--mode", "thinking"), ("phase", "thinking"), ("pause",), ("resume",), ("finish", "--yes", "--result", "no_solution"), ("validate",)):
            result = subprocess.run(
                [sys.executable, str(REPO / "scripts/training.py"), "--root", str(self.root), *command],
                cwd=self.directory.name, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(self.records()), 1)

    def test_cross_midnight_and_taipei_date(self):
        self.run_cli("start", "P")
        data, _ = self.finish(seconds=180)
        self.assertEqual(data["reading"], 3)
        self.assertEqual(str(data["date"]), "2026-12-10")
        self.run_cli("start", "Q", seconds=180)
        self.assertEqual(self.state()["attempt"]["date"], "2026-12-11")

    def test_cross_utc_day(self):
        self.run_cli("start", "P")
        data, _ = self.finish(seconds=90000)
        self.assertEqual(data["reading"], 1500)

    def test_manual_correction_is_absolute_and_timer_continues(self):
        self.run_cli("start", "P")
        self.run_cli("set-time", "reading", "2.5", seconds=60)
        self.run_cli("set-time", "coding", "0", seconds=90)
        data, _ = self.finish(seconds=120)
        self.assertEqual(data["reading"], 3.5)
        self.assertEqual(data["coding"], 0)
        self.assertIsNone(data["debugging"])

    def test_manual_null_and_resume(self):
        self.run_cli("start", "P")
        self.run_cli("set-time", "reading", "null", seconds=30, expected=1)
        self.run_cli("pause", seconds=60)
        self.run_cli("set-time", "reading", "null", seconds=60)
        self.assertIsNone(self.state()["seconds"]["reading"])
        self.run_cli("resume", seconds=120)
        data, _ = self.finish(seconds=180)
        self.assertEqual(data["reading"], 1)

    def test_invalid_manual_time_does_not_change_state(self):
        self.run_cli("start", "P")
        before = (self.root / ".training/session.json").read_bytes()
        for value in ("-1", "NaN", "inf", "not-a-time", "1e308"):
            self.run_cli("set-time", "reading", value, seconds=30, expected=1)
            self.assertEqual(before, (self.root / ".training/session.json").read_bytes())

    def test_highest_assistance_is_preserved(self):
        self.run_cli("start", "P", "--assistance", "none")
        self.run_cli("assistance", "hint_3", seconds=10)
        self.run_cli("assistance", "hint_1", seconds=20)
        data, _ = self.finish("--assistance", "none")
        self.assertEqual(data["assistance"], "hint_3")

    def test_existing_active_session_is_not_overwritten(self):
        self.run_cli("start", "P")
        before = (self.root / ".training/session.json").read_bytes()
        self.run_cli("start", "Q", expected=1)
        self.assertEqual(before, (self.root / ".training/session.json").read_bytes())

    def test_corrupt_session_is_preserved(self):
        self.run_cli("start", "P")
        path = self.root / ".training/session.json"
        path.write_text('{"broken":')
        for command in (("start", "Q"), ("status",), ("resume",)):
            self.assertIn("Session 損壞", self.run_cli(*command, expected=1))
            self.assertEqual(path.read_text(), '{"broken":')

    def test_invalid_session_fields_produce_errors(self):
        self.run_cli("start", "P")
        original = self.state()
        for field, value in (("seconds", []), ("phase", "invalid"), ("last_event", "2026-12-10"), ("completed", "yes")):
            corrupted = dict(original)
            corrupted[field] = value
            (self.root / ".training/session.json").write_text(json.dumps(corrupted))
            self.run_cli("status", expected=1)

    def test_damaged_pending_document_is_not_published(self):
        self.run_cli("start", "P")
        session = self.state()
        session.update(running_since=None, final_document="not valid frontmatter")
        path = self.root / ".training/session.json"
        path.write_text(json.dumps(session))
        self.run_cli("finish", "--yes", seconds=60, expected=1)
        self.assertFalse(self.records())

    def test_concurrent_cli_does_not_modify_locked_session(self):
        self.run_cli("start", "P")
        path = self.root / ".training/session.json"
        before = path.read_bytes()
        with training.session_lock(self.root):
            result = subprocess.run(
                [sys.executable, str(REPO / "scripts/training.py"), "--root", str(self.root), "start", "Q"],
                capture_output=True, text=True,
            )
        self.assertEqual(result.returncode, 1)
        self.assertEqual(path.read_bytes(), before)
        self.run_cli("pause", seconds=60)

    def test_clock_rollback_is_rejected_without_mutation(self):
        self.run_cli("start", "P")
        before = (self.root / ".training/session.json").read_bytes()
        self.assertIn("時鐘倒退", self.run_cli("pause", seconds=-1, expected=1))
        self.assertEqual(before, (self.root / ".training/session.json").read_bytes())

    def test_finish_is_idempotent(self):
        self.run_cli("start", "P")
        self.finish()
        before = self.records()[0].read_bytes()
        self.run_cli("finish", "--yes", seconds=600)
        self.assertEqual(len(self.records()), 1)
        self.assertEqual(before, self.records()[0].read_bytes())

    def test_finish_recovery_after_publication_failure(self):
        self.run_cli("start", "P")
        real_write = training.atomic_write

        def fail_markdown(path, text, replace=True):
            if path.suffix == ".md":
                raise OSError("simulated disk failure")
            return real_write(path, text, replace)

        with patch.object(training, "atomic_write", side_effect=fail_markdown):
            self.run_cli("finish", "--yes", "--result", "no_solution", seconds=60, expected=1)
        self.assertIsNotNone(self.state()["final_document"])
        self.run_cli("start", "Q", seconds=120, expected=1)
        self.run_cli("finish", "--yes", seconds=600)
        data, _ = training.read_record(self.records()[0])
        self.assertEqual(data["reading"], 1)
        self.assertTrue(self.state()["completed"])

    def test_finish_recovery_after_file_published_before_state_save(self):
        self.run_cli("start", "P")
        real_save = training.save_session

        def fail_completed(root, session):
            if session["completed"]:
                raise OSError("simulated state failure")
            return real_save(root, session)

        with patch.object(training, "save_session", side_effect=fail_completed):
            self.run_cli("finish", "--yes", "--result", "no_solution", seconds=60, expected=1)
        self.assertEqual(len(self.records()), 1)
        self.assertFalse(self.state()["completed"])
        self.run_cli("finish", "--yes", seconds=600)
        self.assertEqual(len(self.records()), 1)
        self.assertTrue(self.state()["completed"])

    def test_existing_different_output_is_never_overwritten(self):
        self.run_cli("start", "P")
        path = self.root / "docs/training/attempts" / f"{self.state()['attempt']['id']}.md"
        path.write_text("existing user content")
        self.run_cli("finish", "--yes", "--result", "no_solution", seconds=60, expected=1)
        self.assertEqual(path.read_text(), "existing user content")
        self.assertIsNotNone(self.state()["final_document"])

    def test_correct_solution_requires_valid_proof_and_written_reasoning(self):
        self.run_cli("start", "P", "--mode", "thinking")
        for options in ((), ("--proof", "empirical"), ("--proof", "valid")):
            self.run_cli("finish", "--yes", "--result", "correct_solution", *options, seconds=60, expected=1)
        self.run_cli("finish", "--yes", "--result", "correct_solution", "--proof", "valid", "--correctness", "A complete user-supplied argument.", seconds=120)
        data, body = training.read_record(self.records()[0])
        self.assertEqual(data["reading"], 1)  # invalid finish already paused
        self.assertEqual(data["proof"], "valid")
        self.assertIn("A complete user-supplied argument.", body)

    def test_finish_needs_explicit_result(self):
        self.run_cli("start", "P")
        self.run_cli("finish", "--yes", seconds=60, expected=1)
        self.assertIsNone(self.state()["running_since"])
        self.assertFalse(self.records())

    def test_interactive_finish_cancel_and_retry(self):
        self.run_cli("start", "P")
        with patch.object(sys.stdin, "isatty", return_value=True), patch("builtins.input", side_effect=["no_solution", "none", "none", "observation", "wrong_idea", "n"]):
            self.run_cli("finish", seconds=60)
        self.assertFalse(self.records())
        self.assertIsNone(self.state()["running_since"])
        self.finish(seconds=600)
        data, _ = training.read_record(self.records()[0])
        self.assertEqual(data["reading"], 1)

    def test_interactive_eof_keeps_paused_session(self):
        self.run_cli("start", "P")
        with patch.object(sys.stdin, "isatty", return_value=True), patch("builtins.input", side_effect=EOFError):
            self.run_cli("finish", seconds=60, expected=1)
        self.assertIsNone(self.state()["running_since"])

    def test_modes_and_all_results_supported(self):
        for i, mode in enumerate(training.MODES):
            self.run_cli("start", "P", "--mode", mode, seconds=i * 120)
            self.finish(seconds=i * 120 + 60)
        for i, result in enumerate(training.RESULTS):
            offset = 1000 + i * 120
            self.run_cli("start", "P", seconds=offset)
            options = ["--proof", "valid", "--correctness", "User proof."] if result == "correct_solution" else []
            self.run_cli("finish", "--yes", "--result", result, *options, seconds=offset + 60)
        self.run_cli("validate")

    def test_thinking_cannot_record_first_submission_ac(self):
        self.run_cli("start", "P", "--mode", "thinking")
        self.run_cli("finish", "--yes", "--result", "ac", "--first-submission-ac", "yes", seconds=60, expected=1)

    def test_partial_scoring_and_first_submission_fields(self):
        self.run_cli("start", "P", "--contest-id", "contest-one")
        self.run_cli("finish", "--yes", "--result", "partial", "--score", "30", "--max-score", "100", "--submissions", "2", "--first-submission-ac", "no", seconds=60)
        data, _ = training.read_record(self.records()[0])
        self.assertEqual(data["score"], 30)
        self.assertEqual(data["contest_id"], "contest-one")
        self.assertIs(data["first_submission_ac"], False)

    def test_empty_data_is_valid_and_no_fake_statistics_generated(self):
        self.assertIn("0 筆", self.run_cli("validate"))
        self.assertFalse((self.root / "stats/training.json").exists())

    def test_templates_are_valid_but_not_default_samples(self):
        self.run_cli("validate", str(REPO / "docs/training/templates/attempt.md"), str(REPO / "docs/training/templates/contest.md"))
        self.assertIn("0 筆", self.run_cli("validate"))

    def test_duplicate_attempt_ids(self):
        self.run_cli("start", "P")
        self.finish()
        copy = self.records()[0].with_name("copy.md")
        copy.write_bytes(self.records()[0].read_bytes())
        self.assertIn("ID 重複", self.run_cli("validate", expected=1))

    def test_invalid_yaml_and_duplicate_keys(self):
        path = self.root / "docs/training/attempts/broken.md"
        for text in ("---\nid: [\n---\n", "---\nid: one\nid: two\n---\n", "---\n[]\n---\n", "---\nid: missing-end\n", "no frontmatter", "---\n!!python/object:os.system {}\n---\n"):
            path.write_text(text)
            self.run_cli("validate", expected=1)

    def test_invalid_numeric_fields_and_dates(self):
        data, body = training.read_record(REPO / "docs/training/templates/attempt.md")
        invalid = (("thinking", -1), ("reading", True), ("rating", float("nan")), ("score", float("inf")), ("reading", 10**1000), ("submissions", 1.5), ("date", "2026-02-30"), ("review", "tomorrow"), ("tags", None), ("mistakes", [123]), ("schema_version", True), ("mode", "unknown"), ("id", "../escape"))
        for field, value in invalid:
            with self.subTest(field=field, value=value), self.assertRaises(training.TrainingError):
                training.validate_record({**data, field: value}, body)

    def test_contest_record_is_metadata_not_timer_total(self):
        contest, body = training.read_record(REPO / "docs/training/templates/contest.md")
        contest.update(duration=240, score=50, potential_score=80, max_score=100)
        training.validate_record(contest, body, "contest")
        for values in ({"potential_score": 40}, {"max_score": 60}, {"duration": -1}):
            with self.assertRaises(training.TrainingError):
                training.validate_record({**contest, **values}, body, "contest")
        self.run_cli("start", "P", "--mode", "contest", "--contest-id", contest["id"])
        data, _ = self.finish()
        self.assertEqual(sum(data[p] or 0 for p in training.PHASES), 1)
        self.assertNotIn("duration", data)


class LegacyParserTests(unittest.TestCase):
    def test_empty_field_does_not_consume_comment_ending_or_next_field(self):
        for prefix in ("", "// ", "* "):
            for newline in ("\n", "\r\n"):
                text = newline.join(("/*", f"{prefix}Tags: dp", f"{prefix}Independent:", f"{prefix}Understanding: 5", f"{prefix}Mistakes:", "*/", "int main() {}"))
                self.assertEqual(legacy.get_field(text, "Mistakes"), "")
                self.assertEqual(legacy.get_field(text, "Independent"), "")
                self.assertEqual(legacy.get_integer_field(text, "Understanding"), 5)
                self.assertEqual(legacy.split_list_field(legacy.get_field(text, "Mistakes")), [])

    def test_nonempty_fields_and_legacy_weights_unchanged(self):
        text = "// Tags: dp, greedy\n* Independent: 4\nMistakes: wrong_idea, off_by_one */\n"
        self.assertEqual(legacy.split_list_field(legacy.get_field(text, "Tags")), ["dp", "greedy"])
        self.assertEqual(legacy.get_integer_field(text, "Independent"), 4)
        self.assertEqual(legacy.split_list_field(legacy.get_field(text, "Mistakes")), ["wrong_idea", "off_by_one"])
        self.assertEqual(legacy.WEIGHTS, {"independent": .30, "understanding": .25, "implementation": .25, "recognition": .20})


if __name__ == "__main__":
    unittest.main()
