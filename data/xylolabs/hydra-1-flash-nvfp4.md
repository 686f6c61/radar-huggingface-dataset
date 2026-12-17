# Xylolabs/hydra-1-flash-NVFP4

## Resumen

Hydra-1-flash-NVFP4 es una cuantización en NVFP4 del modelo Perplexity Hydra 1 Flash, realizada por Xylolabs mediante NVIDIA ModelOpt con `group_size=16`. El modelo base es un MoE de 321.000 millones de parámetros totales (8 de 288 expertos activos por token) post-entrenado por Perplexity a partir de GLM-5.3-Flash con aprendizaje por refuerzo asíncrono a gran escala para investigación web en modo agente único y multiagente. Esta variante reduce el checkpoint FP8 original de 328,37 GB a 204,43 GB repartidos en 48 shards de safetensors.

La relevancia de esta versión radica en que hace viable el despliegue del modelo en hardware Blackwell con memoria limitada: los bloques MLP densos (capas 0 a 2) y todos los expertos MoE enrutados de las capas 3 a 44 (288 expertos por capa) pasan a pesos de 4 bits E2M1 con escalas de bloque FP8 E4M3, mientras que la torre de visión, los embeddings, `lm_head`, atención, expertos compartidos, routers, layer norms y los pesos MTP de la capa 45 permanecen en BF16. El modelo está orientado a tareas de investigación con herramientas, búsqueda web, ejecución de código en sandbox JavaScript y coordinación entre pares mediante un tablero de mensajes compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos por capa, 8 activos por token), con torre de visión y capa MTP adicional |
| Parametros totales | 321B (modelo base); el recuento de esta cuantización no está verificado |
| Parametros activos | 8 de 288 expertos por token (número absoluto de parámetros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, `group_size=16`): pesos 4 bits E2M1 + escalas de bloque FP8 E4M3; variantes W4A16_NVFP4 y W4A4_NVFP4; resto de componentes en BF16 |
| Idiomas soportados | No disponible (la evaluación incluye texto en inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | Safetensors (48 shards, 204,43 GB); checkpoint upstream en FP8-GPTQ |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos derivado de GLM-5.3-Flash, con 321B parámetros totales, 288 expertos por capa y 8 activos por token. Incluye torre de visión (pipeline `image-text-to-text`), expertos compartidos, routers y una capa 45 de multi-token prediction (MTP). El post-entrenamiento de Perplexity se realizó con RL puro sobre el modelo base: LoRA de rango 32, CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas, sin supervisión sobre los mensajes entre agentes. El cómputo ascendió a unos 212.000 millones de tokens entrenados en 12.000 sandboxes sobre 1.000 GPUs NVIDIA GB300 durante aproximadamente 5 días.

La cuantización de Xylolabs aplica NVFP4 con `group_size=16` únicamente a los bloques MLP densos (capas 0 a 2) y a los expertos MoE enrutados de las capas 3 a 44, dejando en BF16 la torre de visión, embeddings de tokens, `lm_head`, bloques de atención, expertos compartidos, routers, layer norms y los pesos MTP de la capa 45. Se ofrecen dos variantes: W4A16_NVFP4 (pesos 4 bits, activaciones 16 bits) y W4A4_NVFP4 (pesos y activaciones 4 bits), ambas con escalas de entrada calibradas.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (`low`, `high`, `max`).
- Investigación web agente: búsqueda web, ejecución de código en sandbox JavaScript y coordinación asíncrona entre pares sobre un tablero de mensajes compartido.
- Escalado multiagente: entrenado para K=1 y con generalización zero-shot a K=8 y K=16 pares.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, torre de visión en BF16).
- Integración con harness y CLI propios (`perplexityai/hydra`) con inferencia compatible con OpenAI Chat Completions.
- Capacidades multilingües: no documentadas explícitamente; la evaluación incluye inglés y coreano.
- Soporte de tool calling: implícito en el diseño agente (búsqueda web, shell, código), aunque no se detalla un esquema formal de function calling.

## Casos de uso

- Investigación legal automatizada: el modelo alcanza el primer puesto entre modelos de pesos abiertos en Legal Research Bench v2 de Vals AI (55,77% a 0,09 USD por tarea), por lo que es adecuado para pipelines de revisión documental y búsqueda jurisprudencial con herramientas externas.
- Análisis financiero con agentes: en Finance Agent v2.1 obtiene 63,52% a 0,06 USD, superando al modelo base (60,59% a 0,07 USD); útil para extracción y síntesis de informes financieros con recuperación externa.
- Investigación web multiagente: con K=4 pares a esfuerzo `high` el reward medio sube de 65,5% a 80,6% y la latencia modelada baja de 97 a 69,3 minutos, lo que lo hace apto para tareas de research paralelizable.
- Ejecución de código en sandbox: el harness proporciona JavaScript Code Mode, permitiendo pipelines que combinan generación de código y verificación dentro de un entorno aislado.
- Asistentes conversacionales con visión: al conservar la torre de visión en BF16, puede procesar capturas, documentos escaneados o diagramas junto con texto.
- Despliegue en clústeres Blackwell con memoria restringida: la reducción de 328,37 GB a 204,43 GB permite servir el modelo en 2x DGX Spark de 256 GB o 2x H200/B200 con vLLM, TensorRT-LLM o SGLang.

