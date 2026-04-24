<div align="center">

#  Dashboard Économie Mondiale

**Tableau de bord interactif des indicateurs macroéconomiques mondiaux**


[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Chart.js](https://img.shields.io/badge/Chart.js-4.4-FF6384?style=flat-square&logo=chartdotjs&logoColor=white)](https://www.chartjs.org/)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)](https://developer.mozilla.org/fr/docs/Web/HTML)
[![License](https://img.shields.io/badge/Licence-MIT-green?style=flat-square)](LICENSE)

<br/>

<img width="1432" height="860" alt="image" src="https://github.com/user-attachments/assets/5a4d8fa8-efd2-4976-a4cc-23407e67345b" />


> Projet en deux parties : une **interface web interactive** (HTML/CSS/JS) et un **pipeline de données**
 (Python + SQLite + Pandas + Matplotlib).
> 20 pays · 4 régions · séries historiques 2000–2024.

</div>

---
##  Démo en direct

👉 **[Cliquez ici pour voir le Dashboard en ligne](https://an-steve.github.io/Dashboard-Economie-Mondiale/)**

---
##  Fonctionnalités

### Interface web (`dashboard.html`)
-  **Filtrage par région** — Toutes / Europe / Asie / Amériques / Afrique
-  **4 KPI dynamiques** — PIB, chômage, inflation, commerce mondial
-  **4 onglets interactifs** :
  - *Vue générale* — barres régionales, camembert sectoriel, classement top 10
  - *Évolution* — courbes historiques PIB 2000–2024, macro-indicateurs
  - *Comparaison* — chômage/inflation par région, scatter PIB/hab vs IDH
  - *Code SQL/Python* — requêtes et pipeline mis en avant
-  **Dark mode** automatique (CSS `prefers-color-scheme`)
-  **Zéro dépendance** — une seule ouverture de fichier dans le navigateur

### Pipeline Python (`setup_database.py` + `analyse.py`)
-  **Base SQLite** avec 4 tables relationnelles
-  **5 requêtes SQL** via `pandas.read_sql_query()`
-  **Corrélation de Pearson** PIB/habitant ~ IDH (r = 0.747)
-  **Export PNG** — 4 graphiques Matplotlib en une figure

---

##  Structure du projet

```
dashboard-economie-mondiale/
│
├── dashboard.html            ← Interface web (ouvrir dans un navigateur)
│
├── setup_database.py         ← Création & peuplement de la base SQLite
├── analyse.py                ← Requêtes SQL, analyses Pandas, graphiques
│
├── economie_mondiale.db      ← Généré par setup_database.py
├── dashboard_economie.png    ← Généré par analyse.py
│
└── README.md
```

---

##  Démarrage rapide

### Option A — Interface web (aucune installation)

```bash
# Cloner le dépôt
git clone https://github.com/votre-username/dashboard-economie-mondiale.git
cd dashboard-economie-mondiale

# Ouvrir dans le navigateur
open dashboard.html          # macOS
xdg-open dashboard.html      # Linux
start dashboard.html         # Windows
```

>  Une connexion internet est requise pour charger Chart.js via CDN.

---

### Option B — Pipeline Python + SQLite

#### 1. Prérequis

```bash
python --version    # Python 3.8 ou supérieur requis
```

#### 2. Installation des dépendances

```bash
pip install pandas matplotlib numpy
```

> `sqlite3` est inclus dans la bibliothèque standard Python — aucun serveur de base de données requis.

#### 3. Créer la base de données

```bash
python setup_database.py
```

Résultat attendu :
```
[✓] Base créée : economie_mondiale.db
[✓] Tables créées.
[✓] 20 pays insérés · 15 secteurs · 45 données historiques
```

#### 4. Lancer les analyses

```bash
python analyse.py
```

Résultat attendu :
```
[✓] Données chargées depuis SQLite
[→] Corrélation PIB/hab ~ IDH (Pearson r) : 0.747
[✓] Graphique exporté → dashboard_economie.png

═══════════════════════════════════════════════
  RAPPORT ÉCONOMIE MONDIALE 2024
═══════════════════════════════════════════════
  PIB mondial total  : 78T$
  Chômage moyen      : 6.9%
  Inflation moyenne  : 18.0%
  IDH moyen          : 0.799
  Top 3 croissance   : Inde +7.8% · Éthiopie +7.6% · Égypte +5.5%
```

---

##  Schéma SQL

```sql
-- Données économiques 2024 (20 pays)
CREATE TABLE economies (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    pays        TEXT    NOT NULL,
    region      TEXT    NOT NULL,   -- europe | asie | ameriques | afrique
    pib         REAL    NOT NULL,   -- milliards USD
    pib_hab     REAL    NOT NULL,   -- USD / habitant
    croissance  REAL,               -- % annuel
    chomage     REAL,               -- % population active
    inflation   REAL,               -- % annuel
    idh         REAL,               -- Indice de Développement Humain (0–1)
    annee       INTEGER DEFAULT 2024
);

-- Répartition sectorielle par région
CREATE TABLE secteurs (
    region      TEXT,
    secteur     TEXT,               -- Services | Industrie | Agriculture
    part_pib    REAL                -- % du PIB
);

-- Séries historiques PIB (2000–2024)
CREATE TABLE pib_historique (
    annee   INTEGER,
    region  TEXT,
    pib     REAL                    -- trillions USD
);

-- Macro-indicateurs historiques
CREATE TABLE indicateurs_historiques (
    annee     INTEGER,
    chomage   REAL,
    inflation REAL
);
```

### Exemple de requête

```sql
-- Agrégation régionale
SELECT
    region,
    SUM(pib)           AS pib_total,
    AVG(chomage)       AS chom_moy,
    AVG(inflation)     AS infl_moy,
    AVG(idh)           AS idh_moy,
    COUNT(*)           AS nb_pays
FROM economies
WHERE annee = 2024
GROUP BY region
ORDER BY pib_total DESC;
```

---

##  Stack technique

| Couche          | Technologie              | Rôle                              |
|-----------------|--------------------------|-----------------------------------|
| Base de données | SQLite 3 (`sqlite3`)     | Stockage structuré, requêtes SQL  |
| Manipulation    | Pandas 2.x               | `read_sql_query()`, agrégations   |
| Calcul          | NumPy                    | Corrélation de Pearson, régression|
| Visualisation   | Matplotlib               | Export PNG 4 panneaux             |
| Interface web   | HTML5 / CSS3 / JS        | Dashboard interactif              |
| Graphiques web  | Chart.js 4.4             | Bar, Doughnut, Line, Scatter      |

---

##  Données couvertes

| Indicateur         | Détail                                                    |
|--------------------|-----------------------------------------------------------|
| Pays               | 20 pays répartis sur 4 régions                            |
| Période historique | 2000 – 2024 (9 points temporels)                          |
| Indicateurs        | PIB, PIB/hab, chômage, inflation, IDH, croissance         |
| Secteurs           | Services / Industrie / Agriculture par région             |

**Pays couverts :** États-Unis, Chine, Allemagne, Japon, Inde, Royaume-Uni, France, Brésil, Canada, Italie, Corée du Sud, Mexique, Turquie, Arabie Saoudite, Argentine, Pologne, Nigeria, Afrique du Sud, Éthiopie, Égypte.

>  Les données sont **illustratives** — inspirées d'ordres de grandeur réels mais non certifiées pour un usage  personelle.
> Sources de référence : FMI, Banque Mondiale, OCDE, Our World in Data (2024).

---

##  Contribution

Les contributions sont les bienvenues !

```bash
# Forker le dépôt, puis :
git checkout -b feature/nouvelle-fonctionnalite
git commit -m "feat: description de la modification"
git push origin feature/nouvelle-fonctionnalite
# Ouvrir une Pull Request
```

---

##  Licence

Ce projet est distribué sous licence **MIT** — libre d'utilisation, modification et distribution.

---

<div align="center">
  Réalisé par ANTON NELCON Steve
</div>
