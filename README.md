# TP2 — Data Cleaning CatNat 

## Objectif
Nettoyer `catnat_dirty.csv` pour produire `catnat_clean.csv` prêt à être analysé dans Tableau, en suivant 8 exercices :
1) Exploration
2) Doublons
3) Types (Start Year)
4) Valeurs manquantes
5) Outliers
6) Nettoyage texte
7) Nouvelles colonnes
8) Export final

## Structure
Tp2/
data/catnat_dirty.csv
steps/exo1.py ... exo8.py
run_all.py
profiling.py
requirements.txt



## Installation (VS Code)
### 1) Créer un environnement virtuel
Windows PowerShell :
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
2) Installer les dépendances
bash
Copier le code
pip install -r requirements.txt
Exécuter le pipeline complet
bash
Copier le code
python run_all.py
Le fichier final sera :

data/catnat_clean.csv

Exécuter un seul exercice
Exemple (Exercice 3) :

bash
Copier le code
python steps/ex3_types.py
Générer un rapport de qualité (profiling)
bash
Copier le code
python profiling.py
Cela génère :

rapport_qualite.html (à ouvrir dans un navigateur)