Proyecto: Proyectos-Python
Objetivo general

Crear una aplicación web que funcione como una galería de proyectos Python interactivos.

El usuario entra por index.html, ve los proyectos disponibles, selecciona uno y lo personaliza. Para Heart, podrá configurar colores, frase, fecha, nombre, fuente y otros parámetros. Finalmente, el proyecto se renderizará dentro de la página mediante SVG, reproduciendo el dibujo paso a paso.

Python seguirá existiendo como implementación original/educativa de los proyectos.

Arquitectura que vamos a construir
Proyectos-Python/
│
├── index.html
│
├── css/
│   ├── main.css
│   ├── cards.css
│   ├── modal.css
│   └── renderer.css
│
├── js/
│   ├── app.js
│   │
│   ├── ui/
│   │   ├── cards.js
│   │   ├── modal.js
│   │   └── configurator.js
│   │
│   └── engine/
│       ├── renderer.js
│       ├── svgBuilder.js
│       ├── animation.js
│       └── timeline.js
│
├── proyectos/
│   │
│   └── Heart/
│       ├── model.py
│       ├── turtle_renderer.py
│       ├── renderer.js
│       ├── frases.json
│       ├── colores.json
│       ├── fonts/
│       └── README.md
│
├── assets/
│
├── README.md
└── .gitignore

Pero esta estructura no la vamos a crear toda de golpe.

La iremos construyendo sprint por sprint.

🟢 SP-001 — Limpieza y nueva identidad
Objetivo

Convertir el antiguo repositorio Heart en el nuevo proyecto Proyectos-Python sin perder el trabajo que queremos conservar.

Tareas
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
Resultado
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
Commit
chore(SP-001): reorganiza estructura inicial del proyecto
🟢 SP-002 — Separar Heart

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

Objetivo

Convertir Heart en un proyecto independiente y reutilizable.

Vamos a crear
proyectos/
└── Heart/
    ├── model.py
    ├── turtle_renderer.py
    ├── frases.json
    ├── colores.json
    ├── fonts/
    └── README.md
Resultado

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

Commit
refactor(SP-002): separa modelo y renderizador de Heart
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
🟢 SP-005 — Reproducir Heart en la web

Aquí ocurre la primera gran prueba.

El corazón que tenemos en Python:

Python + Turtle

debe producir visualmente el mismo resultado mediante:

JavaScript + SVG
Objetivo

Que ambos representen el mismo modelo:

             MODEL
               │
       ┌───────┴───────┐
       ▼               ▼
    Turtle             SVG
       │               │
       ▼               ▼
   Python            Browser
Validación

Compararemos:

geometría;
proporciones;
posición;
orientación;
piezas;
relleno;
texto.

Este sprint no termina hasta que el corazón se vea correctamente.

🟢 SP-006 — Animación

Una de las partes bonitas de tu idea.

Actualmente Turtle dibuja todo de golpe relativamente rápido.

La web deberá poder mostrar:

pieza 1
   ↓
pieza 2
   ↓
pieza 3
   ↓
...
pieza 13
Crearíamos
animation.js
timeline.js

Y podríamos controlar:

velocidad
pausa
reinicio

Incluso podríamos tener:

▶ Ejecutar
⏸ Pausar
↻ Reiniciar
🟢 SP-007 — Configurador de Heart

Ahora sí creamos el modal.

Al pulsar:

❤️ Heart

aparece:

┌─────────────────────────┐
│        ❤️ HEART         │
│                         │
│ Nombre                  │
│ [___________________]   │
│                         │
│ Fecha                   │
│ [___________________]   │
│                         │
│ Color del corazón       │
│ ○ Rojo ○ Azul ○ Violeta │
│                         │
│ Color de líneas         │
│ ○ Negro ○ Blanco ...    │
│                         │
│ Frase                   │
│ [___________________]   │
│                         │
│       [ CREAR ]         │
└─────────────────────────┘
🟢 SP-008 — Sistema de colores

