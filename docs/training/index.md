# Training v0.1 / v0.2

記錄每一次練習，即使沒有寫程式、沒有找到解法，也可以保存 Attempt。
本版提供 Markdown 資料格式與本地計時 CLI；統計、Dashboard、比賽多題切換留待後續版本。

第一次使用請先看 [CLI 操作教學](./cli-guide.md)，包含環境設定、Thinking 練習、結果填寫與常見問題。

## 開始使用

需要 Python 3.10 以上。從 repository 根目錄執行：

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-training.txt
python3 scripts/training.py start CF-XXXX-C --mode thinking
python3 scripts/training.py phase thinking
python3 scripts/training.py phase verification
python3 scripts/training.py finish
```

`finish` 先停止計時，再詢問結果、提示程度、證明、觀察與錯誤，確認後保存。
可選欄位留白就是未紀錄，不會推定你獨立解題或已完成證明。
若未找到解法，選 `no_solution`，這也是應該保留的訓練資料。

不需要互動時，例如記錄未解出的練習：

```bash
python3 scripts/training.py finish --yes --result no_solution --assistance none
```

純思考推導成功，需明確記錄 `valid`，並留下正確性論證：

```bash
python3 scripts/training.py finish --yes --result correct_solution --assistance none --proof valid --correctness '填寫你的實際論證'
```

CLI 只驗證欄位一致性與論證是否填寫，**不會判斷證明是否正確**。
請自行檢查或請教練審閱；對拍通過用 `empirical`，不能當成數學證明。
無法確認正確性時，使用 `unverified_solution`。

## 計時指令

| 指令 | 行為 |
| --- | --- |
| `start PROBLEM --mode MODE` | 開始新 Attempt，預設從 reading 計時 |
| `start PROBLEM --mode thinking --phase thinking` | 直接從 thinking 計時 |
| `phase PHASE` | 結束前一階段並切換；暫停中切換仍保持暫停 |
| `pause` | 暫停，休息時間不累計；重複執行不會多算 |
| `resume` | 恢復目前階段；重複執行不會多算 |
| `status` | 查看累計時間，不修改計時資料 |
| `set-time thinking 25.5` | 將 thinking 累計時間改為 25.5 分鐘，不是加上 25.5 |
| `set-time coding null` | 改為未紀錄；仍在計時的階段需先暫停 |
| `assistance hint_2` | 記錄最高提示等級；之後收到 hint_1 不會降低紀錄 |
| `finish` | 暫停、填寫結果、保存 Markdown |
| `validate` | 驗證 attempts/、contests/ 的 YAML、欄位與重複 ID |
| `validate PATH ...` | 驗證指定紀錄或資料夾 |

完整參數可用 `python3 scripts/training.py --help`、`start --help`、`finish --help` 查看。
從其他目錄執行腳本仍會使用該腳本所在 repository；測試或管理其他資料時可在子指令前加 `--root PATH`。

一次只有一個未完成 Session，避免不同題目同時計時。重新練習同一道題時，先 finish，再 start 相同題目 ID；每次都產生新的 Attempt ID。
`mode: contest` 可以記錄比賽中的單題，但本版沒有整場計時器或切題功能。

每個階段以秒數累計於本地狀態，輸出時換算為分鐘，保留六位小數。
可多次回到相同階段。未進入的階段是 `null`；進入後立刻離開可以是 `0`。
跨日、跨程序都依含時區的 UTC 時間戳計算，Attempt 日期預設採臺灣 UTC+08:00，亦可用 `start --date YYYY-MM-DD` 指定。

關掉終端機或電腦不會自動暫停，重新開啟後可以繼續。休息前請 `pause`；忘記暫停時用 `set-time` 修正。
系統時鐘倒退會拒絕更新，保留原 Session，請先校正時鐘；大幅向前調整時鐘則需手動修正累計分鐘。

## 資料位置與恢復

```text
docs/training/
├── index.md
├── attempts/       # 完成的練習紀錄，納入 Git
├── contests/       # 手動填寫的比賽紀錄，納入 Git
└── templates/      # 範本，不是實際訓練樣本

