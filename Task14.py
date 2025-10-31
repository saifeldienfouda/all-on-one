import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Category": ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'],
    "Values": [25, 18, 32, 14, 27, 35, 21, 29, 19, 23]
}

df = pd.DataFrame(data)

print()
print("-Data")
print(df,"\n -----------------\n")
print("-Decription of Data")
ds  = df['Values'].describe()
print(ds)



df.plot(x="Category", y="Values", kind="bar", legend=False, color="orange")
plt.title("Task 14 | Bar Chart")
plt.show()
