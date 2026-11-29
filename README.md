# イラスト卒論の分類データ

従来の卒論分析を再現する場合は **固定版**、追加分だけを扱う場合は **追加版**、最新の結果で分析し直す場合は **全件版**を使ってください。

| データ | 件数 | 内容 |
| --- | ---: | --- |
| [固定版](fixed-11543/manifest.json) | 11,543処理記録 | 従来の分析に使用した版。分類ラベル11,512件と暫定除外31件。 |
| [追加版](additions-20261129/manifest.json) | 9,032ラベル | 固定版にない投稿の分類結果。11月28日公開分の2,333件を含みます。 |
| [全件版](final-20261129/manifest.json) | 20,544ラベル | 固定版の分類ラベル11,512件＋追加9,032件。固定版に含まれる3投稿の有彩色・無彩色の判定を補正しています。 |

全件版の対象は20,628投稿です。分類済み20,544件、暫定除外67件、未確定17件です。除外・未確定の内訳は集計値で掲載しています。分類済みには、添付画像の一部が未確認の投稿が1件含まれます。事前に人が除外した30件は20,628投稿の集計外です。

## 読み出し方

追加版と全件版は、それぞれのフォルダにある `labels.jsonl.gz` がデータ本体です。固定版を読み出すときは、このコミットをチェックアウトして Python 3.10 以上で実行してください。

```sh
python read_dataset.py --dataset fixed-11543 --output ./fixed-export
python read_dataset.py --dataset additions-20261129 --output ./additions-export
python read_dataset.py --dataset final-20261129 --output ./final-export
```

`combined` でも全件版を読み出せます。各出力先の `labels.jsonl` は1行1投稿です。手元の指標データと結合するときは `post_id` を文字列として扱ってください。人数などは `status` が `observed` のときに `value` を集計します。判別不能、対象外、技術的な欠損は区別して記録しています。項目の定義は[分類マニュアル](LABELING_V4_PRODUCTION.md)を参照してください。

[11月28日の配布版](https://github.com/ugin-man/x-illustration-labeling/tree/4e8b3aea7272aecb73bb7abca17a56dfeb337403)も当時のコミットから参照できます。
