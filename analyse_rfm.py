import sqlite3
import pandas as pd

conn = sqlite3.connect("ecommerce.db")

query = """
SELECT 
    c.customer_unique_id,
    MAX(o.order_purchase_timestamp) AS derniere_commande,
    COUNT(DISTINCT o.order_id) AS frequence,
    ROUND(SUM(p.payment_value), 2) AS montant
FROM olist_orders o
JOIN olist_customers c ON o.customer_id = c.customer_id
JOIN olist_order_payments p ON o.order_id = p.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id
"""

rfm = pd.read_sql_query(query, conn)
conn.close()

rfm["derniere_commande"] = pd.to_datetime(rfm["derniere_commande"])
date_reference = rfm["derniere_commande"].max() + pd.Timedelta(days=1)
rfm["recence_jours"] = (date_reference - rfm["derniere_commande"]).dt.days

print("Aperçu RFM :")
print(rfm[["customer_unique_id", "recence_jours", "frequence", "montant"]].head())

print("\nPart des clients ayant commandé plus d'une fois :")
pct_fideles = (rfm["frequence"] > 1).mean() * 100
print(f"{pct_fideles:.2f}%")