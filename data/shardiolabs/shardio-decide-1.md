# shardiolabs/shardio-decide-1

## Resumen

Shardio Decide 1 es un modelo de clasificación de texto y toma de decisiones estructuradas desarrollado por ShardioLabs, construido sobre el backbone Qwen/Qwen3.8-27B. Su propósito es responder preguntas tipadas sobre un texto de estado (`noul`, `choice`, `score`) devolviendo respuestas estructuradas y probabilidades calibradas sin generar ningún token de salida (`output_tokens: 0`). Se distribuye bajo licencia Apache-2.0 en dos variantes: BF16 (48,6 GiB de pesos del backbone) y FineGrainedFP8 (25,9 GiB, una reducción del 46,6 %).

El modelo implementa la API `POST /v1/systemone` de Shardio Keystone y está diseñado para escenarios de decisión de sistema uno: evaluaciones rápidas, calibradas y de baja latencia sobre documentos, en lugar de generación autoregresiva. La arquitectura combina un backbone híbrido Gated DeltaNet + GQA que lee el estado de forma causal y codifica un sufijo bidireccional con la pregunta, el catálogo de opciones y marcadores aprendidos, puntuado por unos `DecisionHeads` de tipo Set-Transformer de 2 capas sobre 4 capas del backbone.

Su relevancia radica en el rendimiento medido: en la evaluación de seis suites con pesos del índice Artificial Analysis v2.1 alcanza 81,78 puntos (BF16) frente a 72,86 de GLiDE-9B y 70,41 de Nemotron 3.5 Decision 8B, con latencias p50 de 37,5 ms en un H200 y calibración ECE de 0,0113.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone híbrido Qwen/Qwen3.8-27B (Gated DeltaNet + GQA) con DecisionHeads Set-Transformer de 2 capas sobre 4 capas destapadas |
| Parametros totales | 27B (backbone Qwen/Qwen3.8-27B; no se detalla el recuento exacto de los DecisionHeads) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con truncado head+tail de 48k caracteres en LongBench-v2 y con sonda de aguja de 34.380 tokens) |
| Tipos de cuantizacion | BF16 y FineGrainedFP8 (128×128 E4M3) |
| Idiomas soportados | ingles y multilingue (Global-MMLU-Lite evaluado en 6 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea el backbone híbrido Gated DeltaNet + GQA de Qwen/Qwen3.8-27B, que lee el texto de estado de forma causal y a continuación codifica un sufijo bidireccional compuesto por la pregunta, el catálogo de opciones, 16 tokens marcadores aprendidos fijos, un marcador de decisión y ranuras de voto por opción. La puntuación la realizan unos `DecisionHeads` de tipo Set-Transformer de 2 capas que operan sobre 4 capas destapadas del backbone. Las opciones de elección se ordenan de forma canónica (0 inversiones en 90 familias de simetría) y se calibran mediante una calibración sensible a la longitud con validación cruzada de 5 pliegues a nivel de pregunta, con un ECE de 0,0113 en BF16 y 0,0120 en FP8.

Los manifiestos de entrenamiento, contexto largo y pulido registran corpus públicos permisivos (Apache-2.0, MIT, CC-BY-4.0, ODC-BY). La auditoría de datos de entrenamiento filtró 19 coincidencias y dejó cero coincidencias sin resolver de hash o de 13-gramas frente a 6.349 filas de evaluación protegidas. El entrenamiento incluyó 4.230 peticiones en formato Paperclip procedentes de 2.115 documentos sintéticos, de las cuales 2.100 se reutilizaron en la etapa final de pulido, sin coincidencias exactas de documento con los 60 documentos de evaluación. No se indica si hubo RLHF o DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación de texto y toma de decisiones estructuradas mediante preguntas tipadas (`noul`, `choice`, `score`) sobre un texto de estado.
- Devolución de probabilidades calibradas a nivel de pregunta, con ECE medido de 0,0113 en BF16.
- Evaluación de múltiples preguntas sobre un mismo documento con caché del prefijo compartido (`passes > 1`).
- Modo de cero tokens de salida (`output_tokens: 0`), sin generación autoregresiva.
- Capacidades multilingües (Global-MMLU-Lite evaluado en 6 idiomas con 92,22 % en BF16).
- Razonamiento de opción múltiple (MMLU-Pro 10 opciones: 82,86 % en dev).
- Capacidad de decisión sobre cuándo actuar o llamar a una herramienta (When2Call: 92,03 % en el conjunto completo de 3.652 muestras).
- Evaluación de preferencias y recompensa (RewardBench-2, 4 vías: 71,67 % en dev).
- Reranking y recuperación (sonda BRIGHT: nDCG@10 de 0,9604 con 14 negativos muestreados).
- No dispone de generación de texto libre, visión ni audio según la información disponible.

## Casos de uso

- **Enrutamiento y clasificación de tickets de soporte**: el modelo recibe el texto del ticket como estado y una pregunta `choice` con las categorías de destino, devolviendo la categoría y su probabilidad calibrada en una sola petición HTTP de ~37,5 ms p50, adecuado para volúmenes altos donde el coste por token de generación es prohibitivo.
- **Motores de decisión de sistema uno en agentes**: integrado como API `POST /v1/systemone`, permite decidir si el agente debe actuar, esperar o consultar al usuario (`When2Call`) sin generar tokens, con 92,03 % de precisión sobre 3.652 muestras.
- **Reranking y filtrado en pipelines de recuperación**: la sonda BRIGHT con nDCG@10 de 0,9604 muestra que puede puntuar documentos candidatos frente a una consulta, sustituyendo a un modelo generativo en la etapa de reranking con latencias de dos dígitos de milisegundo.
- **Evaluación de muestras para RLHF y filtrado de preferencias**: con 71,67 % en RewardBench-2 (4 vías) y probabilidades calibradas (ECE 0,0531), puede usarse como juez rápido para filtrar pares de respuestas antes de etapas más costosas.
- **Moderación y clasificación de seguridad**: el resultado de 81,05 en EvalSafe, con calibración por pregunta, permite umbralizar decisiones sobre contenido con probabilidades interpretables en lugar de texto generado.
- **Análisis de documentos largos con múltiples preguntas**: con caché de prefijo compartido y evaluación de varias preguntas sobre el mismo estado, permite procesar cuestionarios sobre un documento (evaluado en LongBench-v2 con 48,33 % en dev sobre truncado de 48k caracteres).
- **Clasificación multilingüe de intenciones**: el soporte declarado multilingüe y el resultado de 92,22 % en Global-MMLU-Lite (6 idiomas) lo habilitan para clasificar consultas en varios idiomas con el mismo modelo y umbral de confianza.
- **Búsqueda de productos y relevancia comercial**: con 58,33 % en Amazon ESCI (dev) sobre 84 muestras, puede usarse como clasificador de relevancia en catálogos, aunque el margen de mejora es amplio.

## Benchmarks y rendimiento

Evaluación de seis suites con pesos del índice Artificial Analysis v2.1 (`aa_v21_proxy`, evaluación propia, no envío oficial a AA), con IC bootstrap emparejados de 5.000 extracciones y `seed=42`:

| Modelo | Paperclip (30%) | EvalSafe (15%) | Omniscience (15%) | HLE-MC (15%) | Symmetry (15%) | When2Call (10%) | Puntuación | IC 95% vs GLiDE-9B |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Shardio Decide 1 | 86,61 | 81,05 | 90,48 | 38,80 | 99,92 | 92,56 | 81,78 | +8,92 [+6,19, +11,42] |
| Shardio Decide 1 FP8 | 86,37 | 81,11 | 90,20 | 38,53 | 99,89 | 92,48 | 81,62 | +8,76 [+5,98, +11,29] |
| Shardio Decide 1 Flash | 74,14 | 75,63 | 86,45 | 39,35 | 99,84 | 91,15 | 76,55 | +3,69 [+1,07, +6,26] |
| fastino/GLiDE-9B | 54,05 | 81,78 | 90,51 | 44,72 | 99,86 | 91,14 | 72,86 | base |
| Clef-Flash (v1) | 54,59 | 75,99 | 91,18 | 43,63 | 96,82 | 79,75 | 70,50 | — |
| Nemotron 3.5 Decision 8B | 46,14 | 81,25 | 90,45 | 44,80 | 99,95 | 91,05 | 70,41 | — |

Desglose interno (dev) de Shardio Decide 1 BF16 / FP8:

| Evaluación | Muestra | BF16 | FP8 |
|---|---|---:|---:|
| When2Call Full | n=3.652 | 92,03 % / ECE 0,0166 | 92,00 % / ECE 0,0175 |
| When2Call (dev) | n=100 | 95,00 % / 0,0627 | 95,00 % / 0,0538 |
| Global-MMLU-Lite (dev) | n=90 (6 idiomas) | 92,22 % / 0,0827 | 93,33 % / 0,0734 |
| MMLU-Pro (dev) | n=70 (10 opciones) | 82,86 % / 0,0840 | 82,86 % / 0,0724 |
| Typed Decisions (dev) | n=120 casos | 71,33 % / 0,0581 | 71,33 % / 0,0528 |
| RewardBench-2 (dev) | n=120 (4 vías) | 71,67 % / 0,0531 | 73,33 % / 0,0742 |
| LongBench-v2 (dev) | n=60 (truncado head+tail 48k caracteres) | 48,33 % / 0,2405 | 48,33 % / 0,2022 |
| Amazon ESCI (dev) | n=84 | 58,33 % / 0,0722 | 59,52 % / 0,0860 |
| BRIGHT (rerank probe) | n=14 negativos muestreados | nDCG@10 0,9604 | 0,9604 |

Notas metodológicas del autor: la ventaja compuesta está impulsada por Paperclip (51/60 documentos con las 15 preguntas correctas frente a 12/60 de GLiDE-9B); sin Paperclip, GLiDE-9B (80,92) y Nemotron 8B (80,82) superan a Shardio Decide 1 (79,71). Diferencia FP8 frente a BF16: -0,16 [-0,29, -0,02] con un -46,6 % de pesos del backbone.

## Requisitos de hardware

- VRAM para inferencia: BF16 requiere aproximadamente 48,6 GiB solo para los pesos del backbone; FP8 requiere 25,9 GiB. Hay que sumar el estado de caché KV y los buffers de serving.
- GPUs de referencia: el autor midió latencias en 1× NVIDIA H200 (registros SM90, con `--cuda-graphs`); también se mencionan H100 y RTX PRO 6000 para la evaluación FP8.
- No cabe en GPU de consumo convencionales en BF16 ni en FP8 por el tamaño de los pesos; no se han publicado resultados en GPUs de consumo.
- Opciones de despliegue: no se indican en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI); el modelo se sirve mediante el servidor de la API `POST /v1/systemone` de Shardio Keystone.
- Latencia medida (H200, 64–2.048 tokens): sonda HTTP en caliente de 30 repeticiones, 37,5 ms p50 (p95 40,5 ms) en BF16 y 54,0 ms p50 (p95 56,3 ms) en FP8, con `max_drift: 0.0`. Panel HTTP When2Call de 100 filas: 115,2 ms p50 (p95 235,0 ms) BF16 y 126,9 ms p50 (p95 245,6 ms) FP8. Panel Typed Decisions de 120 peticiones: 150,6 ms p50 (p95 283,9 ms) BF16 y 162,0 ms p50 (p95 300,8 ms) FP8.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación seis suites | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shardio Decide 1 | 27B (backbone) | no disponible | 81,78 (BF16) / 81,62 (FP8) | Apache-2.0 | Hugging Face (repo 52,2 GB) |
| fastino/GLiDE-9B | 9B | no disponible | 72,86 | no disponible en la información | checkpoint abierto de 9B |
| Clef-Flash (v1) | 9B | no disponible | 70,50 | no disponible en la información | checkpoint abierto de 9B (no es Clef 2) |
| Nemotron 3.5 Decision 8B | 8B | no disponible | 70,41 | no disponible en la información | no disponible |

