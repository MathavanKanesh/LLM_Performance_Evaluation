# General correct answer counting script 
import pandas as pd
import re

df = pd.read_csv("filename.csv")
correct_count = 0

for i in range(len(df)):
    correct_answer = str(df.iloc[i, 1]).strip().upper()
    response = str(df.iloc[i, 2]).strip().upper()
    if(correct_answer == response):
        correct_count+=1

print(len(df))
print("Correct:", correct_count)
print("Incorrect:", len(df) - correct_count)
print("Accuracy:", correct_count / len(df) * 100)
