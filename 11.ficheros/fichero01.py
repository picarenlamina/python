#creacion fichero lectura y añadir contenido
with open("/home/fernandodomin.ruiz/python/ficheros/hello.txt", "w") as file:
    file.write("Hello, Python Files!")
    file.write("\nFile operations are awesome!")


with open("/home/fernandodomin.ruiz/python/ficheros/hello.txt", "r") as file:
    for linea in file:
        print(linea.strip())

with open("/home/fernandodomin.ruiz/python/ficheros/hello.txt", "a") as file:
    file.write("Hello, Python Files!")
    file.write("\nFile operations are awesome!")


with open("/home/fernandodomin.ruiz/python/ficheros/hello.txt", "r") as file:
    for linea in file:
        print(linea.strip())