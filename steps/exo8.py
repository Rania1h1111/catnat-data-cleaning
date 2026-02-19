import pandas as pd


df = pd.read_csv("data/catnat_step7_features.csv")

# Colonnes utiles 
cols_wanted = [
    "DisNo.",
    "Country",
    "Region",
    "Subregion",
    "Disaster Type",
    "Disaster Subtype",
    "Event Name",
    "Start Year",
    "Start Month",
    "Decennie",
    "Total Deaths",
    "Has_Deaths",
    "Magnitude",
    "Latitude",
    "Longitude",
]

# sélectionner uniquement les colonnes qui existent 
cols_existing = [c for c in cols_wanted if c in df.columns]
df_export = df[cols_existing].copy()

# Renommage  pas d'espaces, noms clairs
df_export = df_export.rename(columns={
    "DisNo.": "DisNo",
    "Disaster Type": "Disaster_Type",
    "Disaster Subtype": "Disaster_Subtype",
    "Event Name": "Event_Name",
    "Start Year": "Start_Year",
    "Start Month": "Start_Month",
    "Total Deaths": "Total_Deaths",
})

print("\n--- Vérification finale info() ---")
df_export.info()

print("\n--- Aperçu head() ---")
print(df_export.head(10))

df_export.to_csv("data/catnat_clean.csv", index=False, encoding="utf-8")
print("\n Export final : data/catnat_clean.csv")
