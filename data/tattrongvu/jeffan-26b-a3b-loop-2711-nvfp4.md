# tattrongvu/Jeffan-26B-A3B-Loop-2711-NVFP4

## Resumen

Jeffan-26B-A3B-Loop-2711-NVFP4 es un checkpoint cuantizado del modelo Jeffan-26B-A3B-Loop-2711, desarrollado por el usuario tattrongvu, que a su vez se construye sobre la arquitectura Inkling-2-Mini de Thinking Machines. No es un modelo generativo de texto al uso: es un modelo de decisión que recibe un estado y un conjunto de preguntas de opción múltiple, y devuelve una probabilidad para cada opción leída de un único forward pass, sin generar tokens. Esto lo sitúa en la categoría de modelos de clasificación y toma de decisiones estructurada.

La arquitectura es un transformer con mezcla de expertos (MoE) y mecanismo de bucle (looped transformer), con 26.388 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B). El checkpoint cuantiza los expertos enrutados en NVFP4 (W4A4) en 20 capas y MXFP8 (W8A8) en 4 capas, manteniendo atención, routers, embeddings y capa de salida en bf16/fp32. El resultado son 20,2 GB de pesos frente a los 52,2 GB del modelo base, lo que reduce drásticamente los requisitos de memoria.

Su relevancia práctica radica en que está diseñado para servirse mediante vLLM en GPUs NVIDIA Blackwell con soporte de tensor cores FP4, exponiendo endpoints específicos (`/v1/systemone` y `/v1/decisions`) para consultas de decisión. Es un componente de infraestructura para sistemas que necesitan puntuar opciones de forma determinista y de baja latencia, no un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y looped transformer (Inkling2LoopForConditionalGeneration) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | Aproximadamente 3B (sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, capas 0-19), MXFP8 W8A8 (capas 20-23); atención, routers, gates, embeddings, capa de salida y normas en bf16/fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato de checkpoint del base, con `hf_quant_config.json`), cuantizado con ModelOpt |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con mezcla de expertos y un mecanismo de bucle (looped transformer), en el que el modelo reutiliza capas de forma iterativa con gates de mensaje y queries específicos del bucle. La cuantización NVFP4 usa valores FP4 E2M1 en bloques de 16 con escalas de bloque FP8 E4M3, mientras que las cuatro capas superiores usan MXFP8 W8A8. Los valores de los expertos son idénticos a los del modelo base, por lo que ambos repositorios contienen los mismos pesos de experto en distinta precisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. El modelo incluye una torre de visión y un modelo draft del base, aunque las lecturas de decisión no utilizan ninguno de los dos. La innovación técnica destacable es el modo de inferencia: en lugar de generar texto, lee probabilidades directamente de la capa de salida en un único forward pass, lo que reduce la latencia y elimina la variabilidad de la decodificación autoregresiva.

## Capacidades

- Toma de decisiones estructurada: responde preguntas de opción múltiple devolviendo una probabilidad por opción en un solo forward pass, sin generación de tokens.
- Formato System One: acepta un estado y un mapa de preguntas de tipo `choice`, `noul` y `score` a través de `/v1/systemone`.
- API Decisions compatible con OpenAI: expone `/v1/decisions`, accesible también mediante `client.decisions.create` del SDK de OpenAI.
- Clasificación de texto: la pipeline declarada es `text-classification`, orientada a la puntuación de alternativas.
- Soporte de múltiples preguntas sobre un mismo estado: permite agrupar hasta 255 preguntas sobre un estado en una sola petición, con reutilización de caché de prefijo.
- Capacidades multimodales del base: incluye torre de visión, aunque no se emplea en las lecturas de decisión.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.

## Casos de uso

- Enrutamiento y clasificación de decisiones en producción: el modelo puntúa opciones discretas con probabilidades calibradas en un único forward pass, lo que permite integrarlo en pipelines de decisión deterministas con latencia mediana de 19,9 ms por petición en una B200.
- Sistemas de recomendación basados en estado: dado un estado del usuario y un conjunto de candidatos, devuelve una probabilidad por candidato; la caché de prefijo permite reutilizar el estado entre múltiples preguntas (de 1.349 ms en frío a 312 ms en caliente para 255 preguntas sobre un estado mediano).
- Moderación y filtrado de contenido: la formulación como preguntas de opción múltiple permite clasificar textos en categorías predefinidas con puntuaciones numéricas, útil para umbrales ajustables.
- Evaluación automática de respuestas: puede puntuar alternativas generadas por otros modelos como parte de un pipeline de evaluación, aprovechando el endpoint `/v1/decisions` y su compatibilidad con el SDK de OpenAI.
- Selección de acciones en agentes: como componente de política que elige entre acciones discretas dado un estado, con throughput de hasta 467 preguntas por segundo a concurrencia 128 en una B200.
- Servicio de clasificación a gran escala: el barrido de concurrencia muestra 186-195 req/s sostenidos con hasta 256 clientes concurrentes, adecuado para backends de clasificación con SLA de latencia moderada.
- Investigación en modelos de decisión: al ser un checkpoint cuantizado de un modelo de decisión abierto, sirve para reproducir y comparar resultados del Jev Decision Index en hardware Blackwell.

## Benchmarks y rendimiento

Resultados del autor sobre las 140.178 peticiones públicas del Jev Decision Index 0.3, servidas mediante vLLM en una NVIDIA B200 por shard. No es un resultado oficial del leaderboard, ya que desde la edición 0.4 la puntuación Full procede de tests privados.

