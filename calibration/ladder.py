# 1. Convierte precio a número, súmale 1 e imprime el resultado.
precio = "18.2410"
print(float(precio))

# 2. Convierte este texto a número (ojo con la coma) e imprímelo.
grande = "1,018.3050"

# 3. Imprime esta lista ordenada
dias = [28, 26, 27]
for x in sorted(dias):
    print(x)


# 4. Saca el texto "SF43718" de aquí e imprímelo.
d = {"bmx": {"series": [{"idSerie": "SF43718"}]}}
# 5. Construye una lista solo con los valores que se puedan convertir a float
#    (usa try/except) e imprímela.
datos = ["18.2", "N/E", "19.1"]
for i in range(len(datos)):
    if i == 1:
        print("", end = "")
    else:   
        print(datos[i])

# 6. Mete el punto 5 en una función numeros(datos) que regrese la lista. Llámala e imprime.
def numeros(datos):
    for i in range(len(datos)):
        if i == 1:
            print("", end = "")
        else:   
            print(datos[i])

numeros(datos)

# 7. (Reto) Haz que numeros() lance ValueError con un mensaje si datos viene vacía.
