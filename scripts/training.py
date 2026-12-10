#!/usr/bin/env python3
"""Local training records and persistent phase timer (Python 3.10+)."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
import json
import math
import os
from pathlib import Path
import re
import sys
import tempfile
import uuid

try:
    import yaml
except ImportError:
    raise SystemExit("請先執行 python -m pip install -r requirements-training.txt")


PHASES = ("reading", "thinking", "verification", "coding", "debugging")
MODES = ("thinking", "verification", "solving", "contest", "upsolving", "review", "learning")
RESULTS = ("ac", "partial", "correct_solution", "unverified_solution", "wrong_solution", "no_solution")
ASSISTANCE = ("none", "hint_1", "hint_2", "hint_3", "editorial", "full_code")
PROOFS = ("valid", "incomplete", "invalid", "empirical", "none", "not_applicable")
TAIPEI = timezone(timedelta(hours=8))
ROOT = Path(__file__).resolve().parents[1]
NOTE_HEADINGS = ("Key Observation", "Failed Approaches", "Correctness", "Complexity", "Lesson")


class TrainingError(ValueError):
    """An actionable input/storage error; never replace damaged user data."""


class UniqueSafeLoader(yaml.SafeLoader):
    """Safe YAML with duplicate-key rejection, rather than silent data loss."""


def unique_mapping(loader, node, deep=False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str):
            raise TrainingError("YAML 欄位名稱必須是字串")
        if key in mapping:
            raise TrainingError(f"YAML 欄位重複：{key}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueSafeLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def now_utc():
    return datetime.now(timezone.utc)


def timestamp(value):
    if not isinstance(value, str):
        raise TrainingError("Session 時間戳必須是含時區的 ISO 字串")
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError as exc:
        raise TrainingError("Session 時間戳損壞") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise TrainingError("Session 時間戳缺少時區")
    return parsed


def iso_date(value, field):
    if isinstance(value, datetime) or not isinstance(value, (str, date)):
        raise TrainingError(f"{field} 必須是 YYYY-MM-DD")
    try:
        parsed = date.fromisoformat(str(value))
    except ValueError as exc:
        raise TrainingError(f"{field} 必須是 YYYY-MM-DD") from exc
    if parsed.isoformat() != str(value):
        raise TrainingError(f"{field} 必須是 YYYY-MM-DD")
    return parsed.isoformat()


def nonnegative(value, field, integer=False):
    if value is None:
        return
    expected = (int,) if integer else (int, float)
    try:
        valid = not isinstance(value, bool) and isinstance(value, expected) and math.isfinite(value) and value >= 0
    except OverflowError:
        valid = False
    if not valid:
        raise TrainingError(f"{field} 必須是非負{'整數' if integer else '有限數字'}或 null")


def validate_metadata(data, kind="attempt"):
    if not isinstance(data, dict):
        raise TrainingError("Frontmatter 必須是 YAML mapping")
    if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        raise TrainingError("schema_version 必須是整數 1")
    identifier = data.get("id")
    if not isinstance(identifier, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", identifier):
        raise TrainingError("id 須由英數字開頭，僅含英數字、底線、連字號或句點")
    iso_date(data.get("date"), "date")
    if kind == "contest":
        for field in ("duration", "score", "potential_score", "max_score"):
            nonnegative(data.get(field), field)
        nonnegative(data.get("year"), "year", integer=True)
        actual, potential = data.get("score"), data.get("potential_score")
        if actual is not None and potential is not None and potential < actual:
            raise TrainingError("potential_score 不可小於 score")
        if data.get("max_score") is not None:
            for field in ("score", "potential_score"):
                if data.get(field) is not None and data[field] > data["max_score"]:
                    raise TrainingError(f"{field} 不可大於 max_score")
        for field in ("source", "url"):
            if data.get(field) is not None and not isinstance(data[field], str):
                raise TrainingError(f"{field} 必須是字串或 null")
        return
    if not isinstance(data.get("problem"), str) or not data["problem"].strip():
        raise TrainingError("problem 必須是非空白字串")
    if data.get("mode") not in MODES:
        raise TrainingError(f"mode 必須是 {', '.join(MODES)}")
    for field, choices in (("result", RESULTS), ("assistance", ASSISTANCE), ("proof", PROOFS)):
        if data.get(field) is not None and data[field] not in choices:
            raise TrainingError(f"{field} 必須是 {', '.join(choices)} 或 null")
    for field in (*PHASES, "score", "max_score", "rating"):
        nonnegative(data.get(field), field)
    nonnegative(data.get("submissions"), "submissions", integer=True)
    if data.get("first_submission_ac") is not None and type(data["first_submission_ac"]) is not bool:
        raise TrainingError("first_submission_ac 必須是 true、false 或 null")
    if data.get("score") is not None and data.get("max_score") is not None and data["score"] > data["max_score"]:
        raise TrainingError("score 不可大於 max_score")
    for field in ("source", "url", "contest_id", "code", "solution"):
        if data.get(field) is not None and not isinstance(data[field], str):
            raise TrainingError(f"{field} 必須是字串或 null")
    if data.get("review") is not None:
        iso_date(data["review"], "review")
    for field in ("tags", "mistakes"):
        values = data.get(field, [])
        if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
            raise TrainingError(f"{field} 必須是非空白字串的陣列，可用 []")
    if data.get("result") == "correct_solution" and data.get("proof") != "valid":
        raise TrainingError("correct_solution 需要 proof: valid，並寫下完整 Correctness 論證")
    if data.get("first_submission_ac") is not None:
        if data["mode"] in ("thinking", "verification", "learning"):
            raise TrainingError("純思考／驗證／學習不填 first_submission_ac")
        if data.get("submissions") is not None and data["submissions"] < 1:
            raise TrainingError("first_submission_ac 有值時 submissions 不可為 0")
        if data["first_submission_ac"] and data.get("result") != "ac":
            raise TrainingError("first_submission_ac: true 需要 result: ac")


def correctness_text(body):
    match = re.search(r"^# Correctness[ \t]*\r?\n(.*?)(?=^# |\Z)", body, re.MULTILINE | re.DOTALL)
    return match.group(1).strip() if match else ""


def validate_record(data, body, kind="attempt"):
    validate_metadata(data, kind)
    if kind == "attempt" and data.get("result") == "correct_solution" and not correctness_text(body):
        raise TrainingError("correct_solution 需要在 # Correctness 寫下論證；CLI 不會判斷證明是否正確")


def parse_record(text):
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        raise TrainingError("缺少 YAML Frontmatter 開頭 ---")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise TrainingError("缺少 YAML Frontmatter 結尾 ---")
    try:
        data = yaml.load("".join(lines[1:end]), Loader=UniqueSafeLoader)
    except (yaml.YAMLError, RecursionError) as exc:
        raise TrainingError(f"YAML 格式錯誤：{exc}") from exc
    return data, "".join(lines[end + 1:])


def read_record(path):
    return parse_record(path.read_text(encoding="utf-8"))


def render_record(data, notes=None):
    notes = notes or {}
    body = "\n".join(f"# {heading}\n\n{notes.get(heading, '').strip()}\n" for heading in NOTE_HEADINGS)
    validate_record(data, body)
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False) + "---\n\n" + body


def atomic_write(path, text, replace=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary = Path(name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as output:
            output.write(text)
            output.flush()
            os.fsync(output.fileno())
        if replace:
            os.replace(temporary, path)
        else:
            # Linking a fully written file publishes atomically and never overwrites.
            os.link(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


@contextmanager
def session_lock(root):
    directory = root / ".training"
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / "session.lock").open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            lock.seek(0)
            lock.write(b"0")
            lock.flush()
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            yield
        finally:
            if os.name == "nt":
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(lock, fcntl.LOCK_UN)


def save_session(root, session):
    atomic_write(root / ".training/session.json", json.dumps(session, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def load_session(root):
    path = root / ".training/session.json"
    if not path.exists():
        return None
    try:
        session = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(session, dict) or type(session.get("schema_version")) is not int or session["schema_version"] != 1:
            raise TrainingError("不支援的 Session 格式")
        validate_metadata(session["attempt"])
        if session["phase"] not in PHASES or not isinstance(session["seconds"], dict) or set(session["seconds"]) != set(PHASES):
            raise TrainingError("Session 階段資料損壞")
        for phase, seconds in session["seconds"].items():
            nonnegative(seconds, phase)
        last = timestamp(session["last_event"])
        if session["running_since"] is not None:
            if timestamp(session["running_since"]) > last or session["seconds"][session["phase"]] is None:
                raise TrainingError("Session 計時狀態不一致")
        if type(session["completed"]) is not bool:
            raise TrainingError("Session 完成狀態損壞")
        if session["final_document"] is not None and not isinstance(session["final_document"], str):
            raise TrainingError("Session 待輸出文件損壞")
        if (session["completed"] or session["final_document"] is not None) and session["running_since"] is not None:
            raise TrainingError("已完成的 Session 不可繼續計時")
        if session["completed"] and session["final_document"] is None:
            raise TrainingError("Session 缺少完成紀錄")
        if session["final_document"] is not None:
            metadata, body = parse_record(session["final_document"])
            validate_record(metadata, body)
            if metadata["id"] != session["attempt"]["id"]:
                raise TrainingError("Session 與待輸出的 Attempt ID 不一致")
        return session
    except (ValueError, KeyError, TypeError, RecursionError) as exc:
        raise TrainingError(f"Session 損壞，原檔保留於 {path}；請備份後修復：{exc}") from exc


def require_active(session):
    if session is None:
        raise TrainingError("目前沒有 Session，請先 start")
    if session["completed"]:
        raise TrainingError("上一筆已完成，請 start 新的 Attempt")
    if session["final_document"] is not None:
        raise TrainingError("有待輸出的完成紀錄，請再次 finish 復原")


def settle(session, now):
    if now < timestamp(session["last_event"]):
        raise TrainingError("系統時鐘倒退；請校正時間後重試，Session 未變更")
    if session["running_since"] is not None:
        seconds = (now - timestamp(session["running_since"])).total_seconds()
        session["seconds"][session["phase"]] += seconds
        session["running_since"] = now.isoformat()
    session["last_event"] = now.isoformat()


def higher_assistance(previous, current):
    known = [value for value in (previous, current) if value is not None]
    return max(known, key=ASSISTANCE.index) if known else None


def show_status(session, now):
    if session is None:
        print("目前沒有 Session。")
        return
    preview = deepcopy(session)
    if not preview["completed"] and preview["final_document"] is None:
        settle(preview, now)
    print(f"Problem: {preview['attempt']['problem']}\nMode: {preview['attempt']['mode']}\nID: {preview['attempt']['id']}")
    state = "completed" if preview["completed"] else "pending finish" if preview["final_document"] else "running" if preview["running_since"] else "paused"
    print(f"State: {state}\nPhase: {preview['phase']}")
    for phase in PHASES:
        value = preview["seconds"][phase]
        print(f"{phase:14} {'—' if value is None else f'{value / 60:.3f} min'}")
    total = sum(value for value in preview["seconds"].values() if value is not None)
    print(f"Total: {total / 60:.3f} min\nAssistance: {preview['attempt'].get('assistance') or '未紀錄'}")


def start_session(args, now):
    problem = args.problem.strip()
    slug = re.sub(r"[^a-z0-9]+", "-", problem.lower()).strip("-")[:48] or "attempt"
    attempt_date = iso_date(args.date, "date") if args.date else now.astimezone(TAIPEI).date().isoformat()
    metadata = {
        "schema_version": 1, "id": f"{attempt_date}-{slug}-{uuid.uuid4().hex[:12]}",
        "date": attempt_date, "problem": problem, "source": args.source, "url": args.url,
        "rating": args.rating, "mode": args.mode, "contest_id": args.contest_id,
        **{phase: None for phase in PHASES},
        "result": None, "assistance": args.assistance, "proof": None,
        "submissions": None, "first_submission_ac": None, "score": None, "max_score": None,
        "tags": args.tag or [], "mistakes": [], "review": None, "code": args.code, "solution": args.solution,
    }
    validate_metadata(metadata)
    return {
        "schema_version": 1, "attempt": metadata, "phase": args.phase,
        "seconds": {phase: 0 if phase == args.phase else None for phase in PHASES},
        "running_since": now.isoformat(), "last_event": now.isoformat(),
        "final_document": None, "completed": False,
    }


def choose(label, choices, default=None):
    suffix = f" [{default}]" if default is not None else " [留白＝未紀錄]"
    while True:
        value = input(f"{label} ({', '.join(choices)}){suffix}: ").strip()
        if not value:
            return default
        if value in choices:
            return value
        print("請輸入列出的選項。")


def publish_attempt(root, session):
    destination = root / "docs/training/attempts" / f"{session['attempt']['id']}.md"
    document = session["final_document"]
    if destination.exists():
        if destination.read_text(encoding="utf-8") != document:
            raise TrainingError(f"輸出檔已存在且內容不同，未覆寫：{destination}")
    else:
        atomic_write(destination, document, replace=False)
    session["completed"] = True
    save_session(root, session)
    print(f"已儲存：{destination}")


def finish_session(root, session, args, now):
    if session is None:
        raise TrainingError("目前沒有 Session，請先 start")
    if session["final_document"] is not None:
        publish_attempt(root, session)
        return
    require_active(session)
    settle(session, now)
    session["running_since"] = None
    # Stop before prompting: writing the retrospective is not solving time.
    save_session(root, session)
    data = deepcopy(session["attempt"])
    for field in ("result", "assistance", "proof", "submissions", "first_submission_ac", "score", "max_score", "review"):
        value = getattr(args, field)
        if value is not None:
            data[field] = higher_assistance(data.get(field), value) if field == "assistance" else value
    if args.tag is not None:
        data["tags"] = args.tag
    if args.mistake is not None:
        data["mistakes"] = args.mistake
    notes = {"Key Observation": args.observation or "", "Correctness": args.correctness or "", "Lesson": args.lesson or ""}
    if not args.yes:
        if not sys.stdin.isatty():
            raise TrainingError("非互動環境請提供 --yes --result ...；Session 已暫停保留")
        show_status(session, now)
        if data["result"] is None:
            data["result"] = choose("Result（必填）", RESULTS)
        if data["assistance"] is None:
            data["assistance"] = choose("Assistance", ASSISTANCE)
        if data["proof"] is None:
            data["proof"] = choose("Proof", PROOFS)
        if not notes["Key Observation"]:
            notes["Key Observation"] = input("Key observation（可留白）: ").strip()
        if data["result"] == "correct_solution" and not notes["Correctness"]:
            notes["Correctness"] = input("Correctness 論證（必填，可存檔後補充細節）: ").strip()
        if args.mistake is None:
            data["mistakes"] = [v.strip() for v in input("Mistakes（逗號分隔，可留白）: ").split(",") if v.strip()]
    if data["result"] is None:
        raise TrainingError("finish 必須提供 result；不知道解法可記 no_solution")
    for phase, seconds in session["seconds"].items():
        data[phase] = None if seconds is None else round(seconds / 60, 6)
    document = render_record(data, notes)
    if not args.yes and input("Save attempt? [Y/n]: ").strip().lower() not in ("", "y", "yes"):
        print("尚未輸出；Session 已暫停保留，可再次 finish 或 resume。")
        return
    session["final_document"] = document
    session["attempt"] = data
    # A retry can recover even if publication or the final state write fails.
    save_session(root, session)
    publish_attempt(root, session)


def validate_paths(root, paths):
    selected = [Path(p) for p in paths] if paths else [root / "docs/training/attempts", root / "docs/training/contests"]
    files = set()
    for path in selected:
        if not path.exists():
            raise TrainingError(f"找不到：{path}")
        files.update(path.rglob("*.md") if path.is_dir() else [path])
    identifiers = {}
    errors = []
    count = 0
    for path in sorted(files):
        if path.name == "README.md":
            continue
        try:
            data, body = read_record(path)
            kind = "contest" if "contests" in path.parts or (isinstance(data, dict) and "duration" in data and "problem" not in data) else "attempt"
            validate_record(data, body, kind)
            if data["id"] in identifiers:
                raise TrainingError(f"ID 重複，另一筆在 {identifiers[data['id']]}")
            identifiers[data["id"]] = path
            count += 1
        except (TrainingError, OSError, UnicodeError) as exc:
            errors.append(f"{path}: {exc}")
    if errors:
        raise TrainingError("\n".join(errors))
    print(f"驗證通過：{count} 筆紀錄。")


def make_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="資料所在 repository（預設為腳本上層）")
    sub = parser.add_subparsers(dest="command", required=True)
    start = sub.add_parser("start", help="開始一次嘗試；不覆蓋未完成 Session")
    start.add_argument("problem")
    start.add_argument("--mode", choices=MODES, default="solving")
    start.add_argument("--phase", choices=PHASES, default="reading")
    for field in ("source", "url", "contest-id", "code", "solution", "date"):
        start.add_argument(f"--{field}")
    start.add_argument("--rating", type=float)
    start.add_argument("--tag", action="append")
    start.add_argument("--assistance", choices=ASSISTANCE)
    phase = sub.add_parser("phase", help="切換階段；已暫停時保持暫停")
    phase.add_argument("phase", choices=PHASES)
    for command in ("pause", "resume", "status"):
        sub.add_parser(command)
    edit = sub.add_parser("set-time", help="覆寫某階段累計分鐘，或設為 null；仍在跑的階段不能設 null")
    edit.add_argument("phase", choices=PHASES)
    edit.add_argument("minutes", help="非負分鐘數或 null")
    assistance = sub.add_parser("assistance", help="記錄收到的最高提示等級，不可降級")
    assistance.add_argument("level", choices=ASSISTANCE)
    finish = sub.add_parser("finish", help="停止計時並產生 Attempt Markdown")
    finish.add_argument("--yes", "-y", action="store_true", help="跳過互動，需明確提供 --result")
    finish.add_argument("--result", choices=RESULTS)
    finish.add_argument("--assistance", choices=ASSISTANCE)
    finish.add_argument("--proof", choices=PROOFS)
    finish.add_argument("--submissions", type=int)
    finish.add_argument("--first-submission-ac", choices=("yes", "no"))
    finish.add_argument("--score", type=float)
    finish.add_argument("--max-score", type=float)
    finish.add_argument("--review")
    finish.add_argument("--tag", action="append")
    finish.add_argument("--mistake", action="append")
    for field in ("observation", "correctness", "lesson"):
        finish.add_argument(f"--{field}")
    validate = sub.add_parser("validate", help="驗證 Attempt／Contest YAML 與重複 ID")
    validate.add_argument("paths", nargs="*")
    return parser


def main(argv=None, now=None):
    args = make_parser().parse_args(argv)
    root = args.root.resolve()
    now = now or now_utc()
    try:
        if args.command == "validate":
            validate_paths(root, args.paths)
            return 0
        with session_lock(root):
            session = load_session(root)
            if args.command == "status":
                show_status(session, now)
                return 0
            if args.command == "start":
                if session is not None and not session["completed"]:
                    raise TrainingError("已有未完成 Session；請先 finish，或用 status／resume 繼續")
                session = start_session(args, now)
            elif args.command == "finish":
                if args.first_submission_ac is not None:
                    args.first_submission_ac = args.first_submission_ac == "yes"
                finish_session(root, session, args, now)
                return 0
            else:
                require_active(session)
                settle(session, now)
                if args.command == "phase":
                    session["phase"] = args.phase
                    if session["seconds"][args.phase] is None:
                        session["seconds"][args.phase] = 0
                elif args.command == "pause":
                    session["running_since"] = None
                elif args.command == "resume":
                    session["running_since"] = now.isoformat()
                    if session["seconds"][session["phase"]] is None:
                        session["seconds"][session["phase"]] = 0
                elif args.command == "set-time":
                    try:
                        value = None if args.minutes == "null" else float(args.minutes)
                    except ValueError as exc:
                        raise TrainingError("時間須是非負分鐘數或 null") from exc
                    nonnegative(value, args.phase)
                    if value is None and args.phase == session["phase"] and session["running_since"] is not None:
                        raise TrainingError("正在計時的階段不能設為 null；請先 pause")
                    session["seconds"][args.phase] = None if value is None else value * 60
                    nonnegative(session["seconds"][args.phase], args.phase)
                elif args.command == "assistance":
                    session["attempt"]["assistance"] = higher_assistance(session["attempt"].get("assistance"), args.level)
            save_session(root, session)
            show_status(session, now)
        return 0
    except (TrainingError, OSError, UnicodeError) as exc:
        print(f"錯誤：{exc}", file=sys.stderr)
        return 1
    except (EOFError, KeyboardInterrupt):
        print("\n已中止互動；Session 保留，可用 status 查看或 finish 重試。", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
