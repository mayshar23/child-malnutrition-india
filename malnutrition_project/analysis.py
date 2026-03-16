"""
Child Malnutrition in India: A Data Analysis using NFHS-5
=========================================================
Author: Mayank Sharma
Institute: IIPS Mumbai | M.Sc. Biostatistics and Demography
Data Source: National Family Health Survey - 5 (2019-21), MoHFW, Government of India
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# ── Style ──────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.titlesize': 13,
    'axes.titleweight': 'bold',
    'axes.labelsize': 11,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'figure.dpi': 150,
})

PALETTE = {
    'North':     '#2E86AB',
    'South':     '#A23B72',
    'East':      '#F18F01',
    'West':      '#C73E1D',
    'Central':   '#3B1F2B',
    'Northeast': '#44BBA4',
}

# ── Load Data ──────────────────────────────────────────────────────────────
df = pd.read_csv('data/nfhs5_malnutrition.csv')
print(f"Dataset loaded: {df.shape[0]} states/UTs, {df.shape[1]} indicators\n")
print(df.describe().round(2))


# ══════════════════════════════════════════════════════════════════════════
# FIGURE 1 — Top & Bottom 10 States: Stunting
# ══════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle('Child Stunting Prevalence Across Indian States (NFHS-5, 2019–21)',
             fontsize=14, fontweight='bold', y=1.02)

df_sorted = df.sort_values('Stunting_Under5', ascending=False)
top10  = df_sorted.head(10)
bot10  = df_sorted.tail(10).sort_values('Stunting_Under5')

colors_top = [PALETTE[r] for r in top10['Region']]
colors_bot = [PALETTE[r] for r in bot10['Region']]

axes[0].barh(top10['State'], top10['Stunting_Under5'], color=colors_top, edgecolor='white')
axes[0].set_xlabel('Stunting Prevalence (%)')
axes[0].set_title('Top 10 States — Highest Stunting')
axes[0].axvline(df['Stunting_Under5'].mean(), color='red', linestyle='--', linewidth=1.2, label=f'National avg: {df["Stunting_Under5"].mean():.1f}%')
axes[0].legend(fontsize=8)
for i, (val, state) in enumerate(zip(top10['Stunting_Under5'], top10['State'])):
    axes[0].text(val + 0.3, i, f'{val}%', va='center', fontsize=8)

axes[1].barh(bot10['State'], bot10['Stunting_Under5'], color=colors_bot, edgecolor='white')
axes[1].set_xlabel('Stunting Prevalence (%)')
axes[1].set_title('Bottom 10 States — Lowest Stunting')
axes[1].axvline(df['Stunting_Under5'].mean(), color='red', linestyle='--', linewidth=1.2, label=f'National avg: {df["Stunting_Under5"].mean():.1f}%')
axes[1].legend(fontsize=8)
for i, (val, state) in enumerate(zip(bot10['Stunting_Under5'], bot10['State'])):
    axes[1].text(val + 0.3, i, f'{val}%', va='center', fontsize=8)

legend_patches = [mpatches.Patch(color=v, label=k) for k, v in PALETTE.items()]
fig.legend(handles=legend_patches, title='Region', loc='lower center',
           ncol=6, bbox_to_anchor=(0.5, -0.05), fontsize=8)

plt.tight_layout()
plt.savefig('outputs/fig1_stunting_states.png', bbox_inches='tight')
plt.close()
print("Figure 1 saved.")


# ══════════════════════════════════════════════════════════════════════════
# FIGURE 2 — Regional Comparison: All 4 Malnutrition Indicators
# ══════════════════════════════════════════════════════════════════════════
region_avg = df.groupby('Region')[['Stunting_Under5','Wasting_Under5',
                                    'Underweight_Under5','Anaemia_Children']].mean().round(1)

fig, ax = plt.subplots(figsize=(13, 6))
x = np.arange(len(region_avg.index))
width = 0.2
indicators = ['Stunting_Under5', 'Wasting_Under5', 'Underweight_Under5', 'Anaemia_Children']
labels     = ['Stunting', 'Wasting', 'Underweight', 'Anaemia']
bar_colors = ['#2E86AB', '#F18F01', '#A23B72', '#44BBA4']

for i, (ind, label, color) in enumerate(zip(indicators, labels, bar_colors)):
    bars = ax.bar(x + i*width, region_avg[ind], width, label=label, color=color, edgecolor='white')
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{bar.get_height():.0f}', ha='center', va='bottom', fontsize=7)

ax.set_xticks(x + width*1.5)
ax.set_xticklabels(region_avg.index, fontsize=10)
ax.set_ylabel('Prevalence (%)')
ax.set_title('Child Malnutrition Indicators by Region — NFHS-5 (2019–21)', pad=12)
ax.legend(loc='upper right', fontsize=9)
ax.set_ylim(0, 85)

plt.tight_layout()
plt.savefig('outputs/fig2_regional_comparison.png', bbox_inches='tight')
plt.close()
print("Figure 2 saved.")


# ══════════════════════════════════════════════════════════════════════════
# FIGURE 3 — Correlation Heatmap
# ══════════════════════════════════════════════════════════════════════════
cols = ['Stunting_Under5', 'Wasting_Under5', 'Underweight_Under5',
        'Anaemia_Children', 'Anaemia_Women', 'Low_Birth_Weight',
        'Improved_Sanitation', 'Skilled_Birth_Attendant',
        'Breastfeeding_1hr', 'Wealth_Index_Poor_Pct']

corr = df[cols].corr()
rename = {
    'Stunting_Under5': 'Stunting',
    'Wasting_Under5': 'Wasting',
    'Underweight_Under5': 'Underweight',
    'Anaemia_Children': 'Anaemia (Child)',
    'Anaemia_Women': 'Anaemia (Women)',
    'Low_Birth_Weight': 'Low Birth Weight',
    'Improved_Sanitation': 'Sanitation',
    'Skilled_Birth_Attendant': 'Skilled Birth',
    'Breastfeeding_1hr': 'Breastfeeding',
    'Wealth_Index_Poor_Pct': 'Poverty %'
}
corr = corr.rename(index=rename, columns=rename)

fig, ax = plt.subplots(figsize=(11, 9))
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='RdBu_r',
            center=0, vmin=-1, vmax=1, ax=ax,
            linewidths=0.5, linecolor='white',
            annot_kws={'size': 8})
ax.set_title('Correlation Matrix: Malnutrition & Contextual Indicators\n(NFHS-5 State-Level Data)', pad=12)
plt.tight_layout()
plt.savefig('outputs/fig3_correlation_heatmap.png', bbox_inches='tight')
plt.close()
print("Figure 3 saved.")


# ══════════════════════════════════════════════════════════════════════════
# FIGURE 4 — Scatter: Poverty vs Stunting + Regression Line
# ══════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Socioeconomic Drivers of Child Malnutrition', fontsize=13, fontweight='bold')

for ax, (x_col, x_label, title) in zip(axes, [
    ('Wealth_Index_Poor_Pct', 'Population in Poorest Wealth Quintile (%)', 'Poverty vs Stunting'),
    ('Improved_Sanitation',   'Access to Improved Sanitation (%)',         'Sanitation vs Stunting'),
]):
    colors = [PALETTE[r] for r in df['Region']]
    ax.scatter(df[x_col], df['Stunting_Under5'], c=colors, s=70, alpha=0.85, edgecolors='white', linewidth=0.5)

    # Regression
    slope, intercept, r, p, _ = stats.linregress(df[x_col], df['Stunting_Under5'])
    x_line = np.linspace(df[x_col].min(), df[x_col].max(), 100)
    ax.plot(x_line, slope*x_line + intercept, color='black', linewidth=1.5, linestyle='--')

    # Labels for extreme states
    for _, row in df.iterrows():
        if row['Stunting_Under5'] > 42 or row['Stunting_Under5'] < 24:
            ax.annotate(row['State'], (row[x_col], row['Stunting_Under5']),
                        textcoords='offset points', xytext=(5, 3), fontsize=7, color='#333333')

    ax.set_xlabel(x_label)
    ax.set_ylabel('Stunting Prevalence (%)')
    ax.set_title(f'{title}\n(r = {r:.2f}, p = {p:.3f})')

legend_patches = [mpatches.Patch(color=v, label=k) for k, v in PALETTE.items()]
fig.legend(handles=legend_patches, title='Region', loc='lower center',
           ncol=6, bbox_to_anchor=(0.5, -0.06), fontsize=8)

plt.tight_layout()
plt.savefig('outputs/fig4_socioeconomic_drivers.png', bbox_inches='tight')
plt.close()
print("Figure 4 saved.")


# ══════════════════════════════════════════════════════════════════════════
# FIGURE 5 — Bubble Chart: Stunting vs Wasting (bubble = Underweight)
# ══════════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(13, 8))

for _, row in df.iterrows():
    color = PALETTE[row['Region']]
    ax.scatter(row['Stunting_Under5'], row['Wasting_Under5'],
               s=row['Underweight_Under5'] * 12,
               color=color, alpha=0.7, edgecolors='white', linewidth=0.8)
    ax.annotate(row['State'], (row['Stunting_Under5'], row['Wasting_Under5']),
                textcoords='offset points', xytext=(4, 3), fontsize=7, color='#222222')

ax.axhline(df['Wasting_Under5'].mean(), color='gray', linestyle=':', linewidth=1)
ax.axvline(df['Stunting_Under5'].mean(), color='gray', linestyle=':', linewidth=1)
ax.text(df['Stunting_Under5'].mean()+0.3, ax.get_ylim()[0]+0.3,
        f'Avg Stunting\n{df["Stunting_Under5"].mean():.1f}%', fontsize=7, color='gray')
ax.text(ax.get_xlim()[0]+0.3, df['Wasting_Under5'].mean()+0.3,
        f'Avg Wasting {df["Wasting_Under5"].mean():.1f}%', fontsize=7, color='gray')

ax.set_xlabel('Stunting Prevalence (%)')
ax.set_ylabel('Wasting Prevalence (%)')
ax.set_title('Triple Burden of Malnutrition by State\n(Bubble size = Underweight prevalence)', pad=12)

legend_patches = [mpatches.Patch(color=v, label=k) for k, v in PALETTE.items()]
ax.legend(handles=legend_patches, title='Region', loc='upper right', fontsize=8)

# Quadrant labels
ax.text(43, 23.5, 'High Stunting\nHigh Wasting', fontsize=8, color='#cc3333', alpha=0.5, ha='center')
ax.text(23, 23.5, 'Low Stunting\nHigh Wasting',  fontsize=8, color='#cc7700', alpha=0.5, ha='center')
ax.text(43, 9,    'High Stunting\nLow Wasting',   fontsize=8, color='#cc7700', alpha=0.5, ha='center')
ax.text(23, 9,    'Low Stunting\nLow Wasting',    fontsize=8, color='#336633', alpha=0.5, ha='center')

plt.tight_layout()
plt.savefig('outputs/fig5_triple_burden_bubble.png', bbox_inches='tight')
plt.close()
print("Figure 5 saved.")


# ══════════════════════════════════════════════════════════════════════════
# FIGURE 6 — Anaemia in Children vs Women (paired bar, top 15 states)
# ══════════════════════════════════════════════════════════════════════════
df_an = df.sort_values('Anaemia_Children', ascending=False).head(15)

fig, ax = plt.subplots(figsize=(13, 7))
x = np.arange(len(df_an))
w = 0.38
ax.bar(x - w/2, df_an['Anaemia_Children'], w, label='Children (<5 yrs)', color='#E63946', edgecolor='white')
ax.bar(x + w/2, df_an['Anaemia_Women'],    w, label='Women (15–49 yrs)', color='#457B9D', edgecolor='white')
ax.set_xticks(x)
ax.set_xticklabels(df_an['State'], rotation=35, ha='right', fontsize=9)
ax.set_ylabel('Anaemia Prevalence (%)')
ax.set_title('Anaemia Among Children and Women — Top 15 States (NFHS-5)', pad=12)
ax.legend(fontsize=9)
ax.axhline(50, color='gray', linestyle=':', linewidth=1, alpha=0.6)
ax.text(14.6, 51, '50%', fontsize=8, color='gray')

plt.tight_layout()
plt.savefig('outputs/fig6_anaemia_children_women.png', bbox_inches='tight')
plt.close()
print("Figure 6 saved.")


# ══════════════════════════════════════════════════════════════════════════
# SUMMARY STATISTICS TABLE
# ══════════════════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("SUMMARY: KEY MALNUTRITION INDICATORS — NATIONAL AVERAGES")
print("="*60)
summary_cols = {
    'Stunting_Under5':       'Stunting (under 5)',
    'Wasting_Under5':        'Wasting (under 5)',
    'Underweight_Under5':    'Underweight (under 5)',
    'Anaemia_Children':      'Anaemia in Children',
    'Anaemia_Women':         'Anaemia in Women',
    'Low_Birth_Weight':      'Low Birth Weight',
    'Improved_Sanitation':   'Access to Sanitation',
    'Wealth_Index_Poor_Pct': 'Population in Poverty',
}
for col, label in summary_cols.items():
    print(f"  {label:<30} Mean: {df[col].mean():.1f}%   Min: {df[col].min():.1f}% ({df.loc[df[col].idxmin(),'State']})   Max: {df[col].max():.1f}% ({df.loc[df[col].idxmax(),'State']})")

print("\nAll figures saved to outputs/ folder.")
print("Analysis complete.")
