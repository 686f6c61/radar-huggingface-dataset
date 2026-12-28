# shardiolabs/shardio-decide-1-FP8

## Resumen
Shardio Decide 1 es un modelo de decisión sobre texto desarrollado por Shardio Labs, afinado a partir del backbone `Qwen/Qwen3.8-27B` y publicado en dos variantes: BF16 (48,6 GiB de pesos del backbone) y FineGrainedFP8 (25,9 GiB). Su función no es generar texto, sino responder preguntas tipadas sobre un estado documental: recibe un `state` textual y un conjunto de `questions` con tipo (`noul`, `choice`, `score`) y devuelve respuestas estructuradas con probabilidades calibradas sin emitir ni un solo token de salida (`output_tokens: 0`).

Esta característica lo sitúa en la categoría de modelos "system-one" de decisión, orientados a evaluación, enrutado y clasificación de alta precisión más que a generación libre. El modelo implementa la API `POST /v1/systemone` del stack Shardio Keystone y está diseñado para peticiones HTTP de baja latencia: en una NVIDIA H200 con CUDA graphs mide 37,5 ms p50 en BF16 y 54,0 ms p50 en FP8 en sondas HTTP de 30 repeticiones.

Es relevante ahora porque propone una alternativa medible a los modelos de razonamiento generativo para tareas de decisión: frente a decodificar cadenas de pensamiento, evalúa preguntas directamente sobre representaciones internas del documento y produce distribuciones calibradas (ECE de 0,0113 en BF16 y 0,0120 en FP8 mediante calibración por pregunta con validación cruzada de 5 pliegues). La versión FP8 reduce un 46,6 % el peso del backbone con una pérdida media de 0,16 puntos en la puntuación compuesta de seis suites.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone híbrido Gated DeltaNet + GQA (`Qwen/Qwen3.8-27B`) con sufijo bidireccional, 16 tokens marcadores aprendidos y `DecisionHeads` de tipo Set-Transformer de 2 capas sobre 4 capas del backbone |
| Parámetros totales | No disponible (el backbone es de 27B; las cabezas de decisión no reportan recuento) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explícita; las mediciones cubren de 64 a 2.048 tokens y hay una sonda needle de 34.380 tokens y una prueba LongBench-v2 con truncado head+tail a 48k caracteres |
| Tipos de cuantización | BF16 (48,6 GiB de backbone) y FineGrainedFP8 (25,9 GiB, bloques 128×128 E4M3) |
| Idiomas soportados | Inglés y multilingüe (Global-MMLU-Lite evaluado en 6 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FineGrainedFP8) |

## Arquitectura y entrenamiento
El modelo parte del backbone híbrido Gated DeltaNet + GQA de `Qwen/Qwen3.8-27B`. El flujo de inferencia lee el estado documental de forma causal y, a continuación, codifica un sufijo bidireccional que contiene la pregunta, el catálogo de opciones, 16 tokens marcadores fijos aprendidos, un marcador de decisión y las ranuras de voto por opción. Las puntuaciones finales las producen unas `DecisionHeads` de tipo Set-Transformer de 2 capas que operan sobre cuatro capas seleccionadas del backbone (taps). Las opciones de tipo `choice` se ordenan de forma canónica, lo que se traduce en 0 cambios de orden en 90 familias de simetría, y las probabilidades se calibran con una calibración sensible a la longitud mediante validación cruzada de 5 pliegues a nivel de pregunta (ECE de 0,0113 en BF16 y 0,0120 en FP8).

En cuanto a los datos, los manifiestos de entrenamiento, contexto largo y pulido registran corpus públicos con licencias permisivas (Apache-2.0, MIT, CC-BY-4.0, ODC-BY). La auditoría de datos de entrenamiento filtró 19 coincidencias y dejó cero coincidencias sin resolver de hashes o de 13-gramas frente a 6.349 filas de evaluación protegidas. El entrenamiento incluyó 4.230 peticiones en formato Paperclip provenientes de 2.115 documentos sintéticos, de las cuales 2.100 se reutilizaron en la etapa final de pulido, sin coincidencias exactas de documento con los 60 documentos de evaluación. No se detalla el número de tokens de entrenamiento ni si se empleó RLHF o DPO.

