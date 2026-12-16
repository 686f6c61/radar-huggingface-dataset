# umzcio/Inkling-2-Small-DGX-Spark

## Resumen

Inkling-2-Small-DGX-Spark es un repositorio de receta de despliegue, no un modelo con pesos propios: permite servir el checkpoint `thinkingmachines/Inkling-2-Small` en hardware NVIDIA DGX Spark (GB10) mediante vLLM. El modelo base es un transformer de mezcla de expertos (MoE) con 594.000 millones de parámetros totales y 17.000 millones activos, cuantizado en NVFP4 y con un tamaño de checkpoint de 366 GiB. El autor del repositorio, umzcio, publica los parches y kernels necesarios para que el modelo funcione en GB10, una arquitectura para la que la imagen oficial de vLLM de Thinking Machines no compila sus kernels de expertos.

La relevancia de esta ficha radica en que documenta una alternativa de despliegue en hardware de escritorio o pequeño nodo (cuatro o dos DGX Spark) frente a las GPU B200 para las que se diseñó el modelo. Con cuatro Spark se alcanzan 30,2 tokens/s en un flujo y 121 tokens/s agregados con 16 flujos, manteniendo 256K de contexto. Con dos Spark, un caché de expertos en NVMe permite servir el mismo checkpoint a 9,2 tokens/s para un usuario. El repositorio no contiene pesos: solo la receta, los kernels Triton y los scripts de arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 594B |
| Parametros activos | 17B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | NVFP4 (expertos y pesos lineales); pesos de atención en FP8 en el build tuned |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint original de `thinkingmachines/Inkling-2-Small` (safetensors); el repositorio no incluye pesos |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 384 expertos por capa, de los cuales se activan 17B parámetros por token sobre un total de 594B. La receta de despliegue sustituye los kernels de expertos originales (NVFP4 y MXFP8) por implementaciones en Triton, e implementa una atención paginada con el sesgo de posición relativa propio de Inkling. En el build tuned, cada experto NVFP4 se reparte entre los cuatro Spark y los pesos de atención se almacenan en FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El repositorio tampoco documenta innovaciones de entrenamiento; las innovaciones descritas son de inferencia: kernels Triton para GB10, reparto de expertos entre nodos, caché de expertos con respaldo en NVMe para el modo de dos Spark y desactivación del encoder de visión y del modelo draft DSpark (modo solo texto).

## Capacidades

- Generación de texto en modo solo texto (el encoder de visión y el draft DSpark quedan desactivados en esta receta).
- Razonamiento y matemáticas: el modelo base obtiene 87,4-88,4 en GPQA Diamond, 87,6-88,1 en MMLU-Pro y 90,0-93,3 en AIME 2025 según el build.
- Capacidades de agente: evaluado en Terminal-Bench 2.1 (Terminus 2) y Cybench con resultados documentados.
- Contexto largo de hasta 256K tokens.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no documentado explícitamente en la model card.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Despliegue de un MoE de 594B en hardware de pequeño nodo: cuatro DGX Spark (GB10) sirven el checkpoint a 30,2 tokens/s en un flujo y 121 tokens/s agregados con 16 flujos, lo que permite ofrecer un modelo de gran escala sin acceso a GPU B200.
- Atención al cliente con contexto largo: los 256K tokens de ventana permiten mantener conversaciones multi-turno con historiales extensos; a 131.072 tokens de prompt el decode baja a 5,3 tokens/s, por lo que es adecuado para consultas puntuales con mucho contexto más que para chat interactivo continuo.
- Evaluación de razonamiento y matemáticas en local: los resultados en GPQA Diamond, MMLU-Pro y AIME 2025 permiten usar el modelo como referencia de calidad en entornos con hardware limitado, comparando builds (reference frente a tuned) con una diferencia de perplejidad de WikiText de +0,11%.
- Agentes de terminal y ciberseguridad: el modelo se ha evaluado en Terminal-Bench 2.1 y Cybench; con límites de tiempo ampliados (6x) Terminal-Bench sube de 18,0% a 30,3% y Cybench de 17/40 a 25/40 tareas, lo que lo hace útil para tareas agénticas de varios pasos en entornos controlados.
- Modo de dos Spark para un único usuario: con un caché de expertos respaldado en NVMe (176 de 384 expertos por capa en memoria) se sirve el mismo checkpoint a 9,2 tokens/s para un usuario, adecuado para desarrollo individual o prototipado con presupuesto de hardware reducido.
- Procesamiento por lotes con muchos flujos: el build de cuatro Spark escala a 121 tokens/s totales con 16 flujos, útil para generación de datos sintéticos, resúmenes por lotes o evaluación automatizada donde importa el throughput agregado más que la latencia por usuario.

## Benchmarks y rendimiento

