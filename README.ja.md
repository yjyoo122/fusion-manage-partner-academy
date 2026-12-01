[English](README.md) | [한국어](README.ko.md) | [日本語](README.ja.md)

# Fusion Manage パートナーアカデミー（非公式参考資料）

## 👉 [ガイドを開く: yjyoo122.github.io/fusion-manage-partner-academy](https://yjyoo122.github.io/fusion-manage-partner-academy/)

[![ガイドを開く](https://img.shields.io/badge/%F0%9F%91%89%20%E3%82%AC%E3%82%A4%E3%83%89%E3%82%92%E9%96%8B%E3%81%8F-%E6%97%A5%E6%9C%AC%E8%AA%9E-000000?style=for-the-badge&labelColor=FFFF00)](https://yjyoo122.github.io/fusion-manage-partner-academy/ja/)
[![最新リリース](https://img.shields.io/github/v/release/yjyoo122/fusion-manage-partner-academy?label=version&style=for-the-badge)](https://github.com/yjyoo122/fusion-manage-partner-academy/releases)

| 言語 | リンク |
|---|---|
| 한국어 (Korean) | **[開く →](https://yjyoo122.github.io/fusion-manage-partner-academy/ko/)** |
| 日本語 (Japanese) | **[開く →](https://yjyoo122.github.io/fusion-manage-partner-academy/ja/)** |
| English | 準備中 |

インストールやサインインは不要です。最新ブラウザでそのまま開けます。以前のバージョンはランディングページから利用できます。

> [!WARNING]
> **本資料は非公式の参考資料であり、Autodesk の資料ではありません。**
> - Autodesk のレビュー・承認・保証を受けていません。Autodesk 公式資料または Autodesk が保証する資料として紹介・引用・配布しないでください。Autodesk ロゴと製品名は識別目的でのみ使用しています。
> - 実際の見積、SOW、提案書、契約、顧客への約束にそのまま使用しないでください。数値・テンプレート・文言はすべて参考用で、それぞれ貴社のレビュー、顧客ディスカバリー、法務レビューが必要です。
> - **成功を保証しません。** 本ガイドに従ってもプロジェクト結果は保証されません。利用は自己責任です。
> - 法的・契約上・税務上のアドバイスではありません。

新規実装・サービスパートナー向けの単一 HTML オフライン研修コースです。Fusion Manage プロジェクトのスコーピング、営業、SOW 作成、見積、実装、トレーニング、サポート、保守に役立ちます。

内容は長期のエンタープライズプロジェクト記録を整理したものです。顧客名・人名・サイト名・契約番号・金額はすべて除去し、パターン・構造・工数（時間・日）のみを残しています。工数は観測されたエンタープライズの範囲なので、使用前に検証してください。

## 開き方

- **オンライン:** 上部のリンクで常に最新版を開きます。
- **オフライン:** `site/fm-partner-academy-ja.html` をダウンロードし、最新ブラウザ（Edge、Chrome、Firefox）で開きます。サーバーやインターネットは不要です。

- **初回訪問:** 参考専用の告知に同意してから入場できます。
- **進捗の保存:** 各ユーザーの進捗、チェックリスト、クイズ回答、見積・ビルダー入力はそのブラウザ・端末にのみ保存されます。サーバーには送信されません。同じブラウザに戻ると **学習を再開する** カードで中断位置に戻れます。別端末・ブラウザ、シークレットウィンドウ、データ削除では引き継がれません。**エクスポート／インポート** で移せます。

## 構成

```
VERSION                    現在バージョン（整数）
CHANGELOG.md               バージョン別変更履歴
publish.ps1                バージョン更新、ビルド、プライバシーチェック、コミット、タグ、プッシュ、リリース
docs/                      GitHub Pages: index.html（ランディング）、<lang>/（最新）、archive/vN/<lang>/
site/                      オフライン用単一 HTML
src/
  template.html            ページシェル
  app.css, app.js          レンダリング、見積ツール、SOW/見積ビルダー、保存/再開、告知ゲート
  assets/                  ビルド用ロゴ
  content/
    <lang>.json            UI 文字列、告知、ナビゲーショングループ
    <lang>.estimator.json  28 ラインアイテム S/M/L 時間
    <lang>.builder.json    SOW/見積ビルダー用 8 範囲テンプレート
    <lang>.modules/        モジュールごとの JSON（NN_id.json）
tools/
  build.py                 site/fm-partner-academy-<lang>.html をビルド
  validate.py              モジュール JSON 検証
  scan_patterns.py         公開前プライバシーゲート
  landing.py               docs/index.html 生成
```

## 新バージョンの公開

```
.\publish.ps1 -Notes "変更内容"
```

`src/` に変更があるときのみ VERSION が上がります。全言語をビルドし、バージョンをアーカイブし、ランディングページを再生成し、プライバシーゲートを実行します（ヒット時は停止）。CHANGELOG 更新、コミット、`vN` タグ、プッシュ、GitHub リリースの後、Pages は約 1 分以内に更新されます。

## ビルド

Python 3.10 以上。標準ライブラリのみです。

```
python tools/validate.py ja
python tools/build.py ja
python tools/scan_patterns.py src site --denylist <リポジトリ外>/denylist.txt
```

プッシュ前に必ずプライバシースキャンを実行し、`TOTAL HITS 0` であること。denylist・生抽出・分析メモはコミットしないでください。`.gitignore` が一般的なパスをブロックします。

## 商標

Autodesk、Fusion、Vault は、米国および／またはその他の国における Autodesk, Inc. の登録商標または商標です。識別目的でのみ使用しています。