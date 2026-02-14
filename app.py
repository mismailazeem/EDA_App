"""
🔬 Universal EDA Explorer v2.0
Main Streamlit application entry point.
Supports any structured dataset (CSV, Excel, TSV, JSON, Parquet) with or without time-series.
Features: Auto-Dashboard, EDA, Statistical Tests, Data Transforms, AI Insights.
"""

import streamlit as st
import pandas as pd
import os

# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="Universal EDA Explorer",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Load Custom CSS ──────────────────────────────────────────
css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
if os.path.exists(css_path):
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ── Imports ──────────────────────────────────────────────────
from utils.data_loader import load_data, detect_column_types, build_sidebar_filters
from utils.data_summary import (
    get_descriptive_stats,
    get_categorical_summary,
    get_missing_values,
    get_duplicate_count,
    get_unique_counts,
    plot_missing_heatmap,
    plot_missing_bar,
    plot_dtype_distribution,
)
from utils.univariate import (
    plot_histogram,
    plot_boxplot,
    plot_violin,
    plot_bar_chart,
    plot_kde_estimate,
)
from utils.bivariate import (
    plot_correlation_heatmap,
    plot_scatter,
    plot_grouped_bar,
    plot_bubble,
    plot_pairplot,
)
from utils.time_series import (
    detect_datetime_columns,
    plot_trend,
    plot_rolling_avg,
    resample_data,
    plot_decomposition,
)
from utils.outlier_detection import (
    detect_iqr,
    detect_zscore,
    plot_outliers_box,
    plot_outliers_scatter,
    get_outlier_table,
)
from utils.export import download_button, register_chart, create_zip
from utils.dashboard import render_dashboard
from utils.statistics import (
    test_normality,
    plot_qq,
    test_ttest,
    test_anova,
    test_chi_square,
    test_correlation_significance,
)
from utils.transformations import (
    handle_missing,
    remove_duplicates,
    cast_column,
    apply_transform,
    scale_column,
    encode_column,
    get_transform_preview,
)
from utils.insights import generate_full_report, generate_column_insights


# ── Sidebar: Header & Upload ────────────────────────────────
st.sidebar.markdown("## 🔬 EDA Explorer v2")
st.sidebar.markdown("Upload any structured dataset to begin.")

uploaded_file = st.sidebar.file_uploader(
    "Choose a file",
    type=["csv", "xlsx", "xls", "tsv", "json", "parquet"],
    help="Supported: CSV, Excel, TSV, JSON, Parquet",
)

# ── Main Title ───────────────────────────────────────────────
st.markdown(
    """
    <h1 style='text-align:center; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 2.4rem;
    margin-bottom: 0;'>🔬 Universal EDA Explorer</h1>
    <p style='text-align:center; color:#888; margin-top:4px; font-size:1rem;'>
    Dashboard · Analyze · Test · Transform · Insights · Export</p>
    """,
    unsafe_allow_html=True,
)

