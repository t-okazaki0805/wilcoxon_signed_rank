# Wilcoxon符号順位検定

このプロジェクトはWilcoxon符号順位検定を実行するための簡単なPythonスクリプトです。

## 概要

Wilcoxon符号順位検定は、対応のある2群のデータセット間に有意差があるかどうかを検定するノンパラメトリック検定法です。

## 使用方法

### ローカル環境での実行（仮想環境 .venv の使用）

1. **仮想環境の作成**
   ```bash
   python -m venv .venv
   ```

2. **仮想環境のアクティベート**
   * macOS / Linux の場合:
     ```bash
     source .venv/bin/activate
     ```
   * Windows (PowerShell) の場合:
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   * Windows (コマンドプロンプト) の場合:
     ```cmd
     .venv\Scripts\activate.bat
     ```

3. **依存パッケージのインストール**
   ```bash
   pip install -r requirements.txt
   ```

4. **スクリプトの実行**
   ```bash
   python main.py
   ```

5. **仮想環境の終了（オプション）**
   ```bash
   deactivate
   ```


## ファイル構成


- `main.py` - Wilcoxon符号順位検定を実行するメインスクリプト

## 依存パッケージ

- scipy - 統計関数を提供する科学計算ライブラリ

詳細は `requirements.txt` を参照してください。
