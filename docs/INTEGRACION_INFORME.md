# Vinculación del componente práctico con el informe

**Objetivo:** implementar una simulación reproducible del retardo de propagación mínimo al usar un satélite como repetidor entre dos terminales terrestres.

**Entradas:** altitud orbital `h` en km y elevación `e` en grados; se comparan GEO (35 786 km), LEO polar (850 km), LEO comercial (550 km) y una altura opcional ingresada por el usuario.

**Modelo:** una Tierra esférica de radio medio 6371 km y dos tramos de igual longitud por salto. Para cada terminal, la distancia oblicua al satélite es `d = sqrt((R+h)^2 − (R cos(e))^2) − R sin(e)`. El retardo mínimo del salto tierra–satélite–tierra es `2d/c`; el de ida y vuelta es `4d/c`, donde `c = 299792.458 km/s`. Con elevación de 90°, `d = h`, de modo que los cálculos coinciden con los resultados presentados en la sección 4.1 del informe.

**Resultados esperados a 90°:** GEO ≈ 477.5 ms de RTT, LEO polar ≈ 11.3 ms y LEO comercial ≈ 7.3 ms. Para elevaciones inferiores, el aumento de la distancia oblicua eleva el retardo mínimo.

**Aplicación a ingeniería de software:** el retardo físico influye en solicitudes secuenciales de API, conexiones sensibles al RTT, ubicación de servicios y caché; no incluye otros factores que explican la latencia real de Internet. La simulación no predice movimiento orbital ni cobertura en tiempo real.

**Validación:** se incluyen pruebas automatizadas de referencia, geometría al cenit y al horizonte, y rechazo de parámetros inválidos. Se proporciona código fuente y pasos de ejecución en el repositorio Git.

**Sugerencia editorial:** integrar una versión condensada de este texto en el apartado 4.1 y actualizar el objetivo 5 del informe cuando la versión final del programa esté verificada. No se modificó el documento de Emely.
