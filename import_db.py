import sqlite3
import pandas as pd
import glob
import os

# Connexion (crée le fichier ecommerce.db automatiquement)
conn = sqlite3.connect("ecommerce.db")

# Parcours de tous les fichiers CSV dans le dossier data/
for fichier in glob.glob("data/*.csv"):
    nom_table = os.path.basename(fichier).replace(".csv", "").replace("_dataset", "")
    df = pd.read_csv(fichier)
    df.to_sql(nom_table, conn, if_exists="replace", index=False)
    print(f"Table créée : {nom_table} ({len(df)} lignes)")

conn.close()
print("Importation terminée !")