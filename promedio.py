"""Cálculo del promedio de una lista de números."""


def calcular_promedio(numeros):
    """Calcula el promedio (media aritmética) de una lista de números.

    Args:
        numeros (list[int | float]): Valores a promediar.

    Returns:
        float: La suma de los valores dividida para la cantidad.

    Raises:
        ValueError: Si la lista está vacía.

    Example:
        >>> calcular_promedio([8, 9, 10])
        9.0
    """
    # Evita la división para cero con un mensaje claro
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")

    return sum(numeros) / len(numeros)


# Solo se ejecuta al correr el archivo directamente, no al importarlo
if __name__ == "__main__":
    notas = [8.5, 9.0, 7.5, 10.0]
    print(f"Promedio: {calcular_promedio(notas):.2f}")
