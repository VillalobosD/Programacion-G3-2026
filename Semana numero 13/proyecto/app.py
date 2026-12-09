"""PROYECTO · PARTE 4 (GUIADA) — app.py: el menú que une todo
Este es el ÚNICO archivo que conversa con la persona: usa input, muestra resultados
y abre las ventanas de los gráficos. No hace cálculos ni filtros propios: los pide.

PASOS
  1. Importe lo necesario de datos (preparar_datos), de analisis y de graficos,
     y pyplot de matplotlib con el alias plt.

  2. Las imágenes se guardan en la carpeta del proyecto: arme cada nombre con la
     carpeta de ESTE archivo (use __file__ y .parent).

  3. Función main()
       a. Pida la tabla con preparar_datos. Si es None, termine.
       b. Repita este menú hasta que elijan 0:
            1. Resumen general
            2. Ver un periodo                   (pide año inicial y final)
            3. Años con saldo menor que un límite
            4. Año récord de nacimientos y de defunciones
            5. Mi pregunta                      (muestre la pregunta y su respuesta)
            6. Gráfico de tendencia             (guarda grafico.png y lo muestra)
            7. Gráfico de un periodo            (pide los años; guarda grafico_periodo.png)
            8. Barras del saldo de un periodo   (pide los años; guarda grafico_saldo.png)
            0. Salir
       c. Si escriben letras donde va un número, el programa no debe caerse:
          avise y vuelva al menú (try/except ValueError).
       d. Si la opción no existe, avise.

  4. Llame a main() dentro de  if __name__ == "__main__":

Ejecute:  python proyecto/app.py
Compruebe: python verificar.py app

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""
import matplotlib.pyplot as plt
# Escriba TODO su código debajo de esta línea

from datos import preparar_datos

from analisis import filtrar_periodo, resumen

from graficos import graficar_tendencia, graficar_periodo, graficar_saldo

df = preparar_datos()
if df is None:
   input("Cerrando el sistema porque no se pudo cargar los datos. Presione Enter para salir...")
else:
   print("Bienvenido al sistema de análisis de nacimientos y defunciones.")
   while True:
      print("\nMenú:")
      print("1. Resumen general")
      print("2. Ver un periodo")
      print("3. Años con saldo menor que un límite")
      print("4. Año récord de nacimientos y de defunciones")
      print("5. Mi pregunta")
      print("6. Gráfico de tendencia")
      print("7. Gráfico de un periodo")
      print("8. Barras del saldo de un periodo")
      print("0. Salir")
      
      opcion = input("Seleccione una opción: ").strip()
      if opcion == "1":
         reporte = resumen(df)
         print("Resumen general:")
         print(f"Cantidad de registros: {reporte['anios']}")
         print(f"Total de nacimientos: {reporte['total_nacimientos']}")
      elif opcion == "2":
         inicio = int(input("Ingrese el año inicial: "))
         fin = int(input("Ingrese el año final: "))
         periodo = filtrar_periodo(df, inicio, fin)
         print(periodo)
      elif opcion == "3":
         limite = int(input("Ingrese el límite de saldo: "))
         # Aquí debería ir la función que filtra por saldo menor que el límite
      elif opcion == "4":
         # Aquí debería ir la función que encuentra el año récord de nacimientos y defunciones
         record_nacimientos = df.loc[df['Nacimientos'].idxmax()]

      elif opcion == "5":
         # Aquí debería ir la función que responde a la pregunta inventada
         mi_pregunta = "¿Cuál es el año con el mayor saldo?"
      elif opcion == "6":
         graficar_tendencia(df, "grafico.png")
         plt.show()  # Mostrar el gráfico generado
         # Aquí debería ir la función que genera el gráfico de tendencia
         print("Generando gráfico de tendencia...")
      elif opcion == "7":
         inicio = int(input("Ingrese el año inicial: "))
         fin = int(input("Ingrese el año final: "))
         # Aquí debería ir la función que genera el gráfico de un periodo
         print(f"Generando gráfico del periodo {inicio}-{fin}...")
      elif opcion == "8":
         inicio = int(input("Ingrese el año inicial: "))
         fin = int(input("Ingrese el año final: "))
         # Aquí debería ir la función que genera las barras del saldo de un periodo
         print(f"Generando gráfico de barras del saldo del periodo {inicio}-{fin}...") 
      elif opcion == "0":
         break
         input("Saliendo del sistema. Presione Enter para cerrar...")
      else:
         print("Opción no válida. Por favor, intente de nuevo.")
      