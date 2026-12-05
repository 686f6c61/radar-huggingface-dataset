# Remek/basal-3.0-max

## Resumen

basal-3.0-max es un modelo de decisión tipada de 11.167.748.096 parámetros (11B), desarrollado por Remek y construido mediante fine-tuning sobre speakleash/Bielik-PL-11B-v3.0-Instruct. Su particularidad es que no genera texto libre: lee un estado (un mensaje, un documento, pasajes recuperados o la traza de un agente) y responde preguntas tipadas —`choice`, `noul` (sí/no), `score`, `act` y `tool`— devolviendo una probabilidad calibrada para cada respuesta permitida en un único forward pass.

El modelo se distribuye con licencia Apache 2.0 y soporta polaco e inglés. Su lectura bidireccional del prompt (hasta 4.096 tokens de contexto, con lectura causal más allá de ese límite) exige el motor propio basal-serve con la opción `--llama-graph on`; los ficheros GGUF para llama.cpp y Ollama funcionan en modo causal con un coste medido que el autor documenta en la ficha GGUF.

Es relevante porque ataca un nicho concreto —clasificación y enrutamiento con calibración probabilística— donde los LLM generativos son caros e imprecisos. En el benchmark Werdykt 2.0 alcanza 0.8156 de exactitud macro, superando a basal-2.0-max en 3,16 puntos y a Bielik-One-11B-v3.1-r1 en 11,30 puntos, y queda a la par de basal-omni-1.1-max (12B).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivada de Bielik-PL-11B-v3.0-Instruct), lectura bidireccional hasta 4.096 tokens de prompt |
| Parámetros totales | 11.167.748.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en lectura bidireccional; prompts más largos en lectura causal |
| Tipos de cuantización | FP8 (soportado por basal-engine); GGUF para llama.cpp/Ollama (modo causal) |
| Idiomas soportados | pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible |

## Arquitectura y entrenamiento

El modelo parte de Bielik-PL-11B-v3.0-Instruct, un transformer decoder de 11B parámetros, y se ajusta para una tarea distinta a la generación: emitir decisiones tipadas con probabilidad calibrada en un solo forward pass. La innovación principal es la lectura bidireccional del prompt en los primeros 4.096 tokens, de modo que cada token ve el estado completo y la pregunta; por encima de ese límite la lectura pasa a ser causal. Esta bidireccionalidad solo la implementa basal-serve con `--llama-graph on`, y el servidor se niega a arrancar sin ese flag.

El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta que el modelo se sirve con calibración incluida (CALIBRATION.llamagraph.json) y que el motor basal 3.0.3 produce probabilidades idénticas bit a bit a basal 3.0.2 (build 1bd1bba2), versión sobre la que se midieron los resultados de la ficha, en las 8.560 decisiones de test leídas de una en una.

## Capacidades

- Decisión tipada con probabilidad calibrada: responde preguntas `choice`, `noul` (sí/no), `score`, `act` y `tool` sobre un estado dado, sin generar texto.
- Clasificación y enrutamiento: asignación de categorías (por ejemplo, departamento de destino de una reclamación) con distribución de probabilidad sobre las opciones permitidas.
- Function calling / tool selection: el tipo `tool` permite elegir herramienta entre un conjunto de opciones.
- Soporte de agentes: puede leer trazas de agente como estado y decidir el siguiente paso (`act`).
- Procesamiento de documentos y pasajes recuperados: acepta mensajes, documentos y contexto RAG como estado de entrada.
- Multilingüe: polaco e inglés, con rendimiento medido en ambos.
- Calibración de confianza: cada respuesta lleva asociada una probabilidad, útil para umbrales y abstención.
- No genera texto libre ni mantiene conversación generativa: es un modelo de decisión, no un chatbot.

## Casos de uso

- Enrutamiento de tickets de soporte: el tipo `choice` asigna cada mensaje entrante al departamento correcto (tarjetas, banca online, préstamos) con probabilidad calibrada, tal como muestra el ejemplo de la model card.
- Moderación y filtrado con umbral: el tipo `noul` permite decidir sí/no sobre si un contenido cumple una política, usando la probabilidad para fijar el umbral de revisión humana.
- Clasificación de documentos en pipelines RAG: dado un documento y pasajes recuperados, decide la categoría o la relevancia sin coste de generación.
- Selección de herramienta en agentes: el tipo `tool` elige qué función invocar en un flujo multi-paso a partir de la traza del agente.
- Puntuación y ranking: el tipo `score` asigna una puntuación calibrada a candidatos, útil para reranking o priorización.
- Decisión de siguiente acción en agentes: el tipo `act` determina el paso siguiente de un agente a partir de su estado, en una sola pasada y con latencia baja.
- Control de calidad y abstención: gracias a la calibración, se puede derivar a revisión humana cuando la probabilidad máxima cae por debajo de un umbral.

## Benchmarks y rendimiento

Resultados de Werdykt 2.0 (5.000 ítems, 20 celdas, exactitud macro con IC 95 %):

| Modelo | Exactitud macro | PL | EN |
|---|---|---|---|
| basal-3.0-max | 0.8156 [0.8054, 0.8252] | 0.8132 | 0.8180 |
| basal-2.0-max | 0.7840 [0.7736, 0.7946] | 0.7868 | 0.7812 |
| basal-omni-1.1-max | 0.8206 [0.8112, 0.8300] | 0.8188 | 0.8224 |
| Bielik-One-11B-v3.1-r1 | 0.7026 [0.6912, 0.7142] | 0.7076 | 0.6976 |

