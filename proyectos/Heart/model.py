"""
Proyecto: Heart
Versión: V1
Archivo: model.py
Autor: Dev_Nelav404
Sprint: SP-002

Descripción:
Define el modelo geométrico del corazón mediante instrucciones
independientes del sistema de renderizado.

Este archivo NO dibuja el corazón.

Su responsabilidad consiste únicamente en representar las
instrucciones geométricas que posteriormente serán interpretadas
por diferentes renderizadores, como Turtle o SVG.
"""


# ============================================================
# CLASE BASE
# ============================================================

class Instruction:
    """
    Clase base para todas las instrucciones geométricas.

    Las instrucciones concretas heredarán de esta clase.
    """

    pass


# ============================================================
# MOVIMIENTO
# ============================================================

class Move(Instruction):
    """
    Mueve el cursor a una posición determinada.

    Equivalente conceptual a turtle.goto(x, y).
    """

    def __init__(self, x, y):
        self.x = x
        self.y = y


# ============================================================
# LÍNEA
# ============================================================

class Line(Instruction):
    """
    Representa una línea definida por dirección y longitud.

    Equivalente conceptual a:

        turtle.seth(direction)
        turtle.forward(length)
    """

    def __init__(self, direction, length):
        self.direction = direction
        self.length = length


# ============================================================
# ARCO
# ============================================================

class Arc(Instruction):
    """
    Representa un arco definido por dirección, radio y ángulo.

    Equivalente conceptual a:

        turtle.seth(direction)
        turtle.circle(radius, angle)
    """

    def __init__(self, direction, radius, angle):
        self.direction = direction
        self.radius = radius
        self.angle = angle


# ============================================================
# INICIO DEL RELLENO
# ============================================================

class BeginFill(Instruction):
    """
    Indica el comienzo de una región que será rellenada.
    """

    pass


# ============================================================
# FINAL DEL RELLENO
# ============================================================

class EndFill(Instruction):
    """
    Indica el final de una región que será rellenada.
    """

    pass


# ============================================================
# PIEZA DEL CORAZÓN
# ============================================================

class Piece:
    """
    Representa una pieza individual del corazón.

    Una pieza está formada por una secuencia de instrucciones
    geométricas.
    """

    def __init__(self, name):
        self.name = name
        self.instructions = []

    def add(self, *instructions):
        """
        Agrega una o varias instrucciones a la pieza.
        """

        self.instructions.extend(instructions)


# ============================================================
# CORAZÓN
# ============================================================

class Heart:
    """
    Representa el corazón completo.

    El corazón está compuesto por una colección ordenada
    de piezas.
    """

    def __init__(self):
        self.pieces = []

    def add_piece(self, piece):
        """
        Agrega una pieza al corazón.
        """

        self.pieces.append(piece)


# ============================================================
# PIEZAS DEL CORAZÓN
# ============================================================

