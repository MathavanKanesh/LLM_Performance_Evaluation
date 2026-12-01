import pandas as pd
import re

df = pd.read_csv("gemini_justification_responses.csv")

correct_count = 0

for i in range(len(df)):
    correct_answer = df.iloc[i]["correct_answer"]
    response = str(df.iloc[i]["gemini_response"])

    # Extract the last standalone answer letter
    matches = re.findall(r'\b([A-D])\b', response.upper())

    if matches:
        gemini_answer = matches[-1]

        if gemini_answer == correct_answer:
            correct_count += 1

print("Correct answers:", correct_count)
print("Total questions:", len(df))
print("Accuracy:", correct_count / len(df) * 100, "%")