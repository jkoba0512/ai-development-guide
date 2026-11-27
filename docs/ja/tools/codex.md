# Codex

このページは[始め方](../index.md#getting-started)の「導入とログイン → フォルダー準備 → フォルダーを開く → 初回確認」に沿っています。使うツールのページだけを進めてください。

利用形態は**一つ**選びます。デスクトップ、CLI、IDE、クラウドでプラン条件が異なる場合があります。[料金・無料枠・学割](../plans.md)で確認してください。有料契約は必須ではありません。

## インストールとログイン {#install-and-sign-in}

### 対象の無料アカウントでデスクトップを使う

以前に確認した料金ページでは、提供状況に応じてChatGPT Freeのデスクトップ利用が含まれています。[公式クイックスタート](https://learn.chatgpt.com/docs/quickstart)で該当アプリを導入し、ChatGPTアカウントでログインします。

自分のアカウントでローカルのコードを扱う機能が実際に使えるか確認します。使えなければ無料利用できる別ツールを選び、このガイドを続けるためだけに課金対象のAPIキーを作りません。[料金](https://learn.chatgpt.com/docs/pricing)。

### CLIを使う場合（任意）

適切なCLIアクセスがある場合か、予算を決めてAPI利用を選ぶ場合に使います。[公式CLI](https://learn.chatgpt.com/docs/codex/cli)の手順で導入し、端末を開き直します。

```sh
codex --version
codex --help
codex login
```

アカウントで使う場合はブラウザーで目的のChatGPTアカウントへログインします。`codex login status`で認証方法を確認できます。API認証は別です。ログインだけでは作業セッションは始まりません。[CLIリファレンス](https://learn.chatgpt.com/docs/developer-commands?surface=cli)。

**確認地点：** 選んだ利用形態が起動し認証済みです。後で版と利用形態をENVIRONMENT.mdに記します。

## 演習フォルダーを準備する {#prepare-the-practice-folder}

共通セットアップから既存のフォルダーを開くために来た場合は、[演習フォルダーを開く](#open-the-practice-folder)へ進みます。

初めてなら[共通セットアップ](../setup.md#prepare-a-working-folder)で[Pythonとuv](../python-uv.md)、`ai-practice`、[最初のファイル](../setup.md#prepare-your-records)を準備します。フォルダーを開く段階で、このページの次の節へ戻ります。

## 演習フォルダーを開く {#open-the-practice-folder}

### デスクトップアプリ

ローカルのプロジェクト／フォルダー選択で**`ai-practice`**を開くか追加し、パスを確認して会話を始めます。最初は読み取りから始める権限を選びます。名称は画面ごとに異なるため[公式手順](https://learn.chatgpt.com/docs/quickstart)を参照します。

### CLI

一つ上のフォルダーから：

```sh
cd ai-practice
codex --sandbox read-only --ask-for-approval on-request
```

すでに中にいれば最初の行は不要です。別の場所からならフルパスで移動します。編集確認の段階では同じフォルダーで再起動します。

```sh
codex --sandbox workspace-write --ask-for-approval on-request
```

`/permissions`で確認します。管理者の制約が優先されます。承認の内容を読み、無制限のアクセスや隔離の無効化を標準にしません。CLIの設定がアプリやIDEにも自動適用されるわけではありません。[CLIリファレンス](https://learn.chatgpt.com/docs/developer-commands?surface=cli)。

このツールの指示ファイルと共通ルールの関係は[ツール固有の指示ファイル](../templates.md#tool-specific-instruction-files)を参照します。自動検出は演習の必須要件ではありません。

## 初回動作確認 {#run-the-first-run-checks}

[初回確認](../setup.md#run-the-first-run-checks)に従い、編集前に[WORKING_RULES.md](../templates.md#tool-independent-working-rules)（[保存方法](../setup.md#prepare-your-records)・[ダウンロード](../assets/templates/WORKING_RULES.md.txt)）とSPEC.mdを読ませます。結果には誰が実行したかも表示させます。

使用量はアカウント画面や対応する`/status`などで確認します。追加クレジットとAPI課金は別の判断です。[料金](https://learn.chatgpt.com/docs/pricing)。

## 開発を続ける

[演習](../practice.md)へ進みます。後でローカルとクラウドを行き来する場合は、フォルダー、ブランチ、依存関係を確認します。クラウドの変更を取得してローカルで再検証し、HANDOFF.mdを更新します。[引き継ぎ](../workflow/handoff.md)。
