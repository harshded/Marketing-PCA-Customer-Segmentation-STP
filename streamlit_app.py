"""Interactive Marketing Analytics App: Varimax PCA Segmentation & Luxury Cruise STP."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.marketing_pca_engine import (
    AZUREVOYAGE_COMPETITORS,
    AZUREVOYAGE_MARKETS,
    DESCRIPTIVE_STATS_JASP,
    PCA_EIGENVALUES_JASP,
    PCA_LOADINGS_JASP,
    PEARSON_CORR_JASP,
    PERSONA_QUADRANTS,
    classify_customer_persona,
    compute_varimax_pca_summary,
    generate_calibrated_customer_cohort,
)

st.set_page_config(
    page_title="Marketing Analytics | PCA Customer Segmentation & STP",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#1D4ED8"
TEAL = "#0D9488"

with st.sidebar:
    st.title("🎯 Marketing Analytics")
    st.caption("Varimax PCA Segmentation & Luxury Cruise Launch STP")
    st.divider()
    cohort_n = st.slider("Synthetic Cohort Size (Tab 2)", 100, 1000, 300, step=50)
    cohort_seed = st.number_input("Random Seed", min_value=1, max_value=999, value=42, step=1)
    st.divider()
    st.info(
        "PCA loadings & correlations are exact verified JASP outputs (75.4% cumulative variance). "
        "The interactive scatter cohort is synthetically calibrated to those 2 orthogonal factors."
    )
    st.caption("Role: Individual Project (MBA Marketing Analytics)")

summary = compute_varimax_pca_summary()

st.title("Marketing Analytics: PCA Customer Segmentation & Luxury Cruise STP")
st.caption(
    "Varimax-Rotated Principal Component Analysis (10 Behavioral Variables → 2 Latent Constructs) "
    "& AzureVoyage 21-Day Multi-Continent Luxury Cruise Launch Strategy"
)

k1, k2, k3, k4 = st.columns(4)
k1.metric(
    "Variance Explained (2 PCs)",
    f"{PCA_EIGENVALUES_JASP['cumulative_var_pct']}%",
    "PC1 44.7% + PC2 30.7%",
    help="Share of all 10 behavioral variables' information retained after compressing them into 2 clean axes.",
)
k2.metric(
    "Strongest Positive Link",
    "r = +0.886",
    "Income ↔ Avg Order Value",
    help="Higher monthly income correlates tightly with larger average order sizes (p < .001).",
)
k3.metric(
    "Strongest Inverse Link",
    "r = -0.801",
    "Brand Loyalty ↔ Discount Sens.",
    help="Loyal customers are much less discount-sensitive, meaning blanket promos erode margin unnecessarily.",
)
k4.metric(
    "Mean Communality",
    f"{summary['mean_communality']:.3f}",
    "Chi-Sq 1543.5 (p < .001)",
    help="Average share of each customer variable explained by the 2-component Varimax PCA model.",
)

with st.expander("Quick Guide: How to Use This App & Key Concepts Explained", expanded=False):
    st.markdown(
        """
        **How to navigate this app:**
        - **Tab 1 (PCA & Correlations):** See how 10 customer metrics group into 2 clean axes and inspect the strongest behavioral links.
        - **Tab 2 (Persona Map):** Explore the 4 customer quadrants and read the recommended marketing playbook for each segment.
        - **Tab 3 (Live Scorer):** Adjust any customer's sliders to classify them into a persona and get an instant campaign recommendation.
        - **Tab 4 (Cruise STP):** Review the Europe & Southeast Asia market sizing and positioning strategy for AzureVoyage Cruises.

        **Key concepts in plain English:**
        - **Varimax PCA:** Condenses 10 overlapping metrics into 2 independent scores—**PC1 (Affluent Loyalty)** and **PC2 (Digital Engagement)**—so targeting stays simple.
        - **4-Quadrant Personas:** Combines high/low PC1 and PC2 to separate VIP advocates, traditional loyalists, digital deal-hunters, and low-engagement buyers.
        - **STP:** Segmentation, Targeting & Positioning—matching the right customer segment to a differentiated product promise.
        """
    )

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1. Varimax PCA & Correlations",
        "2. 4-Quadrant Persona Map",
        "3. Live Customer Scorer",
        "4. AzureVoyage Cruise STP",
    ]
)

# --- TAB 1: Varimax PCA Loadings & Correlations ---
with tab1:
    st.caption(
        "What this view shows: Bar charts of how each of the 10 customer metrics loads onto PC1 (Affluent Loyalty) vs. PC2 (Digital Engagement), alongside the top verified correlations."
    )
    c1, c2 = st.columns([1.2, 1.0])
    with c1:
        st.subheader("Varimax-Rotated Component Loadings (Kaiser Criterion: Eigenvalue > 1)")
        ldf = pd.DataFrame(PCA_LOADINGS_JASP)
        fig_l = go.Figure()
        fig_l.add_trace(go.Bar(y=ldf["feature"], x=ldf["pc1"], name="PC1: Affluent Loyalty (44.7%)", orientation="h", marker_color=NAVY))
        fig_l.add_trace(go.Bar(y=ldf["feature"], x=ldf["pc2"], name="PC2: Digital Engagement (30.7%)", orientation="h", marker_color=TEAL))
        fig_l.update_layout(barmode="group", height=430, xaxis_title="Varimax Loading", yaxis_title="", plot_bgcolor="white", legend=dict(orientation="h", y=1.12))
        st.plotly_chart(fig_l, use_container_width=True)

    with c2:
        st.subheader("Strongest Verified Pearson Correlations (p < .001)")
        cdf = pd.DataFrame(PEARSON_CORR_JASP)
        cdf["pair"] = cdf["var_a"] + " ↔ " + cdf["var_b"]
        cdf_top = cdf.head(10).sort_values("r")
        fig_r = go.Figure(
            go.Bar(
                x=cdf_top["r"],
                y=cdf_top["pair"],
                orientation="h",
                marker_color=[TEAL if v > 0 else "#DC2626" for v in cdf_top["r"]],
                text=[f"{v:+.3f}" for v in cdf_top["r"]],
                textposition="outside",
            )
        )
        fig_r.update_layout(height=430, xaxis_range=[-1.05, 1.05], xaxis_title="Pearson r", yaxis_title="", plot_bgcolor="white")
        st.plotly_chart(fig_r, use_container_width=True)

    st.subheader("Verified Descriptive Statistics (10 Input Features)")
    desc_df = pd.DataFrame.from_dict(DESCRIPTIVE_STATS_JASP, orient="index").reset_index()
    desc_df.columns = ["Feature", "Mean", "Median", "Std. Dev", "Min", "Max"]
    st.dataframe(desc_df, use_container_width=True, hide_index=True)

# --- TAB 2: 4-Quadrant Persona Map ---
with tab2:
    st.subheader(f"Calibrated Synthetic Customer Cohort Projected onto PC1 × PC2 Space (N = {cohort_n})")
    st.caption(
        "What this view shows: Plots customers by Affluent Loyalty (horizontal) vs. Digital Engagement (vertical) to separate four clear personas with distinct marketing playbooks."
    )
    cohort_df = pd.DataFrame(generate_calibrated_customer_cohort(n_customers=int(cohort_n), seed=int(cohort_seed)))

    fig_p = px.scatter(
        cohort_df,
        x="pc1_score",
        y="pc2_score",
        color="persona",
        hover_data=["customer_id", "Monthly_Income", "Avg_Order_Value", "Brand_Loyalty_Score", "Social_Media_Score"],
        labels={
            "pc1_score": "PC1: Affluent Brand-Loyal Value →",
            "pc2_score": "PC2: Digital-First Engagement →",
            "persona": "Marketing Persona",
        },
        height=460,
    )
    fig_p.add_vline(x=0, line_dash="dash", line_color="#64748B")
    fig_p.add_hline(y=0, line_dash="dash", line_color="#64748B")
    fig_p.update_layout(plot_bgcolor="white")
    st.plotly_chart(fig_p, use_container_width=True)

    st.subheader("Persona Playbook & Go-to-Market Actions")
    p_rows = [
        {"Persona": k, "Quadrant": v["quadrant"], "Behavioral Profile": v["profile"], "Recommended GTM Action": v["strategy"]}
        for k, v in PERSONA_QUADRANTS.items()
    ]
    st.dataframe(pd.DataFrame(p_rows), use_container_width=True, hide_index=True)

# --- TAB 3: Live Customer Scorer ---
with tab3:
    st.subheader("Score a Customer Profile into One of the 4 PCA Personas")
    st.caption(
        "What this view shows: Enter any customer's demographics and shopping habits to compute their PC1/PC2 scores and see the recommended retention or campaign action."
    )
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        age = st.slider("Age", 18, 70, 38)
        income = st.slider("Monthly Income", 14000, 130000, 68000, step=2000)
        aov = st.slider("Avg Order Value", 220, 5000, 1850, step=50)
        spend = st.slider("Spending Score (12–100)", 12, 100, 74)
    with col_b:
        loyalty = st.slider("Brand Loyalty Score (1–10)", 1.0, 10.0, 7.5, step=0.5)
        discount = st.slider("Discount Sensitivity (1–10)", 1.0, 10.0, 3.0, step=0.5)
        returns = st.slider("Returns Rate (%)", 1.0, 32.0, 6.5, step=0.5)
    with col_c:
        social = st.slider("Social Media Score (1.5–10)", 1.5, 10.0, 8.0, step=0.5)
        freq = st.slider("Purchase Frequency (1–12)", 1.0, 12.0, 7.5, step=0.5)
        online = st.slider("Online Engagement (1.3–10)", 1.3, 10.0, 8.2, step=0.5)

    res = classify_customer_persona(
        {
            "Age": age,
            "Monthly_Income": income,
            "Spending_Score": spend,
            "Online_Engagement_Score": online,
            "Purchase_Frequency": freq,
            "Brand_Loyalty_Score": loyalty,
            "Discount_Sensitivity": discount,
            "Avg_Order_Value": aov,
            "Returns_Rate_Pct": returns,
            "Social_Media_Score": social,
        }
    )
    st.divider()
    r1, r2, r3 = st.columns(3)
    r1.metric(
        "Assigned Persona",
        res["persona"],
        res["quadrant"],
        help="Customer segment assigned by the sign of PC1 (Affluent Loyalty) and PC2 (Digital Engagement).",
    )
    r2.metric(
        "PC1 (Affluent Loyalty)",
        f"{res['pc1_affluent_loyalty']:+.3f}",
        help="Positive values indicate higher income, spending power, average order value, and brand loyalty.",
    )
    r3.metric(
        "PC2 (Digital Engagement)",
        f"{res['pc2_digital_engagement']:+.3f}",
        help="Positive values indicate stronger online engagement, social media activity, and purchase frequency.",
    )
    st.success(f"**Recommended Action:** {res['recommended_strategy']}")

# --- TAB 4: AzureVoyage Cruise Launch STP ---
with tab4:
    st.subheader("AzureVoyage Cruises — 21-Day Multi-Continent Luxury Launch Strategy")
    st.caption(
        "What this view shows: Applies the PCA segmentation insights to size Europe and Southeast Asia luxury cruise markets and identify competitive white space."
    )
    st.markdown(
        "**Proposed Flagship Routes:** Europe (*Barcelona → Rome → Santorini → Dubrovnik*) & "
        "Southeast Asia (*Singapore → Bali → Phuket → Ho Chi Minh City*)."
    )
    st.markdown("#### Target Regional Market Sizing")
    st.dataframe(pd.DataFrame(AZUREVOYAGE_MARKETS), use_container_width=True, hide_index=True)

    st.markdown("#### Luxury Segment Competitive Landscape")
    st.dataframe(pd.DataFrame(AZUREVOYAGE_COMPETITORS), use_container_width=True, hide_index=True)

    st.info(
        "**Positioning White Space:** Pair **VIP Omnichannel Advocates** and **Affluent Traditional Loyalists** "
        "(high PC1) with boutique, uncrowded cultural itineraries — differentiating against Royal Caribbean's "
        "mega-ship crowding and Viking's older 55+ skew."
    )
