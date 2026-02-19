import pandas as pd

df = pd.read_csv("data/catnat_step5_outliers.csv")

def clean_text_title(s: pd.Series) -> pd.Series:
    """Nettoyage standard : enlève espaces, uniformise la casse."""
    return s.astype(str).str.strip().str.lower().str.title()

# Region
if "Region" in df.columns:
    # on normalise casse + espaces pour éviter des catégories dupliquées (" OCEANIA", "oceania", etc.)
    df["Region"] = clean_text_title(df["Region"])
    print("Nb catégories Region (après nettoyage) :", df["Region"].nunique())

# Disaster Type
if "Disaster Type" in df.columns:
    df["Disaster Type"] = clean_text_title(df["Disaster Type"])

# Country
if "Country" in df.columns:
    df["Country"] = clean_text_title(df["Country"])

    #  correction de variantes fréquentes vers un libellé unique
    df["Country"] = df["Country"].replace({
        "Usa": "United States",
        "Us": "United States",
        "United States Of America": "United States",
        "U.S.": "United States",
        "U.S.A.": "United States",
    })

df.to_csv("data/catnat_step6_text.csv", index=False, encoding="utf-8")
print("\n Export : data/catnat_step6_text.csv")
