import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('supermarket_sales.csv')

plt.figure(figsize=(6,4))
ax = sns.barplot(x='CustomerGender', y='Total', data=df, estimator=sum, errorbar=None, palette=['#1E90FF', '#FF69B4'])

plt.title('Total Sales by Gender', fontsize=16, fontweight='bold')
plt.xlabel('Customer Gender', fontsize=14, fontweight='bold')
plt.ylabel('Total Sales', fontsize=14, fontweight='bold')
plt.xticks(fontsize=12, fontweight='bold')
plt.yticks(fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Explicitly get bar heights and x-coords from the drawn bars
for bar in ax.patches:
    bar_height = bar.get_height()
    bar_x = bar.get_x() + bar.get_width()/2
    plt.text(bar_x, bar_height/2, f'{int(bar_height)}', ha='center', va='center', fontweight='bold', fontsize=16, color='white')

for spine in plt.gca().spines.values():
    spine.set_visible(False)

plt.tight_layout()
plt.show()
