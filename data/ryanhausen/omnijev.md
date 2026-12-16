# ryanhausen/OmniJev

## Resumen

OmniJev v1.1 es un adaptador de decisión multimodal ("omni-modal decision adapter") desarrollado por el usuario ryanhausen como fork del repositorio original de tinnel123, construido sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo generativo al uso: en lugar de producir texto libre, devuelve probabilidades tipadas de elección, "noul" y puntuación (typed choice/noul/score probabilities), lo que lo orienta a tareas de toma de decisiones sobre entradas multimodales (imágenes, vídeo, audio, estados de juego, interfaces web, etc.).

Técnicamente se distribuye como un conjunto de pesos LoRA junto con cabezas de decisión y ordinales, embeddings de tokens añadidos y ficheros de tokenizer/processor, todo bajo licencia Apache 2.0. El backbone completo de Qwen3.5-4B no se incluye y debe descargarse por separado. El repositorio ocupa unos 0.9 GB y requiere la ruta de inferencia "prefix-branch" de Qwen3.5.

Su relevancia radica en que propone una interfaz de decisión estructurada y evaluable (con métricas de calibración como ECE) para agentes y sistemas que necesitan elegir acciones o respuestas entre candidatos en lugar de generar texto, cubriendo 30 familias de tareas que van desde control de Android y robótica hasta juegos de mesa, VQA o seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (ruta de inferencia prefix-branch) con cabezas de decisión y ordinales |
| Parametros totales | No disponible (el adaptador se publica en variantes de 0.8B, 2B y 4B sobre el backbone Qwen3.5; este repo corresponde a la variante 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) más ficheros de tokenizer y processor; no incluye el backbone completo |

## Arquitectura y entrenamiento

OmniJev se implementa como un adaptador PEFT (LoRA) acoplado a Qwen/Qwen3.5-4B, acompañado de cabezas de decisión y ordinales, embeddings de tokens añadidos y ficheros de tokenizer/processor. La inferencia sigue la ruta "prefix-branch" de Qwen3.5 y el modelo no genera texto: emite probabilidades tipadas de elección, "noul" y puntuación. La versión v1.1 lee todas las imágenes fijas como un panel numerado, aplica un sesgo "noul" opcional del checkpoint antes del escalado por temperatura y trata un estado de vídeo como un mosaico de fotogramas; la variable de entorno `MSO_NO_PANELS=1` restaura la ruta histórica de primera imagen para comparaciones controladas.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El repositorio incluye un `release_manifest.json` con sumas SHA-256 y mantiene la revisión `pre-v1.1-20260926` para los pesos anteriores. Existe una versión v1.2 experimental con una interfaz de acción descrita en la documentación del proyecto, pero este repositorio sigue conteniendo los pesos de v1.1.

## Capacidades

- Toma de decisiones estructurada: devuelve probabilidades tipadas de elección, "noul" y puntuación en lugar de texto generado.
- Procesamiento multimodal: maneja imágenes fijas (como panel numerado), vídeo (como mosaico de fotogramas) y, según las familias evaluadas, audio.
- Evaluación en 30 familias de tareas, incluyendo control de Android, Atari, ajedrez, Gomoku, Xiangqi, eventos, juegos, texto largo, VQA, navegación web, robótica (roboarena_wrist, robot_long), seguridad y pilot_web.
- Calibración de confianza: reporta ECE (Expected Calibration Error) por familia, relevante para decisiones con umbral.
- Soporte multilingüe limitado a inglés y chino.
- No dispone de generación de texto libre ni de tool calling/function calling documentados.
- No se documenta soporte de agentes multi-paso ni modo "thinking".

## Casos de uso

- Control de interfaces Android: el modelo puede seleccionar la siguiente acción sobre pantallas capturadas, con una precisión de 77.30% en la familia androidcontrol (v1.1 4B), adecuado para agentes de automatización de dispositivos.
- Toma de decisiones en robótica: en tareas como roboarena_wrist (67.80%) y robot_long (85.04%) el adaptador elige acciones a partir de observaciones visuales, útil en planificación de manipulación.
- Moderación y seguridad: la familia safety alcanza 99.53% en v1.1 4B, lo que permite usar el modelo como clasificador de decisiones de seguridad sobre imágenes (conjunto HaGRID según la model card).
- Selección de respuestas en VQA con candidatos: con la respuesta correcta entre las opciones, la familia vqa alcanza 93.47% en v1.1 4B, útil para reranking de respuestas candidatas en pipelines de pregunta-respuesta visual.
- Agentes de navegación web: las familias web (76.80%), webtest (77.40%) y pilot_web (75.80%) permiten elegir acciones sobre páginas web, aplicable a automatización de flujos en navegador.
- Clasificación de eventos y estados en vídeo: la familia events alcanza 89.13% y video 62.81%, adecuado para detectar eventos en secuencias y disparar acciones.
- Juegos de mesa y entornos de juego: chess2 (62.40%), gomoku (70.60%), snake (84.47%) y game (90.36%) permiten integrar el adaptador como política de decisión en entornos de juego.
- Análisis de texto largo con decisión: la familia longtext alcanza 80.28%, útil para tareas de selección sobre documentos extensos.

## Benchmarks y rendimiento

Resultados agregados por modelo (30 familias, métricas del proyecto, no benchmarks oficiales):

