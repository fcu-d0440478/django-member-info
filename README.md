# Django Homework: Member Info Project

這是一個簡單的 Django 專案，旨在展示如何建立應用程式 (App)、設定路由 (URL) 以及建立視圖 (View) 來回應內容。

## 🚀 如何啟動專案

請按照以下步驟在您的本地環境中啟動伺服器：

1. **進入專案目錄**：
   ```powershell
   cd "c:\Users\Eric\Documents\workspace\django-member-info"
   ```

2. **啟用虛擬環境** (Windows)：
   ```powershell
   .\env\Scripts\Activate.ps1
   ```

3. **啟動 Django 開發伺服器**：
   ```powershell
   python manage.py runserver
   ```

4. **瀏覽成果**：
   * 首頁 (預設火箭頁面): [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   * 成員資訊頁面: [http://127.0.0.1:8000/member_info/](http://127.0.0.1:8000/member_info/)

5. **跨電腦測試**：
   * 在host的部分使用以下指令來執行
   ```powershell
   python manage.py runserver 0.0.0.0:8000
   ```
   * 如果是在本地測試，使用 localhost 或 127.0.0.1
   * 如果是要跨電腦測試，請將 localhost 改成伺服器電腦的區域網路 IP (例如 192.168.0.43)
   ```powershell
   python client.py
   ```
---

## 🛠 實作細節說明

本專案分為兩個主要部分完成：

### Part 1: 基礎環境建置
* 使用 `python -m venv env` 建立虛擬環境，確保套件獨立性。
* 使用 `pip install django` 安裝框架。
* 執行 `django-admin startproject mysite .` 初始化專案結構。

### Part 2: 實作 /member_info/ 功能

1. **建立應用程式 (App)**：
   * 執行 `python manage.py startapp member` 建立名為 `member` 的應用程式。

2. **註冊 App**：
   * 在 `mysite/settings.py` 的 `INSTALLED_APPS` 列表中加入了 `'member'`，讓 Django 知道該應用程式的存在。

3. **撰寫視圖 (View)**：
   * 修改 `member/views.py`，新增了 `member_info` 函數。
   * 該函數使用 `HttpResponse` 回傳格式化字串：`"Name: Eric, Age: 25"`。

4. **設定路由 (URLs)**：
   * **App 層級**：建立 `member/urls.py`，定義路徑 `member_info/` 對應到 `views.member_info`。
   * **專案層級**：修改 `mysite/urls.py`，使用 `include('member.urls')` 將 App 的路由整合進系統主路徑中。

---

## 📂 檔案結構
```text
backend website/
├── env/                # 虛擬環境目錄
├── member/             # 成員資訊 App (邏輯核心)
│   ├── views.py        # 處理請求的視圖
│   └── urls.py         # App 內部的路徑設定
├── mysite/             # 專案配置目錄
│   ├── settings.py     # 全域設定
│   └── urls.py         # 全域路徑入口
├── manage.py           # Django 管理指令程式
└── README.md           # 專案說明文件
```
