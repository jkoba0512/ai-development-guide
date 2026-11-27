# ローカル検証と公開

**ガイドの管理者向けです。** 読者は公開ページをそのまま利用でき、サイトの構築・公開はPython演習とは別です。

Material for MkDocsで構築します。英語版の公開先は`https://jkoba0512.github.io/ai-development-guide/`で、日本語版の公開先は配備後にその下の`ja/`となります。日本語版の追加だけでは公開先は更新されません。

## ローカルでビルドする {#build-locally}

[Pythonとuv](python-uv.md#install-uv)でuvを導入します。このサイトにはpyproject.tomlとuv.lockがあります。`uv init`は実行しません。ルートで実行します。

```sh
uv python install
uv sync --locked
uv run --locked python scripts/check_docs.py
uv run --locked python -m unittest discover -s docs/assets/example -v
uv run --locked python scripts/build_docs.py
uv run --locked python scripts/check_site.py
uv run --locked python -m http.server 8001 --bind 127.0.0.1 --directory site
```

英語版は`http://127.0.0.1:8001/`、日本語版は`http://127.0.0.1:8001/ja/`を開きます。全OSで共通です。最後は起動し続けるので、終了はCtrl+Cです。ループバックだけに接続し、外部へは公開しません。

`build_docs.py`は英語版、日本語版の順で厳格ビルドします。英語版のビルドはsite/を作り直すため、最後に日本語版を作ります。全体の更新時はこのスクリプトを使ってください。

`check_docs.py`は両言語のナビゲーション、相対リンク、アンカー、テンプレートを確認します。`check_site.py`は生成HTML、言語設定、言語切替、検索索引、ダウンロードを確認します。外部リンクや料金の正しさを判定するものではありません。

日本語だけの編集をライブプレビューするなら`uv run --locked mkdocs serve -f mkdocs.ja.yml --dev-addr 127.0.0.1:8001`を使い、`http://127.0.0.1:8001/ai-development-guide/ja/`を開きます。この場合、英語版への切替の動作は両言語の静的プレビューで確認します。

公式情報：[Material導入](https://squidfunk.github.io/mkdocs-material/getting-started/)・[公開](https://squidfunk.github.io/mkdocs-material/publishing-your-site/)。

## 更新時の確認

1. 料金や特典を変える際は公式ページを開き直す。
2. 地域、期限、再認証、更新課金、対応環境を確認する。
3. [公式情報](sources.md)に確認日と変更内容を追記する。
4. 比較表、ツール別ページ、両言語を一致させる。
5. リンクと厳格ビルドを確認し、ブラウザーで検索、表、コード、ダークモード、ダウンロード、スマートフォン幅を確認する。

依存関係を意図して更新する場合はpyproject.tomlの移行用制約も確認し、`uv lock`、`uv sync --locked`の後に検証します。requirements.txtは互換用の出力です。

```sh
uv export --locked --no-hashes --no-emit-project --output-file requirements.txt
```

出力ファイルだけを編集しません。確認できない料金や特典は推測せず未確認と記します。

## GitHub Pagesへの公開・更新 {#publish-or-update-github-pages}

この作業フォルダーには現時点で有効な`.github/workflows/pages.yml`がありません。再利用用の`deployment/pages.yml.example`があります。既存のリポジトリや公開設定を確認してから適用します。

1. 公開内容と履歴、リポジトリの可視性、Pagesの利用条件を確認する。
2. 所有者、リポジトリ名、公開URLを決める。
3. mkdocs.ymlとmkdocs.ja.ymlのsite_url、および言語切替先を実際のURLに合わせる。
4. 必要ならdeployment/pages.yml.exampleを.github/workflows/pages.ymlへ配置する。両言語のビルドが含まれるか確認し、Actionの版も公式情報で確認する。
5. GitHub Settings → PagesでGitHub Actionsを選ぶ。
6. 公開する内容だけをコミットし、合意した送信先へpushする。
7. 手動でワークフローを実行する。pushだけでは配備しない設定。
8. 公開先で両言語、相対リンク、検索、ダウンロードを確認する。

ビルドはcontents: read、配備はpages: writeとid-token: writeを使います。github-pages環境にはレビュー条件も設定できます。[GitHub Pages公式](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)。

## 公開前

- [ ] 内容と履歴に個人情報、秘密、認証書類、私的な実データがない。
- [ ] 未確認条件を確定した事実として書いていない。
- [ ] 依存関係を同じ版で再導入できる。
- [ ] 両言語のリンク、ビルド、サンプルテストが通る。
- [ ] 著作権、配布ライセンス、引用の方針を確認した。
- [ ] 公開先と配備権限を理解している。

任意のブラウザー確認：`uv run --locked --with playwright python scripts/check_preview.py`。両言語を一時的にローカル配信し、検索、言語切替、配色、モバイル幅を確認します。Chrome／Chromiumを自動検出するか、Playwrightのブラウザーを使用します。GUIDE_BROWSER_PATHで実行ファイルを指定できます。
