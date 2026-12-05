# T25 — Comunicaciones Satelitales
## Simulador de retardo de propagación GEO vs. LEO

**INF-327 — Sistema de Comunicaciones**  
Capítulo 1: *Overview of Satellite Systems* — Dennis Roddy (4.ª ed.).

## Ejecución

**Opción principal — aplicación Python:** haz doble clic en `ABRIR_SIMULADOR.bat` en Windows. Inicia directamente la interfaz gráfica de `app.py` (no abre la página HTML). Requiere Python 3 con Tkinter. Si falta Python 3 o Tkinter, el lanzador muestra instrucciones para instalarlos. No abre automáticamente HTML.

**Opción alternativa — sin Python:** abre `index.html` con doble clic. Funciona en un navegador moderno, sin conexión a Internet ni instalación de Python.

**Ejecutable independiente (.exe):** no viene precompilado. Si quieres generarlo en Windows, instala PyInstaller (`py -m pip install pyinstaller`) y ejecuta `herramientas/COMPILAR_EJECUTABLE_WINDOWS.bat`. El resultado queda en `dist/T25_Retardo_GEO_LEO.exe` y no requiere Python en la computadora donde se use. Si el compilador se bloquea, el simulador web sigue siendo la alternativa sin Python.

## Qué calcula

Se comparan las siguientes altitudes de referencia: GEO, 35 786 km; LEO polar, 850 km; y LEO comercial, 550 km. Puede definirse otra altitud y cambiar el ángulo de elevación.

Con radio de la Tierra `R = 6371 km`, altura `h` y elevación `e`:

`d = sqrt((R + h)^2 - (R*cos(e))^2) - R*sin(e)`

con `c = 299792.458 km/s`, se obtiene:

- Retardo de un salto Tierra–satélite–Tierra: `t = 2*d/c`.
- Retardo de ida y vuelta: `RTT = 4*d/c`.

Los tiempos se presentan en milisegundos. A 90° de elevación, `d = h`.

El modelo es ideal: supone dos tramos de igual longitud; no calcula el ping real ni considera procesamiento, congestión o traspasos de satélite. Es una comparación teórica de propagación.

## Resultados de referencia (elevación 90°)

| Órbita | Salto (ms) | RTT (ms) |
|---|---:|---:|
| GEO | 238.7 | 477.5 |
| LEO polar | 5.7 | 11.3 |
| LEO comercial | 3.7 | 7.3 |

## Archivos

- `index.html`: aplicación web local lista para abrir y para publicar mediante GitHub Pages.
- `ABRIR_SIMULADOR.bat`: inicia directamente la aplicación Python/Tkinter en Windows.
- `app.py`: aplicación gráfica alternativa en Python/Tkinter.
- `physics.py`: cálculos matemáticos de la versión Python.
- `tests/test_physics.py`: pruebas unitarias.
- `docs/`: notas de integración al informe y defensa.
- `herramientas/`: inicio de la versión Python y compilación opcional a EXE.

Ejecutar pruebas: `py -m unittest discover -s tests -v`.

## Publicación en GitHub

Subir el **contenido** de esta carpeta al repositorio. `index.html` debe quedar en la raíz; para GitHub Pages seleccionar rama `main` y carpeta `/ (root)`. El enlace público de Pages permite probar la versión HTML sin descargar nada. No subir carpetas de salida `build/`, `dist/` ni `__pycache__/`.

## Bibliografía

Roddy, D. (2006). *Satellite communications* (4th ed.). McGraw-Hill. ISBN 0-07-146298-8. El capítulo 1 contiene el contexto satelital; la fórmula geométrica se aplica en esta simulación como modelo simplificado.
