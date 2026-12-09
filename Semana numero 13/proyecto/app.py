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

# Escriba TODO su código debajo de esta línea

from datos import preparar_datos

from analisis import filtrar_periodo, resumen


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
         saldo_menor = df[df["Saldo"] < limite][["Año", "Saldo"]]
         print(saldo_menor)
      elif opcion == "4":
         anio_nacimientos = df.loc[df["Nacimientos"].idxmax()]
         anio_defunciones = df.loc[df["Defunciones"].idxmax()]
         print(f"Año récord de nacimientos: {anio_nacimientos['Año']} con {anio_nacimientos['Nacimientos']} nacimientos.")
         print(f"Año récord de defunciones: {anio_defunciones['Año']} con {anio_defunciones['Defunciones']} defunciones.")
      elif opcion == "5":
         mi_pregunta = input("Ingrese su pregunta: ")
         # Aquí puede agregar la lógica para responder a la pregunta del usuario
         print(f"Su pregunta fue: {mi_pregunta}")
         # Respuesta ficticia, ya que no se especifica cómo responder   
      elif opcion == "6":
         archivo = "grafico.png"
         graficar_tendencia(df, archivo)
         plt.show()

         # Aquí puede agregar su propia pregunta y respuesta 

         pass
      elif opcion == "0":
         break
         input("Saliendo del sistema. Presione Enter para cerrar...")
      else:
         print("Opción no válida. Por favor, intente de nuevo.")
      