import turtle

t = turtle.Turtle()
t.shape("turtle")
t.pensize(5)

def go(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def arco(direc, radio, ang):
    t.seth(direc)
    t.circle(radio, ang)

def linea(direc, longitud):
    t.seth(direc)
    t.forward(longitud)

t.fillcolor("red")
# Primera parte del corazón
go(-8.51, 225.44)
t.begin_fill()
arco(107.03, 125.68, 70.07)
linea(270, 42.86)
arco(139.59, 25.42, 270)
linea(270, 37.11)
linea(0, 39.67)
arco(128.8, -20.94, 270)
linea(0, 41.81)
linea(90, 30.29)
t.end_fill()

# Segunda parte
go(-122.31, 314.16)
t.begin_fill()
linea(270, 42.86)
arco(139.59, 25.42, 270)
linea(270, 37.11)
linea(175.5, 43.47)
arco(301.45, -23.27, 270)
linea(180, 61.86)
arco(74.04, -164.75, 22.84)
arco(51.19, -125.68, 54.1)
t.end_fill()

# Tercera parte
go(-119.43, 198.35)
t.begin_fill()
linea(175.5, 43.47)
arco(301.45, -23.27, 270)
linea(180, 61.86)
arco(254.04, 164.75, 14.27)
arco(268.31, 164.34, 30.5)
linea(0, 44.75)
arco(135, -21.38, 270)
linea(0, 32.47)
linea(87.67, 42.35)
arco(295.9, 24.10, 270)
linea(85.76, 38.95)
t.end_fill()

# Cuarta parte
go(-242.64, 84.98)
t.begin_fill()
linea(0, 44.75)
arco(135, -21.38, 270)
linea(0, 32.47)
linea(270, 39.72)
arco(126.17, 21.59, 270)
linea(265.93, 48.21)
arco(136.12, -778.72, 9.79)
arco(126.33, -164.34, 7.53)
t.end_fill()

# Quinta parte
go(-143.47, -33.11)
t.begin_fill()
arco(316.12, 778.72, 10.93)
linea(90, 44.90)
arco(225, -20.05, 270)
linea(90, 26.98)
linea(180, 41.27)
arco(62.54, 18.98, 270)
linea(180, 49.34)
t.end_fill()

# Sexta parte
go(-27.27, -125.26)
t.begin_fill()
arco(32.3, 28297.93, 0.24)
arco(32.54, 420.45, 5.75)
linea(180, 67.44)
arco(299.83, -21.98, 270)
linea(172.78, 36.52)
linea(270, 26.98)
arco(135, 20.05, 270)
linea(270, 44.90)
t.end_fill()

# Séptima parte
go(106.40, -37.74)
t.begin_fill()
arco(38.29, 420.45, 19.28)
linea(180, 39.08)
arco(315, -19.96, 270)
linea(180, 30.48)
linea(270, 39.13)
arco(142.07, 19.72, 270)
linea(270, 37.75)
t.end_fill()

# Octava parte
go(200.76, 66.80)
t.begin_fill()
linea(180, 39.08)
arco(315, -19.96, 270)
linea(180, 30.48)
arco(93.71, -65.12, 39.71)
arco(326.05, 21.78, 253.81)
linea(90, 34.48)
linea(0, 47.37)
arco(125.3, -21.72, 270)
linea(0, 40.66)
arco(269.97, -198.84, 32.39)
t.end_fill()

# Novena parte
go(231.77, 173.36)
t.begin_fill()
arco(89.97, 123.10, 63.02)
arco(152.99, 128.04, 20.36)
linea(270, 49.48)
arco(120.76, 22.84, 270)
linea(270.25, 36.89)
linea(0, 47.37)
arco(125.3, -21.72, 270)
linea(0, 40.66)
t.end_fill()

# Décima parte
go(121.25, 296.21)
t.begin_fill()
linea(270, 49.48)
arco(120.76, 22.84, 270)
linea(270.25, 36.89)
arco(145.85, 52.97, 42.16)
arco(293.26, -19.74, 256.39)
linea(180, 54.88)
linea(90, 30.29)
arco(63.86, -128.04, 70.5)
t.end_fill()

# Undécima parte
go(-22.56, 77.05)
t.begin_fill()
linea(90, 40.85)
arco(225, -21.28, 270)
arco(55.93, 81.90, 34.96)
linea(180, 41.81)
arco(38.8, 20.94, 270)
linea(180, 39.67)
linea(265.76, 38.95)
arco(25.9, -24.10, 270)
linea(267.67, 42.35)
linea(0, 49.56)
arco(208.96, 20.30, 270)
linea(0, 35.47)
t.end_fill()

# Duodécima parte
go(-135.19, 84.98)
t.begin_fill()
linea(0, 49.56)
arco(208.96, 20.30, 270)
linea(0, 35.47)
linea(270, 42.07)
arco(35.95, -21.17, 270)
linea(270, 30.45)
linea(180, 41.27)
arco(62.54, 18.98, 270)
linea(180, 49.34)
linea(85.93, 48.21)
arco(215.59, -21.59, 270)
linea(90, 39.72)
t.end_fill()

# Decimotercera parte
go(-22.56, 77.05)
t.begin_fill()
linea(270, 42.07)
arco(35.95, -21.17, 270)
linea(270, 30.45)
linea(352.78, 36.52)
arco(209.83, 21.98, 270)
linea(0, 67.44)
linea(90, 37.75)
arco(232.07, -19.72, 270)
linea(90, 39.13)
arco(160.58, 131.62, 18.86)
arco(39.09, 19.06, 270)
linea(180, 56.25)
t.end_fill()

# Texto debajo del corazón

t.penup()                 # Evita dibujar la línea blanca
t.color("black")          # Cambia a "white" si el fondo es negro

t.goto(0, -340)
t.write(
    "No eras la pieza que faltaba en mi vida;",
    align="center",
    font=("Bradley Hand ITC", 20, "bold")
)

t.goto(0, -370)
t.write(
    "eras el nombre que mi alma pronunciaba en silencio.",
    align="center",
    font=("Bradley Hand ITC", 20, "bold")
)

t.hideturtle()
turtle.done()
