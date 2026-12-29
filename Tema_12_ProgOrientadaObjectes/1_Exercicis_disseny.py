#Exercici 1 - Bàsic - Organitzar sensors.
#1. Dissenyar SistemaMonitoratge amb un diccionari sensors inicialment buit.
#2. Implementar afegir_sensor(self, sensor), amb el nom del sensor com a clau.
# - Si el nom ja existeix, llança ValueError i conserva el sensor original.
#3. Afegir Sensor("T1", "°C") i Sensor("H1", "%").
#4. Mostrar list(sistema.sensors). 
# - Sortida esperada. ['T1', 'H1']
#5. Intentar afegir un segon T1, captura ValueError i mostra "Nom duplicat".
# - Cas límit: El sistema acabat de crear té zero sensors.
from math import isfinite

class Sensor:

    def __init__(self, nom, unitat):
        self.nom = nom
        self.unitat = unitat
        self.lectures = []

    def registrar(self, valor):
        if isinstance(valor, bool) or isinstance(valor, str):
            raise ValueError("La lectura ha de ser un número")   # No es veurá la línia perque será substituïda per "LECTURA REBUTJADA".
        if isinstance(valor, float) and not isfinite(valor):
            raise ValueError("La lectura ha de ser finita")      # Tampoc es veurá aquesta línia.
        self.lectures.append(valor)
    
    def ultima_lectura(self):
        if not self.lectures:
            return None
        return self.lectures[-1] 

class SistemaMonitoratge:
    
    def __init__(self):
        self.sensors = {}

    def afegir_sensor(self, sensor):
        if sensor.nom in self.sensors:
            raise ValueError("Aquest nom ja existeix")
        self.sensors[sensor.nom] = sensor

sistema = SistemaMonitoratge()
sensor_T1 = Sensor("T1", "°C")
sensor_H1 = Sensor("H1", "%")

sistema.afegir_sensor(sensor_T1)
sistema.afegir_sensor(sensor_H1)
print(list(sistema.sensors))

try:
    sistema.afegir_sensor(Sensor("T1", "°C"))
except ValueError:
    print("Aquest nom ja existeix")


# Exercici 2 - Bàsic - Delegar el registre
# Afegeix registrar(nom, valor), que busca el sensor i crida el seu registrar.
# Si el nom és desconegut, llança ValueError sense crear cap sensor.
# Registra 20.0 i 24.0 a T1, i 50.0 a H1.
# Mostra les últimes lectures. Sortides esperades. 24.0 i 50.0
# Intenta registrar 3.3 a V1 i "error" a T1, captura cada ValueError i
# mostra Registre rebutjat per cada intent. T1 ha de conservar 24.0.
# Cas límit. La validació numèrica es delega al Sensor corresponent.


# Exercici 3 - Intermedi - Produir un resum
# Afegeix resum(). Retorna una llista de diccionaris amb les claus sensor,
# unitat i valor. valor és l'última lectura o None si l'històric és buit.
# Conserva l'ordre d'incorporació dels sensors.
# En un sistema nou, afegeix T1 en °C i H1 en %, i registra 22.5 a T1.
# Sortida esperada
# [{'sensor': 'T1', 'unitat': '°C', 'valor': 22.5},
#  {'sensor': 'H1', 'unitat': '%', 'valor': None}]
# Cas límit. El resum d'un sistema sense sensors és [].
# Dibuixa també les dues classes i una associació amb 0..* al costat Sensor.
# Explica que un sistema pot contenir zero o diversos sensors.


# Exercici 4 - Repte opcional - Seleccionar alarmes
# Afegeix alarmes(unitat, llindar). Retorna els noms dels sensors de la unitat
# indicada amb última lectura estrictament superior al llindar.
# Ignora els sensors sense lectures i conserva l'ordre d'incorporació.
# Dades. T1 (°C, 28.0), T2 (°C, 25.0), H1 (%, 70.0) i T3 (°C, sense lectures).
# alarmes("°C", 25.0) retorna ['T1'].
# alarmes("V", 3.0) retorna []. En un sistema buit també retorna [].
# Cas límit. Una lectura igual al llindar no genera alarma.
# Raona per què comparem només mesures amb la mateixa unitat.