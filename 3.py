# EXPERIMENT 3: RANDOM FOREST AND SVM

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix

# Load dataset
df = pd.read_csv("data.csv")

# Select input and output
X = df.drop("target_column", axis=1)
y = df["target_column"]

# Convert categorical data
X = pd.get_dummies(X)

# Fill missing values
X = X.fillna(X.median())

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_pred = rf.predict(X_test)

rf_acc = accuracy_score(y_test, rf_pred)
print("Random Forest Accuracy:", rf_acc)

# SVM
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

svm = SVC()
svm.fit(X_train_scaled, y_train)
svm_pred = svm.predict(X_test_scaled)

svm_acc = accuracy_score(y_test, svm_pred)
print("SVM Accuracy:", svm_acc)

# Plot accuracy comparison
plt.bar(["Random Forest", "SVM"], [rf_acc, svm_acc])
plt.title("Accuracy Comparison")
plt.ylabel("Accuracy")
plt.show()

# Random Forest Confusion Matrix
sns.heatmap(confusion_matrix(y_test, rf_pred), annot=True, fmt="d")
plt.title("Random Forest Confusion Matrix")
plt.show()

# SVM Confusion Matrix
sns.heatmap(confusion_matrix(y_test, svm_pred), annot=True, fmt="d")
plt.title("SVM Confusion Matrix")
plt.show()