## Capacidades
- Decisión tipada sobre texto con tres tipos de pregunta (`noul`, `choice` y `score`), devolviendo respuestas estructuradas y probabilidades.
- Calibración de probabilidades a nivel de pregunta, con ECE medido de 0,0113 (BF16) y 0,0120 (FP8).
- Procesamiento de múltiples preguntas sobre un mismo documento con caché de prefijo en el servidor y evaluaciones múltiples (`passes > 1`).
- Salida con cero tokens generados (`output_tokens: 0`), lo que elimina la dependencia de decodificación autoregresiva en la respuesta.
- Evaluación multilingüe: 92,22 % (BF16) y 93,33 % (FP8) en Global-MMLU-Lite en 6 idiomas.
- Manejo de preguntas de opción múltiple de hasta 10 opciones (MMLU-Pro).
- Capacidad de evaluación de llamadas/decisiones (`When2Call`), conmutación de tipo de respuesta y clasificación de relevancia (sonda BRIGHT con nDCG@10 de 0,9604).
- No se documentan capacidades de generación de texto libre, visión, audio ni tool calling en el sentido clásico; el despliegue es vía la API `POST /v1/systemone`.

## Casos de uso
- Enrutado de consultas en atención al cliente: el modelo recibe el texto del usuario como `state` y un catálogo de intenciones como `questions` de tipo `choice`, y devuelve la intención con probabilidad calibrada, lo que permite fijar umbrales de confianza y delegar a un humano los casos inciertos.
- Clasificación de tickets y correos con varias preguntas por documento: gracias a la caché de prefijo compartido (`passes > 1`), se pueden evaluar decenas de preguntas sobre el mismo estado en una sola petición HTTP, con latencias p50 de 150,6 ms (BF16) en el panel de 120 peticiones multi-pregunta.
- Filtrado o moderación de contenido: usando preguntas `score` sobre el texto, se obtiene una puntuación calibrada apta para umbrales de política sin coste de generación.
- Reranking en pipelines de búsqueda y recuperación: la sonda BRIGHT con nDCG@10 de 0,9604 y la capacidad de evaluar pares de documentos lo hacen utilizable como reranker de baja latencia.
- Evaluación automática de calidad de respuestas (RewardBench-2): con 71,67 % (BF16) y 73,33 % (FP8) con ECE bajo, puede emplearse como juez de comparaciones de 4 vías en pipelines de evaluación interna.
- Decisión en agentes y sistemas de control: al devolver probabilidades calibradas en lugar de texto, se integra en lógica de decisión determinista (llamada a herramientas, escalado de nivel, parada anticipada) sin parseo de salida del modelo.
- Análisis de documentos largos: con soporte de truncado head+tail a 48k caracteres en LongBench-v2 y una sonda needle de 34.380 tokens, sirve para responder preguntas de verificación sobre contratos o informes extensos.

## Benchmarks y rendimiento

Evaluación de seis suites con pesos del índice Artificial Analysis Decision Index v2.1 (`aa_v21_proxy`, no es un envío oficial a AA). Autoevaluado en H200/H100 con 0 errores y bootstraps pareados por clúster de 5.000 extracciones (`seed=42`).

