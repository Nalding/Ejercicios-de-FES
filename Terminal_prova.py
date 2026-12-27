#Exercici 3 - Intermedi - Detectar JSON malmès.
#Implementar carregar_o_informar(ruta). 
# - Retorna les dades si json.load té èxit.
# - Si el fitxer falta, imprimeix "Fitxer absent" i retorna None.
# - Si el JSON és invàlid, imprimeix "JSON invàlid" i retorna None.
# - Casos de prova, fitxer absent, text '{"actiu":' i text '{"actiu": true}'.
# - L'últim cas retorna {"actiu": True}. Un JSON null retorna None sense avís.
import json
from pathlib import Path
from tempfile import TemporaryDirectory

def desar_configuracio(ruta, configuracio):
    with open (ruta, "w", encoding="utf-8") as fitxer:
        json.dump(configuracio, fitxer, ensure_ascii=False, indent=2)

def llegir_configuracio(ruta):
    with open (ruta, "r", encoding="utf-8") as fitxer:
        return json.load(fitxer)

def mitjana_historic(ruta):
    lectures = llegir_configuracio(ruta)
    if not lectures:
        return None
    suma = 0
    for lectura in lectures:
        suma += lectura["valor"]
    return suma / len(lectures)

def carregar_o_informar(ruta):
    try:
        return llegir_configuracio(ruta)
    except FileNotFoundError:
        print("Fitxer Absent!!!")
    except json.JSONDecodeError:
        print("JSON Invàlid!!!")
    return None

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "dades.json"
    text_incomplet = '{"actiu":'
    text_valid = '{"actiu": true}'

    ruta.unlink(missing_ok=True)
    print(carregar_o_informar(ruta))

    ruta.write_text('{"actiu":', encoding="utf-8")
    print(carregar_o_informar(ruta))

    ruta.write_text('{"actiu": true}', encoding="utf-8")
    print(carregar_o_informar(ruta))

    ruta.write_text("null", encoding="utf-8")
    print(carregar_o_informar(ruta))

    



