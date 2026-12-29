#Exercici 1 - Bàsic - Construcció i instàncies.
#1. Definir Sensor amb __init__(nom, unitat) i els atributs nom, unitat i
#   lectures, una llista buida pròpia de cada instància.
#2. Crear Sensor("T1", "°C") i Sensor("H1", "%").
#3. Mostrar nom, unitat i lectures de cadascun.
# - Sortides esperades amb print(nom, unitat, lectures): T1 °C [], H1 % []
from math import isfinite

class Sensor:

    def __init__(self, nom, unitat):
        self.nom = nom
        self.unitat = unitat
        self.lectures = []

sensor1 = Sensor("T1", "°C")
sensor2 = Sensor("H1", "%")

print(sensor1.nom, sensor1.unitat, sensor1.lectures)
print(sensor2.nom, sensor2.unitat, sensor2.lectures)


#Exercici 2 - Bàsic - Registrar i validar.
#1. Afegir registrar(self, valor). 
# - Accepta int i float finits, rebutja bool, textos,
#   nan i infinits amb ValueError abans d'afegir a lectures.
# - Per a T1 registra 20.0 i 24.0. 
# - Per a H1 registra 55.0.
# - Sortides esperades dels historials de lectures: [20.0, 24.0], [55.0].
#2. Intentar registrar "error", True i float("inf") a T1 i captura cada error.
# - Sortida esperada per cada intent rebutjat: Lectura rebutjada.
# - Després dels intents, l'històric de T1 ha de continuar sent [20.0, 24.0].
# - Cas límit: 0 és vàlid i float("nan") ha de provocar ValueError.
from math import isfinite

class Sensor:

    def __init__(self, nom, unitat):
        self.nom = nom
        self.unitat = unitat
        self.lectures = []

    def registrar(self, valor):
        if isinstance(valor, bool) or isinstance(valor, str):
            raise ValueError("La lectura ha de ser un número")   # no es veurá la línia perque será substituïda per "LECTURA REBUTJADA".
        if isinstance(valor, float) and not isfinite(valor):
            raise ValueError("La lectura ha de ser finita")      # tampoc es veurá aquesta línia.
        self.lectures.append(valor)

sensor_T1 = Sensor("T1", "°C")
sensor_H1 = Sensor("H1", "%")
casos_no_valids = ["error", True, float("inf")]

sensor_T1.registrar(20.0)
sensor_T1.registrar(24.0)
sensor_H1.registrar(55.0)

print(sensor_T1.lectures)
print(sensor_H1.lectures)

for valor_invalid in casos_no_valids:
    try:
        sensor_T1.registrar(valor_invalid)
    except ValueError:
        print("LECTURA REBUTJADA")

print(sensor_T1.lectures)

sensor_T1.registrar(0)
print(sensor_T1.lectures)


#Exercici 3 - Intermedi - Consultar l'estat.
#1. Afegir ultima_lectura() i mitjana(). 
# - Retornen None si no hi ha lectures.
# - Amb les lectures de T1 de l'exercici 2, les consultes retornen 24.0 i 22.0.
#2. Crear V1 amb unitat V. 
# - Abans de registrar res, les dues retornen None.
#3. Registrar 0 a V1. 
# - Ara les consultes han de retornar 0 i 0.0.
#4. Mostrar els sis resultats, cadascun en una línia.
# - Sortides esperades: 24.0, 22.0, None, None, 0, 0.0 en aquest ordre.
# - Cas límit: Una lectura única té com a mitjana el seu propi valor.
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
        return self.lectures[-1]          # Es retornen les lectures en ordre invers.

    def mitjana(self):
        if not self.lectures:
            return None
        return sum(self.lectures) / len(self.lectures)
    
sensor_T1 = Sensor("T1", "°C")
sensor_V1 = Sensor("V1", "V")

sensor_T1.registrar(20.0)
sensor_T1.registrar(24.0)
print(sensor_T1.ultima_lectura())
print(sensor_T1.mitjana())

print(sensor_V1.ultima_lectura())
print(sensor_V1.mitjana())

sensor_V1.registrar(0)
print(sensor_V1.ultima_lectura())
print(sensor_V1.mitjana())


# Exercici 4 - Repte opcional - Comptar superacions
# Afegeix comptar_superiors(llindar) a Sensor.
# Rep un llindar numèric finit i retorna quantes lectures són estrictament
# superiors al llindar. No modifiquis l'històric.
# Amb lectures [20.0, 24.0, 24.0, 30.0] i llindar 24.0, retorna 1.
# Amb el mateix històric i llindar 19.0, retorna 4.
# Amb un sensor buit retorna 0. Mostra els tres recomptes.
# Sortida esperada. 1, 4, 0 en aquest ordre.
# Cas límit. Les lectures iguals al llindar no compten com a superacions.