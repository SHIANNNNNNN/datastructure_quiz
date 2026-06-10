# 資料結構測驗系統

## 專案介紹

本系統為資料結構課程期末專題。

主題為第九章「不相交集合（Disjoint Set）」。

系統使用 Django 建置，提供學生進行線上測驗、成績分析與學習追蹤。

---

## 前台功能

- 姓名與學號登入
- 隨機抽題
- 題目選項隨機排列
- 每題限時作答
- 即時成績統計
- 錯題複習
- 排行榜
- 作答紀錄查詢

---

## 後台功能

- 題庫管理
- 題目新增
- 題目修改
- 題目刪除
- 成績紀錄管理

---

## 開發環境

- Python 3.14
- Django 6.0.6
- SQLite3

---

## 安裝方式

安裝套件：

```bash
pip install -r requirements.txt
```

資料庫初始化：

```bash
python manage.py migrate
```

啟動系統：

```bash
python manage.py runserver
```

系統網址：

```text
http://127.0.0.1:8000
```