# 共通テンプレート

必要な段階で使います。ダウンロードを演習フォルダーに保存し、末尾の`.txt`を外します。テキストがブラウザーに開いたらエディターへコピーし、該当するプレースホルダーを置き換えます。

| ファイル | 使う段階 | 目的 |
| --- | --- | --- |
| [SPEC.md](assets/templates/SPEC.md.txt) | 初回確認、その後の演習 | 作るもの、期待結果、重要な決定と理由 |
| [WORKING_RULES.md](assets/templates/WORKING_RULES.md.txt) | 最初の会話の開始時 | AIの作業方法 |
| [ENVIRONMENT.md](assets/templates/ENVIRONMENT.md.txt) | 初回確認の後 | ツール、Python環境、起動コマンド |
| [HANDOFF.md](assets/templates/HANDOFF.md.txt) | 会話や環境を変えるとき | 現状と次の作業 |

[共通セットアップ](setup.md#prepare-your-records)は仕様と作業ルールから始まります。後のメモは観測した情報からAIに作成を手伝わせ、レビューします。不明は不明と書き、該当しない項目は省けます。アカウント名や秘密は書きません。

## ツールに依存しない作業ルール {#tool-independent-working-rules}

[WORKING_RULES.md](assets/templates/WORKING_RULES.md.txt)は通常のMarkdown文書で、特定製品の設定ファイルではありません。共通の指示を一か所にまとめるために使います。[保存方法](setup.md#prepare-your-records)も参照してください。

作業開始時に、ファイルを読むよう依頼するか、添付か貼り付けで明示的に渡します。SPEC.mdなども同様です。ローカルファイルを読めないツールでも渡した文書は利用できます。保存できなければ提案された内容を自分で保存します。

## ツール固有の指示ファイル {#tool-specific-instruction-files}

CLAUDE.mdやAGENTS.mdも作業方法を伝える文書ですが、**指示がAIに届く方法**が異なります。共通ルールには自動検出を仮定しません。製品固有のファイルは、その製品のルールで検出されます。

次は**2026年10月18日**に公式情報を確認したプロジェクト単位の例です。網羅的な一覧ではなく、画面、版、設定、配置場所に依存します。複数のツールが同じ名前を使う場合もあります。

| ツール | ファイル・配置場所 | 利用方法・公式情報 |
| --- | --- | --- |
| Codex | ルートの`AGENTS.md` | 作業前に指示を検出し、下位フォルダーで範囲を調整。名前はSを含むAGENTS.md。[公式](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Claude Code | `CLAUDE.md`または`.claude/CLAUDE.md` | 開始時に読み込む。AGENTS.md対応の条件は版とProject instructions設定を確認。[公式](https://code.claude.com/docs/en/memory) |
| VS CodeのCopilot | `.github/copilot-instructions.md` | セッションと設定に応じて適用。[公式](https://code.visualstudio.com/docs/agent-customization/custom-instructions) |
| Antigravity | `AGENTS.md`、`GEMINI.md`、`.agents/rules/*.md` | ワークスペースやディレクトリのルール。分割ルールは有効化メタデータが必要。[公式](https://antigravity.google/docs/rules) |
| Grok Build | `AGENTS.md`、`CLAUDE.md`、`.grok/rules/*.md` | ディレクトリ階層から検出。`grok inspect`で確認。[公式](https://docs.x.ai/build/features/project-rules) |

### この演習ではどうするか

**共通ルールを使い続け、開始時に明示的に渡します。表の全ファイルを作る必要はありません。** SPEC.mdは要件と理由、指示ファイルは作業方法を扱います。

後で自動検出を使いたければ、共通ルールを参照する短い製品固有ファイルを追加します。例えばCodexの`ai-practice/AGENTS.md`：

```markdown
# プロジェクトの指示

作業前にルートのWORKING_RULES.mdを読み、従ってください。
読めなければ先にユーザーに内容の提供を求めてください。
```

これは別のファイルを読む指示であり、読み込みを保証する構文ではありません。実際に読んだか確認します。Claude Codeの`ai-practice/CLAUDE.md`では明示的なインポートが使えます。

```markdown
@WORKING_RULES.md
```

この`@`構文はClaude Code向けです。他のツールでも同じとは仮定しません。再開前に読んだファイルとルールを要約させます。既存の固有ファイルがあれば、無条件に上書きせず確認・更新します。

文書自体はサンドボックスを強制せず権限も与えません。[権限設定](workflow/permissions.md)は別に行います。

## 情報の置き場所

- SPEC.md：「小数を拒否する」。決定事項と理由も同じ文書に。
- コード：整数変換と範囲の検査。
- 会話の結果：「1.5で終了コード2を確認」。保存は依頼・同意がある場合だけ。
- HANDOFF.md：「実装済み。次は新しい環境で再検証」。

## 演習の例

[参考実装](assets/example/study_stats.py)と[テスト](assets/example/test_study_stats.py)の使い方は[演習](practice.md)にあります。組み合わせる前にファイルの場所と検証対象の版を確認します。表示と期待値は英語版と共通です。

## 以前の版から移行する場合

以前のガイドのAGENTS.mdを共通ルールとして使っていた場合は、内容を確認してWORKING_RULES.mdへ移し、参照を更新します。製品固有の設定を含む場合は先にレビューします。共通ルールを参照する短いAGENTS.mdは残せます。

DECISIONS.mdを使っていたら、関連する記録をSPEC.mdの**決定事項と理由**へ移し、今後はそこで更新します。同じ内容を二重管理しません。履歴が長くなりすぎたときに別の記録を検討します。
