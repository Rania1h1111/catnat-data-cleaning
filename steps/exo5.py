import pandas as pd
import numpy as np


df = pd.read_csv("data/catnat_step4_missing.csv")

# Total Deaths
if "Total Deaths" in df.columns:
    df["Total Deaths"] = pd.to_numeric(df["Total Deaths"], errors="coerce")
    neg_count = (df["Total Deaths"] < 0).sum()
    print("Total Deaths négatifs :", int(neg_count))

    #  un nombre de morts négatif est impossible -> supprimer ces lignes
    before = len(df)
    df = df[df["Total Deaths"] >= 0]
    print("Lignes supprimées (Total Deaths < 0) :", before - len(df))

# Magnitude
if "Magnitude" in df.columns:
    df["Magnitude"] = pd.to_numeric(df["Magnitude"], errors="coerce")
    mag_gt_10 = (df["Magnitude"] > 10).sum()
    print("\nMagnitude > 10 :", int(mag_gt_10))

    # magnitude > 10 (ex: 999) est aberrant -> remplacer par NaN 
    df.loc[df["Magnitude"] > 10, "Magnitude"] = np.nan
    print("Outliers Magnitude corrigés (-> NaN).")

print("\nCheck rapide :")
if "Total Deaths" in df.columns:
    print("Min Total Deaths =", df["Total Deaths"].min())
if "Magnitude" in df.columns:
    print("Max Magnitude =", df["Magnitude"].max())

df.to_csv("data/catnat_step5_outliers.csv", index=False, encoding="utf-8")
print("\n Export : data/catnat_step5_outliers.csv")
