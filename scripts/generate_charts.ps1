Add-Type -AssemblyName System.Drawing

$outDir = "C:\Users\harsh\Documents\TP\Mit\portfolio_staging\09-marketing-pca-segmentation-and-stp\assets\charts"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function New-Canvas {
    param([int]$W = 1280, [int]$H = 720)
    $bmp = New-Object System.Drawing.Bitmap($W, $H)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.Clear([System.Drawing.Color]::White)
    return @{ Bmp = $bmp; G = $g; W = $W; H = $H }
}

$fontTitle    = New-Object System.Drawing.Font("Segoe UI", 20, [System.Drawing.FontStyle]::Bold)
$fontSubtitle = New-Object System.Drawing.Font("Segoe UI", 11, [System.Drawing.FontStyle]::Regular)
$fontAxis     = New-Object System.Drawing.Font("Segoe UI", 10, [System.Drawing.FontStyle]::Bold)
$fontLabel    = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Regular)
$fontVal      = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Bold)
$fontFoot     = New-Object System.Drawing.Font("Segoe UI", 8.5, [System.Drawing.FontStyle]::Italic)

$brushNavy  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(29, 78, 216))
$brushTeal  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(13, 148, 136))
$brushRed   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(220, 38, 38))
$brushAmber = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(217, 119, 6))
$brushDark  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(15, 23, 42))
$brushMuted = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(71, 85, 105))
$brushCard  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(248, 250, 252))

$penGrid = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(226, 232, 240), 1)
$penAxis = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(100, 116, 139), 1.5)
$sfCenter = New-Object System.Drawing.StringFormat; $sfCenter.Alignment = [System.Drawing.StringAlignment]::Center
$sfRight  = New-Object System.Drawing.StringFormat; $sfRight.Alignment  = [System.Drawing.StringAlignment]::Far

# ==============================================================================
# CHART 1: Varimax PCA Component Loadings (PC1 vs PC2)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString("Varimax-Rotated PCA Component Loadings (75.4% Variance Explained)", $fontTitle, $brushDark, 60, 28)
$g.DrawString("PC1: Affluent Brand-Loyal Value (44.7%, Eigenvalue 4.47)  |  PC2: Digital-First Engagement (30.7%, Eigenvalue 3.07)", $fontSubtitle, $brushMuted, 60, 64)

$left = 260; $top = 125; $right = 1200; $bottom = 625; $plotW = $right - $left; $plotH = $bottom - $top
$zeroX = $left + $plotW / 2.0
for ($v = -1.0; $v -le 1.01; $v += 0.5) {
    $px = [float]($zeroX + $v * ($plotW / 2.0))
    $g.DrawLine($penGrid, $px, $top, $px, $bottom)
    $g.DrawString($v.ToString("0.0"), $fontLabel, $brushMuted, $px, $bottom + 10, $sfCenter)
}
$g.DrawLine($penAxis, [float]$zeroX, $top, [float]$zeroX, $bottom)