if uploaded_file is None:
    st.markdown("---")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.info("**📂 Step 1**\n\nUpload your dataset")
    with c2:
        st.info("**🎯 Step 2**\n\nView auto-dashboard")
    with c3:
        st.info("**📊 Step 3**\n\nDeep-dive analysis")
    with c4:
        st.info("**📥 Step 4**\n\nDownload PNG/SVG/JPEG")

    st.markdown(
        """
        <div style='text-align:center; margin-top:40px; color:#666; font-size:0.9rem;'>
        Supports <b>CSV</b>, <b>Excel</b>, <b>TSV</b>, <b>JSON</b>, and <b>Parquet</b> files
        — with or without time-series columns
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.stop()

# ── Load Data ────────────────────────────────────────────────
df = load_data(uploaded_file)
if df is None:
    st.error("Failed to load the dataset. Please check the file format.")
    st.stop()

# ── Detect Types & Build Filters ─────────────────────────────
col_types = detect_column_types(df)
filtered_df = build_sidebar_filters(df, col_types)

# ── Sidebar: Settings ────────────────────────────────────────
st.sidebar.markdown("---")
st.sidebar.markdown("### ⚙️ Settings")
preview_rows = st.sidebar.slider("Preview rows", 5, 100, 10, key="preview_rows")

# ── Reset chart store ─────────────────────────────────────────
st.session_state["all_charts"] = {}

# ── Initialize transformation state ──────────────────────────
if "transformed_df" not in st.session_state:
    st.session_state["transformed_df"] = None

# ── Tabs ──────────────────────────────────────────────────────
tab_dash, tab1, tab2, tab3, tab4, tab5, tab_stats, tab_transform, tab_insights, tab6 = st.tabs([
    "🎯 Dashboard",
    "📊 Overview",
    "📈 Univariate",
    "🔗 Bivariate",
    "⏱️ Time-Series",
    "🔍 Outliers",
    "📐 Statistical Tests",
    "🔧 Transform & Clean",
    "💡 AI Insights",
    "📥 Export",
])


# ═══════════════════════════════════════════════════════════════
# TAB: DASHBOARD (NEW)
# ═══════════════════════════════════════════════════════════════
with tab_dash:
    st.markdown("### 🎯 Auto-Generated Dashboard")
    render_dashboard(filtered_df, col_types)


# ═══════════════════════════════════════════════════════════════
# TAB 1: OVERVIEW & SUMMARY
# ═══════════════════════════════════════════════════════════════
with tab1:
    st.markdown("### 📊 Dataset Overview")

    # KPI Cards
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    kpi1.metric("Rows", f"{len(filtered_df):,}")
    kpi2.metric("Columns", f"{len(filtered_df.columns)}")
    kpi3.metric("Duplicates", f"{get_duplicate_count(filtered_df):,}")
    missing_total = filtered_df.isnull().sum().sum()
    kpi4.metric("Missing Values", f"{missing_total:,}")

    st.markdown("---")

    # Column type badges
    st.markdown("#### Column Types")
    type_col1, type_col2, type_col3 = st.columns(3)
    with type_col1:
        st.success(f"**Numeric ({len(col_types['numeric'])})**")
        st.write(", ".join(col_types["numeric"]) if col_types["numeric"] else "None")
    with type_col2:
        st.warning(f"**Categorical ({len(col_types['categorical'])})**")
        st.write(", ".join(col_types["categorical"]) if col_types["categorical"] else "None")
    with type_col3:
        st.info(f"**Datetime ({len(col_types['datetime'])})**")
        st.write(", ".join(col_types["datetime"]) if col_types["datetime"] else "None")

    st.markdown("---")

    # Data preview
    st.markdown("#### Data Preview")
    preview_tab1, preview_tab2 = st.tabs(["Head", "Tail"])
    with preview_tab1:
        st.dataframe(filtered_df.head(preview_rows), use_container_width=True)
    with preview_tab2:
        st.dataframe(filtered_df.tail(preview_rows), use_container_width=True)

    st.markdown("---")

    # Descriptive stats
    if col_types["numeric"]:
        st.markdown("#### Descriptive Statistics")
        st.dataframe(get_descriptive_stats(filtered_df), use_container_width=True)

    # Unique counts
    with st.expander("🔢 Unique Value Counts"):
        st.dataframe(get_unique_counts(filtered_df), use_container_width=True)

    # Missing values
    st.markdown("#### Missing Values Analysis")
    missing_df = get_missing_values(filtered_df)
    if len(missing_df) > 0:
        st.dataframe(missing_df, use_container_width=True)

        viz_col1, viz_col2 = st.columns(2)
        with viz_col1:
            fig_bar = plot_missing_bar(filtered_df)
            if fig_bar:
                st.plotly_chart(fig_bar, use_container_width=True)
                register_chart("missing_values_bar", fig_bar)
                download_button(fig_bar, "missing_values_bar", key_prefix="ov_mvb")
        with viz_col2:
            fig_hm = plot_missing_heatmap(filtered_df)
            st.plotly_chart(fig_hm, use_container_width=True)
            register_chart("missing_values_heatmap", fig_hm)
            download_button(fig_hm, "missing_values_heatmap", key_prefix="ov_mvhm")
    else:
        st.success("✅ No missing values found!")

    # Dtype distribution
    st.markdown("#### Data Types Distribution")
    fig_dtype = plot_dtype_distribution(filtered_df)
    st.plotly_chart(fig_dtype, use_container_width=True)
    register_chart("dtype_distribution", fig_dtype)
    download_button(fig_dtype, "dtype_distribution", key_prefix="ov_dtype")


# ═══════════════════════════════════════════════════════════════
# TAB 2: UNIVARIATE ANALYSIS
# ═══════════════════════════════════════════════════════════════
with tab2:
    st.markdown("### 📈 Univariate Analysis")

    if not col_types["numeric"] and not col_types["categorical"]:
        st.warning("No numeric or categorical columns detected.")
    else:
        analysis_type = st.radio(
            "Column type",
            ["Numeric", "Categorical"],
            horizontal=True,
            key="uni_type",
        )

        if analysis_type == "Numeric" and col_types["numeric"]:
            selected_col = st.selectbox("Select column", col_types["numeric"], key="uni_num_col")
            bins = st.slider("Histogram bins", 10, 100, 30, key="uni_bins")

            c1, c2 = st.columns(2)
            with c1:
                fig_hist = plot_histogram(filtered_df, selected_col, bins)
                st.plotly_chart(fig_hist, use_container_width=True)
                register_chart(f"histogram_{selected_col}", fig_hist)
                download_button(fig_hist, f"histogram_{selected_col}", key_prefix="uni_hist")

            with c2:
                fig_box = plot_boxplot(filtered_df, selected_col)
                st.plotly_chart(fig_box, use_container_width=True)
                register_chart(f"boxplot_{selected_col}", fig_box)
                download_button(fig_box, f"boxplot_{selected_col}", key_prefix="uni_box")

            c3, c4 = st.columns(2)
            with c3:
                fig_violin = plot_violin(filtered_df, selected_col)
                st.plotly_chart(fig_violin, use_container_width=True)
                register_chart(f"violin_{selected_col}", fig_violin)
                download_button(fig_violin, f"violin_{selected_col}", key_prefix="uni_vio")

            with c4:
                fig_kde = plot_kde_estimate(filtered_df, selected_col)
                st.plotly_chart(fig_kde, use_container_width=True)
                register_chart(f"density_{selected_col}", fig_kde)
                download_button(fig_kde, f"density_{selected_col}", key_prefix="uni_kde")

        elif analysis_type == "Categorical" and col_types["categorical"]:
            selected_col = st.selectbox("Select column", col_types["categorical"], key="uni_cat_col")
            top_n = st.slider("Top N categories", 5, 50, 20, key="uni_topn")

            fig_bar = plot_bar_chart(filtered_df, selected_col, top_n)
            st.plotly_chart(fig_bar, use_container_width=True)
            register_chart(f"bar_chart_{selected_col}", fig_bar)
            download_button(fig_bar, f"bar_chart_{selected_col}", key_prefix="uni_bar")

            with st.expander("📋 Value Counts Table"):
                st.dataframe(
                    filtered_df[selected_col].value_counts().head(top_n).reset_index(),
                    use_container_width=True,
                )
        elif analysis_type == "Numeric":
            st.info("No numeric columns found in this dataset.")
        else:
            st.info("No categorical columns found in this dataset.")


# ═══════════════════════════════════════════════════════════════
# TAB 3: BIVARIATE / MULTIVARIATE
# ═══════════════════════════════════════════════════════════════
with tab3:
    st.markdown("### 🔗 Bivariate / Multivariate Analysis")

    if len(col_types["numeric"]) < 2:
        st.warning("Need at least 2 numeric columns for bivariate analysis.")
    else:
        # Correlation Heatmap
        st.markdown("#### Correlation Heatmap")
        method = st.selectbox(
            "Correlation method",
            ["pearson", "spearman", "kendall"],
            key="corr_method",
        )
        fig_corr = plot_correlation_heatmap(filtered_df, method)
        if fig_corr:
            st.plotly_chart(fig_corr, use_container_width=True)
            register_chart(f"correlation_{method}", fig_corr)
            download_button(fig_corr, f"correlation_{method}", key_prefix="biv_corr")

        st.markdown("---")

        # Scatter Plot
        st.markdown("#### Scatter Plot")
        sc_col1, sc_col2, sc_col3 = st.columns(3)
        with sc_col1:
            x_col = st.selectbox("X axis", col_types["numeric"], key="scatter_x")
        with sc_col2:
            y_opts = [c for c in col_types["numeric"] if c != x_col]
            y_col = st.selectbox("Y axis", y_opts if y_opts else col_types["numeric"], key="scatter_y")
        with sc_col3:
            color_opts = ["None"] + col_types["categorical"]
            color_col = st.selectbox("Color by", color_opts, key="scatter_color")

        fig_scatter = plot_scatter(filtered_df, x_col, y_col, color_col)
        st.plotly_chart(fig_scatter, use_container_width=True)
        register_chart(f"scatter_{x_col}_vs_{y_col}", fig_scatter)
        download_button(fig_scatter, f"scatter_{x_col}_vs_{y_col}", key_prefix="biv_sc")

        st.markdown("---")

        # Grouped Bar Chart
        if col_types["categorical"]:
            st.markdown("#### Grouped Bar Chart")
            gb_col1, gb_col2, gb_col3 = st.columns(3)
            with gb_col1:
                cat_col = st.selectbox("Category column", col_types["categorical"], key="gb_cat")
            with gb_col2:
                num_col = st.selectbox("Numeric column", col_types["numeric"], key="gb_num")
            with gb_col3:
                agg_func = st.selectbox("Aggregation", ["mean", "sum", "median", "count"], key="gb_agg")

            fig_gb = plot_grouped_bar(filtered_df, cat_col, num_col, agg_func)
            st.plotly_chart(fig_gb, use_container_width=True)
            register_chart(f"grouped_bar_{cat_col}_{num_col}", fig_gb)
            download_button(fig_gb, f"grouped_bar_{cat_col}_{num_col}", key_prefix="biv_gb")

            st.markdown("---")

        # Bubble Chart
        if len(col_types["numeric"]) >= 3:
            st.markdown("#### Bubble Chart")
            bb_col1, bb_col2, bb_col3, bb_col4 = st.columns(4)
            with bb_col1:
                bb_x = st.selectbox("X axis", col_types["numeric"], key="bb_x")
            with bb_col2:
                bb_y = st.selectbox("Y axis", [c for c in col_types["numeric"] if c != bb_x], key="bb_y")
            with bb_col3:
                remaining = [c for c in col_types["numeric"] if c not in [bb_x, bb_y]]
                bb_size = st.selectbox("Size", remaining if remaining else col_types["numeric"], key="bb_size")
            with bb_col4:
                bb_color = st.selectbox("Color by", ["None"] + col_types["categorical"], key="bb_color")

            fig_bubble = plot_bubble(filtered_df, bb_x, bb_y, bb_size, bb_color)
            st.plotly_chart(fig_bubble, use_container_width=True)
            register_chart(f"bubble_{bb_x}_{bb_y}", fig_bubble)
            download_button(fig_bubble, f"bubble_{bb_x}_{bb_y}", key_prefix="biv_bb")

            st.markdown("---")

        # Pair Plot
        st.markdown("#### Pair Plot")
        pair_cols = st.multiselect(
            "Select columns (2-5)",
            col_types["numeric"],
            default=col_types["numeric"][:min(4, len(col_types["numeric"]))],
            max_selections=5,
            key="pair_cols",
        )
        if len(pair_cols) >= 2:
            fig_pair = plot_pairplot(filtered_df, pair_cols)
            if fig_pair:
                st.plotly_chart(fig_pair, use_container_width=True)
                register_chart("pair_plot", fig_pair)
                download_button(fig_pair, "pair_plot", key_prefix="biv_pp")
        else:
            st.info("Select at least 2 columns for pair plot.")


# ═══════════════════════════════════════════════════════════════
# TAB 4: TIME-SERIES
# ═══════════════════════════════════════════════════════════════
with tab4:
    st.markdown("### ⏱️ Time-Series Analysis")

    datetime_cols = detect_datetime_columns(filtered_df)

    if not datetime_cols:
        st.warning(
            "⚠️ No datetime columns detected in this dataset. "
            "Time-series analysis requires at least one datetime column."
        )
        st.info(
            "**Tip:** Ensure your date column is in a recognizable format "
            "(e.g., `2024-01-15`, `01/15/2024`, `Jan 15, 2024`)."
        )
    else:
        ts_col1, ts_col2 = st.columns(2)
        with ts_col1:
            date_col = st.selectbox("Date column", datetime_cols, key="ts_date")
        with ts_col2:
            val_col = st.selectbox("Value column", col_types["numeric"], key="ts_val")

        if col_types["numeric"]:
            # Trend Line
            st.markdown("#### 📈 Trend")
            fig_trend = plot_trend(filtered_df, date_col, val_col)
            st.plotly_chart(fig_trend, use_container_width=True)
            register_chart(f"trend_{val_col}", fig_trend)
            download_button(fig_trend, f"trend_{val_col}", key_prefix="ts_trend")

            st.markdown("---")

            # Rolling Average
            st.markdown("#### 📉 Rolling Average")
            window = st.slider("Window size", 2, 100, 7, key="ts_window")
            fig_roll = plot_rolling_avg(filtered_df, date_col, val_col, window)
            st.plotly_chart(fig_roll, use_container_width=True)
            register_chart(f"rolling_avg_{val_col}", fig_roll)
            download_button(fig_roll, f"rolling_avg_{val_col}", key_prefix="ts_roll")

            st.markdown("---")

            # Resampling
            st.markdown("#### 📊 Resampled View")
            freq_map = {"Daily": "D", "Weekly": "W", "Monthly": "M", "Quarterly": "Q", "Yearly": "Y"}
            freq_label = st.selectbox("Resampling frequency", list(freq_map.keys()), index=2, key="ts_freq")
            try:
                fig_resample = resample_data(filtered_df, date_col, val_col, freq_map[freq_label])
                st.plotly_chart(fig_resample, use_container_width=True)
                register_chart(f"resampled_{val_col}_{freq_label}", fig_resample)
                download_button(fig_resample, f"resampled_{val_col}_{freq_label}", key_prefix="ts_res")
            except Exception as e:
                st.warning(f"Resampling failed: {e}")

            st.markdown("---")

            # Decomposition
            st.markdown("#### 🔬 Seasonal Decomposition")
            fig_decomp = plot_decomposition(filtered_df, date_col, val_col)
            if fig_decomp:
                st.plotly_chart(fig_decomp, use_container_width=True)
                register_chart(f"decomposition_{val_col}", fig_decomp)
                download_button(fig_decomp, f"decomposition_{val_col}", key_prefix="ts_dec")
            else:
                st.info("Not enough data for seasonal decomposition. Need at least 2 full periods.")
        else:
            st.info("No numeric columns available for time-series analysis.")


# ═══════════════════════════════════════════════════════════════
# TAB 5: OUTLIER DETECTION
# ═══════════════════════════════════════════════════════════════
with tab5:
    st.markdown("### 🔍 Outlier Detection")

    if not col_types["numeric"]:
        st.warning("No numeric columns available for outlier detection.")
    else:
        out_col1, out_col2 = st.columns(2)
        with out_col1:
            out_column = st.selectbox("Select column", col_types["numeric"], key="out_col")
        with out_col2:
            out_method = st.selectbox("Method", ["IQR (1.5× IQR)", "Z-Score (|z| > threshold)"], key="out_method")

        if "IQR" in out_method:
            mask, summary = detect_iqr(filtered_df, out_column)
        else:
            threshold = st.slider("Z-score threshold", 1.0, 5.0, 3.0, 0.5, key="out_thresh")
            mask, summary = detect_zscore(filtered_df, out_column, threshold)

        # Summary metrics
        s1, s2, s3 = st.columns(3)
        s1.metric("Outliers Found", summary["Outlier Count"])
        s2.metric("Outlier %", f"{summary['Outlier %']}%")
        s3.metric("Method", summary["Method"])

        with st.expander("📋 Detection Parameters"):
            st.json(summary)

        st.markdown("---")

        # Visualizations
        v1, v2 = st.columns(2)
        with v1:
            fig_out_box = plot_outliers_box(filtered_df, out_column, mask)
            st.plotly_chart(fig_out_box, use_container_width=True)
            register_chart(f"outlier_box_{out_column}", fig_out_box)
            download_button(fig_out_box, f"outlier_box_{out_column}", key_prefix="out_box")

        with v2:
            fig_out_sc = plot_outliers_scatter(filtered_df, out_column, mask)
            st.plotly_chart(fig_out_sc, use_container_width=True)
            register_chart(f"outlier_scatter_{out_column}", fig_out_sc)
            download_button(fig_out_sc, f"outlier_scatter_{out_column}", key_prefix="out_sc")

        # Outlier table
        outlier_df = get_outlier_table(filtered_df, out_column, mask)
        if len(outlier_df) > 0:
            st.markdown("#### Outlier Rows")
            st.dataframe(outlier_df, use_container_width=True)

            csv_bytes = outlier_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "📥 Download Outlier Table (CSV)",
                data=csv_bytes,
                file_name=f"outliers_{out_column}.csv",
                mime="text/csv",
                key="out_csv_dl",
            )


# ═══════════════════════════════════════════════════════════════
# TAB: STATISTICAL TESTS (NEW)
# ═══════════════════════════════════════════════════════════════
with tab_stats:
    st.markdown("### 📐 Statistical Hypothesis Testing")

    test_type = st.selectbox(
        "Choose a test",
        ["Normality Test", "T-Test (Two Groups)", "ANOVA (Multiple Groups)",
         "Chi-Square (Categorical Independence)", "Correlation Significance"],
        key="stat_test_type",
    )

    st.markdown("---")

    # ── Normality Test ──
    if test_type == "Normality Test":
        if not col_types["numeric"]:
            st.warning("No numeric columns available.")
        else:
            norm_col = st.selectbox("Select numeric column", col_types["numeric"], key="norm_col")
            results = test_normality(filtered_df, norm_col)

            # Display results
            r1, r2 = st.columns(2)
            with r1:
                if "shapiro_wilk" in results:
                    st.markdown("#### Shapiro-Wilk Test")
                    res = results["shapiro_wilk"]
                    st.metric("P-Value", f"{res['P-Value']:.6f}")
                    st.metric("Normal?", res["Normal?"])
                    st.markdown(res["Interpretation"])

            with r2:
                if "dagostino" in results:
                    st.markdown("#### D'Agostino K² Test")
                    res = results["dagostino"]
                    st.metric("P-Value", f"{res['P-Value']:.6f}")
                    st.metric("Normal?", res["Normal?"])
                    st.markdown(res["Interpretation"])

            # Distribution stats
            if "distribution_stats" in results:
                with st.expander("📋 Distribution Statistics"):
                    st.json(results["distribution_stats"])

            # Q-Q Plot
            st.markdown("#### Q-Q Plot")
            fig_qq = plot_qq(filtered_df, norm_col)
            st.plotly_chart(fig_qq, use_container_width=True)
            register_chart(f"qq_plot_{norm_col}", fig_qq)
            download_button(fig_qq, f"qq_plot_{norm_col}", key_prefix="stat_qq")

    # ── T-Test ──
    elif test_type == "T-Test (Two Groups)":
        if not col_types["numeric"] or not col_types["categorical"]:
            st.warning("Need at least 1 numeric and 1 categorical column.")
        else:
            tt1, tt2 = st.columns(2)
            with tt1:
                tt_num = st.selectbox("Numeric column", col_types["numeric"], key="tt_num")
            with tt2:
                tt_cat = st.selectbox("Grouping column", col_types["categorical"], key="tt_cat")

            groups = filtered_df[tt_cat].dropna().unique().tolist()
            if len(groups) >= 2:
                g1, g2 = st.columns(2)
                with g1:
                    group1 = st.selectbox("Group 1", groups, index=0, key="tt_g1")
                with g2:
                    group2 = st.selectbox("Group 2", [g for g in groups if g != group1], key="tt_g2")

                if st.button("Run T-Test", type="primary", key="run_ttest"):
                    result = test_ttest(filtered_df, tt_num, tt_cat, group1, group2)
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        m1, m2, m3 = st.columns(3)
                        m1.metric("T-Statistic", result["T-Statistic"])
                        m2.metric("P-Value", f"{result['P-Value']:.6f}")
                        cohens_d = result["Cohen's d"]
                        eff_size = result['Effect Size']
                        m3.metric("Effect Size", f"{cohens_d} ({eff_size})")

                        st.markdown(f"**Result:** {result['Interpretation']}")

                        with st.expander("📋 Full Results"):
                            st.json(result)
            else:
                st.warning("Need at least 2 groups in the categorical column.")

    # ── ANOVA ──
    elif test_type == "ANOVA (Multiple Groups)":
        if not col_types["numeric"] or not col_types["categorical"]:
            st.warning("Need at least 1 numeric and 1 categorical column.")
        else:
            an1, an2 = st.columns(2)
            with an1:
                an_num = st.selectbox("Numeric column", col_types["numeric"], key="an_num")
            with an2:
                an_cat = st.selectbox("Grouping column", col_types["categorical"], key="an_cat")

            if st.button("Run ANOVA", type="primary", key="run_anova"):
                result = test_anova(filtered_df, an_num, an_cat)
                if "error" in result:
                    st.error(result["error"])
                else:
                    m1, m2, m3 = st.columns(3)
                    m1.metric("F-Statistic", result["F-Statistic"])
                    m2.metric("P-Value", f"{result['P-Value']:.6f}")
                    m3.metric("Effect Size", f"η²={result['Eta Squared (η²)']} ({result['Effect Size']})")

                    st.markdown(f"**Result:** {result['Interpretation']}")

                    with st.expander("📋 Full Results"):
                        st.json(result)

    # ── Chi-Square ──
    elif test_type == "Chi-Square (Categorical Independence)":
        if len(col_types["categorical"]) < 2:
            st.warning("Need at least 2 categorical columns.")
        else:
            ch1, ch2 = st.columns(2)
            with ch1:
                chi_col1 = st.selectbox("Column 1", col_types["categorical"], key="chi_c1")
            with ch2:
                chi_col2 = st.selectbox("Column 2",
                    [c for c in col_types["categorical"] if c != chi_col1], key="chi_c2")

            if st.button("Run Chi-Square Test", type="primary", key="run_chi"):
                result = test_chi_square(filtered_df, chi_col1, chi_col2)
                if "error" in result:
                    st.error(result["error"])
                else:
                    m1, m2, m3 = st.columns(3)
                    m1.metric("Chi² Statistic", result["Chi² Statistic"])
                    m2.metric("P-Value", f"{result['P-Value']:.6f}")
                    cramers_v = result["Cramér's V"]
                    assoc_str = result['Association Strength']
                    m3.metric("Cramér's V", f"{cramers_v} ({assoc_str})")

                    st.markdown(f"**Result:** {result['Interpretation']}")

                    # Show contingency table
                    with st.expander("📋 Contingency Table"):
                        st.dataframe(
                            pd.crosstab(filtered_df[chi_col1], filtered_df[chi_col2]),
                            use_container_width=True,
                        )

    # ── Correlation Significance ──
    elif test_type == "Correlation Significance":
        if len(col_types["numeric"]) < 2:
            st.warning("Need at least 2 numeric columns.")
        else:
            cs1, cs2, cs3 = st.columns(3)
            with cs1:
                cs_col1 = st.selectbox("Column 1", col_types["numeric"], key="cs_c1")
            with cs2:
                cs_col2 = st.selectbox("Column 2",
                    [c for c in col_types["numeric"] if c != cs_col1], key="cs_c2")
            with cs3:
                cs_method = st.selectbox("Method", ["pearson", "spearman", "kendall"], key="cs_method")

            if st.button("Test Significance", type="primary", key="run_cs"):
                result = test_correlation_significance(filtered_df, cs_col1, cs_col2, cs_method)
                if "error" in result:
                    st.error(result["error"])
                else:
                    m1, m2, m3 = st.columns(3)
                    m1.metric("Correlation (r)", result["Correlation (r)"])
                    m2.metric("P-Value", f"{result['P-Value']:.6f}")
                    m3.metric("Strength", f"{result['Strength']} {result['Direction']}")

                    st.markdown(f"**Result:** {result['Interpretation']}")


# ═══════════════════════════════════════════════════════════════
# TAB: TRANSFORM & CLEAN (NEW)
# ═══════════════════════════════════════════════════════════════
with tab_transform:
    st.markdown("### 🔧 Data Transformation & Cleaning")

    # Use the working dataframe
    work_df = st.session_state.get("transformed_df", None)
    if work_df is None:
        work_df = filtered_df.copy()

    st.info(f"Working with **{len(work_df):,} rows × {len(work_df.columns)} columns**")

    transform_action = st.selectbox(
        "Choose action",
        ["Handle Missing Values", "Remove Duplicates", "Type Casting",
         "Mathematical Transform", "Feature Scaling", "Categorical Encoding"],
        key="transform_action",
    )

    st.markdown("---")

    # ── Handle Missing Values ──
    if transform_action == "Handle Missing Values":
        cols_with_missing = [c for c in work_df.columns if work_df[c].isnull().any()]
        if not cols_with_missing:
            st.success("✅ No missing values to handle!")
        else:
            ms1, ms2 = st.columns(2)
            with ms1:
                ms_col = st.selectbox("Column", cols_with_missing, key="ms_col")
                st.caption(f"Missing: {work_df[ms_col].isnull().sum()} ({work_df[ms_col].isnull().mean()*100:.1f}%)")
            with ms2:
                strategies = ["Fill with mean", "Fill with median", "Fill with mode",
                              "Fill with zero", "Fill with custom value",
                              "Forward fill", "Backward fill", "Drop rows", "Drop column"]
                ms_strategy = st.selectbox("Strategy", strategies, key="ms_strategy")

            custom_val = None
            if ms_strategy == "Fill with custom value":
                custom_val = st.text_input("Custom value", key="ms_custom")

            if st.button("Apply", type="primary", key="apply_missing"):
                work_df = handle_missing(work_df, ms_col, ms_strategy, custom_val)
                st.session_state["transformed_df"] = work_df
                st.success(f"✅ Applied '{ms_strategy}' on '{ms_col}'")
                st.rerun()

    # ── Remove Duplicates ──
    elif transform_action == "Remove Duplicates":
        dup_count = work_df.duplicated().sum()
        st.metric("Duplicate Rows", dup_count)
        if dup_count > 0:
            keep = st.selectbox("Keep", ["first", "last", "none (remove all)"], key="dup_keep")
            keep_val = keep if keep != "none (remove all)" else False
            if st.button("Remove Duplicates", type="primary", key="apply_dedup"):
                work_df = remove_duplicates(work_df, keep=keep_val)
                st.session_state["transformed_df"] = work_df
                st.success(f"✅ Removed {dup_count} duplicates")
                st.rerun()
        else:
            st.success("✅ No duplicates found!")

    # ── Type Casting ──
    elif transform_action == "Type Casting":
        tc1, tc2 = st.columns(2)
        with tc1:
            tc_col = st.selectbox("Column", work_df.columns.tolist(), key="tc_col")
            st.caption(f"Current type: `{work_df[tc_col].dtype}`")
        with tc2:
            tc_type = st.selectbox("Convert to", ["numeric", "categorical", "datetime", "boolean"], key="tc_type")

        if st.button("Cast Type", type="primary", key="apply_cast"):
            work_df = cast_column(work_df, tc_col, tc_type)
            st.session_state["transformed_df"] = work_df
            st.success(f"✅ Converted '{tc_col}' to {tc_type}")
            st.rerun()

    # ── Mathematical Transform ──
    elif transform_action == "Mathematical Transform":
        if not col_types["numeric"]:
            st.warning("No numeric columns available.")
        else:
            mt1, mt2 = st.columns(2)
            with mt1:
                mt_col = st.selectbox("Column", col_types["numeric"], key="mt_col")
            with mt2:
                mt_method = st.selectbox("Transform", ["log", "log10", "sqrt", "square", "reciprocal", "boxcox"], key="mt_method")

            if st.button("Apply Transform", type="primary", key="apply_transform"):
                work_df = apply_transform(work_df, mt_col, mt_method)
                st.session_state["transformed_df"] = work_df
                preview = get_transform_preview(filtered_df, work_df, mt_col)
                st.success(f"✅ Applied '{mt_method}' transform → new column: `{mt_col}_{mt_method}`")
                st.dataframe(preview, use_container_width=True)

    # ── Feature Scaling ──
    elif transform_action == "Feature Scaling":
        if not col_types["numeric"]:
            st.warning("No numeric columns available.")
        else:
            fs1, fs2 = st.columns(2)
            with fs1:
                fs_col = st.selectbox("Column", col_types["numeric"], key="fs_col")
            with fs2:
                fs_method = st.selectbox("Method", ["standardize", "normalize"], key="fs_method")
                st.caption("Standardize: Z-score (μ=0, σ=1) | Normalize: Min-Max [0,1]")

            if st.button("Scale Column", type="primary", key="apply_scale"):
                work_df = scale_column(work_df, fs_col, fs_method)
                st.session_state["transformed_df"] = work_df
                preview = get_transform_preview(filtered_df, work_df, fs_col)
                st.success(f"✅ Applied '{fs_method}' → new column: `{fs_col}_{fs_method}`")
                st.dataframe(preview, use_container_width=True)

    # ── Categorical Encoding ──
    elif transform_action == "Categorical Encoding":
        if not col_types["categorical"]:
            st.warning("No categorical columns available.")
        else:
            en1, en2 = st.columns(2)
            with en1:
                en_col = st.selectbox("Column", col_types["categorical"], key="en_col")
                st.caption(f"Unique: {work_df[en_col].nunique()}")
            with en2:
                en_method = st.selectbox("Method", ["label", "onehot"], key="en_method")
                st.caption("Label: ordinal integers | One-Hot: binary columns")

            if st.button("Encode Column", type="primary", key="apply_encode"):
                work_df, mapping = encode_column(work_df, en_col, en_method)
                st.session_state["transformed_df"] = work_df
                st.success(f"✅ Applied '{en_method}' encoding on '{en_col}'")
                if mapping:
                    with st.expander("📋 Label Mapping"):
                        st.json(mapping)

    st.markdown("---")

    # Preview and Download
    st.markdown("#### 👁️ Transformed Data Preview")
    st.dataframe(work_df.head(20), use_container_width=True)

    csv_out = work_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "📥 Download Transformed Dataset (CSV)",
        data=csv_out,
        file_name="transformed_data.csv",
        mime="text/csv",
        key="dl_transformed",
    )

    # Reset button
    if st.button("🔄 Reset All Transformations", key="reset_transforms"):
        st.session_state["transformed_df"] = None
        st.rerun()


# ═══════════════════════════════════════════════════════════════
# TAB: AI INSIGHTS (NEW)
# ═══════════════════════════════════════════════════════════════
with tab_insights:
    st.markdown("### 💡 AI-Powered Insights")
    st.caption("Rule-based analysis engine — no external API required")

    report = generate_full_report(filtered_df, col_types)

    # Recommendations
    st.markdown("#### 🚀 Recommendations")
    for rec in report["recommendations"]:
        st.markdown(rec)

    st.markdown("---")

    # Correlation Insights
    st.markdown("#### 🔗 Correlation Analysis")
    for ins in report["correlations"]:
        st.markdown(ins)

    st.markdown("---")

    # Anomaly Insights
    st.markdown("#### ⚡ Anomaly Detection")
    for ins in report["anomalies"]:
        st.markdown(ins)

    st.markdown("---")

    # Per-column Insights
    st.markdown("#### 📊 Column-Level Insights")
    for col_name, col_insights in report["columns"].items():
        with st.expander(f"📋 {col_name}"):
            for insight in col_insights:
                st.markdown(insight)

    st.markdown("---")

    # Explore any column
    st.markdown("#### 🔎 Deep-Dive: Explore Any Column")
    explore_col = st.selectbox(
        "Select column",
        filtered_df.columns.tolist(),
        key="insights_explore_col",
    )
    col_insights = generate_column_insights(filtered_df, explore_col)
    for insight in col_insights:
        st.markdown(insight)


# ═══════════════════════════════════════════════════════════════
# TAB 6: EXPORT
# ═══════════════════════════════════════════════════════════════
with tab6:
    st.markdown("### 📥 Bulk Export")
    st.markdown("Download all charts generated during this session.")

    charts = st.session_state.get("all_charts", {})

    if not charts:
        st.info("No charts generated yet. Explore other tabs first to create charts.")
    else:
        st.success(f"**{len(charts)} chart(s)** ready for export")

        # Show chart names
        with st.expander("📋 Charts included"):
            for name in charts:
                st.write(f"• {name}")

        st.markdown("---")

        # Format selection
        fmt_col1, fmt_col2 = st.columns(2)
        with fmt_col1:
            export_fmt = st.selectbox("Export format", ["png", "svg", "jpeg"], key="export_fmt")
        with fmt_col2:
            st.markdown(f"**Format:** `{export_fmt.upper()}`")
            st.markdown(f"**Charts:** `{len(charts)}`")

        # Generate ZIP
        if st.button("🗜️ Generate ZIP Bundle", type="primary", key="gen_zip"):
            with st.spinner("Generating images... This may take a moment."):
                zip_bytes = create_zip(charts, fmt=export_fmt)
                st.download_button(
                    label=f"📥 Download All Charts ({export_fmt.upper()}) as ZIP",
                    data=zip_bytes,
                    file_name=f"eda_charts_{export_fmt}.zip",
                    mime="application/zip",
                    key="zip_dl",
                )
                st.success("✅ ZIP bundle ready!")


# ── Footer ────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    """
    <div style='text-align:center; color:#666; font-size:0.8rem; padding: 10px 0;'>
    🔬 <b>Universal EDA Explorer v2.0</b> · Built with Streamlit & Plotly · 
    Dashboard · Stats · Transforms · AI Insights · Export as PNG, SVG, JPEG
    </div>
    """,
    unsafe_allow_html=True,
)
