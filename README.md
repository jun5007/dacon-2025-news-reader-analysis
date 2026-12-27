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

## 실행 안내 / Setup

공식 Excel 5개(`referrer.xlsx`, `demographics_part001.xlsx`, `demographics_part002.xlsx`, `article_metrics_monthly.xlsx`, `contents.xlsx`)를 `data/`에 준비하세요. 필요한 라이브러리는 각 Notebook import를 확인합니다.

## 검증과 한계 / Verification & limitations

Notebook 3개에 저장 출력 없음; 원본 데이터 미포함, 전체 실행 및 평가 재현 미검증. 탐색 실험을 최종 결과로 간주하지 않습니다.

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