## Benchmarks y rendimiento

Evaluación de la cuantización de Xylolabs en una NVIDIA DGX Spark frente al checkpoint FP8 upstream de-cuantizado a BF16, sobre WikiText-2, transcripciones de chat formateadas y texto retenido en inglés y coreano (ventanas de 512 tokens):

| Variante | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 204,43 GB | 0,071948 | 0,270599 | 0,055372 | 0,132640 | 91,39% | 91,50% | 6/7 |
| Xylolabs W4A4_NVFP4 | 204,43 GB | 0,123862 | 0,376254 | 0,087802 | 0,195973 | 88,47% | 89,27% | 7/7 |

Resultados del modelo base (Hydra 1 Flash) reportados por Perplexity:

| Benchmark | Resultado |
|---|---|
| WANDR (K=1, esfuerzo emparejado) | Más de 35 puntos porcentuales sobre GLM-5.3-Flash; supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea |
| WANDR (K=4, esfuerzo `high`) | 80,6% de reward medio (frente a 65,5% en K=1); latencia modelada de 69,3 min frente a 97 min |
| Vals AI Legal Research Bench v2 | 55,77% a 0,09 USD (GLM-5.3-Flash: 47,60% a 0,23 USD); primer modelo de pesos abiertos a 16 de diciembre de 2026 |
| Vals AI Finance Agent v2.1 | 63,52% a 0,06 USD (GLM-5.3-Flash: 60,59% a 0,07 USD) |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 204,43 GB en disco; con overhead de runtime y KV cache se necesita memoria adicional no cuantificada en la información disponible.
- GPU recomendadas según la model card: 2x DGX Spark de 256 GB o 2x NVIDIA H200/B200 (arquitectura Blackwell obligatoria para NVFP4).
- GPUs de consumo: no disponible; el tamaño del checkpoint (204,43 GB) impide su carga en GPUs consumer de 24-48 GB.
- Motores de despliegue: vLLM, TensorRT-LLM y SGLang con runtimes NVIDIA ModelOpt NVFP4; el harness `perplexityai/hydra` se conecta a endpoints compatibles con OpenAI Chat Completions.
- Latencia y throughput: no disponible para la cuantización; en el modelo base se reporta una latencia modelada de 69,3 minutos para K=4 a esfuerzo `high` en tareas WANDR.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1-flash-NVFP4 (esta ficha) | 321B MoE (8/288 activos) | No disponible | Mean KL 0,1326 (W4A16); Legal Research Bench v2 55,77% | MIT | Hugging Face, 204,43 GB |
| perplexity-ai/hydra-1-flash (FP8) | 321B MoE (8/288 activos) | No disponible | Referencia BF16 de la evaluación; mismos resultados de tarea | MIT | Hugging Face, 328,37 GB |
| zai-org/GLM-5.3-Flash | 321B MoE (8/288 activos) | No disponible | Legal Research Bench v2 47,60%; Finance Agent v2.1 60,59% | No disponible | Hugging Face |
| Claude Opus 5.5 / Sonnet 5.5 | No disponible | No disponible | Hydra empata con Opus 5.5 y supera a Sonnet 5.5 en WANDR a esfuerzo emparejado | Propietaria | API |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: la KL media pasa de referencia BF16 a 0,1326 (W4A16) y 0,1959 (W4A4), con mayor deriva en transcripciones de chat (0,2706 y 0,3763 respectivamente).
- La variante W4A16 obtiene 6/7 en el Question Check frente a 7/7 de W4A4; la elección entre ambas implica un compromiso entre fidelidad de distribución y precisión en preguntas.
- Requiere GPUs Blackwell y runtimes específicos (ModelOpt NVFP4 en vLLM, TensorRT-LLM o SGLang); no es desplegable en hardware anterior sin conversión adicional.
- El modelo está especializado en investigación web agente; su comportamiento fuera de ese dominio (chat general, código aislado, matemáticas) no está evaluado en la información disponible.
- Riesgo de alucinación no cuantificado en la documentación; en tareas de investigación depende de las herramientas y del harness para verificación.
- La evaluación de la cuantización se realizó en una única DGX Spark con ventanas de 512 tokens; no hay datos de contexto largo.
- La licencia MIT permite uso comercial con atribución (NOTICE incluido), pero el modelo base tiene su propia licencia MIT que debe respetarse.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria extensa.
- No se documentan sesgos conocidos ni limitaciones idiomáticas específicas; la evaluación multilingüe se limita a inglés y coreano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Vals AI Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
