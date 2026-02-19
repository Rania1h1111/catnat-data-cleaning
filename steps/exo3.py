import pandas as pd

df = pd.read_csv("data/catnat_step2_nodup.csv")

print("Type Start Year (avant) :", df["Start Year"].dtype, "| dtype.name =", df["Start Year"].dtype.name)

# Afficher quelques valeurs problématiques ("Year" ou "AD")
mask_problem = df["Start Year"].astype(str).str.contains(r"Year|AD", case=False, na=False)
print("\nExemples Start Year problématiques :")
print(df.loc[mask_problem, "Start Year"].head(10))

# extraire la première année sur 4 chiffres trouvée 
year_extracted = df["Start Year"].astype(str).str.extract(r"(\d{4})", expand=False)

# Conversion en numérique (erreurs -> NaN)
df["Start Year"] = pd.to_numeric(year_extracted, errors="coerce").astype("Int64")

print("\nType Start Year (après) :", df["Start Year"].dtype, "| dtype.name =", df["Start Year"].dtype.name)
print("Aperçu Start Year :", df["Start Year"].head(10).tolist())

df.to_csv("data/catnat_step3_types.csv", index=False, encoding="utf-8")
print("\n Export : data/catnat_step3_types.csv")