$rows = @(
    @("Monthly_Income", 0.914, 0.000),
    @("Avg_Order_Value", 0.892, 0.000),
    @("Discount_Sensitivity", -0.866, 0.000),
    @("Brand_Loyalty_Score", 0.834, 0.000),
    @("Spending_Score", 0.786, 0.506),
    @("Age", 0.614, -0.513),
    @("Returns_Rate_Pct", -0.606, 0.558),
    @("Social_Media_Score", 0.000, 0.874),
    @("Purchase_Frequency", 0.000, 0.858),
    @("Online_Engagement", 0.000, 0.840)
)
$rowH = $plotH / $rows.Count
for ($i = 0; $i -lt $rows.Count; $i++) {
    $cy = $top + ($i + 0.5) * $rowH
    $g.DrawString($rows[$i][0], $fontAxis, $brushDark, $left - 12, [float]($cy - 9), $sfRight)
    $v1 = [double]$rows[$i][1]; $v2 = [double]$rows[$i][2]
    if ($v1 -ne 0) {
        $w = [math]::Abs($v1) * ($plotW / 2.0)
        $x = if ($v1 -ge 0) { $zeroX } else { $zeroX - $w }
        $g.FillRectangle($brushNavy, [float]$x, [float]($cy - 14), [float]$w, [float]13)
        $lx = if ($v1 -ge 0) { $x + $w + 6 } else { $x - 42 }
        $g.DrawString($v1.ToString("+0.00;-0.00"), $fontVal, $brushNavy, [float]$lx, [float]($cy - 16))
    }
    if ($v2 -ne 0) {
        $w = [math]::Abs($v2) * ($plotW / 2.0)
        $x = if ($v2 -ge 0) { $zeroX } else { $zeroX - $w }
        $g.FillRectangle($brushTeal, [float]$x, [float]($cy + 1), [float]$w, [float]13)
        $lx = if ($v2 -ge 0) { $x + $w + 6 } else { $x - 42 }
        $g.DrawString($v2.ToString("+0.00;-0.00"), $fontVal, $brushTeal, [float]$lx, [float]($cy - 1))
    }
}
$g.FillRectangle($brushNavy, 830, 96, 18, 13); $g.DrawString("PC1 (Affluent Loyalty)", $fontAxis, $brushDark, 854, 93)
$g.FillRectangle($brushTeal, 1030, 96, 18, 13); $g.DrawString("PC2 (Digital Engagement)", $fontAxis, $brushDark, 1054, 93)
$g.DrawString("Source: Verified JASP Varimax PCA output (Chi-Sq = 1543.54, df = 26, p < .001; loadings < 0.40 suppressed).", $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "01_varimax_pca_loadings.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 2: Top 8 Verified Behavioral Pearson Correlations
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString("Top 8 Behavioral Correlations Driving Customer Segments", $fontTitle, $brushDark, 60, 28)
$g.DrawString("All pairs significant at p < .001 | Clear split between Income/Loyalty axis and Price-Sensitivity/Returns axis", $fontSubtitle, $brushMuted, 60, 64)

$left = 340; $top = 130; $right = 1190; $bottom = 615; $plotW = $right - $left; $plotH = $bottom - $top
$zeroX = $left + $plotW / 2.0
for ($v = -1.0; $v -le 1.01; $v += 0.5) {
    $px = [float]($zeroX + $v * ($plotW / 2.0))
    $g.DrawLine($penGrid, $px, $top, $px, $bottom)
    $g.DrawString($v.ToString("0.0"), $fontLabel, $brushMuted, $px, $bottom + 10, $sfCenter)
}
$g.DrawLine($penAxis, [float]$zeroX, $top, [float]$zeroX, $bottom)

$pairs = @(
    @("Monthly Income <-> Avg Order Value", 0.886),
    @("Brand Loyalty <-> Discount Sensitivity", -0.801),
    @("Spending Score <-> Discount Sensitivity", -0.748),
    @("Monthly Income <-> Spending Score", 0.724),
    @("Spending Score <-> Avg Order Value", 0.709),
    @("Monthly Income <-> Discount Sensitivity", -0.702),
    @("Purchase Freq <-> Social Media Score", 0.682),
    @("Online Engagement <-> Social Media", 0.673)
)
$pH = $plotH / $pairs.Count
for ($i = 0; $i -lt $pairs.Count; $i++) {
    $cy = $top + ($i + 0.5) * $pH
    $val = [double]$pairs[$i][1]
    $g.DrawString($pairs[$i][0], $fontAxis, $brushDark, $left - 12, [float]($cy - 9), $sfRight)
    $w = [math]::Abs($val) * ($plotW / 2.0)
    $x = if ($val -ge 0) { $zeroX } else { $zeroX - $w }
    $br = if ($val -ge 0) { $brushTeal } else { $brushRed }
    $g.FillRectangle($br, [float]$x, [float]($cy - 14), [float]$w, [float]28)
    $lx = if ($val -ge 0) { $x + $w + 8 } else { $x - 52 }
    $g.DrawString($val.ToString("+0.000;-0.000"), $fontVal, $br, [float]$lx, [float]($cy - 9))
}
$g.DrawString("Source: Verified JASP Pearson Correlation Matrix (10 customer behavioral & demographic variables).", $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "02_key_behavioral_correlations.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 3: 4-Quadrant PCA Persona Strategy Matrix
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString("Actionable 4-Quadrant Marketing Persona Matrix (PC1 x PC2)", $fontTitle, $brushDark, 60, 28)
$g.DrawString("Translating orthogonal Varimax PCA dimensions into targeted acquisition, retention & pricing playbooks", $fontSubtitle, $brushMuted, 60, 64)

$qData = @(
    @(60,  125, $brushAmber, "Q2: Digital Deal-Hunters (Low PC1, High PC2)", "Younger, high-frequency online/social shoppers with high discount sensitivity & returns.", "GTM: Influencer bundles, gamified loyalty tiers to cut returns, free-shipping AOV thresholds."),
    @(650, 125, $brushTeal,  "Q1: VIP Omnichannel Advocates (High PC1, High PC2)", "Affluent, brand-loyal, high-AOV customers who are also highly active digitally.", "GTM: Invite-only VIP concierge, early access to launches, referral advocacy (zero discounting)."),
    @(60,  390, $brushMuted, "Q3: Price-Sensitive Dormant (Low PC1, Low PC2)", "Lower-income, infrequent, discount-driven buyers with minimal digital touchpoints.", "GTM: Low-CAC automated reactivation, entry starter packs, seasonal clearance triggers."),
    @(650, 390, $brushNavy,  "Q4: Affluent Traditional Loyalists (High PC1, Low PC2)", "Older, high-income, high-AOV loyalists with low return rates & lower social media usage.", "GTM: High-touch advisor outreach, private luxury events, bundled annual memberships.")
)
foreach ($q in $qData) {
    $g.FillRectangle($brushCard, $q[0], $q[1], 560, 235)
    $g.FillRectangle($q[2], $q[0], $q[1], 560, 10)
    $g.DrawRectangle($penGrid, $q[0], $q[1], 560, 235)
    $g.DrawString($q[3], $fontAxis, $brushDark, ($q[0] + 20), ($q[1] + 28))
    $rect1 = New-Object System.Drawing.RectangleF(($q[0] + 20), ($q[1] + 66), 520, 65)
    $rect2 = New-Object System.Drawing.RectangleF(($q[0] + 20), ($q[1] + 140), 520, 75)
    $g.DrawString($q[4], $fontLabel, $brushMuted, $rect1)
    $g.DrawString($q[5], $fontVal, $brushNavy, $rect2)
}
$g.DrawString("Source: src/marketing_pca_engine.py — Orthogonal PC1 (Affluent Loyalty) x PC2 (Digital Engagement) Persona Framework.", $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "03_four_quadrant_persona_matrix.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 4: AzureVoyage Luxury Cruise Market & Competitor Snapshot
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString("AzureVoyage 21-Day Luxury Cruise Launch: Market & STP Snapshot", $fontTitle, $brushDark, 60, 28)
$g.DrawString('Dual-continent flagship positioning across Europe ($2.1B-$2.5B -> $6B+) & Southeast Asia ($4.5B, ~13% growth)', $fontSubtitle, $brushMuted, 60, 64)

# Two regional cards on top
$g.FillRectangle($brushCard, 60, 120, 565, 165); $g.FillRectangle($brushNavy, 60, 120, 10, 165); $g.DrawRectangle($penGrid, 60, 120, 565, 165)
$g.DrawString('Europe Route: Barcelona -> Rome -> Santorini -> Dubrovnik', $fontAxis, $brushNavy, 85, 136)
$g.DrawString('Market Size: ~$2.1B-$2.5B (2025) -> $6B+ by 2033 (~12-13% CAGR)', $fontVal, $brushDark, 85, 170)
$g.DrawString('Top Nationalities: Germany, UK, USA, Italy, France', $fontLabel, $brushMuted, 85, 202)
$g.DrawString('Driver: High disposable income & established repeat luxury cruise culture', $fontLabel, $brushMuted, 85, 232)

$g.FillRectangle($brushCard, 655, 120, 565, 165); $g.FillRectangle($brushTeal, 655, 120, 10, 165); $g.DrawRectangle($penGrid, 655, 120, 565, 165)
$g.DrawString('SE Asia Route: Singapore -> Bali -> Phuket -> Ho Chi Minh', $fontAxis, $brushTeal, 680, 136)
$g.DrawString('Market Size: ~$4.5B economic contribution (2024, ~13% rebound)', $fontVal, $brushDark, 680, 170)
$g.DrawString("Top Nationalities: Singapore, China, India, Australia, USA", $fontLabel, $brushMuted, 680, 202)
$g.DrawString("Driver: Rising affluent middle class & experiential regional luxury demand", $fontLabel, $brushMuted, 680, 232)

# Competitor table at bottom
$g.DrawString("Luxury Competitor Vulnerability Matrix (Positioning White Space for AzureVoyage)", $fontAxis, $brushDark, 60, 315)
$comps = @(
    @("Royal Caribbean", "Premium-Luxury", "Families & mass affluent", "Less exclusivity; crowded mega-ship perception"),
    @("MSC Cruises", "Premium", "Value luxury travelers", "Weak luxury brand differentiation"),
    @("Norwegian Cruise Line", "Premium-Luxury", "Young affluent flexible", "Inconsistent ultra-premium positioning"),
    @("Viking Cruises", "Luxury", "Affluent 55+ cultural", "Older demographic skew; limited multi-gen appeal")
)
$ty = 352
foreach ($row in $comps) {
    $g.FillRectangle($brushCard, 60, $ty, 1160, 62); $g.DrawRectangle($penGrid, 60, $ty, 1160, 62)
    $g.DrawString($row[0], $fontVal, $brushDark, 80, $ty + 20)
    $g.DrawString($row[1], $fontLabel, $brushNavy, 300, $ty + 20)
    $g.DrawString($row[2], $fontLabel, $brushMuted, 470, $ty + 20)
    $g.DrawString("Gap: " + $row[3], $fontVal, $brushRed, 720, $ty + 20)
    $ty += 74
}
$g.DrawString("Source: AzureVoyage Luxury Cruise Launch Marketing Analytics Case Study (STP & Competitive Audit).", $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "04_azurevoyage_cruise_stp_snapshot.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

Write-Output "Generated 4 charts successfully in $outDir"
