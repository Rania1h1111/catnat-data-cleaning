import pandas as pd



df = pd.read_csv("data/catnat_dirty.csv")

# 1) Dimensions
print("Dimensions (lignes, colonnes) :", df.shape)

# 2) Types + non-nulls
print("\n--- df.info() ---")
df.info()

# 3) Valeurs manquantes : nb + %
missing_nb = df.isnull().sum()
missing_pct = (missing_nb / len(df) * 100).round(2)

print("\n--- Valeurs manquantes (nb et %) ---")
print(
    pd.DataFrame({"missing_nb": missing_nb, "missing_pct": missing_pct})
    .sort_values("missing_nb", ascending=False)
)

# 4) Doublons
dup_count = df.duplicated().sum()
print("\nNombre de doublons :", dup_count)

# 5) Variantes pour "Asia" dans Region
# Décision : on cherche "asia" en ignorant la casse (lower) pour détecter les variantes.
asia_variants = (
    df[df["Region"].astype(str).str.lower().str.contains("asia", na=False)]["Region"]
    .unique()
)
print("\nNombre de variantes différentes pour 'Asia' :", len(asia_variants))

# 6) Total Deaths : stats + négatifs
# Décision : on convertit en numérique (erreurs -> NaN) avant analyse.
deaths = pd.to_numeric(df["Total Deaths"], errors="coerce")

print("\nStatistiques Total Deaths :")
print(deaths.describe())

neg_deaths_count = (deaths < 0).sum()
print("\nValeurs négatives dans Total Deaths :", int(neg_deaths_count))

# Mini-récap 
print("\n--- RÉPONSES ---")
print("Doublons :", dup_count)
print("Top colonnes manquantes :")
print(
    pd.DataFrame({"missing_nb": missing_nb, "missing_pct": missing_pct})
    .sort_values("missing_nb", ascending=False)
    .head(5)
)
print("Variantes 'Asia' :", len(asia_variants))
print("Décès négatifs :", int(neg_deaths_count))