| Modelo | Paperclip (30%) | EvalSafe (15%) | Omniscience (15%) | HLE-MC (15%) | Symmetry (15%) | When2Call (10%) | Puntuación seis suites |
|---|---:|---:|---:|---:|---:|---:|---:|
| Shardio Decide 1 | 86,61 | 81,05 | 90,48 | 38,80 | 99,92 | 92,56 | 81,78 |
| Shardio Decide 1 FP8 | 86,37 | 81,11 | 90,20 | 38,53 | 99,89 | 92,48 | 81,62 |
| Shardio Decide 1 Flash | 74,14 | 75,63 | 86,45 | 39,35 | 99,84 | 91,15 | 76,55 |
| fastino/GLiDE-9B | 54,05 | 81,78 | 90,51 | 44,72 | 99,86 | 91,14 | 72,86 |
| Clef-Flash (v1) | 54,59 | 75,99 | 91,18 | 43,63 | 96,82 | 79,75 | 70,50 |
| Nemotron 3.5 Decision 8B | 46,14 | 81,25 | 90,45 | 44,80 | 99,95 | 91,05 | 70,41 |

Intervalos de confianza pareados (Shardio Decide 1): frente a GLiDE-9B, +8,92 [+6,19; +11,42]; frente a Clef-Flash, +11,28 [+8,68; +13,66]; frente a Nemotron 8B, +11,36 [+7,83; +14,64]. La diferencia FP8 frente a BF16 es de -0,16 [-0,29; -0,02].

En Paperclip, con 60 documentos sintéticos de 562 a 782 caracteres y 15 preguntas cada uno, Shardio Decide 1 acertó las 15 preguntas en 51 de 60 documentos (BF16 y FP8), frente a 12 de 60 de GLiDE-9B. Sin Paperclip y reponderando las otras cinco suites, GLiDE-9B obtiene 80,92, Nemotron 8B 80,82 y Shardio Decide 1 79,71.

| Evaluación | Tamaño / nota | Shardio Decide 1 | Shardio Decide 1 FP8 |
|---|---:|---:|---:|
| When2Call completo | n=3.652, precisión / ECE | 92,03 % / 0,0166 | 92,00 % / 0,0175 |
| When2Call (dev) | n=100, precisión / ECE | 95,00 % / 0,0627 | 95,00 % / 0,0538 |
| Global-MMLU-Lite (dev) | n=90, 6 idiomas | 92,22 % / 0,0827 | 93,33 % / 0,0734 |
| MMLU-Pro (dev) | n=70, 10 opciones | 82,86 % / 0,0840 | 82,86 % / 0,0724 |
| Typed Decisions (dev) | n=120 casos | 71,33 % / 0,0581 | 71,33 % / 0,0528 |
| RewardBench-2 (dev) | n=120, 4 vías | 71,67 % / 0,0531 | 73,33 % / 0,0742 |
| LongBench-v2 (dev) | n=60, truncado head+tail a 48k caracteres | 48,33 % / 0,2405 | 48,33 % / 0,2022 |
| Amazon ESCI (dev) | n=84 | 58,33 % / 0,0722 | 59,52 % / 0,0860 |
| BRIGHT (sonda rerank) | n=14 negativos muestreados, nDCG@10 | 0,9604 | 0,9604 |

