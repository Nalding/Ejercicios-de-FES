# Exercici 2 - Bàsic - Selecció per llindar
# Implementa sensors_en_alerta(ruta, llindar) amb csv.DictReader.
# El CSV d'entrada té la capçalera sensor,valor,unitat i valors finits vàlids.
# Retorna els noms amb valor >= llindar, conservant l'ordre del fitxer.
# Amb les lectures següents i llindar 25.0 s'espera ["T2", "T3"].
# Amb només capçalera s'espera []. El valor igual al llindar s'inclou.
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

lectures = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T2", "valor": 25.0, "unitat": "°C"},
    {"sensor": "T3", "valor": 26.0, "unitat": "°C"},
]
llindar = 25.0

def sensors_en_alerta(ruta, llindar):
    noms = []
    with open(ruta, "r", nweline="", encoding="utf-8") as f1:
        lector = csv.DictReader(f1)
        for fila in lector:
            if fila["valor"] >= llindar:
                noms.append(fila["sensor"])
    return noms

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "sensors.csv"

    print(sensors_en_alerta(ruta, llindar))


    



