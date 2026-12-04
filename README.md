# karasawatakumi0621.github.io

ポートフォリオサイト。Astro で作り、GitHub Actions で GitHub Pages に公開する。

## 内容を変えるとき
- 文章は `src/data/ja.json`（日本語）と `src/data/en.json`（英語）だけを編集すればよい。両方そろえて更新する
- 見た目の方針は `DESIGN.md`（変更前に必ず読む）。CSS は `src/styles/global.css`、レイアウトは `src/components/Page.astro`

## 公開ルール
- 勤務先の社名・サービス名は出さない（「東証プライム市場上場の大手インターネット企業」と表記）
- 住所・電話番号・メールアドレス・健康情報・家族構成などの個人情報は載せない

## ローカル確認
```
npm install
npm run dev
```
