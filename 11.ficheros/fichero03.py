


with open("/home/fernandodomin.ruiz/python/ficheros/syslog", "r") as file:
    for linea in file:
       if "ERROR" in linea:
           print(linea)