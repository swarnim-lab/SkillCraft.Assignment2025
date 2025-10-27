import matplotlib.pyplot as plt
import numpy as np

# Generate synthetic data: 1000 ages between 0 and 90, using a random distribution
np.random.seed(0)
ages = np.random.normal(loc=35, scale=18, size=1000)  # mean=35, std=18
ages = ages[(ages >= 0) & (ages <= 90)]  # keep ages in 0-90 range

plt.figure(figsize=(9,6))
plt.hist(ages, bins=[0,20,40,60,80,100], color='#1E90FF', edgecolor='black', alpha=0.85, rwidth=0.85)
plt.xlabel('Age', fontsize=16, fontweight='bold')
plt.ylabel('Number of People', fontsize=16, fontweight='bold')
plt.title("Simulated Age Distribution Histogram", fontsize=18, fontweight='bold')
plt.xticks(fontsize=13, fontweight='bold')
plt.yticks(fontsize=13)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()
