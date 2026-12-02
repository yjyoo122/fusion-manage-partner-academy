<div align="center">

# Fusion Manage Partner Academy

**언어를 선택하세요 · 言語を選択してください · Choose your language**

</div>

<table>
<tr>
<td width="33%" valign="top" align="center">
<a href="https://yjyoo122.github.io/fusion-manage-partner-academy/ko/"><img src="docs/assets/door-ko.png" alt="한국어 가이드 미리보기"></a>
<h2>한국어</h2>
파트너를 위한 Fusion Manage 구현 실전 가이드<br><br>
<a href="https://yjyoo122.github.io/fusion-manage-partner-academy/ko/"><b>👉 가이드 열기</b></a><br>
<sub><a href="README.ko.md">이 가이드에 대해 (한국어 안내)</a></sub>
</td>
<td width="33%" valign="top" align="center">
<a href="https://yjyoo122.github.io/fusion-manage-partner-academy/ja/"><img src="docs/assets/door-ja.png" alt="日本語ガイドのプレビュー"></a>
<h2>日本語</h2>
Fusion Manage 導入パートナー実践ガイド<br><br>
<a href="https://yjyoo122.github.io/fusion-manage-partner-academy/ja/"><b>👉 ガイドを開く</b></a><br>
<sub><a href="README.ja.md">このガイドについて（日本語の説明）</a></sub>
</td>
<td width="33%" valign="top" align="center">
<a href="https://yjyoo122.github.io/fusion-manage-partner-academy/en/"><img src="docs/assets/door-en.png" alt="English guide preview"></a>
<h2>English</h2>
Fusion Manage implementation guide for partners<br><br>
<a href="https://yjyoo122.github.io/fusion-manage-partner-academy/en/"><b>👉 Open the guide</b></a><br>
<sub><a href="#about-english">About this guide (English)</a></sub>
</td>
</tr>
</table>

> [!CAUTION]
> **비공식 참고 자료 · 非公式の参考資料 · Unofficial reference**
> - **한국어** — Autodesk 공식 자료가 아닙니다. 실제 견적·SOW·계약에 그대로 쓰지 말고 귀사·법무 검토를 거치십시오. 성공을 보장하지 않습니다. [전문 보기](README.ko.md)
> - **日本語** — Autodesk の公式資料ではありません。実際の見積・SOW・契約にそのまま使わず、貴社と法務のレビューを経てください。成功を保証するものではありません。[全文を見る](README.ja.md)
> - **English** — Not Autodesk material. Do not use it as-is for real quotes, SOWs or contracts; review it yourself and with legal. No guarantee of success. [Full notice](#about-english)

<p align="center"><a href="https://yjyoo122.github.io/fusion-manage-partner-academy/">yjyoo122.github.io/fusion-manage-partner-academy</a> · <a href="https://github.com/yjyoo122/fusion-manage-partner-academy/releases">Releases</a> · <a href="CHANGELOG.md">Changelog</a></p>

---

<a id="about-english"></a>
## About (English)

> [!CAUTION]
> **This is an unofficial reference. It is not Autodesk material.**
> - It has not been reviewed, approved or endorsed by Autodesk. Do not present, cite or distribute it as official or Autodesk-backed material. The Autodesk logo and product names are used for identification only.
> - Do not use it as-is for real quotes, statements of work, proposals, contracts or customer commitments. Every number, template and clause is a reference only. Each one needs your own review, customer discovery and legal review.
> - **There is no guarantee of success.** Following this guide does not guarantee any project outcome. You use it at your own risk.
> - It is not legal, contractual or tax advice.

This is a self-contained, offline HTML training course for new implementation and service partners. It helps partners scope, sell, write SOWs, quote, implement, train, support and maintain Autodesk Fusion Manage projects.

The content was distilled from long-running enterprise project records and other Fusion Manage service engagements. All customer names, person names, site names, contract numbers and monetary amounts were removed. Only patterns, structures and effort (in hours and days) remain. Effort figures are observed ranges (enterprise programs and smaller service requests), so validate them before use.

## Open it

- **Online:** use the link at the top. It always shows the latest version.
- **Offline:** download `site/fm-partner-academy-en.html` (or `-ko` / `-ja`) and open it in a modern browser (Edge, Chrome or Firefox). No server or internet connection is needed.

- **First visit:** you must acknowledge the reference-only notice before you can enter.
- **Saving progress:** each person's progress, checklists, quiz answers, and estimator and builder inputs are saved in their own browser on their own device. Nothing is sent to a server, and nobody else can see it. When they come back on the same browser, a **이어서 학습하기** (resume) card returns them to the module and position where they stopped. Progress does **not** follow them to another device or browser, and it is lost in private or incognito windows or if browser data is cleared. Use **내보내기 / 불러오기** (export/import) to move it.

<details>
<summary><b>For maintainers: structure, build and publish</b></summary>

### Structure

```
VERSION                    current version (integer)
CHANGELOG.md               what changed per version
publish.ps1                bump, build, privacy check, commit, tag, push, release
docs/                      GitHub Pages site: index.html (landing), <lang>/ (latest), archive/vN/<lang>/
site/                      built single-file HTML for offline download
src/
  template.html            page shell
  app.css, app.js          rendering, estimator, SOW/quote builder, save/resume, disclaimer gate
  assets/                  logo used by the build
  content/
    <lang>.json            UI strings, disclaimer, navigation groups
    <lang>.estimator.json  28 line items with S/M/L hours
    <lang>.builder.json    11 scope templates for the SOW/quote builder
    <lang>.modules/        one JSON file per module (NN_id.json)
tools/
  build.py                 build site/fm-partner-academy-<lang>.html
  validate.py              check module JSON (block types, links, quizzes, Gantt bounds)
  scan_patterns.py         pre-publish privacy gate (currency, emails, contract-like numbers; optional local denylist)
  landing.py               generate docs/index.html
```

### Publish a new version

```
.\publish.ps1 -Notes "What changed"
```

The version bumps only when something under `src/` changed since the last release. The script builds every language, archives the version, regenerates the landing page and runs the privacy gate (it stops if anything is found). It then updates `CHANGELOG.md`, commits, tags `vN`, pushes and creates a GitHub release. GitHub Pages updates about a minute later.

### Build

Requires Python 3.10 or later. The build uses only the standard library.

```
python tools/validate.py ko
python tools/build.py ko
python tools/scan_patterns.py src site --denylist <path-outside-repo>/denylist.txt
```

Run the privacy scan before every push. It must print `TOTAL HITS 0`. Never commit the denylist, raw source extracts or analyst notes; `.gitignore` blocks the common paths.

</details>

## Trademarks

Autodesk, Fusion and Vault are registered trademarks or trademarks of Autodesk, Inc. in the USA and/or other countries. They are used here for identification only.
