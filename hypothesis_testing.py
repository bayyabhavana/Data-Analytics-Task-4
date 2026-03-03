import pandas as pd
from scipy import stats

print("========== TASK 4 – HYPOTHESIS TESTING ==========\n")

# Load dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Separate groups
young = df[df["Age_Group"] == "Young"]["Purchase_Amount"]
adult = df[df["Age_Group"] == "Adult"]["Purchase_Amount"]

# Perform Independent T-Test
t_stat, p_value = stats.ttest_ind(adult, young)

print("T-Statistic:", t_stat)
print("P-Value:", p_value)

# Interpretation
alpha = 0.05

if p_value < alpha:
    print("\nResult: Statistically Significant Difference")
else:
    print("\nResult: No Statistically Significant Difference")

print("\n========== TASK 4 COMPLETED ==========")