import pandas as pd
data = {
    "Name": ["sri", "dharshana", "kowsi", "ezhil"],
    "Roll no": [22,23,24,25],
    "Mark": [87,89,99,90,],
    "Grade": ["B","B", "A","A"]}
df = pd.DataFrame(data)
print(df)
df.to_csv("mini 2.csv", index=False)
print("✅ Data saved to sample_data.csv")


