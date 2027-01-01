**한국어 / Original** · [English overview](README_EN.md)

# 2025 Newspaper & Broadcasting Reader Analysis

**2025 신문과 방송 독자 데이터 분석 아이디어 경진대회** · 개인 참가 · Notebook 아카이브

Exploratory reader and article performance analysis for an ideas competition.

[DACON 대회](https://dacon.io/competitions/official/236606/overview/) · [데이터](https://dacon.io/competitions/official/236606/data) · [평가 기준](https://dacon.io/competitions/official/236606/overview/evaluation) · [공식 리더보드](https://dacon.io/competitions/official/236606/leaderboard) · [DACON 프로필 (리하르)](https://dacon.io/myprofile/538894/competition) · [포트폴리오](https://jun5007.github.io/ko/) · [GitHub 프로필](https://github.com/jun5007)

## 30초 요약 / At a glance

| 항목 | 내용 |
|---|---|
| 공식 순위 | **13/46 (상위 28.3%)** |
| Public | 해당 없음 |
| 최종 점수 | 1.7점 · 투표 7표 |
| 제출 기록 | 아이디어 평가(횟수 미집계) |
| 평가 기준 | 1차 유저 투표, 2차 심사위원 평가 ([공식 설명](https://dacon.io/competitions/official/236606/overview/evaluation)) |
| 대회 기간 | 2025.09.22 ~ 2025.10.31 |
| 공개 범위 | Notebook 아카이브 |

순위·제출 기록은 2026-12-25 공식 DACON 계정에서 확인했습니다. Public 점수와 최종 순위를 구분합니다.

## 문제와 접근 / Method

유입경로·인구통계·기사 성과 자료의 결합 및 시각화, 군집 분석을 탐색했습니다.

공개 Notebook 3개의 공통 흐름입니다. / Shared flow of the three notebooks:

```mermaid
flowchart LR
  A["공식 Excel 5개"] --> B["기사 ID 기준 결합<br/>좋아요율·댓글률 등 생성"]
  B --> C["카테고리·유입경로·<br/>연령대별 요약"]
  B --> D["GMM 또는 K-Means 군집<br/>PCA로 시각화"]
  B --> E["Random Forest<br/>좋아요 관련 변수 중요도"]
```

- `reader_analysis`는 발행 후 지난 달에 따른 조회수 감소도 살펴봅니다. 전체 자료로 학습해 변수 중요도만 보므로 예측 성능을 뜻하지 않습니다.
- `independent_analysis`는 K-Means, `exploratory_attempt`는 GMM을 쓰고 학습·시험 자료를 8:2로 나눕니다.

## 대회 후 다시 확인한 결과 / Post-competition recheck

2026-12-27에 보관한 공식 자료로 `reader_analysis`의 계산을 점검했고, 해석을 바꿔야 하는 오류 두 가지를 찾았습니다. Notebook은 대회 당시 기록이라 고치지 않고 [`scripts/article_level_summary.py`](scripts/article_level_summary.py)로 다시 계산했습니다.

| 문제 | 영향 | 고친 방법 |
|---|---|---|
| 유입경로·연령대 표를 한꺼번에 결합 | 기사-월 45,344행이 약 510만 행으로 늘어 유입경로가 많은 기사일수록 평균에 크게 반영됨. `미디어 人사이드`의 월평균 조회수가 21.8이 아니라 139.1로 계산됨 | 결합 전 기사-월 1행으로 평균 |
| 자료가 시작된 2023년 7월을 모든 기사의 발행월로 사용 | 2020년 기사도 2023년 7월에 발행된 것으로 처리돼 3개월 뒤 조회수가 늘어난 것처럼 보임 | `contents.xlsx`의 실제 발행일 사용 |

발행 첫 달부터 12개월 뒤까지 모두 관측된 기사 290개의 월평균 조회수입니다.

| 발행 후 | 0개월 | 1개월 | 3개월 | 6개월 | 12개월 |
|---|---:|---:|---:|---:|---:|
| 월평균 조회수 | 176.4 | 70.1 | 36.9 | 25.0 | 14.5 |
| 첫 달 대비 | – | −60% | −79% | −86% | −92% |

조회는 발행 첫 달에 몰리고 한 달 만에 절반 넘게 줄어듭니다. 카테고리 평균에는 발행 시기 차이가 섞여 있어 카테고리의 인기 순위로 해석하지 않습니다.

The archived notebook inflated 45,344 article-months to about 5.1 million rows through many-to-many joins and used the start of the data window as every article's publication month. Recomputed with actual publication dates, average views fall 60% after one month and 79% after three.

## 데이터 / Data

| 파일 | 내용 |
|---|---|
| `contents.xlsx` | 기사 카테고리와 태그 |
| `article_metrics_monthly.xlsx` | 기사별 월간 조회수, 좋아요, 댓글 |
| `referrer.xlsx` | 유입경로별 비율 |
| `demographics_part001.xlsx`, `demographics_part002.xlsx` | 연령대·성별 조회수 |

출처는 [DACON 대회 데이터](https://dacon.io/competitions/official/236606/data)이며 저장소에는 포함하지 않습니다.

## 코드 및 문서 / Repository guide

- [독자 분석 Notebook](notebooks/reader_analysis.ipynb)
- [독립 분석 Notebook](notebooks/independent_analysis.ipynb)
- [탐색 실험 Notebook](notebooks/exploratory_attempt.ipynb)
- [기사 단위 재계산](scripts/article_level_summary.py) — `--self-test`는 자료 없이 실행 가능

## 실행 안내 / Setup

공식 Excel 5개(`referrer.xlsx`, `demographics_part001.xlsx`, `demographics_part002.xlsx`, `article_metrics_monthly.xlsx`, `contents.xlsx`)를 `data/`에 준비하세요. 필요한 라이브러리는 각 Notebook import를 확인합니다.

## 검증과 한계 / Verification & limitations

재계산 스크립트의 함수는 공식 자료로 실행해 확인했습니다. Notebook 3개는 저장 출력이 없고 전체 실행은 확인하지 않았습니다. 탐색 실험을 최종 결과로 간주하지 않습니다.

## 기여와 AI 활용 / Contribution

개인 참가 프로젝트입니다. 대회 중 개발에 AI 코딩 도구 Codex를 사용했습니다. 대회가 끝난 뒤 저장소 문서 정리에는 Claude를 사용했습니다.

Individual entry. Codex, an AI coding tool, was used during development. Claude was used for repository documentation after the competition.

## 공개 원칙 / Data & licensing

대회 원본 데이터, 제출 CSV·ZIP, 모델 가중치, 개인 경로 및 비밀키는 배포하지 않습니다. 대회 규정과 원저작자의 권리를 우선합니다. 별도 오픈소스 라이선스가 지정되지 않았으며, 공개 열람 가능 여부와 제3자의 이용 허가는 다릅니다.

## 공개 저장소 정적 점검 / Static checks

- 공식 데이터 준비: [data/README.md](data/README.md)
- 초기 의존성 목록(버전 미고정): [requirements.txt](requirements.txt)
- `python scripts/verify_portfolio.py` — Python 구문, Notebook 구조/저장 출력, README 상대 링크, 일부 데이터 및 자격 증명 패턴 검토.
- GitHub Actions에서 같은 검사를 실행하도록 구성합니다. 실제 학습·추론, 의존성 설치 호환성, 점수 재현, 전체 보안 감사와는 구분합니다.

### 추가 데이터 검증 / Additional data integrity checks

기사-월 중복(날짜 표기 차이 포함), 기사 정보 누락, 비정상 조회수를 검증 단계에서 차단합니다. `python -m unittest discover -s tests -v`는 합성 자료만 사용하며 대회 원본 자료나 성과를 다시 측정하지 않습니다.
