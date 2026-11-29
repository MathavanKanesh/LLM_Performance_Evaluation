import pandas as pd

df = pd.read_csv("Gemini_3.csv")

count = 0

for i in range(len(df)):
    if df.iloc[i, 1] != df.iloc[i, 2]:
        count += 1

print(count)