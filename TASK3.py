import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt
import seaborn as sns

# Use a modern seaborn style for clean visuals
plt.style.use('seaborn-v0_8-whitegrid')

# Load the dataset
df = pd.read_csv('bank-full.csv', sep=';')

# Encode categorical columns
cat_cols = [col for col in df.columns if df[col].dtype == 'object']
for col in cat_cols:
    df[col] = LabelEncoder().fit_transform(df[col])

# Features and target
X = df.drop('y', axis=1)
y = df['y']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train classifier
clf = DecisionTreeClassifier(max_depth=4, random_state=42)
clf.fit(X_train, y_train)

# Predict and check accuracy
y_pred = clf.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print('\n' + '='*40)
print(f'🎯 Classification Accuracy: {acc:.2f}')
print('='*40)
print('Classification Report:')
print(classification_report(y_test, y_pred))
print('='*40 + '\n')

# Feature importances visualization (Top 10)
importances = pd.Series(clf.feature_importances_, index=X.columns).sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(10,6))
sns.barplot(x=importances.head(10).index, y=importances.head(10).values, ax=ax, palette='crest')

ax.set_title('Top 10 Feature Importances\nBank Term Deposit Subscription - Decision Tree', fontsize=17, fontweight='bold', color='#222244', pad=20)
ax.set_ylabel('Importance', fontsize=14, fontweight='bold')
ax.set_xlabel('Feature', fontsize=14, fontweight='bold')
ax.tick_params(axis='x', labelsize=13, rotation=30)
ax.tick_params(axis='y', labelsize=12)
for spine in ax.spines.values():
    spine.set_visible(False)
for i, v in enumerate(importances.head(10).values):
    ax.text(i, v + 0.01, f'{v:.2f}', ha='center', fontweight='bold', fontsize=13, color='navy')

ax.grid(axis='y', linestyle='--', linewidth=0.7, alpha=0.80)
plt.tight_layout()
plt.show()
