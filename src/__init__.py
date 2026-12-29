"""Marketing Analytics: Varimax PCA Customer Segmentation & Luxury Cruise STP Engine."""

from .marketing_pca_engine import (
    AZUREVOYAGE_COMPETITORS,
    AZUREVOYAGE_MARKETS,
    DESCRIPTIVE_STATS_JASP,
    FEATURES_10,
    PCA_EIGENVALUES_JASP,
    PCA_LOADINGS_JASP,
    PEARSON_CORR_JASP,
    PERSONA_QUADRANTS,
    classify_customer_persona,
    compute_varimax_pca_summary,
    generate_calibrated_customer_cohort,
    get_top_correlations,
)

__all__ = [
    "AZUREVOYAGE_COMPETITORS",
    "AZUREVOYAGE_MARKETS",
    "DESCRIPTIVE_STATS_JASP",
    "FEATURES_10",
    "PCA_EIGENVALUES_JASP",
    "PCA_LOADINGS_JASP",
    "PEARSON_CORR_JASP",
    "PERSONA_QUADRANTS",
    "classify_customer_persona",
    "compute_varimax_pca_summary",
    "generate_calibrated_customer_cohort",
    "get_top_correlations",
]
