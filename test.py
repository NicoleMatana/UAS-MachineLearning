import pandas as pd

df = pd.read_csv("Datacovid-final.csv")

print(df.head(10))
print(df["date"].head(20))