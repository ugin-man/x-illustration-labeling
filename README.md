# イラスト卒論の分類データ

元の卒論分析を再現する場合は **固定版**、追加投稿だけを分析する場合は **追加版**、全体を分析し直す場合は **全件版**を使ってください。

| 版 | 件数 | 内容 |
| --- | ---: | --- |
| [固定版](https://github.com/ugin-man/x-illustration-labeling/tree/28af267de6609abf09ebaf7f64add48e2dede233/fixed-11543) | 11,543処理記録 | 分類ラベル11,512件と暫定除外31件。従来の卒論分析に使用した版です。 |
| [追加版をダウンロード](https://raw.githubusercontent.com/ugin-man/x-illustration-labeling/537be80fafffebe7c578855f60ae46155789d68c/additions-20261129/labels.jsonl.gz) | 9,032ラベル | 固定版との投稿ID重複は0件。11月28日公開分の2,333件を含みます。 |
| [全件版をダウンロード](https://raw.githubusercontent.com/ugin-man/x-illustration-labeling/537be80fafffebe7c578855f60ae46155789d68c/final-20261129/labels.jsonl.gz) | 20,544ラベル | 固定版の分類ラベルと追加分を収録。固定版に含まれる3投稿の有彩色・無彩色ラベルを補正しています。 |

追加版と全件版は、1行が1投稿の gzip 圧縮 JSONL です。いいね数などの指標データとは、`post_id` を文字列として結合できます。固定版の出力手順、全件版の集計対象、分類項目は[データの読み出し手順](https://github.com/ugin-man/x-illustration-labeling/tree/537be80fafffebe7c578855f60ae46155789d68c)を参照してください。

## 過去の配布版

[11月28日](https://github.com/ugin-man/x-illustration-labeling/tree/4e8b3aea7272aecb73bb7abca17a56dfeb337403/additions-20261128) · [11月26日](https://github.com/ugin-man/x-illustration-labeling/tree/f8ba35b2534734988dc40a2a85ca08f08db5fa84/additions-20261126) · [11月24日](https://github.com/ugin-man/x-illustration-labeling/tree/28af267de6609abf09ebaf7f64add48e2dede233/additions-20261124)

[初期の実行基盤の説明](https://github.com/ugin-man/x-illustration-labeling/blob/0f807b0e493d00c0f3b23f52d318be8d1a676e1a/README.md)
