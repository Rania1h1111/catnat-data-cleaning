import pandas as pd
import numpy as np


df = pd.read_csv("data/catnat_step3_types.csv")

print("Nulls avant (top 10) :")
print(df.isnull().sum().sort_values(ascending=False).head(10))

# 1) Region : peu de nulls -> supprimer les lignes où Region est manquant
if "Region" in df.columns:
    before = len(df)
    df = df.dropna(subset=["Region"])
    print(f"\nRegion : lignes supprimées (null) = {before - len(df)}")

# 2) Event Name : null -> "Non nommé"
if "Event Name" in df.columns:
    df["Event Name"] = df["Event Name"].fillna("Non nommé")

# 3) Total Deaths 
# - conversion numérique
# - si manquant => 0 (interprétation : non renseigné / pas de décès déclaré)
if "Total Deaths" in df.columns:
    df["Total Deaths"] = pd.to_numeric(df["Total Deaths"], errors="coerce")
    df["Total Deaths"] = df["Total Deaths"].fillna(0)

# On convertit juste en numérique pour éviter les types incohérents
if "Magnitude" in df.columns:
    df["Magnitude"] = pd.to_numeric(df["Magnitude"], errors="coerce")

print("\nNulls après (top 10) :")
print(df.isnull().sum().sort_values(ascending=False).head(10))

df.to_csv("data/catnat_step4_missing.csv", index=False, encoding="utf-8")
print("\n Export : data/catnat_step4_missing.csv")
