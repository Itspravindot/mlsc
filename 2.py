# EXPERIMENT 2-A: PCA

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Load CSV
data = pd.read_csv("data.csv")

# Select numerical columns
X = data.select_dtypes(include="number")

# Scaling
X = StandardScaler().fit_transform(X)

# Apply PCA
pca = PCA(n_components=2)
result = pca.fit_transform(X)

print(result)

# Plot
plt.scatter(result[:, 0], result[:, 1])
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("PCA Graph")
plt.show()


# ============================================================
# EXPERIMENT 2-B: SVD
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load CSV
data = pd.read_csv("data.csv")

# Convert into matrix
A = data.select_dtypes(include="number").fillna(0).values

# Apply SVD
U, S, VT = np.linalg.svd(A)

print("U:", U)
print("S:", S)
print("VT:", VT)

# Plot
plt.plot(S, marker="o")
plt.xlabel("Components")
plt.ylabel("Singular Values")
plt.title("SVD Graph")
plt.show()


# ============================================================
# EXPERIMENT 2-C: LDA
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
# Load CSV
data = pd.read_csv("data.csv")

# Features and target
X = data.drop("Result", axis=1)
y = data["Result"]

# Apply LDA
lda = LinearDiscriminantAnalysis(n_components=2)
result = lda.fit_transform(X, y)

print(result)

# Plot
plt.scatter(result[:, 0], result[:, 1], c=y)
plt.xlabel("LD1")
plt.ylabel("LD2")
plt.title("LDA Graph")
plt.show()
