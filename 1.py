# EXPERIMENT 1-A: LINEAR REGRESSION

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("data.csv")

# Select input and output
X = df[["Hours"]]
y = df["Marks"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
print("Predicted Marks:", y_pred)
print("MSE:", mean_squared_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# Plot graph
plt.scatter(X_test, y_pred, color="blue", label="Predicted")
plt.plot(X_test, y_test, color="red", label="Actual")

plt.xlabel("Hours")
plt.ylabel("Marks")
plt.title("Linear Regression")
plt.legend()
plt.show()


# ============================================================
# EXPERIMENT 1-B: LOGISTIC REGRESSION
# ============================================================

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load dataset
data = pd.read_csv("machine_failure.csv")

# Separate input and output
X = data.drop("Machine Status", axis=1)
y = data["Machine Status"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Results
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# New machine prediction
new = [[500, 90, 8, 5, 60, 20]]
result = model.predict(new)

print("Machine Status:", "Failure" if result[0] == 1 else "Normal")