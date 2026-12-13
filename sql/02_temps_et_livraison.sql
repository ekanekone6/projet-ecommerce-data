-- 3. Évolution mensuelle du chiffre d'affaires et du nombre de commandes
SELECT 
    strftime('%Y-%m', o.order_purchase_timestamp) AS mois,
    COUNT(DISTINCT o.order_id) AS nb_commandes,
    ROUND(SUM(p.payment_value), 2) AS ca_mensuel
FROM olist_orders o
JOIN olist_order_payments p ON o.order_id = p.order_id
WHERE o.order_status = 'delivered'
  AND o.order_purchase_timestamp IS NOT NULL
GROUP BY mois
ORDER BY mois;

-- 4. Impact du retard de livraison sur la note moyenne des avis clients
SELECT 
    CASE 
        WHEN julianday(o.order_delivered_customer_date) > julianday(o.order_estimated_delivery_date) 
            THEN 'En retard'
        ELSE 'A l heure ou en avance'
    END AS statut_livraison,
    COUNT(*) AS nb_avis,
    ROUND(AVG(r.review_score), 2) AS note_moyenne
FROM olist_orders o
JOIN olist_order_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_estimated_delivery_date IS NOT NULL
GROUP BY statut_livraison;