
# Actualizar el puerto SSH en el archivo de configuración sshd_config
ruta_conf = "/home/fernandodomin.ruiz/python/ficheros/sshd_config"
nuevo_puerto = input("dame numero de puerto")

# 1. Leemos todas las líneas del fichero y las guardamos en una lista
with open(ruta_conf, "r") as file:
    lineas = file.readlines()

# Abrimos el mismo fichero en modo escritura ("w") para actualizarlo
with open(ruta_conf, "w") as file:
    puerto_cambiado = False

    for linea in lineas:
        # Quitamos espacios al inicio para detectar tanto "Port 22" como "#Port 22"
        linea_limpia = linea.lstrip()

        if linea_limpia.startswith("Port "):
            file.write(f"Port {nuevo_puerto}\n")
            puerto_cambiado = True
        elif linea_limpia.startswith("#Port "):
            file.write(f"Port {nuevo_puerto}\n")
            puerto_cambiado = True
        else:
            file.write(linea)

    # 3. Si la directiva Port no existía en el archivo, la añadimos al final
    if not puerto_cambiado:
        file.write(f"\nPort {nuevo_puerto}\n")

print(f"Puerto SSH actualizado correctamente al {nuevo_puerto}")
