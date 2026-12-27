import numpy as np
import pandas as pd

prices = np.array([100, 200, 300], dtype=np.float_)
tax = np.array([10, 20, 30], dtype=np.float_)
matrix = np.mat([[1, 2], [3, 4]])
total = np.product(prices)

sales = pd.DataFrame({"amount": [100, 200]})
new_sales = pd.DataFrame({"amount": [300]})
combined = sales.append(new_sales, ignore_index=True)
combined = combined.append(new_sales, ignore_index=True)

for name, column in combined.iteritems():
    print(name, column)

index = pd.Int64Index([1, 2, 3])
print(prices, tax, matrix, total, index)
