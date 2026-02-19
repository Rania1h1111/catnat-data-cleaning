import pandas as pd

df = pd.read_csv("data/catnat_dirty.csv")

print("Doublons avant :", df.duplicated().sum())

# Afficher quelques lignes dupliquées pour vérifier
print("\nExemples de doublons (5 lignes) :")
print(df[df.duplicated()].head(5))

# supprimer les doublons exacts (toutes colonnes identiques)
df = df.drop_duplicates()

print("\nDoublons après :", df.duplicated().sum())
print("Dimensions après :", df.shape)

df.to_csv("data/catnat_step2_nodup.csv", index=False, encoding="utf-8")
print("\n Export : data/catnat_step2_nodup.csv")
