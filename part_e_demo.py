import numpy as np
import pandas as pd

arr = np.array([1, 2, 3, 4, 5])
print("NumPy array:", arr)
print("Mean:", np.mean(arr))

df = pd.DataFrame({
    "Name": ["Ali", "Sara"],
    "Score": [85, 90]
})
print(df)
