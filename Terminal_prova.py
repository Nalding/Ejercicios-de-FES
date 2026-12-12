#Exercici 3 - Bàsic - Selecció per llindar.
#1. Implementa sensors_en_alerta(ruta, llindar) amb csv.DictReader.
# - El CSV d'entrada té la capçalera sensor,valor,unitat i valors finits vàlids.
# - Retorna els noms amb valor >= llindar, conservant l'ordre del fitxer.
# - Amb les lectures següents i llindar 25.0 s'espera ["T2", "T3"].
# - Amb només capçalera s'espera []. El valor igual al llindar s'inclou.

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

lectures = [
{"sensor": "T1", "valor": 20.0, "unitat": "°C"},
{"sensor": "T2", "valor": 25.0, "unitat": "°C"},
{"sensor": "T3", "valor": 26.0, "unitat": "°C"},
]
capçalera = ["sensor", "valor", "unitat"]
llista_buida = []
llindar = 25.0

def sensors_en_alerta(ruta, llindar):
    noms = []
    with open(ruta, "r", newline="", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            if float(fila["valor"]) >= llindar:
                noms.append(fila["sensor"])
        return noms

def desar_lectures(ruta, lectures):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        escriptor = csv.DictWriter(f, fieldnames = capçalera)
        escriptor.writeheader()
        escriptor.writerows(lectures)

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "lectures.csv"

    desar_lectures(ruta, lectures)
    print(sensors_en_alerta(ruta, llindar))

    desar_lectures(ruta, llista_buida)
    print(sensors_en_alerta(ruta, llindar))





    
    



