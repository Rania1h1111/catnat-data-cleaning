import pandas as pd

df = pd.read_csv("data/catnat_clean.csv")

# Vérifier le nombre d'événements par type
print(df["Disaster_Type"].value_counts())

# Vérifier les régions distinctes
print(df["Region"].unique())

# Vérifier les décès par région
print(df.groupby("Region")["Total_Deaths"].sum())
