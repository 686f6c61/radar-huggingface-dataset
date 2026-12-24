# star-ga/naes-t1

## Resumen

NAES-T1 es una red de política de pequeño tamaño desarrollada por STARGA, Inc. que juega los 25 juegos públicos de demostración de ARC-AGI-3 directamente a partir de píxeles. El modelo recibe el fotograma renderizado de 64 x 64 píxeles junto con su propio contexto de acciones previas y devuelve el siguiente movimiento en una única pasada: fotograma de entrada, movimiento de salida. No consulta identificadores de juego o de nivel, objetos del juego ni el estado del motor durante la partida.

El modelo es relevante por su eficiencia extrema: 324.096 pesos ternarios (-1, 0, +1) más 1.168 escalas y sesgos, con un fichero de pesos de 329.133 bytes. La inferencia está escrita en MIND, el lenguaje de sistemas determinista de STARGA, y utiliza aritmética entera exacta, de modo que la misma entrada produce el mismo movimiento en cualquier máquina. Según las mediciones del autor, completa los 183 niveles de los 25 juegos, con un índice MMAE de 1.000 y 5.499 acciones totales.

La relevancia del resultado está acotada: NAES-T1 fue entrenado con las mecánicas de estos 25 juegos, por lo que no constituye evidencia de rendimiento en juegos con mecánicas no vistas, que es el objetivo explícito de la próxima versión. Los resultados están medidos por STARGA y no han sido verificados todavía por ARC Prize.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política (policy network); arquitectura interna no detallada en la información disponible |
| Parametros totales | 324.096 pesos ternarios + 1.168 escalas y sesgos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; utiliza el fotograma de 64 x 64 y su contexto de acciones previas |
| Tipos de cuantizacion | Pesos ternarios (-1, 0, +1) con una escala por canal; inferencia en aritmética entera exacta |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero binario `naes_t1.bin` (329.133 bytes) |
| Pipeline | reinforcement-learning |
| Tamaño del repositorio | 0,0 GB |
| Distribución de pesos | -1: 124.264 (38,3 %); 0: 129.652 (40,0 %); +1: 70.180 (21,7 %); no nulos: 194.444 (60,0 %) |
| Dependencias de ejecución | Compilador MIND `mindc` 0.10.4 o superior |

## Arquitectura y entrenamiento

NAES-T1 es una red de política pequeña para juego desde píxeles. Cada peso toma un valor ternario (-1, 0 o +1) multiplicado por una escala por canal, lo que da un total de 324.096 pesos y 1.168 escalas y sesgos. El modelo procesa el fotograma de 64 x 64 píxeles renderizado y su propio contexto de acciones precedentes, y emite el siguiente movimiento en una sola pasada. No se detalla en la información disponible la topología interna de la red (número de capas, tipo de bloques ni mecanismo de atención).

El entrenamiento es de aprendizaje por refuerzo (pipeline `reinforcement-learning`) y se realizó sobre las mecánicas de los 25 juegos públicos de demostración de ARC-AGI-3. No se especifican en la información proporcionada el número de tokens o pasos de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. La inferencia se implementa en MIND, el lenguaje de sistemas determinista y compilador de STARGA, con aritmética entera exacta: el mismo fotograma y contexto producen la misma decisión en x86-64 y aarch64, verificado mediante selftest en CI de la release.

## Capacidades

- Juego desde píxeles: lee el fotograma renderizado de 64 x 64 y devuelve el siguiente movimiento.
- Política de un solo paso por movimiento: una pasada por acción.
- Determinismo exacto: aritmética entera, misma salida en cualquier máquina.
- Independencia del entorno: no lee identificador de juego, identificador de nivel, objetos del juego ni estado del motor.
- Juego de una sola partida sin reintentos ni rebobinado; RESET permitido tras el RESET inicial solo después de GAME_OVER.
- Sin capacidades de lenguaje, visión general, tool calling, agentes ni multilingüismo documentadas.

## Casos de uso

- Investigación en ARC-AGI-3: NAES-T1 sirve como referencia reproducible de políticas de bajo coste para el benchmark, ya que permite comprobar cada una de las 5.499 decisiones contra un fixture público.
- Verificación de resultados: el repositorio de código incluye comandos para comprobar el hash de los pesos, reproducir el flujo de decisiones de 16.497 bytes (5.499 decisiones de 3 bytes: acción, x, y) y ejecutar un selftest determinista.
- Auditoría de determinismo en sistemas de IA: por su aritmética entera exacta y su compilación en MIND, es un caso de estudio para pipelines de inferencia reproducibles entre arquitecturas (x86-64 y aarch64).
- Enseñanza de redes ternarias: con 324.096 pesos y 329 KB de fichero, el modelo ilustra entrenamiento e inferencia con pesos ternarios y escalado por canal en un caso real de juego.
- Evaluación de coste computacional: el autor reporta un coste de CPU de 0,01 USD para una partida completa de los 25 juegos, útil como línea base de eficiencia frente a políticas convencionales.
- Referencia para el desarrollo de la próxima versión: el propio autor señala que los juegos con mecánicas nuevas son el objetivo de la versión siguiente, por lo que NAES-T1 funciona como punto de comparación para evaluar generalización.
- Reproducción de bajo coste en CPU: al ser un binario pequeño con inferencia entera, puede ejecutarse en hardware CPU estándar sin GPU dedicada.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por ARC Prize) sobre el conjunto público de demostración de ARC-AGI-3 (25 juegos, 183 niveles):

