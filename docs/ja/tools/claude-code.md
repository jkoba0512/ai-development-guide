# Claude Code

このページは[始め方](../index.md#getting-started)の「導入とログイン → フォルダー準備 → フォルダーを開く → 初回確認」に沿っています。使うツールのページだけを進めてください。

この手順は**CLI**を使います。

Claudeチャットの無料枠がClaude Codeにも適用されるとは限りません。[料金・無料枠・学割](../plans.md)と[公式料金](https://claude.com/pricing)を確認します。利用できず無料で進めたい場合は別のツールを選びます。購入は任意です。

## インストールとログイン {#install-and-sign-in}

[公式概要](https://code.claude.com/docs/en/overview)でOSに合う方法を選びます。確認時の例：

=== "macOS／Homebrew導入済み"
    ```sh
    brew install --cask claude-code
    ```

=== "Windows／WinGet"
    ```powershell
    winget install Anthropic.ClaudeCode
    ```

Linux／WSLや単体インストーラーは該当する公式手順で配布元を確認します。Homebrew／WinGet導入では定期的に更新を確認します。

端末を開き直し、作業セッションを始めずに導入確認とログインを行います。

```sh
claude --version
claude auth login
```

ブラウザーの認証に従い、アカウントと課金元を確認します。`ANTHROPIC_API_KEY`がすでにある場合は契約ではなくAPI課金を選んでいないか確認します。`claude auth status`で秘密を見せずに認証状態を調べられます。[CLIリファレンス](https://code.claude.com/docs/en/cli-reference)。

**確認地点：** バージョン表示と認証が完了しています。後でENVIRONMENT.mdに記します。

## 演習フォルダーを準備する {#prepare-the-practice-folder}

共通セットアップから既存のフォルダーを開くために来た場合は、[演習フォルダーを開く](#open-the-practice-folder)へ進みます。

初めてなら[共通セットアップ](../setup.md#prepare-a-working-folder)で[Pythonとuv](../python-uv.md)、`ai-practice`、[最初のファイル](../setup.md#prepare-your-records)を準備します。フォルダーを開く段階で、このページの次の節へ戻ります。

## 演習フォルダーを開く {#open-the-practice-folder}

一つ上のフォルダーから実行します。

```sh
cd ai-practice
claude
```

すでに中にいれば最初の行は不要です。別の場所からならフルパスで移動します。表示されたパスを確認し、最初の依頼の前に**Plan**モードを選びます。

編集時にはDefaultなどの承認付きモードに切り替え、`/permissions`でルールを確認します。広い許可やbypassは避けます。PlanはOSによる隔離ではないので、シェル、通信、サンドボックスも確認します。[権限](https://code.claude.com/docs/en/permissions)。

このツールの指示ファイルと共通ルールの関係は[ツール固有の指示ファイル](../templates.md#tool-specific-instruction-files)を参照します。自動検出は演習の必須要件ではありません。

## 初回動作確認 {#run-the-first-run-checks}

[初回確認](../setup.md#run-the-first-run-checks)へ戻り、[WORKING_RULES.md](../templates.md#tool-independent-working-rules)（[保存方法](../setup.md#prepare-your-records)・[ダウンロード](../assets/templates/WORKING_RULES.md.txt)）とSPEC.mdを先に読ませ、編集・実行を確かめます。

共通ルールと必要な文書を明示的に提供します。CLAUDE.mdは参照用に使える任意のファイルで、共通手順の必須項目ではありません。

## 開発を続ける

[演習](../practice.md)へ進みます。画面間で会話を移す前にコードを保存し、保存を選んだ結果があれば渡します。なければ移動先で再確認します。別ツールでも共通ファイルから再開できます。[引き継ぎ](../workflow/handoff.md)。