Aquí sacamos los colores del código.

Por ejemplo:

colores.json

contendrá las opciones disponibles.

Algo conceptualmente parecido a:

heart
   ├── rojo
   ├── azul
   ├── violeta
   ├── verde
   └── negro

lineas
   ├── blanco
   ├── negro
   ├── azul
   └── ...

Así no tendremos colores "quemados" dentro de JavaScript.

🟢 SP-009 — Sistema de frases

Aquí entra tu idea de categorías.

Por ejemplo:

frases.json

Feliz
    1
    2
    ...
    15

Romántico
    1
    2
    ...
    15

Triste
    1
    2
    ...
    15

Máximo:

15 frases por categoría.

Y el usuario podrá elegir.

🟢 SP-010 — Nombre + fecha + frase personalizada

Aquí hacemos que la configuración realmente afecte el resultado.

Por ejemplo:

Nombre:
Valentina

Fecha:
12/08/2026

Y el corazón podría incorporar esos datos según el diseño que decidamos.

También podremos permitir:

Frase seleccionada

o:

Frase personalizada
🟢 SP-011 — Fuente personalizada

Aquí retomamos tu carpeta:

fonts/

Y tenemos que resolver correctamente cómo usar esa fuente en el navegador.

En web sí podemos cargar directamente una fuente mediante:

@font-face

Por lo que podremos utilizar la fuente que tienes sin necesidad de instalarla en Windows.

Este sprint será exclusivamente para eso.

🟢 SP-012 — Galería / "Puerta de la casa"

Hasta este momento probablemente solo tendremos Heart.

Ahora creamos la página principal.

                    PROYECTOS PYTHON

       ┌────────────┐      ┌────────────┐
       │     ❤️     │      │     🌻     │
       │   Heart    │      │  Gurazol   │
       │            │      │            │
       │  [Entrar]  │      │  [Entrar]  │
       └────────────┘      └────────────┘

La página será independiente del proyecto.

🟢 SP-013 — Sistema de proyectos

Aquí hacemos algo muy importante:

que agregar un nuevo proyecto no implique modificar todo el sistema.

Por ejemplo:

proyectos/
│
├── Heart/
│
├── Gurazol/
│
└── Tree/

El sistema detectará qué proyectos existen y podrá mostrar sus tarjetas.

Ese será el momento en que Proyectos-Python realmente se convierta en una plataforma, y no simplemente una página para Heart.

🟢 SP-014 — Diseño y experiencia

Después de que todo funcione, hacemos la parte estética:

puerta de entrada;
tarjetas;
transiciones;
modal;
botones;
tipografía;
fondo;
animaciones;
responsive.

No quiero que empecemos por aquí.

Primero:

funcionalidad → arquitectura → estética.

🟢 SP-015 — Documentación y versión 1.0

Finalmente:

README.md

documentará:

qué es Proyectos-Python;
arquitectura;
cómo ejecutar;
proyectos disponibles;
tecnologías;
cómo agregar un proyecto;
cómo funciona el renderizador;
créditos;
versión.

Y cerramos la primera versión:

v1.0.0
📌 Resumen de los sprints
Sprint	Objetivo
SP-001	Reorganización del repositorio
SP-002	Separar Heart
SP-003	Crear modelo geométrico
SP-004	Crear motor SVG
SP-005	Reproducir Heart en web
SP-006	Animación
SP-007	Configurador
SP-008	Sistema de colores
SP-009	Sistema de frases
SP-010	Nombre y fecha
SP-011	Fuente personalizada
SP-012	Galería / puerta de entrada
SP-013	Sistema extensible de proyectos
SP-014	Diseño y UX
SP-015	Documentación + v1.0

Y algo que quiero mantener contigo durante el proyecto: no avanzamos al siguiente sprint simplemente porque "ya hicimos el código". Cada sprint tendrá una condición clara de terminado, se prueba, se registra en la bitácora y, si funciona, hacemos el commit.