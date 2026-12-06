import numpy as np
import matplotlib.pyplot as plt

# 1. Leer el archivo con NumPy
equipos = np.loadtxt("equiposChampions.csv", delimiter=",", skiprows=1,
                     usecols=0, dtype=str)
datos = np.loadtxt("equiposChampions.csv", delimiter=",", skiprows=1,
                   usecols=(2, 3, 4, 5, 6))


ganados = datos[:, 0]
empatados = datos[:, 1]
perdidos = datos[:, 2]
goles_favor = datos[:, 3]
goles_contra = datos[:, 4]


puntos = ganados * 3 + empatados * 1 + perdidos * 0


diferencia = goles_favor - goles_contra


archivo = open("tabla_posiciones.csv", "w")
archivo.write("equipo,puntos,diferencia_goles\n")
for i in range(len(equipos)):
    archivo.write(f"{equipos[i]},{int(puntos[i])},{int(diferencia[i])}\n")
archivo.close()


plt.figure(figsize=(12, 6))
plt.bar(equipos, puntos)
plt.title("Puntos por equipo")
plt.xlabel("Equipo")
plt.ylabel("Puntos")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("grafica_puntos.png")
