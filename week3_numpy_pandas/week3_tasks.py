"""
Week 3: NumPy and Pandas
"""
import numpy as np
import pandas as pd

# NumPy example
arr = np.array([1, 2, 3, 4, 5])
print("Array:", arr)
print("Squared:", arr**2)

# Pandas example
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Score': [85, 90, np.nan, 88]
}
df = pd.DataFrame(data)

print("\nOriginal DataFrame:")
print(df)

# Remove missing values
df_clean = df.dropna()
print("\nCleaned DataFrame:")
print(df_clean)

# Calculate average score
avg_score = df_clean['Score'].mean()
print("\nAverage Score:", avg_score)
