# Antigravity

このページは[始め方](../index.md#getting-started)の「導入とログイン → フォルダー準備 → フォルダーを開く → 初回確認」に沿っています。使うツールのページだけを進めてください。

公式にはアプリ、IDE、CLIの入口があります。この手順はローカルのアプリ／IDEを使います。画面が異なる場合は[公式Getting started](https://antigravity.google/docs/getting-started)で自分の利用形態のタブを選びます。

## インストールとログイン {#install-and-sign-in}

1. [料金・無料枠・学割](../plans.md)を確認します。Individualには使用量制限付きの無料枠があります。
2. [公式ダウンロード](https://antigravity.google/download)でOSと動作条件を確認します。
3. インストールして起動します。
4. 認証画面に従い、使うGoogleアカウントでログインします。組織の制限にも従います。
5. エージェントへの作業依頼はまだ行いません。先にフォルダーを用意します。

**確認地点：** アプリが開き、ログインしたアカウントが表示されます。これはまだファイルの読み取りや実行の確認ではありません。[公式セットアップ](https://antigravity.google/docs/getting-started)。

## 演習フォルダーを準備する {#prepare-the-practice-folder}

共通セットアップから既存のフォルダーを開くために来た場合は、[演習フォルダーを開く](#open-the-practice-folder)へ進みます。

初めてなら[共通セットアップ](../setup.md#prepare-a-working-folder)で[Pythonとuv](../python-uv.md)、`ai-practice`、[最初のファイル](../setup.md#prepare-your-records)を準備します。フォルダーを開く段階で、このページの次の節へ戻ります。

## 演習フォルダーを開く {#open-the-practice-folder}

1. プロジェクトを新規作成するか開きます。
2. Add Folderなどで**`ai-practice`だけ**を選びます。
3. パスを確認します。
4. そのプロジェクトで**Local**の会話を始めます。初回は既存フォルダーを使います。後でGit worktreeを選ぶ場合は別の編集場所を確認します。

[公式のプロジェクト設定](https://antigravity.google/docs/getting-started)。

### 最初の依頼の前に権限を設定する

プロジェクトの権限はRequest Reviewを選びます。IDEでは端末の自動実行もRequest Reviewにし、成果物のレビューを有効にします。フォルダー外のアクセスを制限し、対応環境ではTerminal Sandboxを有効にします。名前はOSと画面で異なります。[公式設定](https://antigravity.google/docs/settings)。

このツールの指示ファイルと共通ルールの関係は[ツール固有の指示ファイル](../templates.md#tool-specific-instruction-files)を参照します。自動検出は演習の必須要件ではありません。

## 初回動作確認 {#run-the-first-run-checks}

[共通の初回確認](../setup.md#run-the-first-run-checks)へ戻り、まず[WORKING_RULES.md](../templates.md#tool-independent-working-rules)（[保存方法](../setup.md#prepare-your-records)・[ダウンロード](../assets/templates/WORKING_RULES.md.txt)）とSPEC.mdを読ませます。計画や成果物をレビューし、編集段階でフォルダー内の変更を許可します。

ブラウザー操作が必要なら練習用ページと専用プロファイルを使い、個人アカウントでログインしたページを避けます。

## 開発を続ける

[演習](../practice.md)へ進み、仕様をSPEC.mdに保存して小さく実装します。引き継ぎ時にはHANDOFF.mdで次の作業を要約します。

別ツールへ移る場合は実際の編集フォルダーと差分を確認し、保存を選んだ検証結果があればコードと渡します。[引き継ぎ](../workflow/handoff.md)を参照します。
