"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_2020        el registro del mi ano de nacimiento (si existe)

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path
import pandas as pd

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA)

MI_ANIO = 1995

desde_mi_anio = datos[datos["Año"] >= MI_ANIO]

muchas_defunciones = datos[datos["Defunciones"] > 25000]

registro_2020 = datos[datos["Año"] == MI_ANIO]


print(desde_mi_anio)
print("\nCantidad filas:", len(desde_mi_anio))

print(muchas_defunciones)
print("\nCantidad filas:", len(muchas_defunciones))

print(registro_2020)
print("\nCantidad filas:", len(registro_2020))