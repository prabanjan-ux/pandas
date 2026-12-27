import pandas as pd

sales = pd.DataFrame({"amount": [100, 200]})
new_sales = pd.DataFrame({"amount": [300]})

combined = sales.append(new_sales, ignore_index=True)
print(combined)
