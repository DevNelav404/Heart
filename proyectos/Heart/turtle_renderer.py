"""
Proyecto: Heart
Versión: V1
Archivo: turtle_renderer.py
Autor: Dev_Nelav404
Sprint: SP-002

Descripción:
Renderizador basado en Turtle.

Este archivo interpreta el modelo geométrico definido en
model.py y convierte sus instrucciones en operaciones reales
de Turtle.

Responsabilidad:
    - Crear y configurar Turtle.
    - Interpretar Move.
    - Interpretar Line.
    - Interpretar Arc.
    - Interpretar BeginFill.
    - Interpretar EndFill.

Este archivo NO define la geometría del corazón.
"""


import turtle

from .model import (
    Move,
    Line,
    Arc,
    BeginFill,
    EndFill,
)


# ============================================================
# TURTLE RENDERER
# ============================================================

class TurtleRenderer:
    """
    Renderizador que utiliza la biblioteca Turtle.

    Parameters
    ----------
    fill_color : str
        Color utilizado para rellenar el corazón.

    line_color : str
        Color utilizado para las líneas del corazón.

    line_width : int
        Grosor de las líneas.
    """

    def __init__(
        self,
        fill_color="red",
        line_color="black",
        line_width=5,
    ):
        self.fill_color = fill_color
        self.line_color = line_color
        self.line_width = line_width

        self.turtle = turtle.Turtle()

        self._configure_turtle()

    # ========================================================
    # CONFIGURACIÓN
    # ========================================================

    def _configure_turtle(self):
        """
        Configura el objeto Turtle.
        """

        self.turtle.shape("turtle")
        self.turtle.pensize(self.line_width)
        self.turtle.color(self.line_color)
        self.turtle.fillcolor(self.fill_color)

    # ========================================================
    # RENDER
    # ========================================================

    def render(self, heart):
        """
        Renderiza todas las piezas del corazón.
        """

        for piece in heart.pieces:
            self._render_piece(piece)

    # ========================================================
    # RENDERIZAR PIEZA
    # ========================================================

    def _render_piece(self, piece):
        """
        Renderiza todas las instrucciones de una pieza.
        """

        for instruction in piece.instructions:
            self._render_instruction(instruction)

    # ========================================================
    # INTERPRETAR INSTRUCCIÓN
    # ========================================================

    def _render_instruction(self, instruction):
        """
        Determina qué operación de Turtle corresponde
        a cada instrucción del modelo.
        """

        if isinstance(instruction, Move):
            self._render_move(instruction)

        elif isinstance(instruction, Line):
            self._render_line(instruction)

        elif isinstance(instruction, Arc):
            self._render_arc(instruction)

        elif isinstance(instruction, BeginFill):
            self._render_begin_fill()

        elif isinstance(instruction, EndFill):
            self._render_end_fill()

        else:
            raise TypeError(
                f"Instrucción no soportada: "
                f"{type(instruction).__name__}"
            )

    # ========================================================
    # MOVE
    # ========================================================

    def _render_move(self, instruction):
        """
        Ejecuta un Move utilizando Turtle.
        """

        self.turtle.penup()
        self.turtle.goto(
            instruction.x,
            instruction.y,
        )
        self.turtle.pendown()

    # ========================================================
    # LINE
    # ========================================================

    def _render_line(self, instruction):
        """
        Ejecuta una Line utilizando Turtle.
        """

        self.turtle.seth(instruction.direction)
        self.turtle.forward(instruction.length)

    # ========================================================
    # ARC
    # ========================================================

    def _render_arc(self, instruction):
        """
        Ejecuta un Arc utilizando Turtle.
        """

        self.turtle.seth(instruction.direction)
        self.turtle.circle(
            instruction.radius,
            instruction.angle,
        )

    # ========================================================
    # BEGIN FILL
    # ========================================================

    def _render_begin_fill(self):
        """
        Inicia el relleno de una pieza.
        """

        self.turtle.begin_fill()

    # ========================================================
    # END FILL
    # ========================================================

    def _render_end_fill(self):
        """
        Finaliza el relleno de una pieza.
        """

        self.turtle.end_fill()

    # ========================================================
    # FINALIZAR
    # ========================================================

    def finish(self):
        """
        Oculta la tortuga y mantiene abierta la ventana.
        """

        self.turtle.hideturtle()
        turtle.done()