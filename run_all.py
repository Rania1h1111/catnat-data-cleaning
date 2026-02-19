import subprocess
import sys

scripts = [
    "steps/exo1.py",
    "steps/exo2.py",
    "steps/exo3.py",
    "steps/exo4.py",
    "steps/exo5.py",
    "steps/exo6.py",
    "steps/exo7.py",
    "steps/exo8.py",
]

for s in scripts:
    result = subprocess.run([sys.executable, s], check=False)

    # stopper si une étape plante, pour éviter un export final incorrect
    if result.returncode != 0:
        print(f"\n Erreur dans {s}. Pipeline interrompu.")
        break
else:
    print("\n Pipeline terminé. Fichier final : data/catnat_clean.csv")
