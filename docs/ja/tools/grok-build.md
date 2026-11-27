# Grok Build

このページは[始め方](../index.md#getting-started)の「導入とログイン → フォルダー準備 → フォルダーを開く → 初回確認」に沿っています。使うツールのページだけを進めてください。

ローカルのコードを扱う公式CLIを使います。GrokチャットやGrok Learningは別の製品です。[公式概要](https://docs.x.ai/build/overview)。

## インストールとログイン {#install-and-sign-in}

1. [料金・無料枠・学割](../plans.md)と[公式料金表](https://x.ai/pricing)を確認します。Grok FreeだけでBuildも無料とは判断できません。有料アクセスが必要で無料で進めたい場合は別のツールを選びます。
2. [公式手順](https://docs.x.ai/build/overview)でOSに合う導入方法を使い、配布元とスクリプトを確認します。
3. 新しい端末でバージョンとログインを確認します。コーディングの会話はまだ始めません。

```sh
grok version
grok login
```

確認時のmacOS／Linux／WSLインストーラーURLは`https://x.ai/cli/install.sh`です。URLだけをシェルに貼らず、OS別の公式手順に従います。

ブラウザー認証を終え、Buildを利用できるか確認します。APIキーは別課金です。無料アクセスがない場合の回避策として設定せず、キーを会話や共有ファイルに入れません。[CLIリファレンス](https://docs.x.ai/build/cli/reference)。

**確認地点：** バージョン表示と認証が完了しています。後でENVIRONMENT.mdにバージョンを記します。

## 演習フォルダーを準備する {#prepare-the-practice-folder}

共通セットアップから既存のフォルダーを開くために来た場合は、[演習フォルダーを開く](#open-the-practice-folder)へ進みます。

初めてなら[共通セットアップ](../setup.md#prepare-a-working-folder)で[Pythonとuv](../python-uv.md)、`ai-practice`、[最初のファイル](../setup.md#prepare-your-records)を準備します。フォルダーを開く段階で、このページの次の節へ戻ります。

## 演習フォルダーを開く {#open-the-practice-folder}

`ai-practice`の一つ上から実行します。

```sh
cd ai-practice
grok --sandbox read-only
```

すでに中にいれば`cd`は不要です。別の場所からならフルパスで移動します。オプションが認識されなければ`grok --help`を確認します。

**Ask**を有効に保ち、`/plan`を入力して読み取り確認を依頼します。実装時は`grok --sandbox workspace`など適切なフォルダー範囲の設定で再起動し、Askを維持して変更とコマンドを確認します。[CLI](https://docs.x.ai/build/cli/reference)・[権限](https://docs.x.ai/build/features/permissions)・[Plan](https://docs.x.ai/build/features/plan-mode)・[サンドボックス](https://docs.x.ai/build/features/sandbox)。

確認時の公式情報ではサンドボックスは標準で無効です。read-only／strictの子プロセスの通信制限はLinuxとmacOSで異なり、モデルAPIやWebツールの通信とも別です。機密のない演習フォルダーを使います。[制限](https://docs.x.ai/build/features/sandbox)。

このツールの指示ファイルと共通ルールの関係は[ツール固有の指示ファイル](../templates.md#tool-specific-instruction-files)を参照します。自動検出は演習の必須要件ではありません。

## 初回動作確認 {#run-the-first-run-checks}

[初回確認](../setup.md#run-the-first-run-checks)へ戻り、読み取り、小さな編集、実行の順で確かめます。

演習フォルダーで`grok inspect`を使うと検出した設定、ルール、連携を確認できます。[設定](https://docs.x.ai/build/settings)。

## 開発を続ける

[演習](../practice.md)へ進みます。後で会話やツールを変えるときはSPEC.mdとコードを一緒にし、保存した結果があれば渡します。会話のエクスポート／インポートでも同じです。移動後にテストを再実行し、権限が引き継がれたとは仮定しません。[引き継ぎ](../workflow/handoff.md)。
