
# abrir un fichero y mostrar lineas que contengan la palabra ERROR y la fecha de hoy y guardarlas en fichero error_log.txt 
with open( "home/fernandodomin.ruiz/python/ficheros/syslog", "r") as file_lectura:
    with open("home/fernandodomin.ruiz/python/ficheros/error_log.txt", "w") as file_escritura:
        for linea in file_lectura:
            if "ERROR" in linea:
                file_escritura.write(linea)