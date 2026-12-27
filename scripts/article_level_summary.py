"""기사별 월 1행 기준으로 조회수를 다시 요약한다.

reader_analysis Notebook은 유입경로와 연령대 표까지 한 번에 결합해 같은 기사-월이
여러 행으로 늘어난다. 여기서는 결합 전 표로 평균을 내고, 경과 월은 실제 발행일로 센다.

    python scripts/article_level_summary.py             # data/의 공식 Excel 사용
    python scripts/article_level_summary.py --self-test # 자료 없이 계산식만 확인
"""

import argparse
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"


def months_since_publish(period, published):
    period, published = pd.to_datetime(period), pd.to_datetime(published)
    return (period.dt.year - published.dt.year) * 12 + period.dt.month - published.dt.month


def summarize(metrics, contents):
    metrics = metrics.copy()
    contents = contents.copy()
    metrics["period"] = pd.to_datetime(metrics["period"], errors="raise", format="mixed").dt.to_period("M").dt.to_timestamp()
    if metrics[["article_id", "period", "views_total"]].isna().any().any():
        raise ValueError("Missing article-month key or view count")
    if metrics.duplicated(["article_id", "period"]).any():
        raise ValueError("Duplicate article-month rows")
    metrics["views_total"] = pd.to_numeric(metrics["views_total"], errors="raise")
    if not metrics["views_total"].map(lambda v: 0 <= v < float("inf")).all():
        raise ValueError("Invalid view count")
    if contents[["article_id", "category", "date"]].isna().any().any():
        raise ValueError("Missing article metadata")
    table = metrics.merge(contents[["article_id", "category", "date"]], on="article_id", how="left", validate="m:1", indicator=True)
    if table.empty or not table["_merge"].eq("both").all():
        raise ValueError("No metrics or unmatched article metadata")
    table = table.drop(columns="_merge")
    table["month"] = months_since_publish(table["period"], table["date"])
    first_period = pd.to_datetime(table["period"]).min()
    category = table.groupby("category")["views_total"].agg(["mean", "median"])
    category["articles"] = table.groupby("category")["article_id"].nunique()
    # 발행 첫 달부터 12개월 뒤까지 모두 관측된 기사만 비교한다.
    seen = table[table["month"].between(0, 12)]
    full = seen.groupby("article_id")["month"].nunique().eq(13)
    cohort = seen[seen["article_id"].isin(full[full].index)]
    lifecycle = cohort.groupby("month")["views_total"].agg(["mean", "median", "size"])
    return category.sort_values("mean", ascending=False), lifecycle, first_period


def inflation(metrics, referrer, demographics):
    keys = ["article_id", "period"]
    rows = metrics[keys]
    for other in (referrer, demographics):
        count = other.groupby(keys).size().rename("n").reset_index()
        rows = rows.merge(count, on=keys, how="left").fillna({"n": 1})
        rows["product"] = rows.get("product", 1) * rows.pop("n")
    return len(metrics), int(rows["product"].sum())


def self_test():
    periods = [str(p) for p in pd.period_range("2023-01", periods=14, freq="M")]
    metrics = pd.DataFrame({"article_id": 1, "period": periods, "views_total": range(14)})
    contents = pd.DataFrame({"article_id": [1], "category": ["가"], "date": ["2023-02-10"]})
    _, lifecycle, _ = summarize(metrics, contents)
    assert lifecycle["mean"].tolist() == list(range(1, 14))
    many = metrics.head(1).loc[[0] * 3, ["article_id", "period"]]
    assert inflation(metrics.head(2), many, many) == (2, 10)
    print("self-test 통과")


def main():
    read = lambda name: pd.read_excel(DATA / f"{name}.xlsx")
    metrics, contents, referrer = read("article_metrics_monthly"), read("contents"), read("referrer")
    demographics = pd.concat([read("demographics_part001"), read("demographics_part002")])
    before, after = inflation(metrics, referrer, demographics)
    print(f"기사-월 {before:,}행 → 표를 모두 결합하면 {after:,}행")
    category, lifecycle, first_period = summarize(metrics, contents)
    print(f"자료 시작 {first_period:%Y-%m}\n\n카테고리별 월 조회수\n{category.round(1).to_string()}")
    print(f"\n발행 후 월별 조회수(13개월 모두 관측된 기사)\n{lifecycle.round(1).to_string()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    self_test() if parser.parse_args().self_test else main()
