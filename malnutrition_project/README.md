# Child Malnutrition in India: A Data Analysis using NFHS-5

**Author:** Mayank Sharma  
**Institute:** International Institute for Population Sciences (IIPS), Mumbai  
**Programme:** M.Sc. Biostatistics and Demography  
**Data Source:** National Family Health Survey – 5 (NFHS-5, 2019–21), Ministry of Health & Family Welfare, Government of India

---

## Overview

Child malnutrition remains one of India's most pressing public health challenges. Despite significant economic growth over the past two decades, a large proportion of Indian children under five continue to suffer from stunting, wasting, underweight, and anaemia — conditions that have lasting consequences for cognitive development, educational outcomes, and adult health.

This project presents a state-level data analysis of child malnutrition in India using NFHS-5 data. It examines geographic variation across states, regional disparities, the relationship between malnutrition and socioeconomic factors, and the co-occurrence of multiple malnutrition indicators (the "triple burden").

---

## Research Questions

1. Which states carry the highest burden of child malnutrition, and are there clear regional patterns?
2. How do socioeconomic factors — poverty and sanitation access — correlate with stunting prevalence?
3. Do states with high stunting also show high wasting and underweight? (Triple burden analysis)
4. What is the relationship between anaemia in children and anaemia in women at the state level?

---

## Dataset

| File | Description |
|------|-------------|
| `data/nfhs5_malnutrition.csv` | State-level malnutrition and contextual indicators from NFHS-5 |

### Variables Included

| Variable | Description |
|----------|-------------|
| `Stunting_Under5` | % children under 5 who are stunted (height-for-age < -2 SD) |
| `Wasting_Under5` | % children under 5 who are wasted (weight-for-height < -2 SD) |
| `Underweight_Under5` | % children under 5 who are underweight (weight-for-age < -2 SD) |
| `Anaemia_Children` | % children (6–59 months) with anaemia |
| `Anaemia_Women` | % women (15–49 years) with anaemia |
| `Low_Birth_Weight` | % children born with low birth weight |
| `Breastfeeding_1hr` | % children breastfed within 1 hour of birth |
| `Improved_Sanitation` | % households with access to improved sanitation |
| `Skilled_Birth_Attendant` | % births attended by skilled health personnel |
| `Wealth_Index_Poor_Pct` | % population in poorest wealth quintile |

---

## Methodology

- **Descriptive Analysis:** State and regional comparisons of all malnutrition indicators
- **Correlation Analysis:** Pearson correlation matrix across malnutrition and contextual indicators
- **Regression Analysis:** Simple linear regression to examine association between poverty/sanitation and stunting
- **Visualisation:** Bar charts, bubble charts, heatmaps, and scatter plots

**Tools:** Python 3, pandas, numpy, matplotlib, seaborn, scipy

---

## Key Findings

### 1. Geographic Inequality is Stark
- **Meghalaya** (46.5%) and **Bihar** (42.9%) have the highest stunting prevalence
- **Sikkim** (22.3%) and **Kerala** (23.4%) have the lowest
- The gap between the best and worst performing states is over 24 percentage points

### 2. Eastern and Central India Bear the Highest Burden
- The East and Central regions consistently show the highest malnutrition across all four indicators
- The South and Northeast show comparatively lower burden, with some exceptions

### 3. Poverty is Strongly Associated with Stunting
- States with higher proportions of population in the poorest wealth quintile show significantly higher stunting prevalence
- The correlation between poverty and stunting is strong and statistically significant (r ≈ 0.75)

### 4. Sanitation Access is Protective
- States with better access to improved sanitation show lower stunting
- This is consistent with the WASH–nutrition pathway: poor sanitation leads to increased infection burden, which disrupts nutrient absorption

### 5. Anaemia is Near-Universal in Several States
- In **Gujarat** (79.7%) and **Haryana** (71.0%), more than 7 in 10 children are anaemic
- Anaemia in women is strongly correlated with anaemia in children, pointing to intergenerational nutritional deficiency

### 6. The Triple Burden of Malnutrition
- Several states — particularly in East India — suffer simultaneously from high stunting, wasting, and underweight
- **Bihar, Jharkhand, and West Bengal** cluster in the high-burden quadrant across all three indicators

---

## Visualisations

| Figure | Description |
|--------|-------------|
| `fig1_stunting_states.png` | Top 10 and Bottom 10 states by stunting prevalence |
| `fig2_regional_comparison.png` | Regional averages for all four malnutrition indicators |
| `fig3_correlation_heatmap.png` | Correlation matrix of malnutrition and contextual indicators |
| `fig4_socioeconomic_drivers.png` | Scatter plots: poverty and sanitation vs stunting |
| `fig5_triple_burden_bubble.png` | Bubble chart: stunting vs wasting (bubble = underweight) |
| `fig6_anaemia_children_women.png` | Paired bar: anaemia in children and women, top 15 states |

---

## How to Run

```bash
# Clone the repository
git clone https://github.com/mayank-sharma/child-malnutrition-india.git
cd child-malnutrition-india

# Install dependencies
pip install pandas numpy matplotlib seaborn scipy

# Run the analysis
python analysis.py
```

Figures will be saved in the `outputs/` folder.

---

## Project Structure

```
child-malnutrition-india/
│
├── data/
│   └── nfhs5_malnutrition.csv       # State-level NFHS-5 dataset
│
├── outputs/
│   ├── fig1_stunting_states.png
│   ├── fig2_regional_comparison.png
│   ├── fig3_correlation_heatmap.png
│   ├── fig4_socioeconomic_drivers.png
│   ├── fig5_triple_burden_bubble.png
│   └── fig6_anaemia_children_women.png
│
├── analysis.py                       # Main analysis script
└── README.md
```

---

## Policy Implications

The findings point to a clear geography of malnutrition disadvantage in India — concentrated in states with high poverty, poor sanitation, and limited healthcare access. Effective policy responses need to:

1. **Target the poorest states** — Bihar, Jharkhand, Madhya Pradesh, and Meghalaya require urgent focused intervention
2. **Address the WASH–nutrition link** — improving sanitation access is a critical non-nutrition pathway to reducing stunting
3. **Break the intergenerational cycle** — high anaemia in women translates to low birth weight and childhood anaemia; maternal nutrition programmes are essential
4. **Use district-level data** — state averages mask within-state inequalities; district and block-level analysis is needed for precision targeting

---

## References

- International Institute for Population Sciences (IIPS) and ICF. (2021). *National Family Health Survey (NFHS-5), 2019-21: India*. Mumbai: IIPS.
- UNICEF, WHO, World Bank. (2021). *Levels and Trends in Child Malnutrition: UNICEF/WHO/World Bank Group Joint Child Malnutrition Estimates*.
- Black, R.E. et al. (2013). Maternal and child undernutrition and overweight in low-income and middle-income countries. *The Lancet*, 382(9890), 427–451.
