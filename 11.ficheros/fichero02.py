


with open("/home/fernandodomin.ruiz/python/ficheros/syslog", "r") as file:
    for linea in file:
        print(linea.strip())