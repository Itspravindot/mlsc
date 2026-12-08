
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data.csv")

# Select numerical columns
data = df.select_dtypes(include="number")

# Calculate correlation
corr = data.corr()

# Plot heatmap
sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")
plt.show()




import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data.csv")

# Select numerical columns
data = df.select_dtypes(include="number")

# Scatter plot
plt.scatter(data.iloc[:, 0], data.iloc[:, 1])

# Labels and title
plt.xlabel(data.columns[0])
plt.ylabel(data.columns[1])
plt.title("Scatter Plot")

plt.grid()
plt.show()


