[← 言語の選択 · Language](README.md)

# Fusion Manage パートナーアカデミー（非公式参考資料）

<a href="https://yjyoo122.github.io/fusion-manage-partner-academy/ja/"><img src="docs/assets/door-ja.png" alt="日本語ガイドのプレビュー" width="640"></a>

### 👉 [ガイドを開く](https://yjyoo122.github.io/fusion-manage-partner-academy/ja/)

インストールやサインインは不要です。最新ブラウザでそのまま開けます。以前のバージョンはランディングページから利用できます。

> [!CAUTION]
> **本資料は非公式の参考資料であり、Autodesk の資料ではありません。**
> - Autodesk のレビュー・承認・保証を受けていません。Autodesk の公式資料、または Autodesk が保証する資料として紹介・引用・配布しないでください。Autodesk ロゴと製品名は識別目的でのみ使用しています。
> - 実際の見積、SOW、提案書、契約、顧客への約束にそのまま使用しないでください。すべての数値・テンプレート・文言は参考用であり、いずれも貴社でのレビュー、顧客ディスカバリー、法務レビューが必要です。
> - **成功を保証するものではありません。** 本ガイドに従っても、プロジェクトの成果は保証されません。ご利用は自己責任でお願いします。
> - 法務・契約・税務上の助言ではありません。

新規の導入・サービスパートナー向けの、単一 HTML ファイルで完結するオフライン研修コースです。Fusion Manage プロジェクトのスコーピング、営業、SOW 作成、見積、導入、研修、サポート、保守に役立ちます。

内容は、長期にわたるエンタープライズプロジェクトの記録と、他の Fusion Manage サービス事例を整理したものです。顧客名・人名・拠点名・契約番号・金額はすべて除去し、パターン・構造・工数（時間・日数）のみを残しています。工数は観測された範囲(エンタープライズのプログラムと小規模なサービス依頼)のため、使用前に検証してください。

## 開き方

- **オンライン:** 上部のリンクから、常に最新版を開けます。
- **オフライン:** `site/fm-partner-academy-ja.html` をダウンロードし、最新ブラウザ（Edge、Chrome、Firefox）で開きます。サーバーやインターネット接続は不要です。

- **初回アクセス時:** 参考資料である旨の告知に同意すると、利用を開始できます。
- **進捗の保存:** 各ユーザーの進捗、チェックリスト、クイズの回答、見積ツール・ビルダーの入力内容は、そのブラウザと端末にのみ保存され、サーバーには送信されません。同じブラウザで再び開くと、**学習を再開する** カードから中断した位置に戻れます。別の端末・ブラウザやシークレットウィンドウでは引き継がれず、ブラウザのデータを削除すると失われます。移行するには **エクスポート／インポート** を使います。

<details>
<summary><b>管理者向け：構成・ビルド・公開</b></summary>

### 構成

```
VERSION                    現在のバージョン（整数）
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
    <lang>.estimator.json  28 明細の S/M/L 時間
    <lang>.builder.json    SOW/見積ビルダー用の 11 種類の範囲テンプレート
    <lang>.modules/        モジュールごとの JSON（NN_id.json）
tools/
  build.py                 site/fm-partner-academy-<lang>.html をビルド
  validate.py              モジュール JSON の検証
  scan_patterns.py         公開前のプライバシーゲート
  landing.py               docs/index.html を生成
```

### 新バージョンの公開

```
.\publish.ps1 -Notes "変更内容"
```

`src/` に変更がある場合のみ VERSION が上がります。スクリプトは全言語をビルドし、バージョンをアーカイブし、ランディングページを再生成してから、プライバシーゲートを実行します（ヒットがあれば停止）。続いて CHANGELOG の更新、コミット、`vN` タグ付け、プッシュ、GitHub リリースを行い、約 1 分後に GitHub Pages が更新されます。

### ビルド

Python 3.10 以上が必要です。標準ライブラリのみを使用します。

```
python tools/validate.py ja
python tools/build.py ja
python tools/scan_patterns.py src site --denylist <リポジトリ外のパス>/denylist.txt
```

プッシュの前には毎回プライバシースキャンを実行し、`TOTAL HITS 0` と表示されることを確認してください。denylist、未加工の抽出データ、分析メモは絶対にコミットしないでください。主なパスは `.gitignore` で除外しています。

</details>

## 商標

Autodesk、Fusion、Vault は、米国および／またはその他の国における Autodesk, Inc. の登録商標または商標です。本資料では識別目的でのみ使用しています。