# 共通セットアップと初回動作確認

**AI開発ツールを一つ導入し、ログインしてから始めます。** フォルダーを準備し、指示をAIに渡し、小さなプログラムを作って実行できるかを確認します。リンク先が終わったら指定の場所に戻ります。ツールが未導入なら[開始ページ](index.md#choose-your-tool-page)で選んでください。

## 作業フォルダーを準備する {#prepare-a-working-folder}

[Pythonとuvのセットアップ](python-uv.md)の「Pythonが動くか確認する」まで進め、下の[ファイル準備](#prepare-your-records)へ戻ります。すでに済んでいれば同じ`ai-practice`を使います。

## 最初のファイルを用意する {#prepare-your-records}

最初は`ai-practice`に**二つのMarkdownファイル**を置きます。Markdown（`.md`）は見出しや箇条書きを書けるテキストです。開発ツールのエディターや別のテキストエディターを使います。

1. `SPEC.md`を作り、次を貼り付けます。

    ```markdown
    # 初回動作確認

    Ready for AI development と表示するPythonファイルsmoke.pyを作る。
    既存のuv環境を使い、追加パッケージやプログラム内のネットワーク通信は使わない。
    ```

2. [作業ルールのテンプレート](assets/templates/WORKING_RULES.md.txt)を同じ場所に[WORKING_RULES.md](templates.md#tool-independent-working-rules)として保存し、内容を読みます。末尾の`.txt`は外します。

ダウンロードがブラウザーにテキストとして開く場合は「名前を付けて保存」かエディターへのコピーを使います。ファイル名が`.md`で終わり、`.md.txt`や`.md.txt.txt`になっていないことを確認します。「プロジェクトのルート」は`pyproject.toml`がある`ai-practice`の最上位です。

```text
ai-practice/
├── SPEC.md
├── WORKING_RULES.md
├── pyproject.toml
├── .python-version
├── uv.lock
├── .venv/
├── src/
└── tests/
```

SPEC.mdは**何を作るか**、作業ルールは**どう作業するか**を伝えます。[共通テンプレート](templates.md)の環境メモと引き継ぎファイルは、必要な段階で用意します。

## フォルダーを開くかCLIを起動する {#open-the-folder-or-start-the-cli}

アプリではフォルダーを選びます。**CLI**（コマンドラインインターフェース）は端末から起動します。使うツールの行だけを選んでください。

| ツール | 開き方と権限 |
| --- | --- |
| Antigravity | [演習フォルダーを開く](tools/antigravity.md#open-the-practice-folder) |
| VS CodeのGitHub Copilot | [演習フォルダーを開く](tools/copilot.md#open-the-practice-folder) |
| Codexアプリ／CLI | [演習フォルダーを開く](tools/codex.md#open-the-practice-folder) |
| Grok Build | [演習フォルダーを開く](tools/grok-build.md#open-the-practice-folder) |
| Claude Code | [演習フォルダーを開く](tools/claude-code.md#open-the-practice-folder) |

**該当箇所を読み、`ai-practice`だけを開き、権限を設定してから[初回動作確認](#run-the-first-run-checks)へ戻ります。** 個人の書類や無関係のフォルダーは含めません。

CLIでは起動前に`ai-practice`へ移動します。一つ上にいれば`cd ai-practice`、別の場所ならフルパスを指定します。空白を含むパスは引用符で囲みます。現在地はmacOS／Linuxで`pwd`、PowerShellで`Get-Location`です。[端末の基本](python-uv.md#before-you-type-commands)も参照します。

[ツール固有の指示ファイル](templates.md#tool-specific-instruction-files)は別途説明します。ここでは自動読み込みを仮定せず、共通ルールを読むよう明示します。

## 初回動作確認 {#run-the-first-run-checks}

ログイン済みで、uv経由でPythonが動き、最初の二つのファイルが保存されていることを確認します。

### 読み取り

[作業ルールの説明](templates.md#tool-independent-working-rules)・[保存方法](#prepare-your-records)・[テンプレート](assets/templates/WORKING_RULES.md.txt)を参照し、次を送ります。

```text
このプロジェクトのWORKING_RULES.mdとSPEC.md、または私が渡した内容を読んでください。
アクセスできない場合は添付または貼り付けを求めてください。
初回確認用プログラムの動作と、使用するフォルダーを説明してください。
まだファイルの変更やコマンドの実行はしないでください。
```

表示だけを行うプログラムと正しいフォルダーを説明しているか確認します。読めない場合は内容を渡し、再度依頼します。

### 小さな編集

読み取り専用／Planモードから承認付き編集モードへ切り替えます。会話が再起動したらファイルを渡し直して読み取りを再確認します。

```text
プロジェクトのルートにsmoke.pyを作り、"Ready for AI development"と表示してください。
外部パッケージやプログラム内のネットワーク通信は使わないでください。
pyproject.toml、uv.lock、.python-versionは変更しないでください。
実行前にファイルの内容を見せてください。
```

内容を開いて確認します。保存できないツールでは提案コードを自分で`ai-practice/smoke.py`に保存します。

### AIによる実行

`ai-practice`から次を実行して実際の結果を示すよう依頼します。承認前にコマンドとフォルダーを確認します。

```sh
uv run --locked python smoke.py
```

期待する出力：

```text
Ready for AI development
```

実行できなければ自分の端末で実行し、結果を貼ります。原因が不明なまま権限を広げず、[トラブル対処](troubleshooting.md)を使います。

**確認地点：** 読み取り、編集、実行を確認しました。結果の保存は必要な場合に依頼します。

### 短い環境メモを残す

ENVIRONMENT.mdは実行方法を未来の自分や別のAIに伝えます。

```text
OS、uvとPythonのバージョン、AIツールと利用形態、演習フォルダー、
smoke.pyの実行コマンドを短いENVIRONMENT.mdにまとめてください。
観測できた情報か私が提供した情報だけを使い、不明な項目は不明としてください。
利用区分が無料・学割・組織契約・有料のどれか、私に確認してください。
アカウント名、キー、その他の秘密情報は含めないでください。
```

レビューし、保存できない場合は自分でコピーします。[環境テンプレート](assets/templates/ENVIRONMENT.md.txt)は該当項目だけ使って構いません。

## 演習へ進む

**次は[演習プロジェクト](practice.md)です。** 同じフォルダー、ツール、環境を使い、初回確認の仕様を学習時間集計プログラムの要件に置き換えます。

会話や環境を変える段階で[引き継ぎ](workflow/handoff.md)を使い、HANDOFF.mdを用意します。

## ローカル環境とクラウド環境

クラウドエージェントは別の場所で動くため、必要なファイルを別途渡します。対象リポジトリとファイルを確認し、変更をローカルでも検証します。[権限設定](workflow/permissions.md)も参照してください。

Gitは任意です。使う場合は追加前に[環境ファイルの扱い](python-uv.md#keep-local-environment-files-out-of-git)を確認します。このサイトの公開は管理者用の[ローカル検証と公開](maintenance.md)にあります。
