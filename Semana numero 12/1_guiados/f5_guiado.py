"""FILTRO 5 · GUIADO — Columna nueva, elegir columnas y ordenar

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Cree la columna "Saldo": nacimientos menos defunciones.
  3. saldo_bajo: con loc, filas con Saldo menor que 30000 y solo las columnas "Año" y "Saldo".
  4. ordenados: datos ordenados por "Saldo" de menor a mayor.
  5. Muestre saldo_bajo y las primeras 5 filas de ordenados.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g5
"""

# Escriba TODO su código debajo de esta línea


from pathlib import Path
import pandas as pd
import numpy as np

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

# Calcular saldo

datos['Saldo'] = datos['Nacimientos'] - datos['Defunciones']
datos["Cambio_Anual"] = datos["Saldo"].diff()

# Condiciones
condiciones = [
    datos['Cambio_Anual'] > 0,
    datos['Cambio_Anual'] < 0,
    datos['Cambio_Anual'] == 0
]

# Etiquetas
etiquetas = [
    "Crecimiento positivo",
    "Decrecimiento",
    "Crecimiento cero"
]

datos["indicador"] = np.select ( condiciones, etiquetas, default = "Sin Satos")

print(datos.head())
print(datos.tail())
#ano con mas crecimiento y menos cremiciento
filtro = datos['Saldo'].idxmax()

anio_max = datos.loc[filtro]

print(anio_max)

print(f"Saldo mas alto: {anio_max ['Año']} con {anio_max['Saldo']} nacimientos mas que defunciones")

filtro = datos['Saldo'].idxmin()

anio_max = datos.loc[filtro]

print(anio_max)

print(f"Saldo mas bajo: {anio_max ['Año']} con {anio_max['Saldo']} nacimientos mas que defunciones")
#calcular la variacion porcentual

fila_max = datos['Cambio_Anual'].idxmax()


print (datos.tail())

ordenados = datos.sort_values("Saldo")
print("\nLos 20 años con menor saldo poblacional son:")
print(ordenados[["Año", "Saldo"]].head(10))


ordenados = datos.sort_values("Saldo", ascending=False)
print("\nLos 20 años con mayor saldo poblacional son:")
print(ordenados[["Año", "Saldo"]].head(10))