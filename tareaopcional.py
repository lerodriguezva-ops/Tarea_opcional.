
import pandas as pd
import matplotlib.pyplot as plt

peliculas = pd.read_csv("peliculas.csv")

print("DATOS ORIGINALES")
print(peliculas)

resultado = peliculas[["titulo", "genero", "calificacion"]].copy()

resultado["clasica"] = peliculas["anio"] < 1995

def clasificar(nota):

    if nota > 8.5:
        return "Excelente"

    elif nota >= 7.0:
        return "Buena"

    elif nota > 5.0:
        return "Regular"

    elif nota > 3.0:
        return "Mala"

    elif nota >= 0.0:
        return "Pesima"

    else:
        return "Sin calificacion"


resultado["Apreciacion"] = peliculas["calificacion"].apply(clasificar)

resultado.to_csv("peliculasAnalizadas.csv", index=False)

print("\nPELICULAS ANALIZADAS")
print(resultado)

promedios = peliculas.groupby("genero")["calificacion"].mean()

print("\nPROMEDIO POR GENERO")
print(promedios)


plt.figure(figsize=(9, 5))
promedios.plot(kind="bar", color="blue")

plt.title("Promedio de calificacion por genero")
plt.xlabel("Genero")
plt.ylabel("Promedio de calificacion")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("generosCalificaciones.png")
plt.close()


cantidades = peliculas.groupby("genero").size()

print("\nCANTIDAD DE PELICULAS POR GENERO")
print(cantidades)


plt.figure(figsize=(9, 5))
cantidades.plot(kind="bar", color="green")

plt.title("Cantidad de peliculas por genero")
plt.xlabel("Genero")
plt.ylabel("Cantidad de peliculas")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("generosCantidad.png")
plt.close()

print("\nProceso terminado correctamente.")
