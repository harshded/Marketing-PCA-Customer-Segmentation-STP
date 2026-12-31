# Marketing Analytics: Varimax PCA Customer Segmentation & Luxury Cruise STP

[![Live Interactive App](https://img.shields.io/badge/Streamlit-Customer%20Segmentation%20App-FF4B4B?logo=streamlit&logoColor=white)](https://marketing-pca-customer-segmentation-stp.streamlit.app)
[![Python](https://img.shields.io/badge/Python-3.11%2B%20PCA%20%26%20Persona%20Engine-3776AB?logo=python&logoColor=white)](src/marketing_pca_engine.py)
[![Notebook](https://img.shields.io/badge/Jupyter-Walkthrough%20Notebook-F37626?logo=jupyter&logoColor=white)](notebooks/marketing_pca_segmentation.ipynb)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_marketing_pca.py)

> **Live Interactive Dashboard:** [PCA Customer Segmentation & STP App](https://marketing-pca-customer-segmentation-stp.streamlit.app)

A **Marketing Analytics & Customer Strategy** project that compresses **10 correlated customer behavior metrics** into **2 clear, independent dimensions** via **Varimax-rotated Principal Component Analysis (PCA)**—explaining **75.4% of total variance**—and operationalizes those factors into a **4-Quadrant Customer Persona Engine** and a dual-continent **Segmentation, Targeting & Positioning (STP)** launch plan for *AzureVoyage Cruises*.

| Project Snapshot | Details |
|---|---|
| **Business Domain** | Customer Segmentation, Retention Strategy & Go-to-Market (STP) |
| **Analytical Scope** | 10 behavioral variables → 2 Varimax PCA factors (`75.4%` variance) · 4 Personas · 2 Regional Launch Markets |
| **Core Tools** | JASP (Varimax PCA & Pearson correlations), Python (`pandas`, `plotly`, `streamlit`, `pytest`), Jupyter Notebook |
| **Primary Deliverable** | Reproducible persona classifier, 4 analytical charts, STP strategy memo, and a 4-tab Streamlit Segmentation App |
| **Key Business Insight** | **Brand Loyalty and Discount Sensitivity are strongly inverse (`r = -0.801`)**—proving blanket discounts erode margin on loyal, high-value customers |

---

## 1. Business Context & Problem Statement

Retail and hospitality marketing teams track dozens of overlapping customer metrics—income, average order value, spending score, brand loyalty, discount sensitivity, return rate, and social media activity. Running campaigns off raw, correlated columns creates noisy rules, duplicate messaging, and margin-eroding discounts.

This project solves that problem in two stages:
1. **Reduce 10 noisy metrics into 2 clean axes** (*Affluent Brand-Loyal Value* and *Digital-First Engagement*) so every customer maps neatly into one of four actionable personas.
2. **Apply that segmentation to a real market-entry strategy** (*AzureVoyage Cruises*, a 21-day Europe & Southeast Asia boutique luxury cruise launch).

---

## 2. What I Did, How I Did It & Business Impact

- **Compressed 10 behavioral metrics into 2 independent marketing axes:** Applied Varimax-rotated PCA (Kaiser criterion: Eigenvalue `> 1`) explaining **75.4% of variance** ($\chi^2 = 1543.54, df = 26, p < .001$) across **PC1: Affluent Brand-Loyal Value (`44.7%`)** and **PC2: Digital-First Engagement (`30.7%`)**.
- **Uncovered margin-protecting behavioral relationships:** Verified key Pearson correlations showing **`Monthly_Income ↔ Avg_Order_Value` (`r = +0.886`)**, **`Brand_Loyalty ↔ Discount_Sensitivity` (`r = -0.801`)**, and younger digital shoppers driving higher return rates (`r = -0.619` with Age)—giving marketing leaders evidence to replace blanket promo codes with VIP experiential perks.
- **Built a reproducible 4-Quadrant Persona Classifier & Live Scorer:** Translated the verified JASP Varimax loadings into a pure-Python scoring engine (`src/marketing_pca_engine.py`) and a 4-tab Streamlit app (`streamlit_app.py`) where marketers can score any customer profile in real time and review tailored Go-to-Market actions.
- **Designed a dual-continent Luxury Cruise STP strategy:** Paired high-PC1 personas (*VIP Omnichannel Advocates* and *Affluent Traditional Loyalists*) with Europe (`$2.1B–$2.5B`, `12–13%` CAGR) and Southeast Asia (`$4.5B`, `~13%` rebound) luxury white space between crowded mega-ships and 55+ retiree cruises.
- **Verified math and data hygiene automatically:** Added a `pytest` suite ([tests/test_marketing_pca.py](tests/test_marketing_pca.py)) confirming variance totals, persona boundaries, synthetic cohort determinism, and zero raw-data or PII exposure.

---

## 3. End-to-End Analytical Workflow

```mermaid
flowchart LR
    A["1. Behavioral Profiling<br/>10 Customer Variables<br/>Pearson Correlations"] --> B["2. Varimax PCA<br/>2 Orthogonal Axes<br/>75.4% Variance Explained"]
    B --> C["3. 4-Quadrant Personas<br/>PC1 (Value/Loyalty) ×<br/>PC2 (Digital Engagement)"]
    C --> D["4. Cruise Launch STP<br/>Europe & SE Asia Sizing<br/>Competitive Positioning"]
    C --> E["5. Executive Delivery<br/>4 Charts + Notebook +<br/>4-Tab Streamlit Scorer"]
    D --> E
```

1. **Exploratory Correlation Analysis:** Mapped positive and inverse behavioral links across 10 retail metrics to expose redundancy and margin leaks.
2. **Dimensionality Reduction (Varimax PCA):** Extracted 2 independent components with Eigenvalues `4.469` and `3.073`, preserving `75.4%` of total information.
3. **Persona Classification:** Split the `PC1 × PC2` plane into four business-friendly customer personas with distinct acquisition, retention, and pricing playbooks.
4. **STP Strategy Formulation:** Sized target luxury cruise segments in Europe and Southeast Asia and mapped competitive positioning against incumbent cruise lines.
5. **Interactive Delivery:** Packaged the loadings, calibrated cohort scatter, live customer scorer, and STP brief into `streamlit_app.py` and [notebooks/marketing_pca_segmentation.ipynb](notebooks/marketing_pca_segmentation.ipynb).

---

## 4. Key Concepts Explained Simply

- **Principal Component Analysis (PCA):** A technique that summarizes many overlapping customer metrics into 2 or 3 clean summary scores while keeping most of the original information.
- **Varimax Rotation:** Rotates the PCA axes so each metric ties clearly to one summary score, making the axes easy to name and explain to marketing leadership.
- **Kaiser Criterion (Eigenvalue > 1):** A standard rule that keeps only summary axes explaining more information than a single raw variable on its own.
- **Communality:** The share of a customer metric's variation successfully captured by our 2 PCA axes (mean communality = `0.754`).
- **4-Quadrant Persona Matrix:** Plots customers by **Value/Loyalty (PC1)** vs. **Digital Activity (PC2)** so teams can instantly match each quadrant to the right channel and offer.
- **STP (Segmentation, Targeting & Positioning):** The classic marketing strategy framework—grouping buyers, selecting the most profitable segments, and crafting a differentiated brand promise.

---

## 5. Verified Key Findings

| Analytical Dimension | Verified Metric | Business Interpretation |
|---|---|---|
| **PC1: Affluent Brand-Loyal Value** | **44.7% variance** (Eigenvalue `4.469`) | Driven by `Monthly_Income` (`+0.914`), `Avg_Order_Value` (`+0.892`), `Brand_Loyalty` (`+0.834`); inversely `Discount_Sensitivity` (`-0.866`) |
| **PC2: Digital-First Engagement** | **30.7% variance** (Eigenvalue `3.073`) | Driven by `Social_Media_Score` (`+0.874`), `Purchase_Frequency` (`+0.858`), `Online_Engagement` (`+0.840`); inversely `Age` (`-0.513`) |
| **Strongest Positive Link** | **`r = +0.886`** ($p < .001$) | Higher monthly income translates directly into higher average order value |
| **Strongest Inverse Link** | **`r = -0.801`** ($p < .001$) | Loyal customers are not discount-driven—stop over-discounting loyal cohorts |
| **Return-Rate Driver** | **`r = -0.619`** ($p < .001$) | Younger, digitally active shoppers return items more often (`Returns_Rate_Pct` loads `+0.558` on PC2) |
| **AzureVoyage Opportunity** | **Europe `$2.1B–$2.5B` (`12–13%` CAGR)** · **SE Asia `$4.5B` (`~13%`)** | Boutique luxury white space between crowded mega-ships and 55+ retiree cruises |

---

## 6. Visual Highlights

### Varimax-Rotated PCA Component Loadings
![Varimax PCA Loadings](assets/charts/01_varimax_pca_loadings.png)
*Clean separation of 10 variables into Affluent Brand-Loyal Value (PC1) and Digital-First Engagement (PC2).*

### Top 8 Verified Behavioral Correlations
![Key Behavioral Correlations](assets/charts/02_key_behavioral_correlations.png)
*Highlights the `+0.886` income-to-order-value link and the `-0.801` loyalty-vs-discount trade-off.*

### Actionable 4-Quadrant Persona Matrix (PC1 × PC2)
![Four Quadrant Persona Matrix](assets/charts/03_four_quadrant_persona_matrix.png)
*Maps customers into four actionable segments with tailored channel, loyalty, and pricing playbooks.*

### AzureVoyage 21-Day Luxury Cruise STP Snapshot
![AzureVoyage STP Snapshot](assets/charts/04_azurevoyage_cruise_stp_snapshot.png)
*Market sizing and competitive positioning across Europe and Southeast Asia luxury cruise routes.*

---

## 7. Repository Structure & Quick Start

```text
Marketing-PCA-Customer-Segmentation-STP/
├── assets/charts/                       # 4 verified analytical charts (1280×720 PNG)
│   ├── 01_varimax_pca_loadings.png
│   ├── 02_key_behavioral_correlations.png
│   ├── 03_four_quadrant_persona_matrix.png
│   └── 04_azurevoyage_cruise_stp_snapshot.png
├── docs/
│   ├── marketing_strategy_case_study.md # Complete PCA + STP strategy case study
│   └── gemini_notebook_upload_pack.md
├── notebooks/
│   └── marketing_pca_segmentation.ipynb # Walkthrough Jupyter notebook
├── scripts/
│   └── generate_charts.ps1              # Chart generator
├── src/
│   ├── __init__.py
│   └── marketing_pca_engine.py          # Verified JASP loadings, persona classifier & cohort engine
├── tests/
│   └── test_marketing_pca.py            # Pytest math & sanitization guards
├── streamlit_app.py                     # 4-tab PCA Explorer, Persona Map, Live Scorer & Cruise STP
├── requirements.txt
├── .gitattributes
├── .gitignore
└── README.md
```

### Quick Start
```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 8. Role Attribution & Limitations

- **Role:** Individual Project (MBA Marketing Analytics).
- **Limitations:** Original raw `.csv`/`.xlsx`/`.jasp` classroom data files are intentionally omitted; the Streamlit cohort scatter uses a deterministic synthetic generator calibrated directly to the verified JASP Varimax loadings and feature distributions.