La comparativa debe interpretarse con cautela: la ventaja de Shardio Decide 1 procede mayoritariamente de Paperclip, y los tres modelos rivales están por debajo en tamaño (8–9B frente a 27B del backbone), por lo que la comparación no es de igualdad de parámetros.

## Limitaciones y advertencias

- La evaluación de seis suites es autoinformada (`aa_v21_proxy`) y no constituye un envío oficial a Artificial Analysis.
- La ventaja frente a GLiDE-9B y Nemotron 8B desaparece si se retira Paperclip de la puntuación compuesta: sin ella, Shardio Decide 1 obtiene 79,71 frente a 80,92 y 80,82 de los rivales.
- Rendimiento inferior en HLE-MC (38,80) y Amazon ESCI (58,33 %) y moderado en LongBench-v2 (48,33 %) y Typed Decisions (71,33 %), lo que limita su uso en tareas de razonamiento complejo o relevancia de producto.
- HLE-MC y LongBench-v2 se midieron en subconjuntos pequeños (n=70 y n=60), con truncado head+tail de 48k caracteres en LongBench-v2; la longitud de contexto máxima no está documentada, por lo que documentos más largos pueden perder información.
- El FP8, pese a ahorrar un 46,6 % de memoria, resultó más lento que BF16 con el kernel Triton W8A8 actual (54,0 frente a 37,5 ms p50), por lo que la cuantización solo es recomendable por restricciones de VRAM.
- El modelo no genera texto libre: requiere clientes que hablen la API `POST /v1/systemone` de Shardio Keystone y el esquema de preguntas tipadas; no es un sustituto directo de un modelo de chat convencional.
- Licencia Apache-2.0 permisiva para uso comercial, pero los corpus de entrenamiento registrados incluyen orígenes variados (Apache-2.0, MIT, CC-BY-4.0, ODC-BY) cuya atribución debe verificarse en producción.
- La calibración empeora en conjuntos pequeños de dev: ECE de 0,0840 en MMLU-Pro y 0,2405 en LongBench-v2, lo que desaconseja umbralizar probabilidades sin recalibración en esos dominios.
- Riesgo de sesgo no evaluado en la información disponible; no se han publicado análisis de sesgos ni datos de la longitud de contexto soportada.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/shardio-decide-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Imagen de evaluación de seis suites: `assets/shardio-decide-1-aa-proxy.png` (citada en la model card)
- Imagen de perfil de suites y splits internos: `assets/shardio-decide-1-suites-and-panels.png` (citada en la model card)
- Imagen de compromiso FP8 medido: `assets/shardio-decide-1-efficiency-fp8.png` (citada en la model card)
- Paper, repositorio de código y demos: no disponibles en la información proporcionada.
