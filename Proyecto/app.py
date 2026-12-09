

"""Importar las librerías necesarias (pandas).
1  Leer el archivo Excel con las cuentas cobradas.
2 Mostrar las primeras Columnas  para verificar que los datos se cargaron correctamente.
3 Revisar los nombres de las columnas.
4 saber cual es la cuenta con mayor pago inicial 
5 ver la cuenta con mayor descuento
6 saber cual es la cuenta con mayor balance
"""


#Extraer datos de el excel
import pandas as pd
from pathlib import Path

DATOS = Path(__file__).parent / "Excel de 350 cuentas cobradas.csv.xlsx"

datos = pd.read_excel(DATOS)

#validar que la ruta esta correcta
#print("Ruta encontrada:")
#print(DATOS)

#limpiar espacios en los nombres de la columnas

datos.columns = datos.columns.str.strip()

# Mostrar los nombres de las columnas

print("\nColumnas encontradas:")
print("---------------------")

for columna in datos.columns:
    print("- " + columna)


# mostrar la cantidad de cuentas cobras en el mes
print("Cantidad de cuentas cobradas:")
print(len(datos))

#mayor pago inical de todas las cuentas
mayor_pago_inicial = datos["Pago inicial"].max()

print("\nMayor pago inicial:")
print(mayor_pago_inicial)
