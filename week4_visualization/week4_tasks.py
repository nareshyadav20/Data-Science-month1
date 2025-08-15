"""
Week 4: Data Visualization
"""
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Sample dataset
data = pd.DataFrame({
    'Feature1': [1, 2, 3, 4, 5],
    'Feature2': [2, 3, 4, 5, 6],
    'Category': ['A', 'B', 'A', 'B', 'A']
})

# Matplotlib scatter plot
plt.scatter(data['Feature1'], data['Feature2'])
plt.title("Scatter Plot")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.savefig("scatter_plot.png")
plt.close()

# Seaborn pairplot
sns.pairplot(data, hue="Category")
plt.savefig("pairplot.png")
plt.close()

print("Plots saved: scatter_plot.png, pairplot.png")
