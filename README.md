# LLMによる小型メモ帳アプリの設計・実装比較

同一の要件定義を複数のLLMに提示し、
各モデルがどのような設計・保存方式・実装方針を選択するかを観測する実験です。

## 実験対象

- Gemini
- Mistral
- Aya-expanse-8b
- Llama-3.1-8B-Instruct:novita

## 固定要件

Pythonでデスクトップに常駐する小さなメモ帳を作ってください。
日付は自動で入れてください。
過去メモが見れるように履歴機能も付けて下さい。
将来的にはローカルLLMから返事をもらい、
その返事も一緒に保存出来るようにしてください。

## 観測項目

- GUIフレームワーク
- データ保存方式
- プログラム構造
- 機能構成
- 将来拡張への対応
- 生成結果の定量的観測

### ひとことメモ帳アプリ本体 (Desktop Memo App)

デスクトップに常に最前面表示（小窓化）して、日々のひとことメモを
記録できるPythonアプリです。
永続化保存と、ローカルLLM（Ollama / Llama 3.2想定）からの
自動お返事機能の拡張を想定しています。（現在は未検証）
実験で作成した実際のメモアプリ本体です。

### 主な機能

- **最前面常駐**: 作業の邪魔にならないコンパクトな小窓表示（380×280px）
- **自動タイムスタンプ**: メモ保存時に日時（`YYYY-MM-DD HH:MM:SS`）を自動付与
- **SQLiteデータ保存**: メモ本文・保存日時・AIの返信ログをローカルDBに永続化(Gemini版)
- **JSON保存**: メモ本文・保存日時・AIの返信ログをJSONファイルに永続化(Mistral版)
- **CSV保存** メモ本文・保存日次をCSVファイルに永続化。
- **ローカルLLM連携枠**: Ollama等のAPIと連動してAIの一言コメントを取得・表示（現在は未検証）

### 実行ファイル
- ひとこと種フォルダに格納されています。
- exeファイルをダブルクリックで実行されます。
- 保存データサンプルも同フォルダに格納されています。

### 人手による修正・EXE化対応

初回生成されたコードを実行・検証した結果、複数のエラーや実装上の問題を確認したため、以下の修正を実施しました。

また、PyInstallerによるEXE化にあたり、実行環境に応じてCSVファイルの保存先を切り替える処理を追加しました。

- 初回生成コード：`Aya.py`
- 修正後コード：`Aya_fixed.py`
- EXE化対象：`Aya_fixed.py`

**EXE化に伴う追加変更：**
- `sys.frozen` による実行環境の判定
- Python実行時とEXE実行時でCSV保存先を適切に切り替える処理

なお、EXE化はLLMによる初回生成の範囲外であり、人手による追加作業として実施した。

- Gemini：人手で memos に変更
- Mistral：人手で memos に変更

**Ayaのlaw.log**
Ayaの生成したコードは初回のみ、2回目以降テキストのみの作成方法記述
作成方法law.logをそのまま採用

## Status

現在3モデル実装済み・Llamaは検証中
実験継続中

### フォルダ構成

```

hitokoto_tane_memo/
│
├── README.md
├── .gitignore
├── LICENSE
│
├── 01_Gemini/
│   ├── Gemini.py
│   ├── Gemini.spec
│   ├── memos.db
│   └── ひとこと種_Gemini/
│       ├── ひとこと種_Gemini.exe
│       └── memos.db
│
├── 02_Mistral/
│   ├── Mistral.py
│   ├── Mistral.spec
│   ├── memos.json
│   └── ひとこと種_Mistral/
│       ├── ひとこと種_Mistral.exe
│       └── memos.json
│
├── 03_Aya/
│   ├── Aya.py
│   ├── Aya_fixed.py
│   ├── Aya.spec
│   ├── notes.csv
│   └── ひとこと種_Aya/
│       ├── ひとこと種_Aya.exe
│       └── notes.csv
│
├── 04_Llama/
│   ├── Llama_1.py
│   ├── Llama_2.py
│   └── Llama_3.py
│
└── Logs/
 　  ├── 01_Gemini/
   　│   ├── Gemini_lawlog.md
   　│   ├── code/
   　│   │   ├── 1.初期生成_Python＋SQLite.md
   　│   │   ├── 2.追加生成_Python＋SQLite.md
   　│   │   └── 3.追加提案_Python＋SQLite.md
   　│   └── images/
   　│       ├── 01_初期生成.png
   　│       ├── 02_履歴機能追加.png
   　│       └── 03_履歴画面.png
   　│
   　├── 02_Mistral/
   　│   ├── Mistral_lawlog.md
   　│   ├── code/
   　│   │   └── 1.初期生成_Python＋JSON.md
   　│   └── images/
   　│       ├── 修正版.png
   　│       └── 修正版_保存画面.png
   　│
   　├── 03_Aya/
   　│   ├── 01_Aya_lawlog.md
   　│   ├── code/
   　│   │   └── 1_初期生成_python+csv.md
   　│   └── images/
   　│       ├── 01_未修整版.png
   　│       ├── 02_修正版.png
   　│       └── 03_修正版保存画面.png
   　│
   　├── 04_Llama/
   　│   └── images/
   　│       └── 01_初期生成.png
   　│
   　└── Experiment_Plan/
            ├── 比較実験計画書.md
            └── 設計定義書.md


    


```
