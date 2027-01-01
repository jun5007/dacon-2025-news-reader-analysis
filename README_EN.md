[한국어 / Original README](README.md) | **English overview**

# 2025 Newspaper & Broadcasting reader analysis

Individual DACON ideas competition; [competition](https://dacon.io/competitions/official/236606/overview/) · [data](https://dacon.io/competitions/official/236606/data) · [evaluation](https://dacon.io/competitions/official/236606/overview/evaluation) · [leaderboard](https://dacon.io/competitions/official/236606/leaderboard).

## Analysis and historical record
Final rank 13/46; 1.7 points, seven votes; no Public leaderboard score. Three archived notebooks explore article performance, referral/demographic data, clustering (GMM or K-Means), PCA and Random Forest feature importance. Exploratory importance is not predictive performance.

A December 27, 2026 recheck identified many-to-many join inflation (45,344 article-months became approximately 5.1 million rows) and incorrect publication-month assignment. The corrected [article summary](scripts/article_level_summary.py) aggregates at article-month level and uses actual publication dates. Among 290 articles observed for months 0–12, mean views declined from 176.4 at publication to 70.1 after one month and 36.9 after three. This is a descriptive finding, not causal evidence.

## Reproduction
[Notebooks](notebooks/), [data setup](data/README.md).
```bash
python scripts/article_level_summary.py --self-test
python scripts/verify_portfolio.py
```
The corrected calculations were checked on archived official data; full notebook execution remains unverified. Codex aided the individual competition development; Claude helped documentation. No raw competition files or submissions are distributed.

## Further details
The original README remains the canonical full documentation; this concise English companion preserves the verified scope and limitations. [Portfolio](https://jun5007.github.io/) · [GitHub profile](https://github.com/jun5007)