.training/
├── session.json    # 未完成或最近完成的 Session，不納入 Git
└── session.lock    # 防止兩個 CLI 同時修改，程序結束即釋放鎖
```

輸出檔案為 `docs/training/attempts/<唯一 ID>.md`。
完成後可以直接編輯 Markdown 補上觀察、證明、複雜度與心得，再執行 `validate`。
也可以直接複製 [Attempt 模板](./templates/attempt.md)，手動建立不經計時器的紀錄。
模板中的日期與內容只是填寫範例，複製後務必修改。

Session 使用原子寫入；損壞資料會報錯，不會默默清空或覆蓋。
若 `finish` 中斷，先用 `status` 查看，再執行 `finish`；已生成的同一筆紀錄不會重複新增。
尚未保存時取消互動，Session 保持暫停；可再次 `finish` 或 `resume`。
輸出檔若已存在且內容不同，CLI 會保留雙方資料並拒絕覆寫。
Session 損壞時，先備份 `.training/session.json` 再修復，沒有自動丟棄資料的指令。

## Attempt 格式

使用 Markdown + YAML Frontmatter，`schema_version: 1`。
必填：`schema_version`、唯一 `id`、`date`、`problem`、`mode`。
其餘欄位可缺省或依模板填入；`tags`、`mistakes` 若提供，使用陣列，空值寫 `[]`。
`id` 由英數字開頭，只含英數字、底線、連字號或句點；題目名稱可用中文。
同一道 Problem 以相同 `problem` 值連結多筆 Attempt，先不建立獨立的 Problem 檔案。

| 欄位 | 說明 |
| --- | --- |
| `date`、`review` | YYYY-MM-DD，分別為練習日期與預定複習日期 |
| `source`、`url`、`rating` | 題目來源、連結、非負難度；不清楚就留 null |
| `contest_id` | 對應 Contest 的 id；賽後補題使用 upsolving，以此欄位連回比賽 |
| `reading`、`thinking`、`verification`、`coding`、`debugging` | 非負分鐘；null 表示未知或不適用，0 表示確實沒有花時間 |
| `submissions` | 非負整數，未知或未實作時用 null |
| `first_submission_ac` | true / false / null；純思考、驗證或學習模式使用 null |
| `score`、`max_score` | 實際得分、滿分，未知用 null，不因 AC 自動填分 |
| `tags`、`mistakes` | 字串陣列；未填 Tags 仍是有效訓練資料 |
| `code`、`solution` | 選填的 repository 相對路徑或連結；不要求檔案存在 |

時間、分數、難度不可為負數、NaN、Infinity 或布林值。YAML 重複欄位會報錯。
舊資料沒有時間就維持未知，不轉成 0；本版不遷移或重新評分舊 C++ 紀錄。

### 分類

| Mode | 用途 |
| --- | --- |
| thinking | 純思考，不要求寫程式 |
| verification | 證明、反例與驗證訓練 |
| solving | 完整解題 |
| contest | 比賽中的單題嘗試 |
| upsolving | 賽後補題 |
| review | 重做與錯題複習 |
| learning | 新演算法學習 |

| Result | 意義 |
| --- | --- |
| ac | 完整通過 |
| partial | 取得部分分 |
| correct_solution | 推導完整解法，有 valid 論證，未必實作 |
| unverified_solution | 有解法但未能確認正確性 |
| wrong_solution | 解法有漏洞或反例 |
| no_solution | 沒有完整解法 |

Assistance 由低至高：`none`、`hint_1`、`hint_2`、`hint_3`、`editorial`、`full_code`，對應獨立、引導問題、方向、方法、完整題解、完整程式碼。
使用 `assistance` 指令及 `finish --assistance` 時保留本次最高等級；未知則為 null。

| Proof | 意義 |
| --- | --- |
| valid | 合理且完整的正確性論證 |
| incomplete | 有尚未解決的缺口 |
| invalid | 證明有錯 |
| empirical | 只做測資或對拍驗證 |
| none | 沒有嘗試證明 |
| not_applicable | 不適用 |

`proof: none` 是「沒有嘗試」，`proof: null` 是「沒有紀錄」，兩者不同。

錯誤標籤沿用 `stats/mistakemap.json` 與舊 C++ 紀錄；暫不強制白名單，避免遺漏現有標籤。
可額外使用 `observation_not_found`、`wrong_observation`、`incomplete_model`、`stuck_in_approach`、`unable_to_prove`、`algorithm_bug`、`bad_problem_switching`、`missed_subtask`。
實作錯誤優先沿用 `wrong_implementation`，溢位沿用現有紀錄的 `overflow` 或 `integer_overflow`；本版不改名或合併歷史資料。

## Contest 模板

複製 [Contest 模板](./templates/contest.md) 至 `contests/`，填寫唯一 id、實際日期與成績。
必填 `schema_version`、`id`、`date`，其他欄位可為 null。
`duration` 單位是分鐘；`year` 為整數；得分與時長須非負，`potential_score` 不小於 `score`。
若有 `max_score`，實際與潛在得分都不可超過滿分。

Potential Score 根據賽後獨立解題與真正能完成的子任務手動評估，不能因看懂題解就判定能拿滿分。
Missed Score = Potential Score − Actual Score；任一未知就維持未知。
未來訓練時數將使用 Attempt 的階段時間，Contest duration 只作賽事背景，不與 Attempt 相加。
本版沒有訓練統計，不產生成功率或能力提升數字。

## 開發驗證

```bash
python3 -m unittest discover -s tests -v
python3 scripts/training.py validate
npm ci
npm run docs:build
```

現有 Skill Statistics 與 Heatmap 繼續掃描 `docs/problems/`，不會把新 Attempt 混入舊熟練度。
