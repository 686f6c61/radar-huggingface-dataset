# RWKV-Agent-Lab/RWKV7-Decision-7.2B-OutputBlock

## Resumen

RWKV7-Decision-7.2B-OutputBlock es un artefacto de investigación publicado por RWKV-Agent-Lab que consiste en un pequeño bloque de salida entrenado (33,7 millones de parámetros, aproximadamente el 0,5 % del backbone) sobre el modelo congelado RWKV7-G1l 7.2B. El bloque lee los estados ocultos de seis capas del backbone y corrige la propia lectura de códigos de opción de un solo token, devolviendo una probabilidad por cada opción en una sola pasada, sin generar texto. No se modifica ningún peso del backbone, que se descarga aparte desde su repositorio original en un commit fijado.

El modelo resuelve un problema acotado: dado un estado (texto o JSON) y preguntas tipadas (verdadero/falso, elección entre opciones, puntuación en niveles ordenados), emitir una distribución de probabilidad sobre las opciones disponibles. Está pensado para tareas de decisión y clasificación, no para generación abierta, y no puede responder fuera del conjunto de opciones que se le proporcionan.

Es relevante ahora porque documenta un resultado negativo con transparencia: en las tareas propias reservadas del autor mejora al modelo sin tocar (+3,1 puntos sobre 36 tareas no vistas, +13,1 en documentos largos), pero no ayuda en una muestra de benchmarks públicos de razonamiento y falló dos de las cinco comprobaciones fijadas antes del experimento. El propio autor recomienda, para uso real, su alternativa afinada por completo RWKV7-Decision-2.9B. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque de salida (output head) entrenado sobre backbone RWKV7 congelado; lectura de estados ocultos de seis capas |
| Parametros totales | 33.655.820 parámetros entrenados en el bloque (el backbone de 7.2B no está incluido en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el backbone se carga en bfloat16; el bloque ocupa 135 MB) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | No especificado en la información disponible (repositorio de 0,1 GB; se ejecuta mediante código Python propio con `trust_remote_code`) |

## Arquitectura y entrenamiento

El componente entrenado es un bloque de salida de 33,7 millones de parámetros que se sitúa sobre el backbone RWKV7-G1l 7.2B completamente congelado. El bloque consume los estados ocultos de seis capas del backbone y produce logits corregidos sobre los códigos de opción de un solo token, de modo que la respuesta se obtiene como una distribución de probabilidad sobre las opciones en una única pasada, sin decodificación autoregresiva de texto. El backbone no se modifica ni se incluye en el repositorio: se descarga desde RWKV/RWKV7-G1l-7.2B-20261031 en el commit `100541a755612fa970f77e04c17d3b25ff7d9d29` y se ejecuta su propio código de modelo.

El entrenamiento se realizó a pequeña escala: según la model card, el 26 de noviembre de 2026 se llevó a cabo una prueba con una décima parte del corpus del autor. El bloque se entrena para corregir la lectura propia del modelo congelado, y la comparación de referencia es exactamente esa lectura sin pesos entrenados y sin temperatura. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card indica que, tras este experimento, el autor abandonó la vía del backbone congelado y pasó a afinar el modelo completo.

## Capacidades

- Clasificación y decisión sobre opciones cerradas: el modelo elige entre hasta 255 opciones nombradas en una sola pasada (más en dos rondas).
- Preguntas de sí/no (`noul`): devuelve la probabilidad de que una afirmación sobre el estado sea verdadera.
- Puntuación en niveles ordenados (`score`): distribución sobre entre 2 y 10 niveles ordenados.
- Procesamiento de estado en texto o JSON, con lectura única del estado para varias preguntas en una misma llamada.
- No genera texto libre: no puede responder fuera de las opciones proporcionadas.
- Idiomas: inglés y chino.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de tickets de soporte: dado un estado JSON con el contenido del ticket, el plan del cliente y el historial, el modelo asigna el equipo responsable entre opciones como facturación, técnico o ventas, y estima la urgencia en una escala ordenada, todo en una sola llamada.
- Detección de intención de reembolso: con la pregunta de tipo sí/no, el modelo devuelve la probabilidad de que el cliente esté solicitando un reembolso, lo que permite umbralizar y enrutar automáticamente sin generación de texto.
- Clasificación de documentos largos: el autor reporta una mejora de +13,1 puntos en documentos largos respecto a la lectura propia del backbone, lo que lo hace adecuado para extraer decisiones sobre estados extensos.
- Enrutamiento de consultas en pipelines: selección entre un conjunto acotado de categorías o colas de procesamiento con una distribución de probabilidad calibrada (error de calibración esperado de 0,025 en las tareas propias no vistas).
- Evaluación automática de afirmaciones: comprobar si una afirmación sobre un estado es verdadera, con probabilidad asociada, para validación de datos o control de calidad.
- Puntuación de severidad o prioridad: asignación de niveles ordenados (por ejemplo, no urgente, pronto, inmediato) con distribución completa, útil en sistemas de alertas.
- Investigación y reproducción: el artefacto incluye scripts y resultados para inspeccionar y reproducir el experimento, incluidos sus fallos, con la opción `--no-block` para comparar contra el backbone sin bloque.

