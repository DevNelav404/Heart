"""
Proyecto: Heart
Versión: V2
Archivo: heart.py
Autor: Dev_Nelav404
Sprint: SP-002

Descripción:
Punto de entrada del proyecto Heart.

Este archivo construye el modelo geométrico del corazón
y utiliza TurtleRenderer para visualizarlo.

La geometría del corazón se encuentra en model.py.
El renderizado se encuentra en turtle_renderer.py.

Responsabilidad:
    - Crear el corazón.
    - Crear el renderizador.
    - Ejecutar el renderizado.
"""


from .model import create_heart
from .turtle_renderer import TurtleRenderer


# ============================================================
# CONFIGURACIÓN
# ============================================================

FILL_COLOR = "red"
LINE_COLOR = "black"
LINE_WIDTH = 5


# ============================================================
# EJECUCIÓN
# ============================================================

def main():
    """
    Construye y renderiza el corazón.
    """

    heart = create_heart()

    renderer = TurtleRenderer(
        fill_color=FILL_COLOR,
        line_color=LINE_COLOR,
        line_width=LINE_WIDTH,
    )

    renderer.render(heart)
    renderer.finish()


# ============================================================
# PUNTO DE ENTRADA
# ============================================================

if __name__ == "__main__":
    main()