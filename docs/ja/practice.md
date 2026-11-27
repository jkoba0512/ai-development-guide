# 演習：学習時間を集計するCLIを作る

**最初のプロジェクトを最後まで進める道順です。** 仕様に合意し、実装を頼み、結果を確認して説明します。リンク先を読む間もこのページを開いておきます。

## 始める前に

[共通セットアップと初回確認](setup.md)を終え、同じ`ai-practice`、ツール、uv環境を使います。`smoke.py`で`Ready for AI development`と表示できる状態です。

新しいプログラムは25分や50分などの学習時間を受け取り、回数、合計、平均を表示します。**CLI**は端末でコマンドを入力して使う方式です。

## 1. 仕様に合意する

[仕様を書く](workflow/specification.md)の五つの手順を終えます。要件の説明、AIへの依頼文、受け入れ条件の確認があります。

**戻るタイミング：** 仕様を`ai-practice/SPEC.md`に保存し、入力と期待出力を説明できたら戻ります。`smoke.py`は起動確認用として残して構いません。

## 2. 実装を依頼する

[実装と検証](workflow/implementation.md#implement-a-small-unit-of-work)の依頼文を一度使い、続く「差分をレビューする」まで進めます。

**戻るタイミング：** `src/study_stats.py`と`tests/test_study_stats.py`があり、変更を確認したら戻ります。前者がプログラム、後者がSPEC.mdと動作を比べるテストです。わからないコードは説明してもらいます。

## 3. 通常入力と不正入力を確かめる {#3-run-normal-and-invalid-input-cases}

同じ会話で送ります。

```text
既存のuv環境でSPEC.mdのAC-01〜AC-05を確認してください。
実際の結果を仕様と比較してください。AC-05はコードと依存関係もレビューしてください。
計算テストだけでは保存や通信の有無は確認できません。
コマンド、実行者、各条件の成功・失敗・未実行を短く表示してください。
失敗の詳細と確認できなかった項目を含めてください。
成功させるために要件を変えないでください。
結果は私が依頼または同意した場合だけ保存してください。
保存が役立つ場合は理由を説明して先に尋ねてください。
```

実行承認前にコマンドと作業場所を読みます。

| 入力 | 期待する出力 | 終了コード |
| --- | --- | --- |
| 25 50 | Count: 2 / Total: 75 min / Average: 37.5 min | 0 |
| 0 | Count: 1 / Total: 0 min / Average: 0.0 min | 0 |
| 1440 | Count: 1 / Total: 1440 min / Average: 1440.0 min | 0 |
| 入力なし、-1、1441、1.5、abcを個別に試す | 標準エラーにエラー | 2 |

終了コードは実行の終わり方です。**意図した不正入力では2が正解**であり、テストの失敗を意味しません。

### 自分で実行する場合

AIが実行できなければ`ai-practice`から一行ずつ実行し、結果を渡します。macOS、Linux、Windows PowerShellで共通です。

```sh
uv run --locked python src/study_stats.py 25 50
uv run --locked python src/study_stats.py 0
uv run --locked python src/study_stats.py 1440
uv run --locked python src/study_stats.py
uv run --locked python src/study_stats.py -1
uv run --locked python src/study_stats.py 1441
uv run --locked python src/study_stats.py 1.5
uv run --locked python src/study_stats.py abc
uv run --locked python -m unittest discover -s tests -v
```

各プログラムの実行直後、次のコマンドの前に、macOS／Linuxは`echo $?`、PowerShellは`$LASTEXITCODE`で終了コードを見ます。

最後は自動テストです。**テスト数が1以上でOK**を確認します。`Ran 0 tests`は何も検査していません。失敗したら[対処手順](workflow/implementation.md#when-a-check-fails)を使い、関連する確認を再実行します。

## 4. 短い結果の要約をレビューする {#4-review-the-short-results-summary}

成功、失敗、未確認を読みます。「動くはず」とだけ返ってきたら、実行か実行できない理由を求めます。AC-05では追加依存、保存、通信をどう確認したか尋ねます。uvの準備ファイルとダウンロードはプログラムの動作と別です。

```text
25と50から平均37.5になる理由を説明してください。
入力なし、負数、小数を拒否するコードを示してください。
```

**完成の条件：** SPEC.mdとプログラムが一致し、例を説明でき、AC-01〜AC-05の実際の結果を確認していることです。失敗や未確認を解決してから完成とします。結果を残したければ要約の保存を依頼します。

### 参考コード

[参考実装](assets/example/study_stats.py)と[テスト](assets/example/test_study_stats.py)を利用できます。置き換える前に自分の作業を保存します。プログラムを`src/study_stats.py`、テストを`tests/test_study_stats.py`に置き、上のコマンドを使います。どの版を試したかAIに確認します。

プログラムの表示とテストの期待値は英語版と共通です。Countは回数、Totalは合計、Averageは平均、minは分です。

## 5. 別の会話へ引き継ぐ

**任意の次の演習：** 会話、ツール、パソコンを変えるなら[環境間の引き継ぎ](workflow/handoff.md)へ進みます。同じAIツールでも試せ、追加契約は不要です。

[Obsidian活用](obsidian.md)も任意です。CSV入力などを追加するときは、先にSPEC.mdで新しい要件に合意します。
