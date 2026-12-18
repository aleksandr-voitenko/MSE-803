from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Read the CSV beside this script. Use country names as row labels.
folder = Path(__file__).parent
data = pd.read_csv(folder / "world_happiness_dataset.csv", index_col="Country")
happiness = data["Happiness_Score"]

# 1. Bar chart — how does each country compare with the average?
# Matplotlib draws the first bar at the bottom. Sort from lowest to highest.
ranked = happiness.sort_values()
average = happiness.mean()

# Colour bars at or above the average teal, and the others light blue.
colours = ["teal" if score >= average else "lightsteelblue" for score in ranked]

plt.figure(figsize=(9, 7), layout="constrained")
bars = plt.barh(ranked.index, ranked, color=colours)
plt.bar_label(bars, fmt="%.2f", padding=4)

# The dashed line marks the average across all countries.
plt.axvline(average, color="black", linestyle="--", label=f"Average = {average:.2f}")
plt.legend(loc="lower right")
plt.title("Happiness scores by country")
plt.xlabel("Happiness score")
plt.margins(x=0.1, y=0.02)
plt.savefig(folder / "01_happiness_by_country.png", dpi=160)

# 2. Scatter plot — do countries with higher GDP score higher on happiness?
# Use the original row order so each country's three values stay together.
gdp = data["GDP_per_Capita"]
life = data["Healthy_Life_Expectancy"]
r = gdp.corr(happiness)  # A value near zero means little linear relationship.

# Each dot represents one country. GDP sets its x-position and happiness sets its y-position.
# The c argument colours each dot by healthy life expectancy.
plt.figure(figsize=(9, 6), layout="constrained")
plt.scatter(gdp, happiness, c=life, cmap="viridis", s=60, edgecolors="black")
plt.colorbar(label="Healthy life expectancy (years)")
plt.title(f"GDP per capita and happiness (Pearson r = {r:.2f})")
plt.xlabel("GDP per capita (dataset units)")
plt.ylabel("Happiness score")

# Label the countries with the highest and lowest happiness scores.
for country in [happiness.idxmax(), happiness.idxmin()]:
    plt.annotate(country, (gdp[country], happiness[country]),
                 xytext=(0, -17), textcoords="offset points", ha="center")
plt.margins(x=0.08, y=0.1)
plt.savefig(folder / "02_gdp_and_happiness.png", dpi=160)

# 3. Heatmap — which variables move together?
# corr() calculates the Pearson correlation for each pair of numeric columns.
correlations = data.corr()
labels = correlations.columns.str.replace("_", " ")
positions = range(len(labels))

# Red means negative correlation, white means near zero and blue means positive.
plt.figure(figsize=(10, 8), layout="constrained")
plt.imshow(correlations, cmap="RdBu", vmin=-1, vmax=1)
plt.colorbar(label="Pearson correlation (r)", shrink=0.8)
plt.xticks(positions, labels, rotation=35, ha="right")
plt.yticks(positions, labels)
plt.title("Correlations between variables")

# Write the value in each cell. Use white text on darker colours.
for row in positions:
    for col in positions:
        value = correlations.iloc[row, col]
        colour = "white" if abs(value) > 0.6 else "black"
        plt.text(col, row, f"{value:.2f}", ha="center", va="center", color=colour)

plt.savefig(folder / "03_correlations.png", dpi=160)
print(f"Saved three charts in {folder}")

# Show the charts when running with a graphical display.
if plt.get_backend().lower() != "agg":
    plt.show()
