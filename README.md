# uv-devcontainer-template

`uv` を使用した Python 開発環境の Dev Container テンプレート

[![Python Version](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![pytest](https://img.shields.io/badge/tested%20with-pytest-0A9EDC.svg?logo=pytest)](https://docs.pytest.org/)

## 🚀 特徴

- **Dev Container 対応**: Ubuntu ベースのコンテナと `uv` のインストールが定義済みで、起動時に `uv sync --no-cache` によりプロジェクト内の `.venv` を自動構築
- **uv による高速なパッケージ管理**: `pyproject.toml` と `uv.lock` による再現性の高い環境管理
- **Ruff による品質維持**: 静的解析・インポート整理・フォーマット設定を `pyproject.toml` に同梱し、VS Code の保存時自動実行に対応
- **pytest 導入済み**: 開発用依存グループに `pytest` を含め、`tests/` 配下にテスト構成を準備
- **AI エージェント設定を同梱**: コーディング規約（`AGENTS.md`）および再利用可能なエージェントスキル（`.agents/skills/`）を標準装備

## 🛠️ 技術スタック

- **Python**: `>= 3.13`（`.python-version` に `3.13` を指定）
- **パッケージ管理**: [uv](https://github.com/astral-sh/uv)
- **開発コンテナ**: Dev Containers（ベースイメージ: `ubuntu:latest` / `git`・`uv` 導入済み）
- **品質・テストツール**（`dev` 依存グループ）:
  - [Ruff](https://github.com/astral-sh/ruff)（リンター・フォーマッター）
  - [pytest](https://docs.pytest.org/)（テストフレームワーク）
- **VS Code 拡張機能**（`devcontainer.json` で自動インストール）:
  - `ms-python.python`
  - `kevinrose.vsc-python-indent`
  - `mhutchie.git-graph`
  - `eamodio.gitlens`
  - `charliermarsh.ruff`

## 📋 前提条件

- Docker および Dev Container（VS Code の Dev Containers 拡張機能等）の設定が完了していること
- GPU を使用しない環境では、`.devcontainer/devcontainer.json` の `"runArgs": ["--gpus", "all"]` を必要に応じて削除・変更してください

## 🏁 使い方 (Getting Started)

### 1. リポジトリのクローン

お好きなフォルダで以下のコマンドを実行します。

```bash
git clone https://github.com/muetaek0321/uv-devcontainer-template.git
```

### 2. Dev Container の起動

リポジトリのフォルダを VS Code で開き、「**コンテナで再度開く（Reopen in Container）**」を実行します。

- コンテナ作成時に `postCreateCommand` として `uv sync --no-cache` が実行され、プロジェクト直下に仮想環境（`.venv`）が作成されます。
- `.vscode/settings.json` により、Python インタープリタは `${workspaceFolder}/.venv/bin/python` がデフォルトに設定されます。
- ポート `8000` がフォワード対象（`forwardPorts`）に設定されています。
- リモートユーザーは `root`、デフォルトシェルは `bash` です。

### 3. プロジェクトの初期設定（テンプレートとして使う場合）

新しいプロジェクトとして利用する場合は、`pyproject.toml` を開き、以下の項目をお使いのプロジェクト情報に書き換えてください。

```toml
[project]
name = "your-project-name"
version = "0.1.0"
description = "Your project description"
```

### 4. 依存関係の確認・手動同期

Dev Container 外やロックファイル更新時などに手動で環境を同期する場合は以下を実行します。

```bash
uv sync
```

## 💻 開発用コマンド

### パッケージの追加・削除

`<package_name>` はインストールしたいライブラリ名（`numpy`, `pandas` など）に置き換えてください。

```bash
# 通常の依存関係を追加
uv add <package_name>

# 開発用依存関係を追加
uv add --dev <package_name>

# パッケージを削除
uv remove <package_name>
```

### リンター & フォーマッター (Ruff)

`pyproject.toml` で `line-length = 100`、`target-version = "py313"`、ルールセット `E`, `W`, `F`, `I`, `C`, `B`, `UP`（無視ルール: `E501`, `C901`, `UP015`）を設定しています。

VS Code では `.vscode/settings.json` により、Python ファイル保存時に自動フォーマット・自動修正・インポート整理（`charliermarsh.ruff`）が実行されます。

```bash
# コードの自動フォーマット
uv run ruff format .

# 静的解析チェック
uv run ruff check .

# 自動修正可能なエラーを修正
uv run ruff check --fix .
```

> **Note**: `src/test_ruff_config.py` は Ruff のリント設定を確認するためのテスト用サンプルファイルです。実際の開発では削除または置き換えてご利用ください。

### テスト実行 (pytest)

```bash
uv run pytest
```

## 🤖 AI エージェント設定

本リポジトリには、AI エージェントでの開発を補助する規約・スキルが含まれています。

- **`AGENTS.md`**: コーディング規約（Python >= 3.13、型ヒント、Google スタイル Docstring、pytest、uv 利用方針など）
- **`.agents/skills/`**:
  - `auto-commit`: 変更内容（`git diff`, `git status`）を確認し、リポジトリの規約に沿ったメッセージで Git コミットを作成・分割するスキル
  - `technical-debt-audit`: プロジェクトのコード・テスト・設定・依存関係を監査し、`technical_debt_report.md` を出力するスキル
  - `write-readme`: プロジェクト構成・設定を解析して `README.md` を生成・更新するスキル

## 📂 ディレクトリ構成

```text
.
├── .agents/
│   └── skills/               # AI エージェント用スキル定義
│       ├── auto-commit/      # Git コミット自動作成スキル
│       ├── technical-debt-audit/  # 技術的負債監査スキル
│       └── write-readme/     # README 自動生成・更新スキル
├── .devcontainer/
│   └── devcontainer.json     # Dev Container 設定
├── .vscode/
│   └── settings.json         # VS Code ワークスペース設定（Ruff / Python パス）
├── src/
│   └── test_ruff_config.py   # Ruff 設定確認用サンプルファイル
├── tests/
│   └── conftest.py           # pytest 共通設定
├── .gitignore                # Git 管理除外設定
├── .python-version           # Python バージョン指定（3.13）
├── AGENTS.md                 # AI エージェント向けコーディング規約・動作規範
├── Dockerfile                # Dev Container 用 Dockerfile
├── pyproject.toml            # プロジェクト定義・依存関係・Ruff 設定
├── uv.lock                   # uv ロックファイル
└── README.md                 # 本ドキュメント
```

## 🔗 下記の記事も併せてご参照ください

- [https://fallpoke-tech.hatenadiary.jp/entry/2025/02/25/080000](https://fallpoke-tech.hatenadiary.jp/entry/2025/02/25/080000)

## 👤 Author

- **プロジェクト作成者**: muetaek0321
- **README 更新**: Gemini Helium (High)