| Medida | Valor |
|---|---|
| Niveles superados | 183 de 183 |
| Juegos completados | 25 de 25 |
| Acciones totales (excluido el RESET inicial) | 5.499 |
| Acciones de la línea base humana, mismos 183 niveles | 17.135 |
| Índice RHAE | 1,149 |
| MMAE | 1,000 |
| Coste de CPU de una partida completa de 25 juegos | 0,01 USD |
| Puntuación en la ejecución de competición en vivo (ARC Prize API, 2026-11-19) | 100,00 % |

Acciones por juego:

| Juego y acciones | | | | |
|---|---|---|---|---|
| ar25 253 | bp35 322 | cd82 69 | cn04 173 | dc22 416 |
| ft09 75 | g50t 274 | ka59 242 | lf52 641 | lp85 79 |
| ls20 309 | m0r0 179 | r11l 57 | re86 507 | s5i5 240 |
| sb26 124 | sc25 121 | sk48 213 | sp80 86 | su15 61 |
| tn36 85 | tr87 118 | tu93 185 | vc33 167 | wa30 503 |

Notas del autor: los suelos de los 183 niveles están demostrados; en 2 de ellos (wa30 niveles 8 y 9) la prueba es empírica. En wa30 nivel 8, NAES-T1 usa 91 acciones frente a una cota inferior de 57; en wa30 nivel 9, 57 acciones frente a una cota inferior de 50. Las proyecciones de búsqueda exhaustiva se estiman en 10 a 30 años-core de CPU para el nivel 9 y en unos 300.000 millones de años-core de CPU para el nivel 8. La línea base humana proviene de la API de ARC Prize y emplea aproximadamente 3,1 veces más acciones (17.135 frente a 5.499).

## Requisitos de hardware

- VRAM: no disponible; el autor no reporta requisitos de GPU. El fichero de pesos ocupa 329.133 bytes y la inferencia es entera, lo que sugiere una huella de memoria muy reducida.
- GPU recomendadas: no disponible. El modelo no requiere GPU: la inferencia es un programa CPU en MIND.
- GPU de consumo: no aplica; al no usar inferencia en GPU no se necesita ni cabe en el sentido habitual del término.
- Opciones de despliegue: binario CPU compilado con `mindc` 0.10.4 o superior desde el repositorio `github.com/star-ga/naes-t1`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; el autor reporta un coste de 0,01 USD en CPU para una partida completa de 25 juegos (5.499 acciones).
- Verificación: `./naes_t1 verify model/naes_t1.bin naes_t1_fixture.bin` imprime `MATCH 5499/5499` si la reproducción es exacta; `./naes_t1 selftest model/naes_t1.bin` imprime `WEIGHTS_SHA256` y `SELFTEST_SHA256`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (políticas ternarias de juego desde píxeles para ARC-AGI-3) ni de resultados de otros agentes en el mismo conjunto de evaluación.

| Modelo | Parámetros | Contexto | Rendimiento ARC-AGI-3 demo | Licencia |
|---|---|---|---|---|
| NAES-T1 | 324.096 pesos ternarios + 1.168 escalas y sesgos | No disponible (fotograma 64 x 64 + contexto de acciones) | 183/183 niveles, MMAE 1,000 (medido por STARGA) | Apache 2.0 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance restringido: el resultado cubre solo los 25 juegos públicos de demostración y sus 183 niveles; el modelo fue entrenado con las mecánicas de esos 25 juegos y no evidencia generalización a mecánicas no vistas.
- Verificación pendiente: los resultados están medidos por STARGA y no han sido verificados por ARC Prize, según la propia model card.
- Determinismo vinculado al entorno: el fichero de pesos y el fixture de decisiones reproducen el comportamiento exacto; no se documenta cómo se comporta el modelo ante fotogramas o contextos fuera del fixture.
- Sesgos: no se reportan sesgos ni análisis de robustez en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el modelo emite movimientos, no texto.
- Idioma: no es un modelo de lenguaje y no se declaran idiomas soportados.
- Licencia: Apache 2.0, sin restricciones comerciales conocidas en la información proporcionada; no obstante, conviene revisar los términos de uso de ARC-AGI-3 y de la API de ARC Prize para competiciones.
- Madurez del ecosistema: la inferencia depende del compilador MIND `mindc` 0.10.4 o superior y del lenguaje MIND, no de stacks habituales de despliegue.
- El repositorio no incluye código de entrenamiento documentado en la información disponible; solo el programa CPU de inferencia y el fixture de verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/star-ga/naes-t1
- Scorecard de ARC Prize: https://arcprize.org/scorecards/46dc8e53-0718-4182-84a9-88ffe31e282e
- Repositorio de código: https://github.com/star-ga/naes-t1
- Compilador y lenguaje MIND: https://mindlang.dev
- STARGA, Inc.: https://star.ga
