#Exercici 1 - Bàsic - Taula de tensions.
#1. Implementar desar_tensions(ruta, tensions) amb csv.writer.
# - Escriu la capçalera ["sensor", "volts"] i les files rebudes.
# - Amb les dades següents, csv.reader ha de recuperar: [["sensor", "volts"], ["V1", "3.3"], ["V2", "5.0"]].
# - Una llista buida ha de produir només la capçalera.
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

llista_tensions = [("V1", 3.3), ("V2", 5.0)]
llista_buida = []

def desar_tensions(ruta, tensions):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        escriptor = csv.writer(f)
        escriptor.writerow(["sensor", "volts"])
        escriptor.writerows(tensions)

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "tensions.csv"

    desar_tensions(ruta, llista_tensions)
    with open(ruta, "r", newline="", encoding="utf-8") as f:
        print(list(csv.reader(f)))

    desar_tensions(ruta, llista_buida)
    with open(ruta, "r", newline="", encoding="utf-8") as f:
        print(list(csv.reader(f)))


#Exercici 2 - Intermedi - Anada i tornada.
#1. Implementar desar_lectures(ruta, lectures) i recuperar_lectures(ruta).
# - Fer servir DictWriter/DictReader i la capçalera sensor,valor,unitat.
# - Les entrades són diccionaris vàlids i els valors recuperats han de ser float.
# - La llista següent s'ha de recuperar igual, incloent-hi la coma del nom.
# - Una llista buida s'ha de recuperar com [], amb capçalera al fitxer.
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

lectures_amb_coma = [
    {"sensor": "Sala, nord", "valor": 19.5, "unitat": "°C"},
]
capçalera = ["sensor", "valor", "unitat"]
llista_buida = []

def desar_lectures(ruta, lectures):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        escriptor = csv.DictWriter(f, fieldnames = capçalera)
        escriptor.writeheader()
        escriptor.writerows(lectures)

def recuperar_lectures(ruta):
    with open(ruta, "r", newline="", encoding="utf-8") as f:
        lectures = list(csv.DictReader(f))
        for lectura in lectures:
            lectura["valor"] = float(lectura["valor"])
        return lectures

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "lectures.csv"

    desar_lectures(ruta, lectures_amb_coma)
    print(recuperar_lectures(ruta))

    desar_lectures(ruta, llista_buida)
    print(recuperar_lectures(ruta))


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


#Exercici 4 - Repte opcional - Capçalera incorrecta.
#1. Implementar llegir_amb_capcalera_validada(ruta).
# - Exigeix exactament sensor,valor,unitat en aquest ordre.
# - Si falta la capçalera o és diferent, genera ValueError.
# - Amb capçalera correcta, retorna una llista de diccionaris amb valor float.
# - Per simplificar, les files posteriors a la capçalera són completes i vàlides.
# - Entrada "nom,valor\nT1,20\n" genera ValueError.
# - Entrada "sensor,valor,unitat\n" retorna []. Fitxer buit genera ValueError.
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

lectures = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T2", "valor": 25.0, "unitat": "°C"},
    {"sensor": "T3", "valor": 26.0, "unitat": "°C"},
]
capçalera_incorrecta = "nom,valor\nT1,20\n" 
capçalera_correcta = ["sensor", "valor", "unitat"]
llista_buida = []

def llegir_amb_capçalera_validada(ruta):
    with open(ruta, "r", newline="", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        if lector.fieldnames != capçalera_correcta:
            raise ValueError("Capçalera Incorrecta")
        lectures = list(lector)
        for lectura in lectures:
            lectura["valor"] = float(lectura["valor"])
        return lectures

def desar_lectures(ruta, lectures):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        escriptor = csv.DictWriter(f, fieldnames = capçalera_correcta)
        escriptor.writeheader()
        escriptor.writerows(lectures)

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "lectures.csv"

    desar_lectures(ruta, lectures)
    print(llegir_amb_capçalera_validada(ruta))

    desar_lectures(ruta, llista_buida)
    print(llegir_amb_capçalera_validada(ruta))

    ruta.write_text(capçalera_incorrecta, encoding="utf-8")
    try:
        print(llegir_amb_capçalera_validada(ruta))
    except ValueError as error:
        print(error)

    ruta.write_text("", encoding="utf-8")
    try:
        print(llegir_amb_capçalera_validada(ruta))
    except ValueError as error:
        print(error)