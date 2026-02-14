"""Quick functional test for the EDA application modules."""
import pandas as pd
from utils.data_loader import detect_column_types
from utils.data_summary import get_descriptive_stats, get_missing_values, get_duplicate_count
from utils.univariate import plot_histogram, plot_boxplot
from utils.bivariate import plot_correlation_heatmap, plot_scatter
from utils.time_series import detect_datetime_columns
from utils.outlier_detection import detect_iqr, detect_zscore
from utils.export import fig_to_bytes

df = pd.read_csv("test_data.csv", parse_dates=["date"])
types = detect_column_types(df)
print("Numeric:", types["numeric"])
print("Categorical:", types["categorical"])
print("Datetime:", types["datetime"])

mv = get_missing_values(df)
print("Missing values rows:", len(mv))
print("Duplicates:", get_duplicate_count(df))

fig = plot_histogram(df, "sales", 20)
png = fig_to_bytes(fig, "test", fmt="png")
print("PNG export:", len(png), "bytes")

svg = fig_to_bytes(fig, "test", fmt="svg")
print("SVG export:", len(svg), "bytes")

jpeg = fig_to_bytes(fig, "test", fmt="jpeg")
print("JPEG export:", len(jpeg), "bytes")

mask, summary = detect_iqr(df, "sales")
print("IQR outliers:", summary["Outlier Count"])

dt_cols = detect_datetime_columns(df)
print("Datetime cols:", dt_cols)

corr = plot_correlation_heatmap(df, "pearson")
print("Correlation heatmap: OK")

scatter = plot_scatter(df, "sales", "units")
print("Scatter plot: OK")

mask2, summary2 = detect_zscore(df, "returns", 3.0)
print("Z-score outliers:", summary2["Outlier Count"])

print("\nALL FUNCTIONAL TESTS PASSED")
