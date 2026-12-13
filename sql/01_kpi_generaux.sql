-- 1. Chiffre d'affaires total, nombre de commandes et panier moyen
SELECT 
    COUNT(DISTINCT o.order_id) AS total_commandes,
    ROUND(SUM(p.payment_value), 2) AS chiffre_affaires_total,
    ROUND(SUM(p.payment_value) / COUNT(DISTINCT o.order_id), 2) AS panier_moyen
FROM olist_orders o
JOIN olist_order_payments p ON o.order_id = p.order_id
WHERE o.order_status = 'delivered';

-- 2. Top 5 des catégories de produits par chiffre d'affaires
SELECT 
    COALESCE(t.product_category_name_english, pr.product_category_name, 'Inconnu') AS categorie,
    COUNT(DISTINCT oi.order_id) AS nb_commandes,
    ROUND(SUM(oi.price), 2) AS ca_categorie
FROM olist_order_items oi
JOIN olist_orders o ON oi.order_id = o.order_id
JOIN olist_products pr ON oi.product_id = pr.product_id
LEFT JOIN product_category_name_translation t 
    ON pr.product_category_name = t.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY categorie
ORDER BY ca_categorie DESC
LIMIT 5;