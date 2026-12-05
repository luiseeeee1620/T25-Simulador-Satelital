# Guion de demostración técnica (equipo de tres)

## Demostración del simulador (3–4 minutos dentro de la defensa de 10 minutos)

1. **Problema (30 s).** Un satélite en órbita más alta exige mayor tiempo de propagación. El software no puede eliminar ese límite físico.
2. **Modelo (60 s).** Explicar la distancia oblicua `d`, la altura `h`, el ángulo de elevación `e` y `c`. Mostrar que a 90° el recorrido por tramo coincide con la altitud. Recordar que el camino tiene **dos tramos** por salto y **cuatro** por ida y vuelta.
3. **Demostración (60 s).** Abrir `app.py`, elevación 90°, comparar 477.5 ms GEO, 11.3 ms LEO polar, 7.3 ms LEO comercial. Cambiar elevación a 30° y observar aumento por distancia oblicua.
4. **Validación (30 s).** Mostrar `python -m unittest discover -s tests -v` y explicar que hay pruebas para modelos verticales, horizonte y entradas inválidas.
5. **Aplicación (30 s).** Relacionar resultados con APIs que evitan solicitudes secuenciales, almacenamiento local, manejo de desconexiones y selección de infraestructura próxima al usuario.

## Preguntas que pueden aparecer

**¿Por qué no equivale a un ping real?** Porque no incluye latencia de red terrestre, equipos, procesamiento, colas ni protocolos.

**¿Por qué usaron la velocidad de la luz?** Porque las ondas electromagnéticas se propagan aproximadamente a esa velocidad en el vacío; el modelo idealiza la atmósfera.

**¿Qué pasa si baja el ángulo de elevación?** Aumenta la distancia en línea de vista y, por tanto, el tiempo mínimo de propagación.

**¿Es una predicción de cobertura?** No. Compara enlaces geométricamente supuestos; no predice posiciones ni ventanas de visibilidad de una constelación real.

**¿Por qué separar `physics.py` y `app.py`?** Permite verificar los cálculos sin depender de la interfaz y reutilizar la lógica.

**¿Qué representa RTT?** El tiempo mínimo en propagación para enviar un mensaje desde una estación A a B a través del satélite y recibir una respuesta de regreso por la misma ruta.

**¿Qué limitación adicional tienen las LEO?** Su visibilidad y posición cambian con el tiempo. Una menor distancia no garantiza continuidad ni el mismo RTT durante toda una sesión.

## Reparto sugerido de la defensa

- **Emely:** fundamentos del capítulo y arquitectura.
- **Lisbeth:** aplicaciones y caso Cospas-Sarsat.
- **Luis:** simulación, modelo físico, pruebas y relación con software.

El equipo debe repasar en conjunto todas las secciones; Navarro puede evaluar individualmente.
