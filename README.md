# Analyse E-Commerce Brésilien (Olist) — SQL & Python

Projet d'analyse de données e-commerce réalisé sur le jeu de données public **Brazilian E-Commerce Public Dataset by Olist** (~100 000 commandes). L'objectif est d'extraire des indicateurs clés de performance (KPI), d'évaluer l'impact de la logistique sur la satisfaction client et d'explorer le comportement d'achat via une segmentation RFM.

## Stack technique
- **Base de données :** SQLite (`ecommerce.db`)
- **Langage & analyse :** Python, `pandas`, `matplotlib`
- **Requêtes :** SQL (`JOIN`, agrégations, fonctions de dates `strftime` / `julianday`, `CASE WHEN`)

## Principaux résultats
- **Volume & chiffre d'affaires (commandes livrées) :** **96 477 commandes** livrées, pour un chiffre d'affaires total d'environ **15,42 M** et un panier moyen d'environ **159,86**.
- **Top 5 catégories par chiffre d'affaires :** *health_beauty*, *watches_gifts*, *bed_bath_table*, *sports_leisure* et *computers_accessories*.
- **Impact du retard de livraison :** la note moyenne passe de **4,29 / 5** (livraison à l'heure ou en avance, 88 653 avis) à **2,57 / 5** (livraison en retard, 7 700 avis).
- **Rétention client (RFM) :** seulement **3,00 %** des clients uniques ont passé plus d'une commande, mettant en évidence un fort enjeu de fidélisation.

## Visualisation
![Impact du retard de livraison sur la satisfaction client](impact_livraison.png)

## Structure du projet
- `import_db.py` : chargement des fichiers CSV (`data/*.csv`) vers la base SQLite `ecommerce.db`.
- `sql/01_kpi_generaux.sql` : KPI globaux (commandes, CA, panier moyen) et top 5 des catégories.
- `sql/02_temps_et_livraison.sql` : évolution mensuelle des ventes et impact des retards de livraison sur les notes.
- `run_sql.py` : exécution des scripts SQL et affichage des résultats dans le terminal.
- `analyse_rfm.py` : calcul de la récence, de la fréquence et du montant par client unique.
- `graphique_livraison.py` : génération du graphique `impact_livraison.png`.