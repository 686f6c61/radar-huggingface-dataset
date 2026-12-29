# star-ga/naes-t1

## Resumen

NAES-T1 es una red de politicas pequena desarrollada por STARGA, Inc. (star.ga) para jugar a videojuegos de ARC-AGI-3 directamente desde pixeles. Recibe un fotograma renderizado de 64 x 64 pixeles junto con el contexto de acciones previas y devuelve el siguiente movimiento en una sola pasada (frame in, move out). Tiene 324.096 pesos ternarios y 1.168 escalas y sesgos, con un fichero de pesos de 329.133 bytes (329 KB).

El modelo es relevante porque declara haber completado los 183 niveles de los 25 juegos publicos de demostracion de ARC-AGI-3 en 5.499 acciones, con un indice MMAE de 1.000 y un indice RHAE de 1.149, frente a las 17.135 acciones de la linea base humana en esos mismos 183 niveles. Ademas, su inferencia esta escrita en MIND, un lenguaje de sistemas deterministico de STARGA, y usa aritmetica entera exacta: la misma entrada produce el mismo movimiento en cualquier maquina.

El alcance es acotado: NAES-T1 se entreno con las mecanicas de esos 25 juegos publicos, por lo que su resultado no se extiende a juegos con mecanicas no vistas. Los datos estan medidos por STARGA y enviados a ARC Prize, con revision pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politicas (policy network); detalles de capas no disponibles |
| Parametros totales | 324.096 pesos ternarios (-1, 0, +1) mas 1.168 escalas y sesgos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: fotograma de 64 x 64 pixeles y contexto de acciones previas) |
| Tipos de cuantizacion | Pesos ternarios con una escala por canal; fichero `naes_t1.bin` de 329.133 bytes |
| Idiomas soportados | No disponible (el modelo no es de lenguaje; juega a juegos desde pixeles) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato binario propio (`naes_t1.bin`), con inferencia en MIND; no es safetensors ni GGUF |

Datos adicionales del fichero de pesos: 124.264 pesos con valor -1 (38,3 %), 129.652 con valor 0 (40,0 %) y 70.180 con valor +1 (21,7 %); 194.444 pesos no nulos (60,0 %). SHA-256 de `naes_t1.bin`: `fa54f507fdf9a9c74a8bc22d95a1c970e3528b3fe1707b6eb61d74bad2419fec`.

## Arquitectura y entrenamiento

NAES-T1 es una red de politicas entrenada con aprendizaje por refuerzo (etiqueta `reinforcement-learning` en Hugging Face) que opera como politica de juego en entornos ARC-AGI-3. La entrada es el fotograma renderizado de 64 x 64 pixeles mas su propio contexto de acciones precedentes; la salida es la siguiente accion, en una sola pasada por movimiento. No lee identificadores de juego ni de nivel, ni objetos del juego, ni estado del motor durante el juego.

La innovacion tecnica mas destacable es el uso de pesos ternarios (-1, 0, +1) con una escala por canal y aritmetica entera exacta, lo que hace la inferencia determinista entre maquinas. La implementacion de inferencia esta escrita en MIND (mindlang.dev), un lenguaje de sistemas deterministico con compilador propio (`mindc` 0.10.4 o superior). No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron RLHF o DPO; el autor indica que el modelo se entreno con las mecanicas de los 25 juegos publicos de demostracion.

## Capacidades

- Juego desde pixeles en ARC-AGI-3: lee un fotograma de 64 x 64 pixeles y devuelve el siguiente movimiento.
- Juego eficiente: declara jugar cada nivel en el minimo de acciones (MMAE de 1.000 sobre los 183 niveles publicos).
- Inferencia determinista con aritmetica entera exacta: la misma entrada produce el mismo movimiento en toda maquina.
- Contexto de acciones propias para decidir el siguiente movimiento.
- Verificacion reproducible: el repositorio incluye un fixture con el que se pueden reproducir las 5.499 decisiones y comparar el flujo de decisiones (5.499 decisiones de 3 bytes: accion, x, y; 16.497 bytes en total).
- No dispone de generacion de texto, codigo, matematicas simbologicas, vision general, tool calling, agentes multimodelo ni capacidades multilingues segun la informacion disponible.

## Casos de uso

- Investigacion en ARC-AGI-3: reproducir el scorecard publico y auditar las 5.499 decisiones con el fixture y las instrucciones del repositorio; el modelo es adecuado porque su inferencia entera y determinista permite verificar cada movimiento en distintas arquitecturas (x86-64 y aarch64).
- Evaluacion de politicas de juego eficientes: usar NAES-T1 como referencia de MMAE 1.000 en los 183 niveles publicos para comparar nuevos agentes frente al suelo de acciones por nivel.
- Inferencia en CPU de bajo coste: segun el autor, un ciclo completo de los 25 juegos cuesta 0,01 USD en CPU de gama minorista, por lo que sirve para experimentar sin GPU.
- Sistemas deterministas y auditables: integrar la politica en entornos donde se exige que la misma entrada produzca siempre la misma salida, aprovechando la aritmetica entera exacta y el flujo de decisiones verificable.
- Validacion de implementaciones MIND: el proyecto sirve como ejemplo practico de una red de politicas compilada con `mindc` y de un selftest con hashes reproducibles en CI.
- Linea base para investigacion en generalizacion a nuevas mecanicas: el propio autor indica que los juegos con mecanicas nuevas son el objetivo de la siguiente version, por lo que NAES-T1 es el punto de partida para medir ese salto.
- Educacion y demostracion de redes ternarias: con 329 KB y pesos en {-1, 0, +1}, es un caso manejable para ensenar cuantizacion ternaria e inferencia determinista.

