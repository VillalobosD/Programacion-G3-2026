"""FILTRO 2 · RETO — Las defunciones
Cargue el CSV en datos y cree:

  tabla_defunciones      tabla con las columnas "Año" y "Defunciones"
  total_defunciones      suma de todas las defunciones
  promedio_defunciones   promedio
  max_defunciones        valor más alto
  min_defunciones        valor más bajo

Muestre los resultados con un mensaje claro para cada uno.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r2
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd
from pathlib import Path

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)
filtro = ["año", "defuciones"]


tabla_defunciones = datos[filtro]
datos = None

total_defunciones = tabla_defunciones["Defunciones"].sum()
promedio_defunciones = tabla_defunciones["Defunciones"].mean()
max_defunciones = tabla_defunciones["Defunciones"].max()
min_defunciones = tabla_defunciones["Defunciones"].min()

print("total_ defuciones:", total_defunciones)
print("promedio_defunciones:", promedio_defunciones)
print("max_defunciones:", max_defunciones)
print("min_defunciones:", min_defunciones)  







