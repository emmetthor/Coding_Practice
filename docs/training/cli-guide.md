# Training CLI 操作教學

這份教學帶你記錄一次練習：開始讀題、切換思考與驗證、暫停，以及保存結果。
Thinking mode 不要求寫 C++ 或 AC；沒解出來、想法錯誤的練習也值得記錄。

## 1. 準備環境與確認目錄

以下使用 `python3`，適用於目前 Ubuntu 環境。可以先查看版本與指令說明：

```bash
cd ~/code/Coding_Practice
python3 --version
python3 scripts/training.py --help
```

需要 Python 3.10 以上。如果 `--help` 能正常顯示，可以直接跳到下一節。
如果提示缺少 PyYAML，在專案根目錄建立虛擬環境並安裝相依套件：

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-training.txt
```

若系統提示無法建立 venv，依錯誤訊息補裝系統的 Python venv 套件後再試。
之後每次開新的終端機，先回到專案根目錄並執行 `source .venv/bin/activate`。

依你所在的目錄，選擇對應的腳本路徑：

| 目前目錄 | 指令寫法 |
| --- | --- |
| `~/code/Coding_Practice` | `python3 scripts/training.py status` |
| `~/code/Coding_Practice/scripts` | `python3 training.py status` |

**下文除了明確標示的例子，都從專案根目錄執行。**
`DEMO-PROBLEM` 是示範名稱，開始真實練習時請換成題目 ID 或名稱。

## 2. 記錄一次 Thinking 練習

### 開始讀題

```bash
python3 scripts/training.py start DEMO-PROBLEM --mode thinking
```

執行後會顯示題目、ID、模式、目前階段與累計分鐘，然後回到命令提示字元。
**回到命令提示字元是正常的，時間仍會累計。**

`mode` 與 `phase` 的用途不同：

| 欄位 | 用途 | 例子 |
| --- | --- | --- |
| mode | 分類這一次訓練的目的 | thinking：這次只要求思考，不要求實作 |
| phase | 記錄你現在正在做什麼 | reading、thinking、verification |

因此 `--mode thinking` 預設仍從 **reading** 開始。
如果已經讀懂題目，想直接從思考計時，可在開始時指定：

```bash
python3 scripts/training.py start DEMO-PROBLEM --mode thinking --phase thinking
```

這是另一種開始方式，不要接著前一個 `start` 再執行一次；同時只能有一個未完成的 Session。

### 開始思考與驗證

讀完題目，切到思考階段：

```bash
python3 scripts/training.py phase thinking
```

有初步解法後，切到驗證階段，嘗試證明或找反例：

```bash
python3 scripts/training.py phase verification
```

切換時會自動結算上一階段，不需要先 `pause`。
如果驗證時發現問題，想繼續推導，切回 thinking 即可；之前的思考時間會保留並繼續累加：

```bash
python3 scripts/training.py phase thinking
```

### 不寫程式，直接結束

```bash
python3 scripts/training.py finish
```

**不必進入 coding 階段。** `finish` 會先暫停計時，再讓你填寫練習結果。
未進入的 coding、debugging 階段會保留 `null`。

## 3. finish 要填什麼？

互動時輸入英文選項，例如 `unverified_solution`，不是選項編號。
請依實際情況填寫；不知道或未紀錄的可選欄位可以留白。

| 問題 | 如何填寫 |
| --- | --- |
| Result | 必填，依下表選擇練習結果 |
| Assistance | 本次收到的最高提示等級；完全獨立才填 none，未知可留白 |
| Proof | 正確性驗證的狀態；未紀錄可留白 |
| Key observation | 關鍵觀察，可留白後到 Markdown 補充 |
| Correctness | 選 correct_solution 時需寫下實際正確性論證 |
| Mistakes | 錯誤標籤，逗號分隔，例如 wrong_idea, unable_to_prove；沒有可留白 |
| Save attempt? | 按 Enter 或輸入 y 保存；輸入 n 先不保存 |

已用指令記錄的欄位可能不會再次詢問。互動模式不會逐一詢問標籤、分數、提交次數等所有欄位；可用 `finish --help` 查看參數，或保存後編輯 Markdown。

### Result：最後做到哪裡？

| 狀況 | Result |
| --- | --- |
| 完整通過測試 | `ac` |
| 得到部分分數 | `partial` |
| 已推導完整解法，有完整正確性論證，但未必實作 | `correct_solution` |
| 有解法，尚不能確認正確性 | `unverified_solution` |
| 解法已找到反例或確定有漏洞 | `wrong_solution` |
| 尚未找到完整解法 | `no_solution` |

`correct_solution` 需要同時填 `proof: valid`，並提供完整的 Correctness 論證。
CLI 只檢查是否填寫，不會檢查論證是否正確；`todo` 或「感覺是對的」不能當成完成證明。
如果證明還有缺口，先記 `unverified_solution`，搭配 `incomplete`。

### Proof：你如何確認正確性？

| Proof | 意義 |
| --- | --- |
| `valid` | 有合理且完整的正確性論證 |
| `incomplete` | 有證明，但仍存在缺口 |
| `invalid` | 原本的證明已發現錯誤 |
| `empirical` | 只有測資測試或對拍，尚無完整證明 |
| `none` | 沒有嘗試證明 |
| `not_applicable` | 不適用 |

Result 與 Proof 分開判斷。例如發現解法有反例，可記 `wrong_solution`；如果先前根本沒有嘗試證明，Proof 應是 `none`，而不是自動填 `invalid`。
`none` 是明確記錄「沒有嘗試」，留白產生的 `null` 則是「未紀錄」。

### 不想互動，可以直接指定結果

下面是兩種不同情況的結束方式，依這次練習的實際結果選一種。
有想法但尚未確認正確性：

```bash
python3 scripts/training.py finish --yes --result unverified_solution --proof incomplete
```

已找到反例，今天先結束：

```bash
python3 scripts/training.py finish --yes --result wrong_solution --mistake wrong_idea
```

`--yes` 會跳過互動詢問與保存確認；要記錄提示程度，請另外提供 `--assistance` 或事先使用 `assistance` 指令，否則未知的欄位仍維持 `null`。

## 4. 休息、重新開啟與修正時間

休息前暫停：

```bash
python3 scripts/training.py pause
```

回來後先查看狀態，再恢復：

```bash
python3 scripts/training.py status
python3 scripts/training.py resume
```

關閉終端機、關機或跨日都不會自動暫停，回來後仍能讀到原來的 Session。
如果忘記暫停，休息時間也會被算入，請手動修正。

假設確認實際思考了 25 分鐘，可以這樣修正：

```bash
python3 scripts/training.py pause
python3 scripts/training.py set-time thinking 25
python3 scripts/training.py status
python3 scripts/training.py resume
```

`set-time` 是**覆寫該階段的累計分鐘**，不是加上指定時間；也可填小數，例如 `25.5`。
如果接下來要結束，改執行 `finish`，不需要 `resume`。

在暫停狀態執行 `phase verification`，仍然保持暫停，需要 `resume` 才會繼續。
未紀錄的階段顯示 `—`，輸出為 `null`；確實花費 0 分鐘則是 `0`。

## 5. 記錄提示、標籤與程式連結

收到提示時，可以當下記錄：

```bash
python3 scripts/training.py assistance hint_1
```

| 等級 | 意義 |
| --- | --- |
| `none` | 完全獨立 |
| `hint_1` | 收到引導問題 |
| `hint_2` | 收到解題方向 |
| `hint_3` | 收到具體方法 |
| `editorial` | 看過完整題解 |
| `full_code` | 參考完整程式碼 |

同一次練習保留最高等級，例如先 hint_3 再 hint_1，最後仍記 hint_3。
如果某個階段想法錯了，但後來修正成功，Result 可以記最後的成功結果，並把錯誤想法留在 Failed Approaches 和 mistakes。

開始新練習時，也能補上來源、標籤與程式路徑：

```bash
python3 scripts/training.py start DEMO-PROBLEM --mode solving \
  --source TOI \
  --tag greedy --tag observation \
  --code 'docs/problems/範例.cpp'
