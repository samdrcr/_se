# 第 12 週：從 LLM API 到 Agent

> 學號 / 姓名：（請填寫）　｜　AI 工具：（請如實填寫）　｜　對話連結：（貼上你的 AI 對話分享連結）

**一句話：Agent = LLM + 工具 + 迴圈。**
沒有框架、沒有魔法：模型負責「決定要做什麼」，我的程式負責「真的去做」，再把結果回報給模型，直到模型說完成為止。

## 這個專案做了什麼

問它一個問題。能直接回答就直接答；需要計算或看檔案時，它會「請求」使用工具，我的程式執行後把結果送回去，重複到有答案為止。

| 工具 | 功能 | 安全措施 |
|---|---|---|
| `calculator` | 算術，如 `2*(3+4)` | 用 `ast` 解析，不用 `eval()`；只允許數字與 `+ - * / // % **`；拒絕過大的次方 |
| `list_dir` | 列出資料夾內容 | 只能在啟動資料夾內，隱藏檔不顯示 |
| `read_file` | 讀文字檔 | 同上沙盒，最多回傳 4000 字，`.env` / `.git` 禁止讀取 |
| `word_count` | 計算檔案字數 | 同上沙盒 |

工具出錯時不會讓程式崩潰，而是回傳 `ERROR: ...` 文字，讓模型自己看到錯誤並換個方法。

## 從 LLM API 一步步變成 Agent

**Step 0 — API 只是一個函式。** 送入訊息，回傳一則回覆。它不能執行程式、開檔案或上網，只會「讀文字、寫文字」。`resp.content` 是一串區塊（blocks），`resp.stop_reason` 說明模型為何停下（一般回答是 `end_turn`）。→ `agent/step1_chat.py`

**Step 1 — API 沒有記憶，我就是記憶。** 伺服器不記得上一次呼叫，所以我用 Python 的 list 保存整段對話（user、assistant 交替），每次都整串重送。這個 list 就是 agent 的全部記憶，也是為什麼對話越長越花 token。

**Step 2 — 向模型「描述」工具。** 模型看不到我的程式碼，只看得到工具的名稱、說明與 JSON schema（輸入格式）。說明寫得越清楚，模型越會用。

**Step 3 — 模型只「請求」，不「執行」。** 問「1234×5678 是多少」時，`stop_reason` 變成 `tool_use`，回覆裡出現一個 `tool_use` 區塊（含 `id`、工具名稱、參數）。模型決定「該做什麼」，由我的程式決定「要不要做、怎麼做」。→ `agent/step2_one_tool.py`（只印出原始區塊，不執行）

**Step 4 — 執行工具並把結果送回去。** 規則（違反就會被 API 拒絕）：

1. 原封不動保存模型的回合（`tool_use` 的 id 不能變）。
2. 每個 `tool_use` 都要有一個 `id` 相同的 `tool_result`。
3. 結果放在緊接著的下一則 user 訊息。
4. 同時多個工具請求，結果要放在同一則 user 訊息裡。
5. 工具失敗也要回 `tool_result`（標記 `is_error`），讓模型能讀到錯誤。

**Step 5 — 用迴圈包起來，就是 Agent。** 模型可能先讀檔、再計算、最後才回答，每一輪都可能再要求工具。所以用 `for` 迴圈重複：呼叫 → 若 `stop_reason == "tool_use"` 就執行工具並附加結果 → 再呼叫，直到模型不再要求工具。`MAX_STEPS = 10` 是保險：避免模型卡住而無限迴圈、無限計費。→ `agent/agent.py`

**一次真實執行的樣子**（數字僅為示意）：問「README.md 有幾個字元，乘以 2？」

```
call 1 → [user: 問題]                         ← tool_use read_file
call 2 → [... + tool_result: 檔案內容]         ← tool_use calculator
call 3 → [... + tool_result: "16246"]         ← 文字答案 (end_turn)
```

共三次 API 呼叫，每次都重送前面所有內容。沒有人寫「先讀檔再計算」，順序是模型自己決定的，這就是 agent 與一般腳本的差別。

**Step 6 — 可測試。** `run_agent` 把 `client` 當參數傳入，測試時就能換成假的 client（回覆由我手寫），不需要金鑰、不需要網路、不花錢，結果也每次相同。→ `tests/test_agent.py`

## 我的學習過程

（請用自己的話寫，這是這份作業最重要的部分。老師建議的循環是：對話 → 寫程式 → 對話 → 寫書/筆記。）

- 我先問了什麼：
- 我跑了哪些程式、看到什麼：
- 讓我意外或卡住的地方：
- 我還不懂的地方：

## 已知限制

- 測試都是離線的；真正呼叫模型需要在 `.env` 放入有效的 API 金鑰。
- 若回答被 `max_tokens` 截斷，只會拿到被截斷的文字。
- 對話歷史不會被修剪，非常長的對話最終會超過 context 上限。
- 工具都是唯讀的；若要加「寫檔」工具，應先加上「確定嗎？」的確認步驟。

## 如何執行

```bash
cd week12
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

pytest -q                       # 離線測試，不需要金鑰
```

要連到真正的模型：把 `.env.example` 複製成 `.env` 並填入金鑰，然後依序執行：

```bash
python agent/step1_chat.py                                  # 單純呼叫，沒有工具
python agent/step2_one_tool.py                              # 看模型如何「請求」工具
python agent/agent.py "What is 17*23 and what's in README.md?"
```

請在 `week12/` 資料夾內執行；工具只能存取啟動資料夾底下的檔案。

## 專案結構

```
week12/
├── README.md
├── agent/
│   ├── step1_chat.py        # 單純的 LLM 呼叫
│   ├── step2_one_tool.py    # 一個工具，印出原始區塊
│   ├── tools.py             # 四個工具 + schema + run_tool
│   └── agent.py             # 迴圈（最多 10 步）
├── tests/test_agent.py      # 用假 client 的離線測試
├── requirements.txt
└── .env.example
```
