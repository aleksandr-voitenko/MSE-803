# World happiness across 20 countries

These three charts use the 20 countries in [world_happiness_dataset.csv](world_happiness_dataset.csv). 

## 1. Which countries scored highest and lowest?

The average happiness score was **5.17**. Canada scored highest at **7.34**, or 2.17 points above average. South Africa scored lowest at **3.53**, or 1.64 points below average.

![Horizontal bars rank all 20 countries by happiness score. A dashed line marks the group average of 5.17.](01_happiness_by_country.png)

## 2. Do countries with higher GDP per capita report higher happiness?

GDP per capita showed almost no linear relationship with happiness in this sample (**r = 0.01**). Healthy life expectancy had a weak positive correlation with happiness (**r = 0.16**). Each dot represents a country, and its colour shows healthy life expectancy in years.

![Scatter plot of GDP per capita against happiness. Canada has the lowest GDP per capita in the sample and the highest happiness score.](02_gdp_and_happiness.png)

## 3. Which variables are most closely related?

**Freedom to make choices and generosity** had the strongest correlation between two different variables (**r = −0.56**). Of the variables paired with happiness, **perceptions of corruption** had the strongest correlation (**r = −0.34**).

![Heatmap of Pearson correlations among seven variables. Blue indicates positive correlations, red indicates negative correlations and white indicates values near zero.](03_correlations.png)

