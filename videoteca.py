# Fundamentos de Programación - Fase 5 - Problema 4
# Videoteca digital: conteo de títulos populares y actuales
# Felipe Trigueros Rueda - 213022_552 

def contar_titulos(catalogo, umbral, anio_limite):
    """Cuenta los títulos con calificación >= umbral Y año >= anio_limite."""
    contador = 0
    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]
        if calificacion >= umbral and anio >= anio_limite:
            contador += 1
    return contador


def pedir_numero(mensaje, minimo, maximo):
    """Pide un entero y repite hasta que esté en el rango válido."""
    while True:
        try:
            valor = int(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"Ingrese un valor entre {minimo} y {maximo}.")
        except ValueError:
            print("Entrada inválida. Ingrese un número entero.")


def main():
    # Matriz: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo = [
        ["Inception",    2010, 9, "Ciencia ficción"],
        ["Parasite",     2019, 9, "Suspenso"],
        ["Joker",        2019, 8, "Drama"],
        ["Coco",         2017, 8, "Animación"],
        ["Titanic",      1997, 8, "Romance"],
        ["Oppenheimer",  2023, 9, "Drama"],
        ["Cats",         2019, 3, "Musical"],
        ["Dune",         2021, 8, "Ciencia ficción"],
    ]

    print("=== VIDEOTECA DIGITAL ===")
    umbral = pedir_numero("Calificación mínima (1 a 10): ", 1, 10)
    anio_limite = pedir_numero("Año límite (ej. 2015): ", 1900, 2026)

    total = contar_titulos(catalogo, umbral, anio_limite)

    print(f"\nTítulos con calificación >= {umbral} y año >= {anio_limite}: {total}")


main()