| Modelo | Indice publico | Knowledge | Language | Retrieval | Tools | Arts | Full leaderboard |
|---|---:|---:|---:|---:|---:|---:|---:|
| Jeffan-26B-A3B-Loop-2711-NVFP4 (ejecucion del autor) | 61,23 | 46,7 | 65,4 | 57,9 | 85,2 | 50,9 | – |
| Jeffan-26B-A4B-2511 (Gemma-4-26B-A4B), ejecucion del autor | 67,02 | 53,9 | 69,4 | 70,1 | 84,3 | 57,0 | – |
| Jeffan-27B-1211 (Qwen3.8-27B), ejecucion del autor | 73,39 | 62,5 | 75,3 | 76,1 | 89,5 | 61,9 | 70,30 |
| Jeffan-31b-1710 (Gemma-4-31B), ejecucion del autor | 73,15 | 63,2 | 76,1 | 72,2 | 89,5 | 63,5 | 69,75 (v0.4.1) |
| karpo-decision-31B, leaderboard | 75,05 | | | | | | 73,86 |
| GLiDE 27B, leaderboard | 72,49 | | | | | | 73,37 |
| REAX 1.3, leaderboard | 73,71 | | | | | | 72,64 |

En una muestra de 4.150 peticiones del suite público, el modelo obtiene 61,90 (63,22 excluyendo HLE), con latencia mediana de 21,7 ms y p95 de 163 ms. Sobre el suite completo, una petición a la vez: mediana de 19,9 ms y p95 de 65 ms por petición.

Barrido de concurrencia (bucle cerrado, latencias en ms):

| c | req/s `/v1/systemone` | preguntas/s | p50 | p95 | p99 |
|---:|---:|---:|---:|---:|---:|
| 1 | 44,96 | 109,1 | 18 | 42 | 97 |
| 8 | 129,13 | 309,4 | 43 | 136 | 410 |
| 32 | 186,55 | 446,5 | 97 | 534 | 842 |
| 128 | 194,68 | 467,1 | 473 | 1.196 | 2.493 |
| 256 | 186,97 | 448,8 | 1.407 | 1.728 | 4.975 |

Sin errores en ningún nivel de concurrencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,2 GB de pesos; el modelo requiere tensor cores FP4, por lo que no basta con memoria, sino que se necesita hardware Blackwell.
- GPU recomendadas: NVIDIA B200 (medido por el autor). El modelo está pensado para GPUs NVIDIA Blackwell con soporte NVFP4. No se ha medido en RTX PRO 6000.
- ¿Cabe en GPU consumer? No hay datos que lo confirmen; la dependencia de tensor cores FP4 limita la compatibilidad a la generación Blackwell, y no se han publicado mediciones en GPUs de consumo.
- Opciones de despliegue: vLLM (nightly `8d5e012ab` con el plugin `inference/vllm_decisions/`); transformers carga el repositorio bf16, no este checkpoint cuantizado. vLLM estándar devuelve HTTP 501 en estos endpoints al no tener estrategia de lectura para Inkling-2.
- Latencia y throughput: mediana de 19,9 ms y p95 de 65 ms por petición en el suite público; hasta 467 preguntas por segundo a concurrencia 128 y 448,8 a concurrencia 256 en una B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Indice publico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeffan-26B-A3B-Loop-2711-NVFP4 | 26,4B totales, ~3B activos | No disponible | 61,23 | Apache 2.0 | Hugging Face, requiere vLLM con plugin |
| Jeffan-27B-1211 (Qwen3.8-27B) | 27B | No disponible | 73,39 | No disponible en esta ficha | Hugging Face |
| Jeffan-31b-1710 (Gemma-4-31B) | 31B | No disponible | 73,15 | No disponible en esta ficha | Hugging Face |
| karpo-decision-31B | 31B | No disponible | 75,05 | No disponible en esta ficha | Leaderboard |
| GLiDE 27B | 27B | No disponible | 72,49 | No disponible en esta ficha | Leaderboard |
| REAX 1.3 | No disponible | No disponible | 73,71 | No disponible en esta ficha | Leaderboard |

El modelo se sitúa por debajo de las alternativas comparadas en el índice público, con la ventaja de un menor tamaño de pesos (20,2 GB) y una licencia Apache 2.0 explícita.

## Limitaciones y advertencias

- Rendimiento inferior a alternativas de tamaño similar en el Jev Decision Index público (61,23 frente a 67-75 de los modelos comparados), especialmente en Knowledge (46,7) y Arts (50,9).
- No dispone de puntuación Full en el leaderboard oficial: desde la edición 0.4 esa métrica solo la calcula el leaderboard con tests privados.
- Requiere hardware NVIDIA Blackwell con tensor cores FP4; no es desplegable en GPUs anteriores ni en CPU.
- vLLM estándar no soporta los endpoints de decisión de Inkling-2 (HTTP 501); es necesario el plugin específico y una versión nightly concreta de vLLM, lo que introduce riesgo de incompatibilidad en producción.
- No es un modelo generativo: no produce texto libre, solo probabilidades sobre opciones predefinidas, lo que limita su uso a tareas de clasificación y decisión.
- No hay información publicada sobre sesgos, riesgo de alucinación, cobertura idiomática ni composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias (Inkling-2-Mini, plugin de vLLM) deben verificarse por separado.
- El checkpoint incluye torre de visión y modelo draft del base que no se usan en las lecturas de decisión, lo que añade peso innecesario al repositorio.
- No se ha validado el rendimiento en GPUs distintas de la B200 (por ejemplo, RTX PRO 6000).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tattrongvu/Jeffan-26B-A3B-Loop-2711-NVFP4
- Modelo base: https://huggingface.co/tattrongvu/Jeffan-26B-A3B-Loop-2711
- Modelo original Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
