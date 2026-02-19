import pandas as pd

df = pd.read_csv("data/catnat_step6_text.csv")

# Decennie
if "Start Year" in df.columns:
    df["Start Year"] = pd.to_numeric(df["Start Year"], errors="coerce")
    df["Decennie"] = (df["Start Year"] // 10) * 10

# Has_Deaths
if "Total Deaths" in df.columns:
    df["Total Deaths"] = pd.to_numeric(df["Total Deaths"], errors="coerce")
    df["Has_Deaths"] = df["Total Deaths"] > 0

print(df[["Start Year", "Decennie", "Total Deaths", "Has_Deaths"]].head(10))

df.to_csv("data/catnat_step7_features.csv", index=False, encoding="utf-8")
print("\n Export : data/catnat_step7_features.csv")
