import pandas as pd
from ydata_profiling import ProfileReport   # version moderne

# Chargement du dataset
df = pd.read_csv("data/catnat_dirty.csv")

# Génération du rapport automatique
profile = ProfileReport(df, title="Rapport de qualité")

# Export en HTML
profile.to_file("rapport_qualite.html")

print("Rapport généré : rapport_qualite.html")