Diferencias pareadas de basal-3.0-max: +3,16 pt [+2,22, +4,10] frente a basal-2.0-max; -0,50 pt [-1,54, +0,54] frente a basal-omni-1.1-max (intervalo incluye 0); +11,30 pt [+10,10, +12,52] frente a Bielik-One-11B-v3.1-r1.

Resultados en los conjuntos de la release:

| Benchmark | basal-2.0-max | basal-omni-1.1-max | basal-3.0-max |
|---|---|---|---|
| Decisiones en polaco (7.081 ítems) | 0.9379 | 0.9441 | 0.9376 |
| Polaco general (3.079 ítems) | 0.8100 | 0.8009 | 0.8084 |
| PL-Real-300 (300 ítems) | 0.9700 | 0.9733 | 0.9700 |
| Corpus inglés (1.479 ítems) | 0.6714 | 0.7214 | 0.7032 |
| Panel inglés (10 tareas) | 0.7182 | 0.7641 | 0.8065 |

Resultados de Werdykt-MAX v1.3.0 (split de descubrimiento):

| Modelo | Overall | PL | EN | Full4 |
|---|---|---|---|---|
| basal-3.0-max | 67.10 | 70.00 | 64.20 | 63.69 |
| basal-2.0-max | 57.00 | 57.10 | 56.90 | 54.36 |
| basal-omni-1.1-max | 77.87 | 78.00 | 77.73 | 71.39 |
| Bielik-One-11B-v3.1-r1 | 50.63 | 49.43 | 51.83 | 48.68 |

En Werdykt-MAX, basal-3.0-max supera a basal-2.0-max en +10,10 pp [+7,62, +12,56] y queda por detrás de basal-omni-1.1-max en -10,77 pp (el intervalo de la comparación aparece truncado en la información disponible).

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 22 GB de pesos, más overhead del motor; el repo ocupa 22,3 GB. En FP8 se reduce a la mitad, aproximadamente 11 GB de pesos.
- GPU recomendadas: NVIDIA H100 80GB y RTX PRO 6000 Blackwell Max-Q son las usadas en las mediciones del autor; se requiere driver CUDA 12.8 o superior.
- Consumer GPU: en FP8 (unos 11 GB de pesos) podría caber en GPUs de 16 GB o más, aunque el autor no documenta pruebas en consumer; en bf16 requiere al menos 24 GB.
- Despliegue: basal-serve (obligatorio para lectura bidireccional, con `--llama-graph on`), imagen Docker `ghcr.io/rkinas/basal-serve:3.0.3`; llama.cpp y Ollama solo en modo causal vía GGUF, con coste medido.
- Latencia y throughput: el autor indica que basal-3.0-max en FP8 es más rápido que basal-omni-1.1-max; no se publican cifras concretas de latencia o tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Werdykt 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-3.0-max | 11B | 4.096 (bidireccional) | 0.8156 | Apache 2.0 | Hugging Face + basal-serve |
| basal-omni-1.1-max | 12B | no disponible | 0.8206 | no disponible | basal-serve |
| basal-2.0-max | no disponible | no disponible | 0.7840 | no disponible | basal-serve |
| Bielik-One-11B-v3.1-r1 | 11B | no disponible | 0.7026 | no disponible | Hugging Face (adaptador) |

basal-3.0-max se sitúa a la par de basal-omni-1.1-max en Werdykt 2.0 y por detrás en Werdykt-MAX, pero por delante de basal-2.0-max y de Bielik-One-11B-v3.1-r1 en ambos. Frente a un LLM generativo de tamaño similar, la ventaja es la latencia de una sola pasada y la calibración; la desventaja es que no genera texto.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde preguntas tipadas sobre un estado.
- La lectura bidireccional solo funciona con basal-serve y `--llama-graph on`; en llama.cpp u Ollama (GGUF) la lectura es causal y el rendimiento se degrada según el coste documentado en la ficha GGUF.
- Contexto limitado a 4.096 tokens en modo bidireccional; más allá se lee de forma causal.
- Solo polaco e inglés; no hay soporte documentado de otros idiomas.
- El rendimiento en inglés es inferior al de polaco en varios conjuntos (por ejemplo, 0.7032 en el corpus inglés frente a 0.9376 en decisiones en polaco).
- Los resultados de Werdykt 2.0 son de una sola ejecución por modelo y sin modo determinista; ejecuciones repetidas con pequeñas diferencias de serving movieron la puntuación hasta 0,3 pt.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; la calibración mitiga parcialmente la sobreconfianza, pero no la elimina.
- Licencia Apache 2.0 permite uso comercial, pero el motor basal-serve y sus dependencias deben verificarse por separado.
- Requiere driver CUDA 12.8 o superior y GPU NVIDIA; no hay soporte documentado para CPU ni otras aceleradoras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-3.0-max
- Modelo base: https://huggingface.co/speakleash/Bielik-PL-11B-v3.0-Instruct
- Repositorio del motor basal: https://github.com/rkinas/basal
- Release del motor basal 3.0.3: https://github.com/rkinas/basal/archive/refs/tags/v3.0.3.tar.gz
- Imagen Docker: ghcr.io/rkinas/basal-serve:3.0.3