## Benchmarks y rendimiento

Resultados reportados en la model card, comparando el backbone congelado más el bloque frente a la lectura propia del mismo modelo congelado:

| Metrica | 7.2B congelado + bloque | Lectura propia del modelo |
|---|---:|---:|
| Tareas no vistas, filas propias reservadas (36 tareas, n = 11.237) | 55,0 % | 51,9 % |
| Documentos largos, filas propias reservadas (10 tareas, n = 809) | 35,6 % | 22,4 % |
| Log loss por pregunta en tareas no vistas | 1,007 | 1,064 (1,057 con temperatura ajustada y sin pesos entrenados) |
| Error de calibración esperado en tareas no vistas | 0,025 | 0,056 (0,020 con temperatura ajustada y sin pesos entrenados) |
| Muestra de benchmarks públicos de razonamiento (habilidad media, un orden de opciones, n = 2.398) | 14,9 | 16,4 |
| Parámetros entrenados | 33.655.820 | 0 |

La diferencia en la muestra de razonamiento es de −1,5 puntos, con intervalo del 95 % de −4,2 a +1,4 (remuestreo emparejado). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El backbone requiere una GPU CUDA que pueda alojar los aproximadamente 14,4 GB en bfloat16; el bloque en sí ocupa 135 MB.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con suficiente VRAM para el backbone en bfloat16 (por ejemplo, A100, H100 o RTX 4090 de 24 GB) debería poder alojarlo.
- En GPU de consumo: viable en tarjetas con 24 GB o más de VRAM para el backbone en bfloat16; no se documentan opciones de cuantización para reducir requisitos.
- Opciones de despliegue: el repositorio proporciona `rwkv7_output_block.py` y una interfaz Python (`Rwkv7OutputBlock`) que descarga el backbone y ejecuta su código con `trust_remote_code`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-Decision-7.2B-OutputBlock | 33,7 M entrenados sobre backbone de 7,2B | No disponible | Bloque de salida sobre backbone congelado | Apache-2.0 | Hugging Face |
| RWKV7-Decision-2.9B | No disponible | No disponible | Modelo completo afinado; recomendado por el autor para uso real | No disponible | Hugging Face |
| RWKV7-G1l-7.2B (sin bloque) | 7,2B | No disponible | Backbone congelado con lectura propia | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no el modelo de decisión recomendado por el propio autor; para uso real se indica RWKV7-Decision-2.9B.
- No ayuda en la muestra de benchmarks públicos de razonamiento evaluada (−1,5 puntos) y falló dos de las cinco comprobaciones fijadas antes del experimento.
- Solo responde dentro del conjunto de opciones proporcionado; no puede generar respuestas abiertas.
- Idiomas limitados a inglés y chino.
- No se documentan sesgos conocidos ni evaluación específica de alucinación; al ser un clasificador cerrado, el riesgo se traslada a la calibración de probabilidades.
- Requiere descargar y ejecutar el backbone con `trust_remote_code`, lo que implica ejecutar código de terceros.
- La licencia Apache-2.0 permite uso comercial, pero el estado de investigación y los resultados mixtos desaconsejan su uso en producción sin validación propia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-7.2B-OutputBlock
- Modelo base: https://huggingface.co/RWKV/RWKV7-G1l-7.2B-20261031
- Modelo recomendado por el autor: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B
