import sqlite3, pandas as pd, numpy as np

# Connexion
conn = sqlite3.connect('economie_mondiale.db')
cursor = conn.cursor()

# Lecture + agrégation
df = pd.read_sql_query("""
  SELECT region, SUM(pib) AS pib_total,
  AVG(chomage) AS chom_moy, AVG(inflation) AS infl_moy
  FROM economies WHERE annee = 2024
  GROUP BY region ORDER BY pib_total DESC
""", conn)

# Corrélation Pearson PIB/hab ~ IDH
df2 = pd.read_sql_query("SELECT pib_hab, idh FROM economies WHERE annee=2024", conn)
corr = np.corrcoef(df2['pib_hab'], df2['idh'])[0,1]
print(f"r = {corr:.3f}")

conn.close() 