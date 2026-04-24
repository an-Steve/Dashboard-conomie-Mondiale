-- ① Création des tables
CREATE TABLE economies (
  id SERIAL PRIMARY KEY,
  pays VARCHAR(100),
  region VARCHAR(50),
  pib DECIMAL(15,2),
  pib_hab DECIMAL(10,2),
  croissance DECIMAL(5,2),
  chomage DECIMAL(5,2),
  inflation DECIMAL(5,2),
  idh DECIMAL(4,3),
  annee INTEGER
);

-- ② Agrégation régionale
SELECT region,
  SUM(pib) AS pib_total,
  AVG(chomage) AS chom_moy,
  AVG(inflation) AS infl_moy,
  AVG(idh) AS idh_moy
FROM economies
WHERE annee = 2024
GROUP BY region
ORDER BY pib_total DESC;