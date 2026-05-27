# 台科大資管 Python 考試作答區

---

## 基本資料

**學號：** B11409038 
**系級：** 資管系大一  
**姓名：** 吳思穎  

---

## 一、 原始碼分析報告 (Static Analysis) (共8小題，每小題3分，總共24分)

### 1.1 變數與邏輯對照表

| 原始變數名稱 | 代表意義 (Business Logic) | 建議修正名稱 |
|---|---|---|
| Q1 l1 (in load_proc) |圖書資料檔案中的每一行文字(Raw File Line) | raw_file_lines|
| Q2 d2 (in main) |圖書資料的清單 (Library Data List)  |library_data |
| Q3 c_res (in check) |檢查 ISBN 是否存在的結果 (Check ISBN Result) | is_isbn_exist |

### 1.2 壞味道 (Code Smells) 診斷

請列出原程式碼中至少 5 個嚴重的設計問題，並說明為什麼不好：
#(範例：缺乏XXX，當XXX)
- **Q1：** 
全域變數 d2 的使用
問題：d2 是一個全域變數，直接在多個函式中被修改，缺乏封裝性。
為什麼不好：全域變數會導致程式的可讀性和可維護性降低，因為任何函式都可以隨意修改它，增加了除錯的難度。
- **Q2：**
硬編碼的檔案名稱 F_NAME
問題：檔案名稱 F_NAME 被硬編碼在程式中，無法靈活配置。
為什麼不好：如果需要更改檔案名稱，必須修改程式碼，這不符合軟體開發中的可配置性原則。
- **Q3：**
函式 load_proc 的職責過多
問題：load_proc 同時負責檢查檔案是否存在、讀取檔案內容、解析資料並更新全域變數。
為什麼不好：這違反了單一職責原則 (Single Responsibility Principle)，使得函式過於複雜且難以測試。
- **Q4：**
缺乏錯誤處理
問題：程式中對於檔案操作（如 open 和 readlines）缺乏錯誤處理。
為什麼不好：如果檔案不存在或讀取失敗，程式會直接崩潰，缺乏穩定性。
- **Q5：**
資料結構的命名不具描述性
問題：d2、l1、p、p2 等變數名稱過於簡短，無法清楚表達其用途。
為什麼不好：不具描述性的命名會降低程式的可讀性，讓其他開發者難以理解程式邏輯。
- **Q6：**
缺乏功能模組化
問題：所有功能都集中在一個檔案中，且 main 函式過於臃腫，包含了多種操作邏輯。
為什麼不好：缺乏模組化設計，導致程式難以擴展和維護，且不符合單一職責原則。
---

## 二、 Vibe-Coding 協作紀錄 (共6小題，每小題3分，總共18分)

請記錄你如何引導 GitHub Copilot 進行重構。
重構的要求，請根據題目卷以及你發現的 Code Smells 來進行。

### 2.1 關鍵 Prompt 紀錄

請貼出你對 AI 下達過最有效的 3 個 Prompt：

```log
Prompt A： 關於我選取的這段程式碼， l1與d2與c_res這三個變數所代表的意義是什麼?建議修正的名稱又是什麼?請幫我整理出一個清楚的表格

Prompt B： 關於我選取的這段程式碼，請列出原程式碼中至少 5 個嚴重的設計問題，並說明為什麼不好。

Prompt C：針對我選取的這段程式碼，請幫我依照你剛剛提出的問題一並修正到modern_library.py這個檔案裡
```

### 2.2 AI 錯誤處理

1. AI 在撰寫過程中是否有出錯？（例如：漏寫了某個功能、語法錯誤）你是如何發現並請它修正的？
在修正問題的過程中，它漏掉了借書功能，我是先問他有沒有漏掉原始功能，他發現之後就立即修正

2. 發現的問題： (範例：AI 漏掉了 exit 時要印出分類統計的功能)
少了圖書館借書的功能

3. 修正的對話： (範例：我告訴它「請在結束前迴圈遍歷 JSON 資料並計算分類總額」)
我:你有漏掉什麼應該要有的原始功能嗎?

它:在重構程式碼時，以下功能需要保留：

借書功能 (borrow)：需要檢查書籍是否存在，並更新狀態。
資料儲存格式：原始程式使用 @@ 和 ## 分隔符儲存資料，需改為更標準的 JSON 格式。
---

## 三、 成果驗證與測試  (共2小題，每小題10分，總共20分)

確保你的 `modern_library.py` 功能正確。

### 3.1 測試結果驗證 (Terminal)

請貼上執行程式並輸入 show 後，顯示資料清單。(請從呼叫執行程式到結束程式完整的把操作對話複製到下框)

```log
PS C:\Users\pclab\Desktop\38\NTUST-0527-Final-master> python modern_library.py
=== 圖書管理系統 v1.0 (Modern) ===
> add 深入淺出Python/978001/available
ISBN already exists
> add 資料結構理論/978002/available
ISBN already exists
> add 演算法實作/978003/available
ISBN already exists
> add 重複測試書/978001/available
ISBN already exists
> borrow 978002
Book is already borrowed
> show
書名: 深入淺出Python, ISBN: 978001, 狀態: available
書名: 資料結構理論, ISBN: 978002, 狀態: borrowed
書名: 演算法實作, ISBN: 978003, 狀態: available
> exit
系統關閉
```

### 3.2 產出的資料檔案格式

請貼上重構後生成的 `books.json` 前幾行內容：

```json
[
    {
        "title": "深入淺出Python",
        "isbn": "978001",
        "status": "available"
    },
    {
        "title": "資料結構理論",
        "isbn": "978002",
        "status": "borrowed"
    },
    {
        "title": "演算法實作",
        "isbn": "978003",
        "status": "available"
    }
]
```

---

## 四、 Git 提交紀錄 (Commit History)  (共2小題，總共13分)

### 4.1. 請執行 `git log --oneline` 並將 Commit 紀錄貼在此處，以證明你的開發流程(此小題6分)


```log
# 請在此處貼上 git log 內容
```
PS C:\Users\pclab\Desktop\38\NTUST-0527-Final-master> git log --oneline
1f67dd2 (HEAD -> master) v2
3ecd4ce v1
### 4.2. GitHub Repository 連結(此小題7分)

將專案推送到 GitHub (Public) 若提交到 Private 連結不給分。 請設定 Repository 名稱為 `學號-0527-Final` Ex: B11526748-0527-Final **請用 - 不是 _**

```log
# 請貼上你的 Repo 網址
```https://github.com/Sing27-ink/B11409038-0527-Final

希望這兩份 Markdown 格式能幫你省下不少排版時間！祝你的考試順利舉行！

最後請保留整份專案資料夾歐！
