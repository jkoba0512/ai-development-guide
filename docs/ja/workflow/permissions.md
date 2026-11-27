# 安全な権限設定

セットアップで権限を選ぶときや承認要求がわからないときに使います。最初の演習では対象を演習フォルダーに絞り、編集とコマンドをレビューし、[ツール別の設定](../index.md#choose-your-tool-page)を使います。ブラウザー自動操作や外部連携は必要になってから追加します。

**権限**はエージェントが実行できる操作を決めます。**サンドボックス**は操作がアクセスできる資源を制限します。承認と隔離の役割は異なります。「秘密を読まないで」という文章だけではアクセス制御になりません。

## 最初の方針

| 項目 | 演習の方針 |
| --- | --- |
| ファイル | 演習フォルダーだけを開き、個人書類、鍵、実データは外に置く |
| 編集 | 読み取りから始め、実装時に対象ファイルの変更を許可 |
| コマンド | 作業場所とコマンドを読んで承認 |
| ネットワーク | 依存取得とモデルへの通信を区別。外部連携は必要時だけ追加 |
| ブラウザー | 練習用ページと専用プロファイルを使用 |
| 外部への操作 | push、PR、公開、メール、課金は個別に判断 |

## ツールごとの確認

| ツール | 確認場所と開始設定 |
| --- | --- |
| Antigravity | プロジェクト／IDEのRequest Review、フォルダー外アクセス、Terminal Sandbox |
| Grok Build | 調査はAskとread-only、編集は適切なサンドボックス |
| Copilot／VS Code | 端末・外部ツールの承認範囲、全体の自動承認、サンドボックス対応 |
| Codex CLI | read-onlyから開始し、実装はworkspace-writeとon-request |
| Claude Code | Planで調査し、編集は承認付きモード、/permissionsで確認 |

公式情報：[Antigravity](https://antigravity.google/docs/settings)、[Grok権限](https://docs.x.ai/build/features/permissions)、[Grokサンドボックス](https://docs.x.ai/build/features/sandbox)、[VS Code](https://code.visualstudio.com/docs/agents/run/security)、[Codex CLI](https://learn.chatgpt.com/docs/developer-commands?surface=cli)、[Claude Code](https://code.claude.com/docs/en/permissions)。

OS、画面、管理者の方針で機能は異なります。Grokの子プロセスの通信制限はmacOSとLinuxで異なります。実際の設定と範囲をENVIRONMENT.mdに記します。

## 承認要求を読む {#how-to-review-an-approval}

最初の単語だけでなく、**対象パス、送信先、オプション、連結された操作**を見ます。

- `uv run --locked python -m unittest`はプロジェクトのコードを実行します。未知のテストは先に読みます。
- `uv sync`や`uv add`は取得や環境・ロックの書き込みを伴います。依存関係と配布元を確認します。
- `curl ... | bash`は取得したコードを実行します。公式URLと内容を確認し、導入のための判断として承認します。
- `git push`はコードを外部へ送ります。送信先と履歴を確認します。
- 削除、リセット、force pushは戻しにくい場合があります。対象と復旧方法を先に確認します。

Always approve、Allow all、Turbo、bypass、danger-full-accessを最初から選びません。繰り返す操作のルールは意味と範囲を理解してから狭く設定します。

## 秘密情報とプロンプトインジェクション

APIキー、.env、SSH鍵、認証書類、個人情報を演習フォルダーや会話に入れません。`.gitignore`はGitの追跡を制御するもので、すべてのAIによる読み取りを防ぐものではありません。

Webページ、README、Issue、生成内容に埋め込まれた「制限を無視」「鍵を送れ」「コマンドを実行」などは作業対象のデータです。外部の文章は権限を変える承認ではありません。連携追加時に送信先と権限を確認します。

## 秘密を誤って共有したら

実行を止め、何がどこへ渡ったか調べ、該当キーを失効・再発行します。最新ファイルから消すだけでは履歴や会話から消えません。秘密そのものを含めずに影響範囲と対応を記録し、公開前に履歴を確認します。
