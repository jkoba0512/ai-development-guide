# 発展：Obsidianでプロジェクトの知識を整理する

**[演習](practice.md)を終えてから**、議論、学習メモ、次のAIに渡す情報を整理したい場合に読みます。通常のエディターだけでも演習は完了できます。Obsidianは同じMarkdownファイルを閲覧・編集する任意の選択肢です。

## 役立つ場面

要件と説明を結び付ける、以前の議論を探す、長い会話を繰り返さず短い引き継ぎを作る場合に役立ちます。小さな作業なら既存のエディターでも十分です。

ノートは**保管庫（vault）**と呼ぶ通常のフォルダーにMarkdownとして保存されます。他のエディターやローカルAIも使え、外部の変更はObsidianに反映されます。[保存の説明](https://help.obsidian.md/Files+and+folders/How+Obsidian+stores+data)。

アプリはアカウントなしで無料利用できます。SyncとPublishは任意の有料サービスで、この手順には不要です。[料金](https://obsidian.md/pricing)。この情報の確認日は2026年10月19日です。

## 既存のプロジェクトで試す

1. [公式サイト](https://obsidian.md/download)から導入します。
2. 保管庫の選択で**Open folder as vault**を選び、既存の`ai-practice`を指定します。別のノートフォルダーへ複製せず一つの実体を使います。[公式手順](https://help.obsidian.md/Getting+started/Create+a+vault)。
3. SPEC.mdの要件と決定を読みます。HANDOFF.mdがあれば次の作業も確認します。まだなければ必要時に下の例で作成します。
4. 必要なら疑問、自分の説明、関連文書へのリンクを学習メモにします。合意した要件はSPEC.mdに置きます。

最初は内蔵エディター、検索、リンクで十分です。プラグインや自動化は慣れてから検討できます。

`.obsidian`はアプリの設定フォルダーです。仕様やAIの指示ファイルではありません。プログラムとテストは引き続き[Pythonの手順](python-uv.md)に従い、プロジェクトの端末からuvで実行します。

## 例：役立つ議論を次の会話へ渡す

あるAIと「0分を有効にする理由」を決め、別のAIに実装を頼むとします。

1. SPEC.mdの要件と理由が合意どおりか確認します。
2. 引き継ぎを保存するときに次を頼みます。

    ```text
    合意した目的、重要な決定、未解決の疑問、次の作業をHANDOFF.mdにまとめてください。
    要件は複製せずSPEC.mdを参照してください。
    仮定を合意済みの決定として扱わないでください。
    ```

3. ObsidianでHANDOFF.mdを開き、正確さを確認します。
4. 最初のAIを止め、同じフォルダーで次の会話を始めるか、[引き継ぎ手順](workflow/handoff.md)で移します。
5. [再開用の依頼](workflow/handoff.md#after-moving)で、変更前に文書を要約させます。

共通の[WORKING_RULES.md](templates.md#tool-independent-working-rules)（[準備](setup.md#prepare-your-records)・[ダウンロード](assets/templates/WORKING_RULES.md.txt)）も渡します。保管庫を開くだけでは各AIに内容は届きません。ファイルのアクセス、添付、貼り付けで明示します。

検証結果は保存を依頼・承認しない限り会話内に置きます。引き継ぎに含めたい結果があれば具体的に依頼し、なければ移動先で再確認します。

## 共有を簡単にする

- GitHubや他のエディターでも読む文書には通常のMarkdownリンクを使います。ObsidianはWikilinkと両方に対応します。[公式](https://help.obsidian.md/Linking+notes+and+files/Internal+links)。
- 無関係な個人ノートを含む保管庫ではなく、演習プロジェクトだけをAIに渡します。
- 同じファイルの書き手は一度に一つにします。ObsidianはAIの作業分担や同時編集の競合を調整しません。
- 別PCやクラウドへは対象ファイルを明示的に移します。ローカルの保管庫だけでは共有されません。

毎回の会話を記録する必要はありません。理解や再開に役立つときにメモを追加します。
