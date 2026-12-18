
# lectura de un fichero y mostrar lineas que contengan la palabra ERROR


with open("/home/fernandodomin.ruiz/python/ficheros/syslog", "r") as file:
    for linea in file:
       if "ERROR" in linea:
           print(linea)