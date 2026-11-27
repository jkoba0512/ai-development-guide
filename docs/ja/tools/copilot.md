# GitHub Copilot

このページは[始め方](../index.md#getting-started)の「導入とログイン → フォルダー準備 → フォルダーを開く → 初回確認」に沿っています。使うツールのページだけを進めてください。

**VS Code**のGitHub Copilotを使います。Microsoft 365 Copilotとは契約も用途も異なります。

## インストールとログイン {#install-and-sign-in}

1. [料金・無料枠・学割](../plans.md)でFreeやStudentの対象か確認します。有料購入は必須ではありません。
2. 学割を使う場合だけ[公式手順](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students)で申請・有効化します。
3. [公式セットアップ](https://code.visualstudio.com/docs/setup/copilot)でVS Codeを導入し開きます。
4. Copilotを有効にします。拡張機能の導入を求められたら公式GitHubの発行元を確認します。
5. Copilotを使えるGitHubアカウントでログインします。

認証したアカウントとVS Codeのログイン先が違うと学割を使えない場合があります。

**確認地点：** VS Codeが開き、Copilotにログインしています。フォルダー準備前に作業依頼を送りません。

## 演習フォルダーを準備する {#prepare-the-practice-folder}

共通セットアップから既存のフォルダーを開くために来た場合は、[演習フォルダーを開く](#open-the-practice-folder)へ進みます。

初めてなら[共通セットアップ](../setup.md#prepare-a-working-folder)で[Pythonとuv](../python-uv.md)、`ai-practice`、[最初のファイル](../setup.md#prepare-your-records)を準備します。フォルダーを開く段階で、このページの次の節へ戻ります。

## 演習フォルダーを開く {#open-the-practice-folder}

1. **File → Open Folder**で**`ai-practice`**を選びます。
2. ExplorerにSPEC.md、[WORKING_RULES.md](../templates.md#tool-independent-working-rules)（[保存方法](../setup.md#prepare-your-records)・[ダウンロード](../assets/templates/WORKING_RULES.md.txt)）、あれば環境メモが見えるか確認します。
3. Copilot Chatを開きます。
4. WORKING_RULES.mdとSPEC.mdを添付するか、最初の依頼で明示します。

未知のリポジトリを信頼する前に設定とスクリプトを確認します。

### 最初の依頼の前に権限を設定する

端末とツールの全体的な自動承認は無効にし、コマンドと差分をレビューします。外部連携を加える場合は送信先と承認範囲を確認します。サンドボックスはOSとセッションの種類に依存します。[VS Codeのセキュリティ](https://code.visualstudio.com/docs/agents/run/security)。

このツールの指示ファイルと共通ルールの関係は[ツール固有の指示ファイル](../templates.md#tool-specific-instruction-files)を参照します。自動検出は演習の必須要件ではありません。

## 初回動作確認 {#run-the-first-run-checks}

質問・説明用モードで始め、[初回確認](../setup.md#run-the-first-run-checks)へ進みます。小さな編集の段階で編集用エージェントへ切り替えます。保存や実行ができなければ自分で行い、AIに結果を渡します。

モード名は版により変わります。ENVIRONMENT.mdには実際の利用形態を書きます。Free／Studentではモデル選択がAutoのみの場合があります。この確認に特定モデルは不要です。[プラン](https://docs.github.com/en/copilot/get-started/plans)。

## 開発を続ける

[演習](../practice.md)へ進み、コード提案をレビューしてAIに確認を実行させます。できなければ自分で行います。Copilot内で別会社のモデルを使っても、その会社の製品の契約は得られません。

[引き継ぎ](../workflow/handoff.md)では製品別ファイルから共通の作業ルールと読む順番を参照し、別々のルールを維持しないようにします。
