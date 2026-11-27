# 料金・無料枠・学割

**公式情報の確認日：2026年10月6日。** 以下の米ドル表記は提供元の表示価格です。税、為替、地域、支払経路、キャンペーンで最終額は変わるため、決済画面で確認します。日本語版の作成時に料金や特典を再調査していません。

無料プラン、期間限定特典、組織契約、従量制APIを区別します。学生メールでログインするだけですべて無料になるわけではありません。

## 利用できる入口を選ぶ

承認済みのツールでローカルのPythonファイルを扱えるなら、そのツールを使えます。なければ表の**一般向け無料枠**を見て[ツール別手順](index.md#choose-your-tool-page)へ進みます。実際のアカウントで使えるか確認してください。学割は選択肢の一つで、演習の前提ではありません。

一つ選んで導入へ進み、特典の詳細は自分に関係する場合に読みます。全社の特典を申請する必要はなく、上限に達したら追加購入せず回復を待つこともできます。

## 比較

| 製品 | 一般向け無料枠 | 学割 | 有料アクセスと条件 |
| --- | --- | --- | --- |
| Antigravity | Individualは月額$0、基本の週単位上限あり | 地域とプランに依存。日本向け告知はAI Plus一年無料とAI Pro割引。これだけでAntigravityの上限増加は確認できない | Google AI Pro／Ultraは上限とクレジットが増加。地域の決済価格を確認 |
| Grok Build | Grok Freeは$0だが、取得した料金表の文章だけではBuildの無料枠と回数を確定できなかった | 確認した公式ページではBuild専用の無料学割は見つからなかった | SuperGrok月$30、Plus月$100。PlusはBuildの使用量増加を明記。下位プランの利用資格は決済時に確認。APIは別課金 |
| GitHub Copilot | Freeは月2,000回の補完とAIクレジット枠 | GitHub Education認証済み学生はCopilot Student無料、対象資格を毎月再評価 | Pro月$10、Pro+月$39、Max月$100。AIはクレジット制。追加使用量を別途確認 |
| Codex | ChatGPT Freeに含まれるが、デスクトップの提供状況などの条件あり | 確認した料金ページでは全学生向けの継続無料特典は見つからなかった。Eduは組織契約 | Plus月$20はCLI、IDE、Webなどに対応。Proは月$100から。APIキーは別課金 |
| Claude Code | Claudeチャットの無料枠をCodeの無料枠とみなさない | 全学生向けのCode無料特典は見つからなかった。Educationは大学単位の契約 | ProにCodeを含み、月払い$20、年払いは年$200の前払い。MaxやAPIも選択肢。使用上限あり |

出典：[Antigravity料金](https://antigravity.google/pricing)、[Googleの日本向け告知](https://blog.google/intl/ja-jp/company-news/technology/gemini-student-offer-google-ai/)、[Grok料金](https://x.ai/pricing)、[Copilotプラン](https://docs.github.com/en/copilot/get-started/plans)、[学割有効化](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students)、[Codex料金](https://learn.chatgpt.com/docs/pricing)、[Claude料金](https://claude.com/pricing)。

## 学割の申請前に

### Google／Antigravity

日本向け告知では、対象の大学生にAI Plusを12か月無料で提供し、AI Proには割引を設定しています。「AI Proが無料」という古い説明を確認なしに使わないでください。[申請ページ](https://gemini.google/students/)で地域、資格、期限、認証、支払方法の条件を調べます。個人と学校のアカウントで条件が異なる場合があります。

申請した特典だけでなく、Antigravity内で実際に有効なプラン、モデル、残量を確認します。AI Plusの特典からPro相当の利用権を推測しません。無料期間後の価格と解約期限をENVIRONMENT.mdに記します。[日本向け告知](https://blog.google/intl/ja-jp/company-news/technology/gemini-student-offer-google-ai/)。

### GitHub Copilot

GitHub Educationへ申請・学生認証し、Copilot Studentを有効にして同じアカウントで開発環境にログインします。認証書類をAIや公開リポジトリに渡す必要はありません。[公式手順](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students)。

公式告知の6月1日更新は**月200 AIクレジットとコード補完無制限**です。確認したプラン文書ではFree／Studentのモデル選択はAutoのみです。「月300 premium requests」「学生はProと同じ」といった古い説明を再利用しません。[告知](https://github.com/orgs/community/discussions/189268)・[プラン](https://docs.github.com/en/copilot/get-started/plans)。

AIクレジットは会話回数ではなく使用枠です。モデルとトークン（入出力テキストの単位）で消費が変わり、長い作業では多く使う場合があります。[課金の説明](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing)。

### Codex／Claude Code／Grok Build

Edu／Educationの組織契約と個人向け無料特典は別です。所属先に契約があってもCode、CLI、外部連携の許可を確認します。[Codex](https://learn.chatgpt.com/docs/pricing)・[Claude Education](https://claude.com/solutions/education)。

Grokはブラウザーの料金表でBuildの対応表示を読み、ログイン後の利用資格と残量を確認します。このガイドでは全員が無料、または特定の有料プランが必須とは確定していません。[料金表](https://x.ai/pricing)・[Build](https://docs.x.ai/build/overview)。

## 契約と追加料金の確認

試用、追加課金、有料プランを使う場合に確認します。支払方法を登録しない無料利用なら、更新価格などは「該当なし」で構いません。

- [ ] プラン名、金額、通貨、月払いか年払いかを確認した。
- [ ] 無料期間、申請期限、学生資格の再認証条件を確認した。
- [ ] 更新日、更新額、解約場所を記録した。
- [ ] 上限時に停止するか、追加クレジットやAPI課金になるか確認した。
- [ ] 追加使用、自動チャージ、APIには予算の上限を設定した。
- [ ] アカウントに紐付く支払元を確認した。

無料枠が足りなければ作業を小さくし、進捗をファイルに残して待つか、利用できる別の環境へ移れます。先に[引き継ぎ](workflow/handoff.md)を用意すれば、課金を落ち着いて判断できます。
