"""Unit tests & sanitization guards for Project #9 (Marketing PCA & STP)."""

from __future__ import annotations

import pathlib
import pytest

from src.marketing_pca_engine import (
    AZUREVOYAGE_COMPETITORS,
    AZUREVOYAGE_MARKETS,
    DESCRIPTIVE_STATS_JASP,
    FEATURES_10,
    PCA_EIGENVALUES_JASP,
    PCA_LOADINGS_JASP,
    classify_customer_persona,
    compute_varimax_pca_summary,
    generate_calibrated_customer_cohort,
    get_top_correlations,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_jasp_pca_summary_and_variance_explained() -> None:
    summary = compute_varimax_pca_summary()
    assert summary["n_variables"] == 10
    assert PCA_EIGENVALUES_JASP["pc1_var_pct"] == 44.7
    assert PCA_EIGENVALUES_JASP["pc2_var_pct"] == 30.7
    assert PCA_EIGENVALUES_JASP["cumulative_var_pct"] == 75.4
    assert summary["mean_communality"] == pytest.approx(0.754, abs=0.01)


def test_top_correlations_match_verified_jasp_pairs() -> None:
    top = get_top_correlations(min_abs_r=0.75)
    assert len(top) == 2
    assert top[0]["var_a"] == "Monthly_Income" and top[0]["var_b"] == "Avg_Order_Value"
    assert top[0]["r"] == 0.886
    assert top[1]["var_a"] == "Brand_Loyalty_Score" and top[1]["var_b"] == "Discount_Sensitivity"
    assert top[1]["r"] == -0.801


def test_persona_classification_all_four_quadrants() -> None:
    vip = {
        "Age": 45, "Monthly_Income": 105000, "Spending_Score": 90,
        "Online_Engagement_Score": 9.5, "Purchase_Frequency": 10.5,
        "Brand_Loyalty_Score": 9.0, "Discount_Sensitivity": 1.5,
        "Avg_Order_Value": 3800, "Returns_Rate_Pct": 4.0, "Social_Media_Score": 9.2,
    }
    assert classify_customer_persona(vip)["persona"] == "VIP Omnichannel Advocates"

    deal_hunter = {
        "Age": 22, "Monthly_Income": 22000, "Spending_Score": 45,
        "Online_Engagement_Score": 9.2, "Purchase_Frequency": 9.8,
        "Brand_Loyalty_Score": 2.0, "Discount_Sensitivity": 9.2,
        "Avg_Order_Value": 380, "Returns_Rate_Pct": 22.0, "Social_Media_Score": 9.4,
    }
    assert classify_customer_persona(deal_hunter)["persona"] == "Digital Deal-Hunters"

    with pytest.raises(ValueError):
        classify_customer_persona({"Age": 30})


def test_synthetic_cohort_determinism_and_coverage() -> None:
    c1 = generate_calibrated_customer_cohort(200, seed=42)
    c2 = generate_calibrated_customer_cohort(200, seed=42)
    assert c1 == c2
    personas = {row["persona"] for row in c1}
    assert len(personas) == 4
    assert len(FEATURES_10) == 10
    assert len(DESCRIPTIVE_STATS_JASP) == 10
    assert len(AZUREVOYAGE_MARKETS) == 2
    assert len(AZUREVOYAGE_COMPETITORS) == 4


def test_sanitization_no_pii_jasp_or_raw_data_files() -> None:
    for ext in ("*.csv", "*.xlsx", "*.jasp"):
        assert list(REPO_ROOT.rglob(ext)) == []
    forbidden = ["1062241595", "Samantak Chakraborty", "C:\\Users\\", "certificate"]
    for p in REPO_ROOT.rglob("*"):
        if p.is_file() and p.suffix in {".py", ".md"} and p.name != "test_marketing_pca.py":
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in forbidden:
                assert tok not in txt, f"Forbidden token '{tok}' found in {p}"
