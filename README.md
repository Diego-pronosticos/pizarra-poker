# Pizarra de Póker

Herramienta de **estudio** de póker para Texas Hold'em y Omaha PLO5, pensada para el teléfono y para compartir manos con amigos.

**Herramienta de estudio. No usar durante partidas en línea. +18, juego responsable.** No promete ganancias.

- **App:** https://diego-pronosticos.github.io/pizarra-poker/

## Qué hace
- **Equity:** Monte Carlo de 20.000 repartos (en un Web Worker, unos 100 ms) contra 1–9 rivales (1–8 en PLO5) con cartas al azar. "De cada 100 veces, ganas unas X".
- **Pot odds:** equity mínima = pago ÷ (pozo + pago), veredicto de si pagar es rentable y tamaños de subida del 50/75/100% del pozo.
- **Outs:** cuenta las cartas que mejoran la jugada (color, escalera abierta, gutshot, trío, full…) con la regla del 2 y del 4.
- **Rangos:** tabla de apertura por posición (6 jugadores) en Hold'em; puntuación de fuerza inicial 0–100 en PLO5.
- **Compartir una mano:** el botón genera un enlace (`#plo5/AsKsQhJh9d/Ts8s2c/3`) que abre la misma situación.
- Se instala como app (PWA) y funciona sin conexión.

Las cartas se ponen siempre a mano: la app no se conecta a ninguna sala ni lee la pantalla.

## Archivos
- `index.html`: toda la app (una sola página, sin dependencias).
- `sw.js`: modo sin conexión. `manifest.webmanifest`: instalación.
- `tools/iconos.py`: genera los iconos y `compartir.png` (necesita Pillow).