def create_heart():
    """
    Construye el modelo geométrico completo del corazón.

    Actualmente contiene las piezas 01 y 02.
    Las demás piezas serán agregadas progresivamente.
    """

    heart = Heart()

    # --------------------------------------------------------
    # ? Primera parte
    # --------------------------------------------------------

    piece_01 = Piece("Primera parte")

    piece_01.add(
        Move(-8.51, 225.44),
        BeginFill(),

        Arc(107.03, 125.68, 70.07),
        Line(270, 42.86),
        Arc(139.59, 25.42, 270),
        Line(270, 37.11),
        Line(0, 39.67),
        Arc(128.8, -20.94, 270),
        Line(0, 41.81),
        Line(90, 30.29),

        EndFill()
    )

    heart.add_piece(piece_01)

    # --------------------------------------------------------
    #  ? Segunda parte
    # --------------------------------------------------------

    piece_02 = Piece("Segunda parte")

    piece_02.add(
        Move(-122.31, 314.16),
        BeginFill(),

        Line(270, 42.86),
        Arc(139.59, 25.42, 270),
        Line(270, 37.11),
        Line(175.5, 43.47),
        Arc(301.45, -23.27, 270),
        Line(180, 61.86),
        Arc(74.04, -164.75, 22.84),
        Arc(51.19, -125.68, 54.1),

        EndFill()
    )

    heart.add_piece(piece_02)

    # ----------------------------------------------------------
    # ? Tercera parte
    #-----------------------------------------------------------

    piece_03 = Piece("Tercera parte")

    piece_03.add(
        Move(-119.43, 198.35),
        BeginFill(),

        Line(175.5, 43.47),
        Arc(301.45, -23.27, 270),
        Line(180, 61.86),
        Arc(254.04, 164.75, 14.27),
        Arc(268.31, 164.34, 30.5),
        Line(0, 44.75),
        Arc(135, -21.38, 270),
        Line(0, 32.47),
        Line(87.67, 42.35),
        Arc(295.9, 24.10, 270),
        Line(85.76, 38.95),

        EndFill()

    )

    heart.add_piece(piece_03)

    # --------------------------------------------------------
    #  ? Cuarta parte
    # --------------------------------------------------------

    piece_04 = Piece("Cuarta parte")

    piece_04.add(
        Move(-242.64, 84.98),
        BeginFill(),

        Line(0, 44.75),
        Arc(135, -21.38, 270),
        Line(0, 32.47),
        Line(270, 39.72),
        Arc(126.17, 21.59, 270),
        Line(265.93, 48.21),
        Arc(136.12, -778.72, 9.79),
        Arc(126.33, -164.34, 7.53),

        EndFill()
    )

    heart.add_piece(piece_04)


    # ----------------------------------------------------------
    # ? Quinta parte
    #-----------------------------------------------------------

    piece_05 = Piece("Quinta parte")

    piece_05.add(
        Move(-143.47, -33.11),
        BeginFill(),

        Arc(316.12, 778.72, 10.93),
        Line(90, 44.90),
        Arc(225, -20.05, 270),
        Line(90, 26.98),
        Line(180, 41.27),
        Arc(62.54, 18.98, 270),
        Line(180, 49.34),

        EndFill()

    )

    heart.add_piece(piece_05)

    # --------------------------------------------------------
    # ? Sexta parte
    # --------------------------------------------------------

    piece_06 = Piece("Sexta parte")

    piece_06.add(
        Move(-27.27, -125.26),
        BeginFill(),

        Arc(32.3, 28297.93, 0.24),
        Arc(32.54, 420.45, 5.75),
        Line(180, 67.44),
        Arc(299.83, -21.98, 270),
        Line(172.78, 36.52),
        Line(270, 26.98),
        Arc(135, 20.05, 270),
        Line(270, 44.90),

        EndFill()
    )

    heart.add_piece(piece_06)

    # ----------------------------------------------------------
    # ? Séptima parte
    #-----------------------------------------------------------

    piece_07 = Piece("Séptima parte")

    piece_07.add(
        Move(106.40, -37.74),
        BeginFill(),

        Arc(38.29, 420.45, 19.28),
        Line(180, 39.08),
        Arc(315, -19.96, 270),
        Line(180, 30.48),
        Line(270, 39.13),
        Arc(142.07, 19.72, 270),
        Line(270, 37.75),

        EndFill()

    )

    heart.add_piece(piece_07)

    #--------------------------------------------------------
    # ? Octava parte
    # --------------------------------------------------------

    piece_08 = Piece("Octava parte")

    piece_08.add(
        Move(200.76, 66.80),
        BeginFill(),

        Line(180, 39.08),
        Arc(315, -19.96, 270),
        Line(180, 30.48),
        Arc(93.71, -65.12, 39.71),
        Arc(326.05, 21.78, 253.81),
        Line(90, 34.48),
        Line(0, 47.37),
        Arc(125.3, -21.72, 270),
        Line(0, 40.66),
        Arc(269.97, -198.84, 32.39),

        EndFill()
    )

    heart.add_piece(piece_08)

    # ----------------------------------------------------------
    # ? Novena parte
    #-----------------------------------------------------------

    piece_09 = Piece("Novena parte")

    piece_09.add(
        Move(231.77, 173.36),
        BeginFill(),

        Arc(89.97, 123.10, 63.02),
        Arc(152.99, 128.04, 20.36),
        Line(270, 49.48),
        Arc(120.76, 22.84, 270),
        Line(270.25, 36.89),
        Line(0, 47.37),
        Arc(125.3, -21.72, 270),
        Line(0, 40.66),

        EndFill()

    )

    heart.add_piece(piece_09)

    # --------------------------------------------------------
    # ? Décima parte
    # --------------------------------------------------------

    piece_10 = Piece("Décima parte")

    piece_10.add(
        Move(121.25, 296.21),
        BeginFill(),

        Line(270, 49.48),
        Arc(120.76, 22.84, 270),
        Line(270.25, 36.89),
        Arc(145.85, 52.97, 42.16),
        Arc(293.26, -19.74, 256.39),
        Line(180, 54.88),
        Line(90, 30.29),
        Arc(63.86, -128.04, 70.5),

        EndFill()
    )

    heart.add_piece(piece_10)

    # --------------------------------------------------------
    # ? Undécima parte
    # --------------------------------------------------------

    piece_11 = Piece("Undécima parte")

    piece_11.add(
        Move(-22.56, 77.05),
        BeginFill(),

        Line(90, 40.85),
        Arc(225, -21.28, 270),
        Arc(55.93, 81.90, 34.96),
        Line(180, 41.81),
        Arc(38.8, 20.94, 270),
        Line(180, 39.67),
        Line(265.76, 38.95),
        Arc(25.9, -24.10, 270),
        Line(267.67, 42.35),
        Line(0, 49.56),
        Arc(208.96, 20.30, 270),
        Line(0, 35.47),

        EndFill()
    )

    heart.add_piece(piece_11)

    # --------------------------------------------------------
    # ? Duodécima parte
    # --------------------------------------------------------

    piece_12 = Piece("Duodécima parte")

    piece_12.add(
        Move(-135.19, 84.98),
        BeginFill(),

        Line(0, 49.56),
        Arc(208.96, 20.30, 270),
        Line(0, 35.47),
        Line(270, 42.07),
        Arc(35.95, -21.17, 270),
        Line(270, 30.45),
        Line(180, 41.27),
        Arc(62.54, 18.98, 270),
        Line(180, 49.34),
        Line(85.93, 48.21),
        Arc(215.59, -21.59, 270),
        Line(90, 39.72),

        EndFill()
    )

    heart.add_piece(piece_12)

    # --------------------------------------------------------
    # ? Decimotercera parte
    # --------------------------------------------------------

    piece_13 = Piece("Decimotercera parte")

    piece_13.add(
        Move(-22.56, 77.05),
        BeginFill(),

        Line(270, 42.07),
        Arc(35.95, -21.17, 270),
        Line(270, 30.45),
        Line(352.78, 36.52),
        Arc(209.83, 21.98, 270),
        Line(0, 67.44),
        Line(90, 37.75),
        Arc(232.07, -19.72, 270),
        Line(90, 39.13),
        Arc(160.58, 131.62, 18.86),
        Arc(39.09, 19.06, 270),
        Line(180, 56.25),

        EndFill()
    )

    heart.add_piece(piece_13)

    return heart