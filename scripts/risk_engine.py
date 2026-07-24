import json
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
base_dir = os.path.dirname(script_dir)

data_file = os.path.join(base_dir, 'data', 'scenarios.json')
output_dir = os.path.join(base_dir, 'outputs')

os.makedirs(output_dir, exist_ok=True)

with open(data_file, 'r') as file:
    scenarios = json.load(file)

df = pd.DataFrame(scenarios)

# 3. Calculate Risk Scores
df['inherent_risk_score'] = df['likelihood_inherent'] * df['impact_inherent']
df['residual_risk_score'] = df['likelihood_residual'] * df['impact_residual']


def categorize_risk(score):
    if score >= 15: return "Critical"
    elif score >= 10: return "High"
    elif score >= 5: return "Medium"
    else: return "Low"

df['inherent_risk_level'] = df['inherent_risk_score'].apply(categorize_risk)
df['residual_risk_level'] = df['residual_risk_score'].apply(categorize_risk)

# 5. Export to CSV 
csv_path = os.path.join(output_dir, 'risk_report.csv')
df.to_csv(csv_path, index=False)
print(f" Risk calculations complete. Saved to {csv_path}")


matrix = np.zeros((5, 5))

for _, row in df.iterrows():
    l = int(row['likelihood_residual'])
    i = int(row['impact_residual'])
    matrix[5 - l, i - 1] += 1

plt.figure(figsize=(8, 6))
sns.heatmap(matrix, annot=True, cmap="YlOrRd", cbar=False, 
            xticklabels=[1, 2, 3, 4, 5], 
            yticklabels=[5, 4, 3, 2, 1])

plt.title("Residual Risk Distribution Matrix")
plt.xlabel("Impact (1-5)")
plt.ylabel("Likelihood (1-5)")


heatmap_path = os.path.join(output_dir, 'residual_risk_heatmap.png')
plt.savefig(heatmap_path)
print(f" Heatmap generated. Saved to {heatmap_path}")
