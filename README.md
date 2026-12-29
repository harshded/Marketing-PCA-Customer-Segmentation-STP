# Marketing Analytics: Varimax PCA Customer Segmentation & Luxury Cruise STP

> **Multivariate Customer Segmentation (JASP Varimax PCA → Reproducible Python Engine), 4-Quadrant Persona Targeting & Luxury Cruise Launch Strategy**

[![Live Interactive App](https://img.shields.io/badge/Streamlit-Customer%20Segmentation%20App-FF4B4B?logo=streamlit&logoColor=white)](https://marketing-pca-customer-segmentation-stp.streamlit.app)
[![Python](https://img.shields.io/badge/Python-3.11%2B%20PCA%20%26%20Persona%20Engine-3776AB?logo=python&logoColor=white)](src/marketing_pca_engine.py)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_marketing_pca.py)

> **Live Interactive Dashboard:** [`Marketing Analytics`](https://marketing-pca-customer-segmentation-stp.streamlit.app)  

---

## Executive Impact & Contribution Highlights

- **Compressed** 10 correlated behavioral metrics into **2 orthogonal Varimax PCA dimensions** explaining **75.4% of variance** (`44.7%` Affluent Loyalty + `30.7%` Digital Engagement; `Income ↔ AOV r = +0.886`, `Loyalty ↔ Discount Sensitivity r = -0.801`).
- **Operationalized** statistical factor loadings into a reproducible Python **4-Quadrant Persona Classifier**, calibrated synthetic cohort engine, and a 4-tab **Streamlit Segmentation App** paired with a walkthrough notebook ([marketing_pca_segmentation.ipynb](notebooks/marketing_pca_segmentation.ipynb)).
- **Translated** segmentation insights into a dual-continent **STP Go-to-Market strategy** for *AzureVoyage Cruises* across Europe (`$2.1B–$2.5B`, `12–13%` CAGR) and Southeast Asia (`$4.5B`, `~13%` rebound).

---

## 1. Overview & Business Problem

Modern retail and hospitality teams track dozens of correlated customer metrics (income, order value, spending score, brand loyalty, discount sensitivity, returns, social media engagement) that create redundant targeting rules and wasted ad spend.

This project converts a 10-variable behavioral dataset into **two orthogonal, business-ready latent constructs** using **Varimax-rotated Principal Component Analysis (PCA)** — explaining **75.4% of total variance** ($\chi^2 = 1543.54, df = 26, p < .001$) — and translates those components into:
1. A **4-Quadrant Customer Persona Engine** with real-time scoring (`src/marketing_pca_engine.py` + `streamlit_app.py`).
2. A full **Segmentation, Targeting & Positioning (STP) Go-to-Market Case** for **AzureVoyage Cruises** (21-day Europe & Southeast Asia luxury launch).

---

## 2. Verified Key Findings

| Analytical Dimension | Verified Metric | Business Interpretation |
|---|---|---|
| **PC1: Affluent Brand-Loyal Value** | **44.7% variance** (Eigenvalue `4.469`) | Driven by `Monthly_Income` (`+0.914`), `Avg_Order_Value` (`+0.892`), `Brand_Loyalty` (`+0.834`), inversely `Discount_Sensitivity` (`-0.866`) |
| **PC2: Digital-First Engagement** | **30.7% variance** (Eigenvalue `3.073`) | Driven by `Social_Media_Score` (`+0.874`), `Purchase_Frequency` (`+0.858`), `Online_Engagement` (`+0.840`), inversely `Age` (`-0.513`) |
| **Strongest Positive Link** | **`r = +0.886`** ($p < .001$) | `Monthly_Income` ↔ `Avg_Order_Value` |
| **Strongest Inverse Link** | **`r = -0.801`** ($p < .001$) | `Brand_Loyalty_Score` ↔ `Discount_Sensitivity` (proving discounts erode margin on loyal cohorts) |
| **Return-Rate Driver** | **`r = -0.619`** ($p < .001$) | Younger digital shoppers exhibit higher return rates (`Returns_Rate_Pct` loads `+0.558` on PC2) |
| **AzureVoyage Market Opportunity** | **Europe `$2.1B–$2.5B` (`12–13%` CAGR)** / **SE Asia `$4.5B` (`~13%`)** | Boutique luxury white space between crowded mega-ships and 55+ retiree cruises |

---

## 3. Visual Highlights

### Varimax-Rotated PCA Component Loadings
![Varimax PCA Loadings](assets/charts/01_varimax_pca_loadings.png)

### Top 8 Verified Behavioral Correlations
![Key Behavioral Correlations](assets/charts/02_key_behavioral_correlations.png)

### Actionable 4-Quadrant Persona Matrix (PC1 × PC2)
![Four Quadrant Persona Matrix](assets/charts/03_four_quadrant_persona_matrix.png)

### AzureVoyage 21-Day Luxury Cruise STP Snapshot
![AzureVoyage STP Snapshot](assets/charts/04_azurevoyage_cruise_stp_snapshot.png)

---

## 4. Repository Structure

```text
09-marketing-pca-segmentation-and-stp/
├── streamlit_app.py                     # 4-tab PCA Explorer, Persona Map, Live Scorer & Cruise STP
├── src/
│   ├── __init__.py
│   └── marketing_pca_engine.py          # Verified JASP loadings, persona classifier & synthetic cohort generator
├── tests/
│   └── test_marketing_pca.py            # Automated pytest math & PII/raw-data sanitization checks
├── scripts/
│   └── generate_charts.ps1              # Publication-grade PNG chart generator
├── assets/charts/                       # 4 verified analytical charts (1280x720 PNG)
├── docs/
│   ├── marketing_strategy_case_study.md # Complete PCA + STP executive case study
│   └── gemini_notebook_upload_pack.md   # NotebookLM interview prep pack
├── requirements.txt
└── .gitignore
```

---

## 5. Quick Start

```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 6. Role Attribution & Limitations
- **Role:** Individual Project (MBA Marketing Analytics).
- **Limitations:** Original raw `.csv`/`.xlsx`/`.jasp` classroom data files are intentionally omitted; the Streamlit cohort scatter uses a deterministic synthetic generator calibrated directly to the verified JASP Varimax loadings and feature distributions.