| Modelo | Familias | Preguntas | Macro accuracy % | Micro accuracy % | ECE medio por familia % |
|---|---:|---:|---:|---:|---:|
| Base 0.8B | 30 | 21,456 | 40.07 | 40.04 | 20.83 |
| SFT 0.8B | 30 | 41,951 | 47.86 | 48.09 | — |
| v1.1 0.8B | 30 | 41,975 | 64.52 | 65.40 | 4.30 |
| Base 2B | 30 | 21,456 | 36.30 | 35.94 | 34.21 |
| v1.1 2B | 30 | 41,975 | 64.46 | 65.42 | 6.27 |
| Base 4B | 30 | 21,456 | 40.12 | 39.79 | 30.04 |
| v1.1 4B | 30 | 41,975 | 70.00 | 70.82 | 5.89 |

Resultados por familia seleccionados (v1.1 4B frente a Base 4B):

| Familia | Base 4B | v1.1 4B |
|---|---:|---:|
| androidcontrol | 28.81 | 77.30 |
| events | 55.56 | 89.13 |
| game | 15.36 | 90.36 |
| longtext | 59.40 | 80.28 |
| robot_long | 29.36 | 85.04 |
| safety | 67.90 | 99.53 |
| snake | 44.86 | 84.47 |
| vqa | 85.73 | 93.47 |
| web | 31.28 | 76.80 |
| webtest | 30.45 | 77.40 |

Advertencias de la model card: la tabla no es una ablación con muestras emparejadas; los modelos base usan probabilidades de respuesta candidata (`A1_raw`) con hasta 1,000 preguntas por familia, mientras que OmniJev y SFT usan unas 1,500. La fila `genmcq` está retirada por etiquetas yes/no generadas incorrectamente; las predicciones válidas de opción múltiple puntúan 56.67% / 68.40% / 77.07% para 0.8B / 2B / 4B (750 preguntas cada una) y son tareas propias del proyecto, no benchmarks oficiales. El 56.05% de Mario no es precisión de siguiente acción (43.52% sobre 193 preguntas) y los replays no establecen juego en bucle cerrado. El 93.47% de OK-VQA es selección de candidato con la respuesta correcta suministrada, no VQA abierta oficial. La fila POPE cubre solo su subconjunto aleatorio y safety cubre HaGRID. Base/SFT y los modelos de decisión no se evaluaron sobre muestras idénticas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al requerir el backbone Qwen3.5-4B completo más el adaptador, la inferencia en precisión nativa (bf16/fp16) rondaría los 8-10 GB solo para pesos del backbone, sin contar overhead de activaciones ni del procesamiento multimodal.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 4B en bf16 es en principio viable en GPUs de consumo con 12-16 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio usa la librería `peft` y una ruta de inferencia específica (`mso.infer.MSO1`) con la ruta prefix-branch de Qwen3.5; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (macro acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniJev v1.1 4B | Adaptador sobre Qwen3.5-4B | No disponible | 70.00% (30 familias, métricas propias) | Apache 2.0 | HF (ryanhausen/OmniJev, fork de tinnel123/OmniJev) |
| SFT 0.8B (mismo proyecto) | 0.8B | No disponible | 47.86% | Apache 2.0 | HF (tinnel123/OmniJev) |
| Base Qwen3.5-4B | 4B | No disponible | 40.12% (probabilidades de candidato) | No disponible en la información | HF (Qwen/Qwen3.5-4B) |

No se dispone de comparativas con modelos externos de decisión multimodal en la información proporcionada.

## Limitaciones y advertencias

- No genera texto: solo emite probabilidades de elección, "noul" y puntuación; no sirve para tareas generativas.
- Los resultados publicados no constituyen una ablación con muestras emparejadas; los tamaños de muestra difieren entre modelos base y adaptadores.
- La fila `genmcq` está retirada por etiquetas incorrectas y las medias macro/micro antiguas no deben tratarse como rendimiento validado.
- El 56.05% de Mario no es precisión de siguiente acción (43.52% sobre 193 preguntas) y los replays no demuestran juego en bucle cerrado.
- El 93.47% de OK-VQA es selección de candidato con la respuesta correcta suministrada, no VQA abierta.
- La fila POPE cubre solo su subconjunto aleatorio y safety cubre HaGRID.
- Idiomas limitados a inglés y chino.
- Requiere descargar Qwen/Qwen3.5-4B por separado; el backbone no está incluido en el repositorio.
- v1.2 es experimental y este repositorio sigue conteniendo pesos v1.1.
- Licencia Apache 2.0 permite uso comercial, pero las métricas publicadas son del proyecto y no benchmarks oficiales.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ryanhausen/OmniJev
- Repositorio original: https://huggingface.co/tinnel123/OmniJev
- Código: https://github.com/tinnel123666888/OmniJev
- README en chino: https://github.com/tinnel123666888/OmniJev/blob/main/README_zh.md
- Métricas: https://github.com/tinnel123666888/OmniJev/blob/main/results_v11_zh.md
- Informes legibles por máquina: https://github.com/tinnel123666888/OmniJev/blob/main/results_v11.json
- Documentación v1.2 experimental: https://github.com/tinnel123666888/OmniJev/blob/main/docs/v12_development.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
