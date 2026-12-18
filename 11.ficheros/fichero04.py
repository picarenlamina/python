
# abrir un fichero y mostrar lineas que contengan la palabra ERROR y la fecha de hoy
from datetime import datetime

# Obtenemos la fecha de hoy en formato "2026-12-17"
hoy = datetime.now().strftime("%Y-%m-%d")

with open("/home/fernandodomin.ruiz/python/ficheros/syslog", "r") as file:
    for linea in file:
        if linea.startswith(hoy) and "ERROR" in linea:
            print(linea.strip())