## Benchmarks y rendimiento

Datos declarados por el autor (medidos por STARGA, sometidos a ARC Prize, revision pendiente; ningun resultado esta verificado).

| Metrica | Valor |
|---|---|
| Dataset | ARC-AGI-3 public demo set (25 juegos, 183 niveles) |
| Niveles completados | 183 de 183 |
| Juegos completados | 25 de 25 |
| Acciones totales (sin contar el RESET inicial) | 5.499 |
| Linea base humana en las mismas 183 acciones | 17.135 acciones |
| Indice RHAE | 1,149 |
| MMAE | 1,000 |
| Coste de una partida completa de 25 juegos en CPU minorista | 0,01 USD |

Acciones por juego: ar25 253, bp35 322, cd82 69, cn04 173, dc22 416, ft09 75, g50t 274, ka59 242, lf52 641, lp85 79, ls20 309, m0r0 179, r11l 57, re86 507, s5i5 240, sb26 124, sc25 121, sk48 213, sp80 86, su15 61, tn36 85, tr87 118, tu93 185, vc33 167, wa30 503.

Notas del autor sobre el MMAE: los suelos de los 183 niveles estan demostrados; 2 de ellos (wa30 niveles 8 y 9) por demostracion empirica. En wa30 nivel 8, NAES-T1 usa 91 acciones y la cota inferior rigurosa es 57; en wa30 nivel 9, usa 57 acciones y la cota rigurosa es 50. Para el nivel 9, una comprobacion completa a 56 acciones se proyecta en 10 a 30 anos-core de CPU; para el nivel 8, comprobar todas las cotas hasta 90 acciones se proyecta en unos 300.000 millones de anos-core de CPU.

## Requisitos de hardware

- VRAM: no disponible; el modelo no requiere GPU segun la informacion del autor (inferencia en CPU).
- GPU recomendadas: no disponibles; no se han publicado requisitos de GPU.
- Cabe en GPU consumer: no disponible; la ejecucion indicada es en CPU (x86-64 y aarch64).
- Despliegue: binario compilado con el compilador MIND (`mindc` 0.10.4 o superior) desde `github.com/star-ga/naes-t1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor informa un coste de 0,01 USD en CPU minorista para jugar los 25 juegos completos (5.499 acciones).
- Ficheros: `naes_t1.bin` de 329.133 bytes; el fixture permite verificar 5.499 decisiones con `./naes_t1 verify` y el selftest con `./naes_t1 selftest`.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en el material proporcionado.

| Modelo | Parametros | Contexto | Resultado en ARC-AGI-3 public demo | Licencia | Estado |
|---|---|---|---|---|---|
| NAES-T1 (STARGA) | 324.096 pesos ternarios | No disponible | 183/183 niveles, MMAE 1,000, 5.499 acciones | Apache-2.0 | Pesos publicados; revision de ARC Prize pendiente |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en sentido linguistico, pero el alcance es limitado; el modelo no lee estado del juego, por lo que cualquier fallo se manifiesta como una accion incorrecta sin explicacion textual.
- Alcance experimental: el resultado cubre solo los 25 juegos publicos y sus 183 niveles; NAES-T1 se entreno con las mecanicas de esos juegos, por lo que su rendimiento no se extiende a juegos con mecanicas no vistas.
- Verificacion pendiente: los datos estan medidos por STARGA y sometidos a ARC Prize, con revision pendiente; las metricas del model-index figuran como `verified: false`.
- Dos suelos de nivel (wa30 niveles 8 y 9) son empiricos y no con cotas rigurosas cerradas; las proyecciones de comprobacion alcanzan de 10 a 30 anos-core de CPU y unos 300.000 millones de anos-core de CPU respectivamente, por lo que la optimalidad en esos dos niveles no esta agotada formalmente.
- Licencia Apache-2.0: permite uso comercial segun los terminos de la licencia; no se indican restricciones adicionales en la model card.
- Infraestructura ligada a MIND: la inferencia depende de `mindc` 0.10.4 o superior, un compilador externo al ecosistema habitual de inferencia (no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI).
- Tamano del repositorio de Hugging Face indicado como 0.0 GB, lo que puede deberse a redondeo; el unico fichero de pesos documentado es `naes_t1.bin` de 329.133 bytes.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/star-ga/naes-t1
- Scorecard de ARC Prize: https://arcprize.org/scorecards/46dc8e53-0718-4182-84a9-88ffe31e282e
- Repositorio de codigo (inferencia en MIND y fixture de verificacion): https://github.com/star-ga/naes-t1
- Compilador MIND: https://mindlang.dev
- Web de STARGA: https://star.ga