## Requisitos de hardware
- VRAM estimada: los propios pesos del backbone suman 48,6 GiB en BF16 y 25,9 GiB en FP8; a eso hay que añadir memoria para activaciones y contexto (no detallada). En BF16 se requiere una GPU de 80 GB o superior; en FP8 es viable en GPUs de 32–48 GB.
- GPUs medidas: NVIDIA H200 (registros de servidor en SM90) para latencias BF16 y FP8; RTX PRO 6000 para la evaluación When2Call en FP8.
- Cabe en GPU de consumo: no hay configuración de cuantización inferior a FP8 documentada en la información disponible, por lo que con BF16/FP8 no cabe en GPUs de 24 GB.
- Opciones de despliegue: la model card describe un servidor propio con la API `POST /v1/systemone` y CUDA graphs; usa un kernel Triton W8A8 para FP8. No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: sonda HTTP cálida de 30 repeticiones: 37,5 ms p50 (p95 40,5 ms) en BF16 y 54,0 ms p50 (p95 56,3 ms) en FP8, con `max_drift` de 0,0. Panel When2Call de 100 filas y una pregunta: 115,2 ms p50 (p95 235,0 ms) en BF16 y 126,9 ms p50 (p95 245,6 ms) en FP8. Panel Typed Decisions de 120 peticiones multi-pregunta: 150,6 ms p50 (p95 283,9 ms) en BF16 y 162,0 ms p50 (p95 300,8 ms) en FP8. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Backbone / tamaño | Puntuación seis suites | Precisión When2Call (completo) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Shardio Decide 1 (BF16) | Qwen3.8-27B, 48,6 GiB | 81,78 | 92,03 % | Apache-2.0 | Hugging Face |
| Shardio Decide 1 FP8 | Qwen3.8-27B, 25,9 GiB | 81,62 | 92,00 % | Apache-2.0 | Hugging Face |
| Shardio Decide 1 Flash | no disponible | 76,55 | no disponible | no disponible | citado en la model card |
| fastino/GLiDE-9B | 9B | 72,86 | no disponible | no disponible | checkpoint abierto v1 |
| Clef-Flash (v1) | 9B | 70,50 | no disponible | no disponible | checkpoint abierto v1, no Clef 2 |
| Nemotron 3.5 Decision 8B | 8B | 70,41 | no disponible | no disponible | citado en la model card |

La ventaja de Shardio Decide 1 se concentra en la suite Paperclip (86,61 frente a 54,05 de GLiDE-9B y 46,14 de Nemotron 8B). En el resto de suites, GLiDE-9B y Nemotron 8B superan a Shardio Decide 1 en HLE-MC (44,72 y 44,80 frente a 38,80) y esta última en EvalSafe, Omniscience y Symmetry mantienen cifras muy cercanas. Sin Paperclip, GLiDE-9B (80,92) y Nemotron 8B (80,82) quedan por delante de Shardio Decide 1 (79,71).

## Limitaciones y advertencias
- Las puntuaciones de seis suites proceden de una evaluación propia sobre el índice `aa_v21_proxy`, no de un envío oficial a Artificial Analysis; no son directamente comparables con clasificaciones públicas.
- El liderazgo en la puntuación compuesta depende de la suite Paperclip, con 30 % de peso y documentos sintéticos de 562 a 782 caracteres; sin ella el modelo queda por detrás de GLiDE-9B y Nemotron 8B.
- En tareas de conocimiento y razonamiento de opción múltiple (HLE-MC, 38,80), el modelo rinde por debajo de las alternativas comparadas.
- El rendimiento en documentos largos es limitado: LongBench-v2 en dev marca 48,33 % con ECE de 0,2405, muy superior al del resto de suites, por lo que las probabilidades son poco fiables en ese régimen.
- La cuantización FP8 reduce el tamaño del backbone un 46,6 % pero ejecuta más lento que BF16 con el kernel Triton W8A8 actual (54,0 ms frente a 37,5 ms p50), según los registros del propio autor.
- No se documentan tasas de alucinación, sesgos conocidos ni restricciones específicas para uso comercial distintas de las del modelo base (Apache-2.0, que permite uso comercial).
- El despliegue depende de un servidor propio que implementa `POST /v1/systemone`; no hay rutas de inferencia estándar documentadas en motores como vLLM o llama.cpp, lo que eleva el coste de integración.
- El modelo está orientado a decisión y clasificación; no está pensado para generar texto libre ni para conversaciones abiertas.
- Algunos datos clave (parámetros totales de las cabezas, longitud de contexto máxima, proceso de entrenamiento completo, tokenizador y THROUGHPUT) no están publicados en la información disponible.

## Enlaces
- [Hugging Face: shardiolabs/shardio-decide-1-FP8](https://huggingface.co/shardiolabs/shardio-decide-1-FP8)
