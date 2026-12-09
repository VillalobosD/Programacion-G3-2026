"""
PROYECTO · PARTE 2 — analisis.py: responder preguntas
"""

# Escriba TODO su código debajo de esta línea


def filtrar_periodo(df, inicio, fin):
    filtro = (df["Año"] >= inicio) & (df["Año"] <= fin)
    return df[filtro]


def anios_saldo_menor(df, limite):
    return df.loc[df["Saldo"] < limite, ["Año", "Saldo"]]


def resumen(df):
    return {
        "anios": len(df),
        "total_nacimientos": int(df["Nacimientos"].sum()),
        "total_defunciones": int(df["Defunciones"].sum()),
        "promedio_nacimientos": float(df["Nacimientos"].mean())
    }


def anio_mayor(df, columna):
    fila = df.loc[df[columna].idxmax()]

    return (
        int(fila["Año"]),
        int(fila[columna])
    )


def mi_pregunta(df):
    """
    ¿Cuál fue el saldo promedio de todo el período?
    """
    return float(df["Saldo"].mean())


if __name__ == "__main__":
    from datos import preparar_datos

    tabla = preparar_datos()

    if tabla is None:
        print("No se pudieron cargar los datos.")
    else:
        print("\n=== Filtrar período 1950-1955 ===")
        print(filtrar_periodo(tabla, 1950, 1955))

        print("\n=== Filtrar período 2000-2010 ===")
        print(filtrar_periodo(tabla, 2000, 2010))

        print("\n=== Años con saldo menor que 1000 ===")
        print(anios_saldo_menor(tabla, 1000))

        print("\n=== Resumen ===")
        print(resumen(tabla))

        print("\n=== Año con más nacimientos ===")
        print(anio_mayor(tabla, "Nacimientos"))

        print("\n=== Año con más defunciones ===")
        print(anio_mayor(tabla, "Defunciones"))

        print("\n=== Mi pregunta ===")
        print(mi_pregunta(tabla))
