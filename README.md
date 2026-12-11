# Coding_Practice

競程知識庫、題目程式與 TOI 訓練紀錄。

## 專案導覽

| 路徑 | 用途 |
| --- | --- |
| `docs/problems/` | 舊有題目程式，保留原結構 |
| `docs/problem_solutions/` | 題解筆記 |
| `docs/techniques/` | 演算法知識與技巧 |
| `docs/mindset_and_implementation/` | 心態、策略與實作原則 |
| `docs/templates/` | C++ 演算法模板 |
| [docs/training/](docs/training/index.md) | v0.1 / v0.2 訓練格式、模板與操作說明 |
| `scripts/`、`stats/` | CLI、統計程式與原有分類資料 |
| `tests/` | Training CLI 與舊解析器回歸測試 |
| [inbox/](inbox/README.md) | 尚待確認來源的程式與草稿 |

## 記錄一次練習

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-training.txt
python3 scripts/training.py start CF-XXXX-C --mode thinking
python3 scripts/training.py phase thinking
python3 scripts/training.py finish
```

不必 AC 或寫 C++ 也能記錄；關閉 CLI 後計時狀態會保留，休息前請 `pause`。
詳見 [Training 使用說明](docs/training/index.md)。本版尚未提供訓練統計與 Dashboard。

第一次使用請看 [CLI 操作教學](docs/training/cli-guide.md)，包含從 `scripts/` 操作、純思考結束與結果填寫。

## 統計

## Daily Solved Problems

![daily solved](docs/public/heatmap.svg)

預期題數： $38 \times (7 + 5) = 456$

<!-- STATS_START -->

| 知識點 | 題數 | 已評分 | 獨立 | 理解 | 實作 | 辨識 | 熟練度 | 等級 | 常見錯誤 | 最近練習 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `alternating_color_path` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `average_extremum` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `bellman_ford` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `binary_lifting` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `binary_search_on_sparse_table` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `binary_tree` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `bit_functions` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `carry_system` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `cycle_dp` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `difference_on_tree` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `distinct_value_queries` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `divide_and_conquer` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `dsu` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `dynamic_kth_extremum` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `euler_tour_techique` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `expected_value` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `floyd_warshall` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `game_theory_dp` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `gcd` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `hash_table` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `hex_map_implementation` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `kth_extremum` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `kth_shortest_path` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `lcm` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `lcs` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `median_extremum` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `memoized_search` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `micro_scan_line` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `minimax_problems` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `minimum_cycle` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `monotonicity_extremum` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `mst` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `negative_cycle` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `order_statistic_tree` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `pairing_greedy` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `path_on_grid_dp` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `prefix_xor` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `probability` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `pruning` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `range_greedy` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `rmq` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `sparse_table` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `state_compression_dp` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `steiner_tree` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `subsequence_greedy` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `ternary_search` | 0 | 0 | - | - | - | - | - | 尚未使用 | - | - |
| `modulo` | 6 | 4 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-08-29 |
| `multiple_enumeration` | 5 | 1 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-27 |
| `equation_optimize` | 4 | 4 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-30 |
| `graph` | 4 | 3 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-08 |
| `bit_enumeration` | 3 | 3 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-26 |
| `constructive` | 3 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-27 |
| `bfs` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-08-22 |
| `fenwick_tree` | 2 | 1 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-11-07 |
| `interactive` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | debugging_slow(1) | 2026-07-11 |
| `knapsack_problems` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-23 |
| `muiti_source` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | reading_misunderstanding(1), template_not_familiar(1) | 2026-08-22 |
| `permutation` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-27 |
| `prime` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-08-07 |
| `stack` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | wrong_proof(1) | 2026-08-06 |
| `state_compression` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-27 |
| `structural_bounds` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-24 |
| `swap_linked_technique` | 2 | 1 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-08-07 |
| `vector` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-27 |
| `custom_containers` | 1 | 1 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-04-25 |
| `different_side_two_pointer` | 1 | 1 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-04 |
| `palindrome_problems` | 1 | 1 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-25 |
| `priority_queue` | 1 | 1 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-09 |
| `sequence_containers` | 1 | 1 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-07-02 |
| `sliding_window` | 1 | 1 | 5.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 100.0% | 精通 | - | 2026-08-22 |
| `graph_modeling` | 5 | 4 | 5.0/5 | 4.8/5 | 5.0/5 | 5.0/5 | 98.8% | 精通 | - | 2026-07-12 |
| `lower_upper_bound` | 3 | 3 | 5.0/5 | 5.0/5 | 5.0/5 | 4.7/5 | 98.7% | 精通 | - | 2026-07-23 |
| `observation` | 10 | 7 | 4.7/5 | 5.0/5 | 5.0/5 | 5.0/5 | 98.3% | 精通 | wrong_idea(1), wrong_proof(1) | 2026-11-07 |
| `sort` | 2 | 2 | 5.0/5 | 5.0/5 | 5.0/5 | 4.5/5 | 98.0% | 精通 | - | 2026-06-13 |
| `same_side_two_pointer` | 3 | 3 | 5.0/5 | 4.7/5 | 5.0/5 | 4.7/5 | 97.0% | 精通 | debugging_slow(1), overcomplicated_solution(1), wrong_idea(1) | 2026-07-11 |
| `associative_containers` | 9 | 8 | 4.8/5 | 4.9/5 | 4.9/5 | 4.9/5 | 96.8% | 精通 | wrong_proof(1) | 2026-11-07 |
| `dfs` | 10 | 9 | 4.9/5 | 4.8/5 | 4.7/5 | 5.0/5 | 96.6% | 精通 | reading_misunderstanding(1), wrong_complexity(1) | 2026-08-29 |
| `dijkstra` | 3 | 3 | 4.7/5 | 4.7/5 | 5.0/5 | 5.0/5 | 96.3% | 精通 | reading_misunderstanding(1), template_not_familiar(1) | 2026-07-29 |
| `greedy` | 24 | 23 | 4.8/5 | 4.8/5 | 4.8/5 | 4.8/5 | 96.0% | 精通 | debugging_slow(1), overcomplicated_solution(1), special_case_not_found(1) | 2026-11-07 |
| `math` | 6 | 5 | 4.6/5 | 5.0/5 | 5.0/5 | 4.6/5 | 96.0% | 精通 | - | 2026-08-29 |
| `difference` | 4 | 4 | 4.5/5 | 5.0/5 | 5.0/5 | 4.5/5 | 95.0% | 精通 | overcomplicated_solution(1) | 2026-08-07 |
| `monotonic_sequence` | 1 | 1 | 5.0/5 | 5.0/5 | 4.0/5 | 5.0/5 | 95.0% | 精通 | - | 2026-04-18 |
| `geometry` | 3 | 2 | 4.5/5 | 5.0/5 | 4.5/5 | 5.0/5 | 94.5% | 精通 | integer_overflow(1) | 2026-07-24 |
| `range_dp` | 7 | 6 | 4.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 94.0% | 精通 | constant(1) | 2026-07-30 |
| `binary_search` | 3 | 1 | 4.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 94.0% | 精通 | - | 2026-11-07 |
| `matrix` | 2 | 1 | 4.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 94.0% | 精通 | - | 2026-07-12 |
| `parity` | 1 | 1 | 4.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 94.0% | 精通 | debugging_slow(1), off_by_one(1), too_slow_solving(1) | 2026-07-11 |
| `tree` | 3 | 2 | 5.0/5 | 4.5/5 | 4.0/5 | 5.0/5 | 92.5% | 精通 | reading_misunderstanding(1) | 2026-07-27 |
| `find_cycle` | 2 | 2 | 4.5/5 | 4.5/5 | 4.5/5 | 5.0/5 | 92.0% | 精通 | - | 2026-08-22 |
| `rolling_hash` | 3 | 2 | 3.5/5 | 5.0/5 | 5.0/5 | 5.0/5 | 91.0% | 精通 | - | 2026-08-06 |
| `tree_dp` | 3 | 2 | 3.5/5 | 5.0/5 | 5.0/5 | 5.0/5 | 91.0% | 精通 | - | 2026-07-15 |
| `subtree_merge_dp` | 2 | 2 | 3.5/5 | 5.0/5 | 5.0/5 | 5.0/5 | 91.0% | 精通 | - | 2026-07-15 |
| `implementation` | 2 | 1 | 5.0/5 | 4.0/5 | 4.0/5 | 5.0/5 | 90.0% | 精通 | reading_misunderstanding(1) | 2026-11-07 |
| `1d_prefix_sum` | 11 | 7 | 4.4/5 | 4.4/5 | 4.4/5 | 4.7/5 | 89.7% | 熟練 | debugging_slow(1), not_learned(1), overcomplicated_solution(1) | 2026-08-29 |
| `binary_search_on_segment_tree` | 1 | 1 | 3.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 88.0% | 熟練 | - | 2026-07-10 |
| `delayed_greedy` | 1 | 1 | 3.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 88.0% | 熟練 | - | 2026-08-07 |
| `digit_dp` | 1 | 1 | 3.0/5 | 5.0/5 | 5.0/5 | 5.0/5 | 88.0% | 熟練 | - | 2026-07-11 |
| `counting_equivalent_states` | 3 | 2 | 4.0/5 | 5.0/5 | 4.0/5 | 4.5/5 | 87.0% | 熟練 | debugging_slow(1), overcomplicated_solution(1) | 2026-07-06 |
| `dp` | 11 | 7 | 4.0/5 | 4.7/5 | 4.7/5 | 3.9/5 | 86.6% | 熟練 | wrong_idea(2), debugging_slow(1) | 2026-11-14 |
| `segment_tree` | 5 | 5 | 2.6/5 | 5.0/5 | 5.0/5 | 5.0/5 | 85.6% | 熟練 | - | 2026-07-10 |
| `complicated_implementation` | 1 | 1 | 5.0/5 | 4.0/5 | 3.0/5 | 5.0/5 | 85.0% | 熟練 | reading_misunderstanding(1) | 2026-06-12 |
| `inclusion_exclusion` | 2 | 1 | 3.0/5 | 5.0/5 | 5.0/5 | 4.0/5 | 84.0% | 熟練 | - | 2026-04-26 |
| `2d_map_implementation` | 4 | 4 | 4.0/5 | 4.0/5 | 4.0/5 | 4.8/5 | 83.0% | 熟練 | not_learned(1), overcomplicated_solution(1) | 2026-06-13 |
| `lca` | 1 | 1 | 5.0/5 | 3.0/5 | 5.0/5 | 1.0/5 | 74.0% | 可使用 | wrong_recognition(1) | 2026-07-04 |
| `weighted_interval_scheduling_dp` | 1 | 1 | 3.0/5 | 5.0/5 | 5.0/5 | 1.0/5 | 72.0% | 可使用 | not_learned(1), overcomplicated_solution(1) | 2026-06-12 |
| `combinatorics` | 2 | 1 | 1.0/5 | 2.0/5 | 2.0/5 | 4.0/5 | 42.0% | 學習中 | not_learned(1) | 2026-05-16 |
| `2d_prefix_sum` | 1 | 1 | 1.0/5 | 2.0/5 | 2.0/5 | 4.0/5 | 42.0% | 學習中 | not_learned(1) | 2026-06-06 |
| `partition_dp` | 2 | 0 | - | - | - | - | - | 未評分 | - | 2026-04-15 |
| `answer_enumeration` | 1 | 0 | - | - | - | - | - | 未評分 | - | 2026-03-13 |
| `bitwise_operators` | 1 | 0 | - | - | - | - | - | 未評分 | - | 2026-03-13 |
| `discretization` | 1 | 0 | - | - | - | - | - | 未評分 | - | 2026-11-07 |
| `meet_in_the_middle_enumeration` | 1 | 0 | - | - | - | - | - | 未評分 | - | 2026-03-13 |
| `recursive_enumeration` | 1 | 0 | - | - | - | - | - | 未評分 | - | 2026-04-05 |
| `topological_sort` | 1 | 0 | - | - | - | - | - | 未評分 | - | 2026-03-13 |

<!-- STATS_END -->

<!-- MISTAKES_START -->

| 錯誤類型 | 次數 |
| --- | ---: |
| `overcomplicated_solution` | 6 |
| `debugging_slow` | 4 |
| `wrong_idea` | 4 |
| `not_learned` | 3 |
| `reading_misunderstanding` | 3 |
| `wrong_proof` | 2 |
| `constant` | 1 |
| `integer_overflow` | 1 |
| `off_by_one` | 1 |
| `special_case_not_found` | 1 |
| `template_not_familiar` | 1 |
| `too_slow_solving` | 1 |
| `wrong_complexity` | 1 |
| `wrong_greedy_choice` | 1 |
| `wrong_recognition` | 1 |

<!-- MISTAKES_END -->
