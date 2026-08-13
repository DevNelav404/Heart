## SP-001 — Limpieza y nueva identidad

## Objetivo

Convertir el antiguo repositorio Heart en el nuevo proyecto Proyectos-Python sin perder el trabajo que queremos conservar.

## Tareas

Confirmar nombre del repositorio en GitHub.

Confirmar nombre de la carpeta local.

Limpiar los archivos del antiguo proyecto web.

Crear la nueva estructura base.

Conservar heart.py.

Conservar fonts/.

Crear .gitignore.

Crear README.md principal.

Crear proyectos/Heart/.

Mover Heart a su nueva ubicación.

## Resultado

Proyectos-Python/
│
├── proyectos/
│   └── Heart/
│       ├── heart.py
│       └── fonts/
│
├── index.html
├── README.md
└── .gitignore

## Estado: CERRADO

## Commit: 643c94b

## Mensaje: chore(SP-001): reorganiza estructura inicial del proyecto

----------------------------------------------

## SP-002 — Separar Heart

Aquí empieza la parte importante de arquitectura.

Actualmente tenemos un único:

heart.py

que contiene:

geometría
+
Turtle
+
colores
+
texto
+
fuente

Vamos a separarlo.

# Objetivo

Convertir Heart en un proyecto independiente y reutilizable.

- Vamos a crear

proyectos/
└── Heart/
    ├── model.py ✓
    ├── turtle_renderer.py ✓
    ├── frases.json ✓
    ├── colores.json ✓
    ├── fonts/
    └── README.md

- Resultado

Python seguirá funcionando.

La diferencia será:

model.py
   ↓
describe Heart

turtle_renderer.py
   ↓
dibuja Heart
Importante

Aquí no vamos a cambiar todavía el aspecto del corazón.

Primero debemos conseguir que la separación funcione.

# Commit

---------------------------------------------

🟢 SP-003 — Definir el modelo geométrico

Este será uno de los sprints más importantes.

Vamos a transformar instrucciones como:

go(...)
arco(...)
linea(...)

en una estructura que no dependa exclusivamente de Turtle.

Por ejemplo, conceptualmente:

Heart
 │
 ├── Piece 01
 │    ├── move
 │    ├── arc
 │    ├── line
 │    └── ...
 │
 ├── Piece 02
 │
 └── ...

El objetivo es que podamos decir:

"Esta es la geometría de Heart."

sin decir todavía cómo se dibuja.

Resultado

Tendremos:

Modelo
   │
   ├── Turtle
   │
   └── SVG
🟢 SP-004 — Motor SVG

Ahora sí entra JavaScript.

Objetivo

Crear el primer renderizador web.

js/
└── engine/
    ├── renderer.js
    └── svgBuilder.js

El motor deberá ser capaz de interpretar:

move
line
arc
beginFill
endFill

y convertirlos en SVG.

Primer objetivo visual

Conseguir:

Página web

        ❤️

pero generado mediante SVG.

Todavía sin modal, frases ni configuraciones.

Commit
feat(SP-004): implementa renderizador SVG