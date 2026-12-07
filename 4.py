
# EXPERIMENT 4: SELF ORGANIZING MAPS (SOM)

import pandas as pd

from minisom import MiniSom
from sklearn.preprocessing import MinMaxScaler

# Load dataset
df = pd.read_csv("air_quality.csv")

# Select features
X = df[
    ["CO", "NO2", "NOx", "Benzene", "Temperature", "Humidity"]
]

# Normalize data
X = MinMaxScaler().fit_transform(X)

# Create and train SOM
som = MiniSom(5, 5, X.shape[1])
som.random_weights_init(X)
som.train_random(X, 100)

# Find clusters
clusters = [som.winner(x) for x in X]
df["Cluster"] = clusters

# Calculate pollution score
score = df[["CO", "NO2", "NOx", "Benzene"]].mean(axis=1)

# Divide pollution into LOW, MEDIUM, HIGH
df["Pollution"] = pd.qcut(
    score, 3, labels=["LOW", "MEDIUM", "HIGH"]
)

# Display results
print("SOM Training Completed!")

print("\nClusters:")
print(df["Cluster"].value_counts())

print("\nPollution Levels:")
print(df["Pollution"].value_counts())

print("\nFirst 10 Records:")
print(df[["Cluster", "Pollution"]].head(10))

print("\nQuantization Error:")
print(som.quantization_error(X))
