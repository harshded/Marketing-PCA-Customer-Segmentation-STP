# Marketing Analytics Case Study: Varimax PCA Customer Segmentation & AzureVoyage STP Strategy

**Role:** Individual Project (MBA Marketing Analytics)  
**Methods:** Descriptive Diagnostics, Pearson Correlation Analysis, Varimax-Rotated Principal Component Analysis (JASP → Python), 4-Quadrant Persona Targeting, and Competitive STP Strategy.

---

## 1. Varimax PCA Customer Segmentation (10 Variables → 2 Latent Constructs)

To compress 10 overlapping demographic and behavioral customer metrics into actionable targeting dimensions, we ran a Principal Component Analysis with **Varimax orthogonal rotation** and the **Kaiser criterion (Eigenvalue > 1)**. Model adequacy was strongly confirmed ($\chi^2 = 1543.538$, $df = 26$, $p < 0.001$).

### Component Variance Explained
| Component | Marketing Construct Name | Eigenvalue | Variance Explained | Cumulative Variance |
|---|---|---:|---:|---:|
| **PC1** | **Affluent Brand-Loyal Value** | 4.469 | **44.7%** | 44.7% |
| **PC2** | **Digital-First High-Frequency Engagement** | 3.073 | **30.7%** | **75.4%** |

### Key Behavioral Correlations ($p < 0.001$)
- **Purchasing Power & Basket Size:** `Monthly_Income` ↔ `Avg_Order_Value` (`r = +0.886`), `Monthly_Income` ↔ `Spending_Score` (`r = +0.724`).
- **Loyalty vs. Price Sensitivity:** `Brand_Loyalty_Score` ↔ `Discount_Sensitivity` (`r = -0.801`), `Spending_Score` ↔ `Discount_Sensitivity` (`r = -0.748`).
- **Digital Engagement Cluster:** `Purchase_Frequency` ↔ `Social_Media_Score` (`r = +0.682`), `Online_Engagement_Score` ↔ `Social_Media_Score` (`r = +0.673`).
- **Age & Return Behavior:** `Age` ↔ `Returns_Rate_Pct` (`r = -0.619`) — younger digital shoppers buy more frequently but generate higher return rates.

---

## 2. Four Actionable Marketing Personas (PC1 × PC2)

1. **VIP Omnichannel Advocates (High PC1, High PC2):** Affluent, brand-loyal, digitally active buyers. *Action:* Invite-only concierge, early flagship access, and referral ambassadorship — **avoid price discounting** (erodes margin without lifting loyalty).
2. **Affluent Traditional Loyalists (High PC1, Low PC2):** Older, high-AOV buyers with low return rates and lower social media activity. *Action:* High-touch email/advisor outreach, private events, and bundled annual memberships.
3. **Digital Deal-Hunters (Low PC1, High PC2):** Younger, frequent social shoppers with high discount sensitivity and elevated return rates. *Action:* Influencer flash bundles, fit/quality UX guidance to lower returns, and free-shipping thresholds to expand AOV.
4. **Price-Sensitive Dormant Buyers (Low PC1, Low PC2):** Lower-income, infrequent shoppers. *Action:* Low-CAC automated reactivation and seasonal clearance triggers.

---

## 3. Applied STP Case: AzureVoyage 21-Day Luxury Cruise Launch

Applying segmentation and competitive positioning to **AzureVoyage Cruises**, a premium operator launching a 21-day dual-continent luxury route:
- **Europe Itinerary:** *Barcelona → Rome → Santorini → Dubrovnik* (`~$2.1B–$2.5B` market in 2025, projected `$6B+` by 2033 at `~12–13%` CAGR; top nationalities: Germany, UK, USA, Italy, France).
- **Southeast Asia Itinerary:** *Singapore → Bali → Phuket → Ho Chi Minh City* (`~$4.5B` economic contribution in 2024, `~13%` rebound; top nationalities: Singapore, China, India, Australia, USA).
- **Competitive Positioning White Space:** Royal Caribbean suffers from crowded mega-ship perception, MSC lacks luxury differentiation, Norwegian has inconsistent premium positioning, and Viking skews heavily toward 55+ retirees. AzureVoyage targets **VIP Omnichannel Advocates** and **Affluent Traditional Loyalists** with uncrowded, boutique multi-generational cultural voyages.
