# Dance zone VIVACE — ホームページ 中間バージョン

使い捨ての試作サイトです（Studio AKASHI）。既存のスタイルC（`dance-zone-vivace-mature`）・文字少なめ版（`dance-zone-vivace-light`）とは独立しています。

- 公開URL（GitHub Pages）: https://plainfield-dev.github.io/dance-zone-vivace-mid/
- 世界観: スタイルCのモールテックス（グレー）× シルバー × 白＋実ロゴ。そこへ文字少なめ版／Bの温かみを少しだけ（大きな角丸・アーチ型写真・ずらしコラージュ＋重なる丸ラベル・料金の赤 `#c23f5f`・バッジの緑 `#2f6a52`・花びらと葉）。
- フォント: Zen Maru Gothic に統一。花の切り抜きは透明背景PNGのみ。
- ボタン音・BGM・JavaScript は付けていません（後から移植予定）。

## 構成
`build.py` が各HTMLを生成します（`python3 build.py`）。ページ: index / lesson / schedule / events / faq / access / trial。CSS は `css/mid.css`。

## 事実の出典
料金・時間割・先生・FAQ・アクセス・イベントはスタイルC（https://github.com/plainfield-dev/dance-zone-vivace-mature）の記載を転記。お客様の声は Google口コミ の確認済み3件のみ（3件目は抜粋）。`noindex` 設定。
