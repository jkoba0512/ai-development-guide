# Pythonとuvのセットアップ

初回確認と学習時間集計CLIにはPythonを使います。**このガイドのPython演習はuvで実行します。** 他のプロジェクトでは各自の言語と環境の要件に従ってください。

Pythonはプログラムを実行します。**uv**はPythonの導入、プロジェクト専用環境の作成、依存関係の管理を行います。どちらにもAIの有料契約は不要です。まず、uvでPythonが動く演習フォルダーを作ります。

## コマンドを入力する前に {#before-you-type-commands}

**端末**はコマンドを入力するアプリです。macOSはSpotlightから「ターミナル」、WindowsはスタートからPowerShell、Linuxは端末アプリを開きます。エディター内蔵の端末でも構いません。

コマンドはAIチャットではなく端末に入力します。一行ずつ実行して完了を待ち、失敗したら止まって[トラブル対処](#troubleshooting)を確認します。**作業ディレクトリ**はコマンドの対象となる現在のフォルダーです。`cd`で移動し、macOS／Linuxは`pwd`、PowerShellは`Get-Location`で現在地を表示します。

## uvをインストールする {#install-uv}

OSに合う手順を選びます。Pythonの事前インストールは不要です。

=== "macOS"
    Homebrewがすでにある場合：
    ```sh
    brew install uv
    ```
    それ以外は公式の単体インストーラー：
    ```sh
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

=== "Windows PowerShell"
    WinGetがある場合：
    ```powershell
    winget install --id=astral-sh.uv -e
    ```
    それ以外は[公式手順](https://docs.astral.sh/uv/getting-started/installation/)のWindows向け手順を使います。管理されたパソコンでは認められた方法に従います。

=== "Linux / WSL"
    ```sh
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

単体インストーラーはスクリプトを取得して実行します。公式の配布元と内容を実行前に確認してください。端末を開き直し、次を実行します。

```sh
uv --version
```

バージョンが出れば導入済みです。見つからない場合は[トラブル対処](#troubleshooting)へ進みます。更新には導入時のパッケージ管理ツールを使います。単体導入は`uv self update`が使えます。[公式ドキュメント](https://docs.astral.sh/uv/getting-started/installation/)。

## Pythonを導入する {#install-python}

共通の基準として**Python 3.12**を使います。すべての課題に必要なバージョンという意味ではありません。

```sh
uv python install 3.12
```

必要ならuvがPythonを取得します。既存のシステムPythonは削除しません。ネットワークやプロキシで止まる場合は管理者に確認します。[Python管理手順](https://docs.astral.sh/uv/guides/install-python/)。

## 演習プロジェクトを作る {#create-the-practice-project}

普段コードを置く場所など、親フォルダーを選び、端末の`cd`かエディターの内蔵端末で開きます。`cd "/path/to/your/projects"`は例なので実際のパスに置き換えます。無関係なファイルと分けてください。

次の**どちらか一つ**を選びます。以後は同じ`ai-practice`内で実行します。

=== "新しい演習フォルダー"
    ```sh
    mkdir ai-practice
    cd ai-practice
    uv init --bare --python 3.12 --vcs none --no-workspace
    uv python pin 3.12
    uv sync
    ```

=== "既存の演習フォルダー"
    既存の`ai-practice`で端末を開きます。`pyproject.toml`がない場合：
    ```sh
    uv init --bare --python 3.12 --vcs none --no-workspace
    uv python pin 3.12
    uv sync
    ```
    すでにある場合は初期化や上書きをせず、Python要件を読みます。ロックがあれば`uv sync --locked`、まだない新規プロジェクトなら`uv sync`です。

uvのコマンドは全OSで共通です。`--bare`は最小構成、`--vcs none`はGitを作らない指定、`--no-workspace`は親のプロジェクトから独立させる指定です。[プロジェクト作成](https://docs.astral.sh/uv/concepts/projects/init/)。

`src`と`tests`がなければ作ります。

=== "macOS / Linux"
    ```sh
    mkdir src tests
    ```

=== "Windows PowerShell"
    ```powershell
    mkdir src, tests
    ```

このガイドのサイト用リポジトリでは`uv init`を実行しません。演習は別の`ai-practice`で行います。

## 環境ファイルの意味 {#understand-the-environment-files}

| ファイル・フォルダー | 意味 | 扱い |
| --- | --- | --- |
| pyproject.toml | 設定、Python要件、依存関係 | コードと保管し、変更をレビュー |
| .python-version | uvで選ぶPythonバージョン | 次の環境にも伝えるため保管 |
| uv.lock | 解決済みの正確な依存バージョン | 保管し、手では編集しない |
| .venv/ | このプロジェクト専用の環境 | uvに管理させ、他PCへコピーしない |

`.venv`はパッケージを他のプロジェクトから分離します。**手動の有効化は不要です。** `uv run`で実行します。演習には外部パッケージが不要なので、依存関係が空でも正常です。[構成の説明](https://docs.astral.sh/uv/concepts/projects/layout/)。

## Pythonが動くか確認する {#check-that-python-runs}

`ai-practice`内で実行します。

```sh
uv run --locked python --version
uv run --locked python -c "import sys; print(sys.executable)"
uv run --locked python -c "print('Python and uv are ready')"
```

期待する結果：

- バージョンが**3.12.x**。
- Pythonがプロジェクトの`.venv`内。通常macOS／Linuxは`.venv/bin/python`、Windowsは`.venv\Scripts\python.exe`。
- **Python and uv are ready**と表示。

`uv run`はプロジェクト環境でコマンドを起動します。`--locked`は設定とロックの不一致をエラーにし、勝手に変更しません。[実行](https://docs.astral.sh/uv/concepts/projects/run/)・[同期](https://docs.astral.sh/uv/concepts/projects/sync/)。

バージョン出力を後の環境メモで参照できるようにします。**三つの結果が出れば準備完了です。[共通セットアップのファイル準備](setup.md#prepare-your-records)へ戻ります。** 以下は必要になった際の参照用です。

## プログラムとテストを実行する {#run-programs-and-tests}

初回確認で`smoke.py`を作成した後：

```sh
uv run --locked python smoke.py
```

集計プログラムとテストの実装後：

```sh
uv run --locked python src/study_stats.py 25 50
uv run --locked python -m unittest discover -s tests -v
```

ファイルが存在してから実行します。新しい端末では`ai-practice`へ移動し直します。毎回プロジェクトを作る必要はありません。

環境準備時の取得や`.venv`・`uv.lock`の作成と、演習プログラム内の通信・データ保存禁止は別です。準備後にuvの通信も止めるなら`uv run --offline --locked python smoke.py`を使います。

## ローカル環境のファイルをGitに入れない {#keep-local-environment-files-out-of-git}

Gitを使う場合、追加前に`ai-practice/.gitignore`に次を含めます。

```text
.venv/
__pycache__/
*.py[cod]
.env
```

pyproject.toml、.python-version、uv.lockはGitで管理します。環境をコピーせず再構築するためです。

## 依存関係と別PCへの移動 {#dependencies-and-moving-to-another-computer}

最初の演習にはパッケージを追加しません。後で必要になれば`uv add PACKAGE_NAME`を承認された名前で使い、設定とロックの差分を確認します。削除は`uv remove PACKAGE_NAME`です。[依存関係管理](https://docs.astral.sh/uv/concepts/projects/dependencies/)。

移動にはコード、共通文書、pyproject.toml、.python-version、uv.lockを持参し、.venvは持参しません。移動先でuvを導入し、プロジェクト内で実行します。

```sh
uv python install
uv sync --locked
uv run --locked python -m unittest discover -s tests -v
```

最後はテストがある場合だけ実行します。依存関係を意図して変える場合は`uv sync`で更新し、差分を確認してlockedに戻します。不明な不一致を隠すために`--locked`を外さないでください。

## トラブル対処 {#troubleshooting}

| 症状 | 対応 |
| --- | --- |
| uvがない | 端末を開き直し、コマンド探索先のPATHを確認。異なる方法で何度も導入しない |
| Python取得に失敗 | ネットワーク、プロキシ、組織の方針を確認。証明書検証は無効にしない |
| すでにプロジェクトがある | 設定を残し、既存フォルダーの手順を使用 |
| ロックがない | 新規の設定を確認し、uv syncを一度実行 |
| ロックが古い | 設定の変更が意図したものか確認してuv sync |
| smoke.pyを開けない | 作業場所と作成状況を確認 |
| エディターでimportに失敗 | プロジェクトの.venv内のPythonを選択 |
| オフライン実行に失敗 | オンラインでuv sync --locked後に再試行 |

## 初回演習へ進む前の確認

- [ ] uv --versionが動く。
- [ ] Pythonが3.12.x。
- [ ] 実行場所がai-practice/.venv内。
- [ ] Python and uv are readyと出る。
- [ ] ai-practiceを端末とエディターで開き直せる。

[ファイルの準備](setup.md#prepare-your-records)へ戻り、初回確認を進めます。
