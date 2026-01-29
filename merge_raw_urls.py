import pandas as pd

# Load datasets
phish = pd.read_csv("datasets/phishing_urls.csv")
legit = pd.read_csv("datasets/legitimate_urls.csv")

phish["label"] = 1
legit["label"] = 0

df = pd.concat([phish, legit], ignore_index=True)
df.drop_duplicates(subset="url", inplace=True)

df.to_csv("raw_urls_final.csv", index=False)

print("Merged dataset created")
print(df["label"].value_counts())

