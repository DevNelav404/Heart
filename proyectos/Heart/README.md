# ❤️ Heart

Proyecto Python que reproduce un corazón dibujado mediante instrucciones
geométricas.

Heart comenzó como un script realizado con Python Turtle. Durante su
evolución, la geometría y el renderizado fueron separados para permitir
que el mismo modelo pueda utilizar diferentes motores de renderizado.

---

## 📌 Estado del proyecto

**Versión:** V2  
**Sprint actual:** SP-002  
**Estado:** En desarrollo

---

## 🧩 Arquitectura

El proyecto está dividido en tres responsabilidades principales:

```text
heart.py
    │
    ▼
model.py
    │
    ▼
TurtleRenderer
    │
    ▼
Python Turtle