# 如何上傳此專案到 GitHub

這份說明將引導您如何將本專案上傳至您的 GitHub 帳號。

## 1. 建議的 Repository 設定

在 GitHub 建立新專案時，建議使用以下資訊：

*   **Repository Name**: `django-member-info` (或 `django_hw`)
*   **Description**: `A simple Django project to display member information and practice fundamental Django routing.`
*   **Public/Private**: 依您的需求選擇（作業通常建議 Public 方便助教查看，除非有特殊規定）。
*   **Initialize this repository with**: **不要**勾選 README, .gitignore 或 License（因為我們在本地已經建立好了）。

---

## 2. 上傳指令 (Step-by-Step)

請開啟您的 terminal (PowerShell 或 Git Bash)，並確保您在專案根目錄下：

### A. 初始化本地 Git 倉庫
如果您還沒初始化過 Git，請執行：
```bash
git init
```

### B. 將檔案加入暫存區
由於我們已經寫好了 `.gitignore`，執行以下指令會自動跳過虛擬環境檔案：
```bash
git add .
```

### C. 提交變更
```bash
git commit -m "Initial commit: Django project with member_info page"
```

### D. 關聯到遠端 GitHub 倉庫
請將下方的 `YOUR_GITHUB_USERNAME` 改成您的帳號名稱，以及將 `REPOSITORY_NAME` 改成您剛建立的名稱：
```bash
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/REPOSITORY_NAME.git
```

### E. 推送到 GitHub
```bash
git push -u origin main
```

---

## 3. 常見問題
*   **上傳太慢？**：請檢查是否誤將 `env/` 資料夾上傳。如果 `.gitignore` 設定正確，`env/` 應該不會被加入。
*   **權限問題**：如果第一次上傳，系統可能會彈出視窗要求您登入 GitHub。