```

這裡的題目、來源、標籤和路徑都是示範，請依實際題目替換；程式連結是選填。
`--tag`、`--mistake` 可重複使用。若在 `finish` 提供 `--tag`，會取代開始時的整份標籤清單，需把要保留的標籤都列出。

完整解題可以依實際進度使用 reading、thinking、verification、coding、debugging；不需要強迫每題走完所有階段。
所有支援的訓練模式與欄位，見 [資料規格](./index.md)。

## 6. 找到紀錄並補上心得

完成後，CLI 會印出儲存路徑：

```text
docs/training/attempts/<這次的唯一 ID>.md
```

在編輯器開啟這個檔案，補充以下內容：

| 區段 | 建議寫什麼 |
| --- | --- |
| Key Observation | 關鍵性質，及你從哪裡發現它 |
| Failed Approaches | 原先的想法、反例、哪一步推論失效 |
| Correctness | 解法為什麼成立，及其必要前提 |
| Complexity | 時間與空間複雜度 |
| Lesson | 下次遇到哪些特徵時，應想起這次經驗 |

`---` 之間是 YAML 欄位，不是 Markdown 內容。例如新增多個錯誤標籤：

```yaml
mistakes:
  - wrong_idea
  - unable_to_prove
```

沒填寫的值用 `null`；空清單用 `[]`；不要用 `todo` 代替 result、proof、時間等有指定格式的欄位。

修改後執行：

```bash
python3 scripts/training.py validate
```

也可以只驗證一份檔案；以下請替換成真正的路徑：

```bash
python3 scripts/training.py validate 'docs/training/attempts/你的紀錄.md'
```

如果 finish 後才發現想法錯誤，直接修改原紀錄的 result、proof 與反例說明；不要再次 finish 來覆寫已保存的筆記。
之後重新挑戰同一道題時，使用相同的題目 ID 或名稱 `start`，系統會建立另一筆唯一 Attempt。

## 7. 常見問題

| 遇到的情況 | 處理方式 |
| --- | --- |
| `python: command not found` | 本教學統一使用 python3 |
| `can't open file ... training.py` | 檢查目前在根目錄還是 scripts/，依第 1 節調整路徑 |
| 提示缺少 PyYAML | 啟用虛擬環境，依第 1 節安裝相依套件 |
| 已有未完成 Session | 先 status，決定 resume 繼續或 finish 保存，再 start 新題 |
| finish 後說需要 valid 或 Correctness | Session 已暫停；依實際證明狀態重新 finish，可改記 unverified_solution |
| finish 留空 Result | 不會保存；再次 finish 並填入結果，沒解出可用 no_solution |
| 保存時輸入 n 或按 Ctrl+C | 計時 Session 保留；finish 互動中已暫停，可再次 finish 或 resume，未保存的回答需重新輸入 |
| finish 過程中磁碟寫入失敗 | 先 status，再次 finish 恢復待輸出紀錄 |
| 輸出檔已存在且內容不同 | CLI 不會覆寫；先保留並檢查原筆記與 Session，避免反覆 finish 覆蓋修改 |
| Session 損壞 | 先備份 .training/session.json 再修復；不要直接刪掉來清空紀錄 |

`.training/session.json` 與 `session.lock` 是本地狀態，平常透過指令操作即可。
`session.lock` 檔案留著是正常的，程序退出時會釋放作業系統的鎖；不需要手動刪除它。

## 指令速查

以下是各自獨立的範例，不是要從上到下整段執行的腳本。

| 想做的事 | 從根目錄執行 |
| --- | --- |
| 開始純思考 | `python3 scripts/training.py start 題目名稱 --mode thinking` |
| 切換階段 | `python3 scripts/training.py phase verification` |
| 查看狀態 | `python3 scripts/training.py status` |
| 暫停／恢復 | `python3 scripts/training.py pause` / `python3 scripts/training.py resume` |
| 記錄提示 | `python3 scripts/training.py assistance hint_2` |
| 修正分鐘數 | `python3 scripts/training.py set-time thinking 25` |
| 結束並填寫結果 | `python3 scripts/training.py finish` |
| 驗證筆記格式 | `python3 scripts/training.py validate` |
| 查詢可用參數 | `python3 scripts/training.py start --help` / `python3 scripts/training.py finish --help` |

目前版本尚無 `stats`、`review` 或整場 Contest Timer 指令；`--mode contest` 只分類單題練習。
