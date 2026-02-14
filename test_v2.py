"""Functional tests for v2.0 — dashboard, statistics, transformations, insights."""
import pandas as pd
import numpy as np

# Load sample data
df = pd.read_csv("test_data.csv")
from utils.data_loader import detect_column_types
col_types = detect_column_types(df)
print(f"Loaded: {df.shape}, types: { {k: len(v) for k, v in col_types.items()} }")

# 1. Dashboard
from utils.dashboard import _data_quality_score, _top_correlations, plot_quality_gauge, plot_mini_histogram, plot_donut_chart
score = _data_quality_score(df)
print(f"[Dashboard] Quality score: {score}%")
assert 0 <= score <= 100, "Score out of range"

corrs = _top_correlations(df, n=3)
print(f"[Dashboard] Top correlations: {len(corrs)}")

fig_gauge = plot_quality_gauge(score)
assert fig_gauge is not None, "Gauge chart failed"
print("[Dashboard] Gauge chart OK")

if col_types["numeric"]:
    fig_mini = plot_mini_histogram(df, col_types["numeric"][0])
    assert fig_mini is not None
    print("[Dashboard] Mini histogram OK")

if col_types["categorical"]:
    fig_donut = plot_donut_chart(df, col_types["categorical"][0])
    assert fig_donut is not None
    print("[Dashboard] Donut chart OK")

# 2. Statistics
from utils.statistics import test_normality, plot_qq, test_ttest, test_anova, test_chi_square, test_correlation_significance

if col_types["numeric"]:
    norm = test_normality(df, col_types["numeric"][0])
    assert "distribution_stats" in norm
    print(f"[Stats] Normality test OK — keys: {list(norm.keys())}")

    fig_qq = plot_qq(df, col_types["numeric"][0])
    assert fig_qq is not None
    print("[Stats] Q-Q plot OK")

if col_types["numeric"] and col_types["categorical"]:
    cat_col = col_types["categorical"][0]
    groups = df[cat_col].dropna().unique()
    if len(groups) >= 2:
        tt = test_ttest(df, col_types["numeric"][0], cat_col, groups[0], groups[1])
        print(f"[Stats] T-test: p={tt.get('P-Value', 'N/A')}")

    if len(groups) >= 3:
        an = test_anova(df, col_types["numeric"][0], cat_col)
        print(f"[Stats] ANOVA: p={an.get('P-Value', 'N/A')}")

if len(col_types["categorical"]) >= 2:
    chi = test_chi_square(df, col_types["categorical"][0], col_types["categorical"][1])
    print(f"[Stats] Chi-square: p={chi.get('P-Value', 'N/A')}")

if len(col_types["numeric"]) >= 2:
    cs = test_correlation_significance(df, col_types["numeric"][0], col_types["numeric"][1])
    print(f"[Stats] Correlation sig: r={cs.get('Correlation (r)', 'N/A')}, p={cs.get('P-Value', 'N/A')}")

# 3. Transformations
from utils.transformations import handle_missing, remove_duplicates, apply_transform, scale_column, encode_column

df_filled = handle_missing(df.copy(), col_types["numeric"][0], "Fill with mean")
assert df_filled[col_types["numeric"][0]].isnull().sum() <= df[col_types["numeric"][0]].isnull().sum()
print("[Transform] Fill with mean OK")

df_dedup = remove_duplicates(df)
print(f"[Transform] Remove duplicates: {len(df)} -> {len(df_dedup)}")

if col_types["numeric"]:
    df_log = apply_transform(df, col_types["numeric"][0], "log")
    new_cols = [c for c in df_log.columns if c not in df.columns]
    assert len(new_cols) > 0, "No new column from transform"
    print(f"[Transform] Log transform OK -> {new_cols[0]}")

    df_std = scale_column(df, col_types["numeric"][0], "standardize")
    new_cols = [c for c in df_std.columns if c not in df.columns]
    assert len(new_cols) > 0
    print(f"[Transform] Standardize OK -> {new_cols[0]}")

if col_types["categorical"]:
    df_enc, mapping = encode_column(df, col_types["categorical"][0], "label")
    assert mapping is not None
    print(f"[Transform] Label encoding OK -- {len(mapping)} labels")

# 4. Insights
from utils.insights import generate_full_report, generate_column_insights

report = generate_full_report(df, col_types)
assert "recommendations" in report
assert "correlations" in report
assert "anomalies" in report
assert "columns" in report
print(f"[Insights] Full report OK — {len(report['recommendations'])} recommendations")
print(f"[Insights] {len(report['anomalies'])} anomaly insights")
print(f"[Insights] {len(report['columns'])} column analyses")

for col_name, insights in report["columns"].items():
    assert len(insights) > 0, f"No insights for {col_name}"
print("[Insights] All column insights non-empty")

print("\nALL V2 TESTS PASSED")
