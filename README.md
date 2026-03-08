# 天気予報デスクトップアプリ

`tkinter` で作成したシンプルな天気アプリです。  
ラジオボタンで都市（広島市・山口市・大阪市・横浜市）を選び、`天気を取得` ボタンで現在の天気情報を表示します。

## 動作環境

- Python 3.9 以上
- インターネット接続

## セットアップ

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## 実行

```bash
python app.py
```

## 取得元API

- [wttr.in](https://wttr.in/)
