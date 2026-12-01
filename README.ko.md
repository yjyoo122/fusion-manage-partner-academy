[English](README.md) | [한국어](README.ko.md) | [日本語](README.ja.md)

# Fusion Manage 파트너 아카데미 (비공식 참고 자료)

## 👉 [가이드 열기: yjyoo122.github.io/fusion-manage-partner-academy](https://yjyoo122.github.io/fusion-manage-partner-academy/)

[![가이드 열기](https://img.shields.io/badge/%F0%9F%91%89%20%EA%B0%80%EC%9D%B4%EB%93%9C%20%EC%97%B4%EA%B8%B0-%ED%95%9C%EA%B5%AD%EC%96%B4-000000?style=for-the-badge&labelColor=FFFF00)](https://yjyoo122.github.io/fusion-manage-partner-academy/ko/)
[![최신 릴리스](https://img.shields.io/github/v/release/yjyoo122/fusion-manage-partner-academy?label=version&style=for-the-badge)](https://github.com/yjyoo122/fusion-manage-partner-academy/releases)

| 언어 | 링크 |
|---|---|
| 한국어 (Korean) | **[열기 →](https://yjyoo122.github.io/fusion-manage-partner-academy/ko/)** |
| 日本語 (Japanese) | **[열기 →](https://yjyoo122.github.io/fusion-manage-partner-academy/ja/)** |
| English | 준비 중 |

설치나 로그인 없이 최신 브라우저에서 바로 열립니다. 이전 버전은 랜딩 페이지에서 볼 수 있습니다.

> [!WARNING]
> **본 자료는 비공식 참고 자료이며 Autodesk 자료가 아닙니다.**
> - Autodesk의 검토·승인·보증을 받지 않았습니다. Autodesk 공식 자료나 Autodesk가 보증한 자료로 소개·인용·배포하지 마십시오. Autodesk 로고와 제품명은 식별 목적으로만 사용했습니다.
> - 실제 견적, SOW, 제안서, 계약, 고객 약속에 그대로 사용하지 마십시오. 모든 수치·템플릿·문구는 참고용이며, 각각 귀사의 검토, 고객 디스커버리, 법무 검토가 필요합니다.
> - **성공을 보장하지 않습니다.** 이 가이드를 따른다고 프로젝트 결과가 보장되지 않습니다. 사용은 본인 책임입니다.
> - 법률·계약·세무 자문이 아닙니다.

신규 구현·서비스 파트너를 위한 단일 HTML 오프라인 교육 과정입니다. Fusion Manage 프로젝트의 스코핑, 영업, SOW 작성, 견적, 구현, 교육, 지원, 유지보수에 도움이 됩니다.

내용은 장기간의 엔터프라이즈 프로젝트 기록을 정리한 것입니다. 고객명·인명·사이트명·계약 번호·금액은 모두 제거했고, 패턴·구조·공수(시간·일)만 남겼습니다. 공수는 관측된 엔터프라이즈 범위이므로 사용 전에 검증하십시오.

## 열기

- **온라인:** 상단 링크로 항상 최신 버전을 엽니다.
- **오프라인:** `site/fm-partner-academy-ko.html`을 다운로드해 최신 브라우저(Edge, Chrome, Firefox)에서 엽니다. 서버나 인터넷이 필요 없습니다.

- **첫 방문:** 참고 전용 고지에 동의해야 입장할 수 있습니다.
- **진행 저장:** 각 사용자의 진행, 체크리스트, 퀴즈 답, 견적·빌더 입력은 해당 브라우저·기기에만 저장됩니다. 서버로 전송되지 않습니다. 같은 브라우저로 돌아오면 **이어서 학습하기** 카드로 중단 지점으로 돌아갑니다. 다른 기기·브라우저나 시크릿 창, 데이터 삭제 시에는 이어지지 않습니다. **내보내기 / 불러오기**로 옮길 수 있습니다.

## 구조

```
VERSION                    현재 버전(정수)
CHANGELOG.md               버전별 변경 내역
publish.ps1                버전 증가, 빌드, 프라이버시 검사, 커밋, 태그, 푸시, 릴리스
docs/                      GitHub Pages: index.html(랜딩), <lang>/(최신), archive/vN/<lang>/
site/                      오프라인용 단일 HTML
src/
  template.html            페이지 껍데기
  app.css, app.js          렌더링, 견적기, SOW/견적 빌더, 저장/재개, 고지 게이트
  assets/                  빌드용 로고
  content/
    <lang>.json            UI 문자열, 고지, 네비게이션 그룹
    <lang>.estimator.json  28개 라인 아이템 S/M/L 시간
    <lang>.builder.json    SOW/견적 빌더용 8개 범위 템플릿
    <lang>.modules/        모듈당 JSON (NN_id.json)
tools/
  build.py                 site/fm-partner-academy-<lang>.html 빌드
  validate.py              모듈 JSON 검사
  scan_patterns.py         배포 전 프라이버시 게이트
  landing.py               docs/index.html 생성
```

## 새 버전 배포

```
.\publish.ps1 -Notes "변경 내용"
```

`src/` 변경이 있을 때만 VERSION이 올라갑니다. 모든 언어를 빌드하고, 버전을 아카이브하고, 랜딩 페이지를 재생성하며, 프라이버시 게이트를 실행합니다(히트 시 중단). CHANGELOG 갱신, 커밋, `vN` 태그, 푸시, GitHub 릴리스 후 Pages가 약 1분 내 갱신됩니다.

## 빌드

Python 3.10 이상. 표준 라이브러리만 사용합니다.

```
python tools/validate.py ko
python tools/build.py ko
python tools/scan_patterns.py src site --denylist <repo외부>/denylist.txt
```

푸시 전마다 프라이버시 스캔을 실행하고 `TOTAL HITS 0`이어야 합니다. denylist·원본 추출·분석 메모는 커밋하지 마십시오. `.gitignore`가 일반 경로를 차단합니다.

## 상표

Autodesk, Fusion, Vault는 미국 및/또는 기타 국가에서 Autodesk, Inc.의 등록 상표 또는 상표입니다. 식별 목적으로만 사용했습니다.