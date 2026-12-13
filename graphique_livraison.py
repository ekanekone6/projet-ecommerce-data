import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("ecommerce.db")

query = """
SELECT 
    CASE 
        WHEN julianday(o.order_delivered_customer_date) > julianday(o.order_estimated_delivery_date) 
            THEN 'En retard'
        ELSE 'À l''heure / En avance'
    END AS statut_livraison,
    ROUND(AVG(r.review_score), 2) AS note_moyenne
FROM olist_orders o
JOIN olist_order_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_estimated_delivery_date IS NOT NULL
GROUP BY statut_livraison
"""

df = pd.read_sql_query(query, conn)
conn.close()

plt.figure(figsize=(7, 4.5))
barres = plt.bar(df["statut_livraison"], df["note_moyenne"], color=["#2ecc71", "#e74c3c"], width=0.5)
plt.ylim(0, 5.2)
plt.ylabel("Note moyenne sur 5")
plt.title("Impact du retard de livraison sur la satisfaction client")

for barre in barres:
    hauteur = barre.get_height()
    plt.text(barre.get_x() + barre.get_width()/2, hauteur + 0.1, f"{hauteur:.2f}/5", ha="center", fontweight="bold")

plt.tight_layout()
plt.savefig("impact_livraison.png", dpi=150)
print("Graphique enregistré sous impact_livraison.png !")