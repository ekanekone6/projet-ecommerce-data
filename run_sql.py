import sqlite3
import pandas as pd

conn = sqlite3.connect("ecommerce.db")

with open("sql/02_temps_et_livraison.sql", "r", encoding="utf-8") as f:
    requetes = f.read().split(";")

for i, req in enumerate(requetes):
    req = req.strip()
    if req:
        print(f"\n--- Résultat Requête {i+1} ---")
        df = pd.read_sql_query(req, conn)
        print(df.to_string(index=False))

conn.close()