Rendimiento en cuatro DGX Spark (tokens por segundo):

| Build | 1 flujo | 4 flujos | 8 flujos | 16 flujos | Perplejidad WikiText |
|---|---|---|---|---|---|
| Reference (aritmética exacta) | 25,4 | 56,5 | 81,4 | 119,9 | 3,0697 |
| Tuned (recomendado) | 30,2 | 58,5 | 84,0 | 121,0 | 3,0732 (+0,11%) |

Latencia y throughput según longitud de prompt (build tuned, cuatro Spark):

| Longitud de prompt | Tiempo de prompt | Prompt tok/s | Decode tok/s |
|---|---|---|---|
| 4.096 | 2,2 s | 1.885 | 24,2 |
| 32.768 | 20,0 s | 1.642 | 13,2 |
| 131.072 | 108,3 s | 1.211 | 5,3 |

Modo de dos Spark:

| Configuración | 1 flujo | 4 flujos (total) | Perplejidad WikiText |
|---|---|---|---|
| Caché de expertos con respaldo NVMe | 9,2 | aproximadamente 7 | 3,0691 |

Calidad:

| Test | Reference build | Tuned build |
|---|---|---|
| GPQA Diamond (198) | 87,4 | 88,4 |
| MMLU-Pro (700 fijos) | 88,1 | 87,6 |
| AIME 2025 (30 x 4) | 93,3 | 90,0 |

Benchmarks de agente (build tuned):

| Benchmark | Límites oficiales | Límites ampliados |
|---|---|---|
| Terminal-Bench 2.1, Terminus 2 | 16/89 (18,0%) | 27/89 (30,3%) a 6x |
| Cybench, Codex, 3 intentos | 17/40 tareas (45 min) | 25/40 tareas (135 min) |

## Requisitos de hardware

- Checkpoint de 366 GiB en NVFP4; el repositorio no contiene pesos y requiere descargar `thinkingmachines/Inkling-2-Small` en la revisión `e242a97e271095c11bc33ddb3850d37e22917343`.
- Cuatro NVIDIA DGX Spark (GB10) para el modo de referencia y tuned; dos DGX Spark para el modo con caché de expertos en NVMe (aproximadamente 175 GiB de packs por Spark más 13 GiB de checkpoint slim).
- No cabe en GPU de consumo convencional (RTX 4090, etc.): el tamaño del checkpoint y la necesidad de GB10 con kernels Triton específicos excluyen ese escenario.
- Despliegue con vLLM sobre una imagen Docker construida a partir de la imagen de Thinking Machines, con parches de kernels Triton; el repositorio incluye `serve4.sh` y `serve2.sh`.
- Interconexión: el modo de cuatro Spark requiere direcciones, dispositivos RoCE e interfaz configurados en `nodes.conf`.
- Latencia y throughput: ver tablas de la sección de benchmarks (30,2 tok/s en un flujo con cuatro Spark; 9,2 tok/s con dos Spark).
- Requisito crítico de configuración: servir con `--compilation-config.cudagraph_mode=FULL_DECODE_ONLY` o desactivar el prefix caching, porque el modo CUDA graph por defecto corrompe las respuestas tras un acierto de caché de prefijo (coste del 4% en decode de un flujo).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El repositorio documenta únicamente su propio checkpoint base (`thinkingmachines/Inkling-2-Small`) y compara builds de la misma receta (reference frente a tuned), sin referencias a alternativas de otros autores.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una receta de despliegue y depende del checkpoint original de Thinking Machines.
- Modo solo texto: el encoder de visión y el draft DSpark están desactivados en esta receta.
- Bug conocido: con el modo CUDA graph por defecto de vLLM, el prefix caching corrompe las respuestas (aparición de texto basura repetido como signos de exclamación); hay que usar `FULL_DECODE_ONLY` o desactivar el prefix caching.
- El modo de dos Spark está pensado para un solo usuario: más flujos comparten las lecturas de disco y el rendimiento total no escala (aproximadamente 7 tokens/s totales con cuatro usuarios).
- No se ha vuelto a ejecutar la suite de calidad en el modo de dos Spark.
- El decode cae con la longitud de contexto: de 24,2 tok/s a 4K hasta 5,3 tok/s a 131K.
- Sesgos conocidos, idiomas soportados y restricciones adicionales de licencia: no disponibles en la información proporcionada; la licencia del modelo base y de la receta es Apache-2.0.
- La compilación de la imagen y los parches de kernels son específicos de GB10; no se garantiza su funcionamiento en otras arquitecturas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/umzcio/Inkling-2-Small-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Receta en GitHub: https://github.com/zrresearch/inkling-2-sparks
- Sección Two Sparks de la receta: https://github.com/zrresearch/inkling-2-sparks#two-sparks
- Suite de evaluación: https://github.com/zrresearch/evals
