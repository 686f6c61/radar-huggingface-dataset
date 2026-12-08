# yasutoshi-lab/Freesia-300M

## Resumen

Freesia-300M es un modelo de embeddings de frases (sentence embeddings) bilingüe japonés-inglés desarrollado por yasutoshi-lab. Convierte frases y documentos en vectores densos de 768 dimensiones destinados a tareas de recuperación de información, similitud semántica y clasificación. El modelo tiene 291.823.184 parámetros reales (unos 292M según la model card) y una longitud máxima de entrada de 2.048 tokens.

La relevancia del modelo no reside en su rendimiento —el propio autor advierte explícitamente que «la calidad como modelo de embeddings no es alta»— sino en su carácter de experimento arquitectónico abierto. Introduce dos innovaciones propias: Bloom gate, una compuerta por cabeza de atención que aprende cuánto debe mirar cada cabeza hacia tokens posteriores, y Petal Pooling, un mecanismo de agregación basado en 8 vectores de consulta entrenados que aplican cross-attention sobre la salida de la última capa.

Se entrenó exclusivamente con datos de código abierto (Wikipedia y FineWeb) y datos sintéticos derivados de ellos, en tres fases: preentrenamiento (~6B tokens), aprendizaje contrastivo débilmente supervisado y aprendizaje contrastivo supervisado. La licencia es Apache 2.0 y los pesos están en safetensors en fp32. Es un modelo de investigación, no un componente listo para producción de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con Bloom gate en atención y Petal Pooling |
| Parametros totales | 291.823.184 (~292M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (RoPE con YaRN) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, fp32, ~1,17 GB) |

Otros datos técnicos: 28 capas, dimensión oculta 768, dimensión intermedia FFN 3.072, 12 cabezas de atención con dimensión de cabeza 64, q_norm y k_norm, activación SiLU (SwiGLU), vocabulario de 32.768 tokens con BPE a nivel de byte, embeddings de 768 dimensiones con normalización L2.

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de 28 capas con atención multi-cabeza estándar en lo esencial, pero con dos modificaciones. La primera, Bloom gate, añade a cada una de las 336 cabezas (12 cabezas × 28 capas) una compuerta escalar g que controla cuánto puede atender esa cabeza a tokens posteriores: se suma log(g) a las puntuaciones de atención sobre tokens futuros, con g = 0,1 + 0,9 × sigmoid(bloom_logit), de modo que g queda acotada entre 0,1 y 1. Tras el entrenamiento, los valores de g se distribuyen entre 0,11 y 0,98 con media 0,39, lo que indica que algunas cabezas operan en régimen casi causal y otras en régimen bidireccional. La segunda, Petal Pooling, sustituye el mean pooling clásico: 8 vectores de consulta entrenados aplican cross-attention sobre la salida de la última capa, y la media de ese resultado se suma al mean pooling convencional antes de normalizar.

El entrenamiento se estructuró en tres etapas. El preentrenamiento usó aproximadamente 6.000 millones de tokens de Wikipedia y FineWeb en japonés e inglés (dataset `freesia-pt`). Después se aplicó aprendizaje contrastivo débilmente supervisado sobre pares consulta-documento sintéticos generados con un LLM a partir de los documentos de `freesia-pt` (`freesia-weak-cl`), y finalmente aprendizaje contrastivo supervisado con tripletas consulta-positivo-negativo y pares de clasificación temática (`freesia-supervised-cl`). El tokenizador se entrenó sobre el mismo corpus mixto de Wikipedia y FineWeb. No se documenta uso de RLHF ni DPO; el ajuste es puramente contrastivo.

## Capacidades

- Generación de embeddings de frases y documentos en 768 dimensiones, normalizados L2.
- Recuperación de información (retrieval) bilingüe japonés-inglés, con nombres de tarea dedicados: `ja-retrieval` y `en-retrieval`.
- Similitud semántica de frases (STS) con tareas `ja-sts` y `en-sts`.
- Clasificación de texto por temas con tareas `ja-classification` y `en-classification`.
- Soporte de instrucciones por tarea mediante chat template: el prefijo de instrucción se incluye en la atención pero se excluye del pooling.
- Manejo de documentos largos de hasta 2.048 tokens, con truncado por la derecha y sustitución del token EOS perdido por el último token.
- No genera texto, no razona de forma autoregresiva, no soporta tool calling ni agentes y no tiene capacidades multimodales: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en corpus japoneses: indexar documentos con el modelo sin tarea especificada y consultar con `ja-retrieval`; adecuado para bases documentales de hasta 2.048 tokens por fragmento, aunque con nDCG@10 medio de 0,543 en JMTEB-lite conviene reservarlo a prototipos.
- Búsqueda semántica en corpus ingleses: mismo flujo con `en-retrieval`; el rendimiento medio en MTEB es de 0,563, suficiente para experimentación y sistemas internos de baja exigencia.
- Deduplicación y agrupación de documentos: usar `ja-sts` o `en-sts` para calcular similitud entre pares de textos y agrupar por umbral, aprovechando la correlación Spearman de 0,768 en japonés y 0,696 en inglés.
- Clasificación temática de tickets o artículos: generar embeddings con `ja-classification` o `en-classification` y entrenar un clasificador lineal ligero encima; el modelo actúa como extractor de características congelado.
- Recuperación aumentada (RAG) en prototipos bilingües: integrar el endpoint compatible con la API de embeddings de vLLM incluido en el repositorio para alimentar un almacén vectorial, aceptando que la calidad de recuperación está por debajo de alternativas como ruri-v3-310m.
- Investigación sobre mecanismos de atención: el código y los pesos permiten estudiar la distribución aprendida de las compuertas Bloom (media 0,39, rango 0,11-0,98) y evaluar el efecto de Petal Pooling frente a mean pooling en tareas controladas.
- Evaluación comparativa de embeddings en japonés: usar los resultados publicados en JMTEB-lite y MTEB como línea base reproducible para experimentos académicos con datos exclusivamente abiertos.

## Benchmarks y rendimiento

Resultados publicados por el autor. Los valores de recuperación son nDCG@10 y los de STS, correlación de Spearman. Se comparan con modelos de ~300M que admiten 2.048 tokens o más.

**Japonés (JMTEB-lite)**

| Tarea | Tipo | Freesia-300M | ruri-v3-310m | gemma-300m | granite-311m-r2 | arctic-m-v2.0 | gte-base |
|---|---|---:|---:|---:|---:|---:|---:|
| JAQKET | Recuperación | 0,418 | 0,739 | 0,654 | 0,473 | 0,452 | 0,437 |
| Mr.TyDi | Recuperación | 0,389 | 0,620 | 0,568 | 0,578 | 0,561 | 0,613 |
| JaGovFaqs-22k | Recuperación | 0,630 | 0,772 | 0,722 | 0,714 | 0,643 | 0,622 |
| MIRACL | Recuperación | 0,484 | 0,708 | 0,665 | 0,641 | 0,599 | 0,659 |
| JaCWIR | Recuperación | 0,794 | 0,841 | 0,853 | 0,808 | 0,818 | 0,785 |
| JSTS | STS | 0,742 | 0,836 | 0,849 | 0,775 | 0,726 | 0,806 |
| JSICK | STS | 0,794 | 0,780 | 0,771 | 0,801 | 0,807 | 0,800 |
| Media recuperación | | 0,543 | 0,736 | 0,692 | 0,643 | 0,615 | 0,623 |
| Media STS | | 0,768 | 0,808 | 0,810 | 0,788 | 0,767 | 0,803 |
| Media global | | 0,607 | 0,757 | 0,726 | 0,684 | 0,658 | 0,675 |

**Inglés (MTEB)**

| Tarea | Tipo | Freesia-300M | ruri-v3-310m | gemma-300m | granite-311m-r2 | arctic-m-v2.0 | gte-base |
|---|---|---:|---:|---:|---:|---:|---:|
| SciFact | Recuperación | 0,579 | 0,624 | 0,784 | 0,704 | 0,718 | 0,730 |
| TREC-COVID | Recuperación | 0,573 | 0,675 | 0,763 | 0,692 | 0,804 | 0,571 |
| SCIDOCS | Recuperación | 0,139 | 0,163 | 0,195 | 0,218 | 0,204 | 0,182 |
| SICK-R | STS | 0,638 | 0,793 | 0,813 | 0,707 | 0,713 | 0,793 |
| STS13 | STS | 0,713 | 0,842 | 0,858 | 0,824 | 0,774 | 0,855 |
| STS15 | STS | 0,737 | 0,862 | 0,879 | 0,860 | 0,818 | 0,889 |
| Media recuperación | | 0,430 | 0,488 | 0,580 | 0,538 | 0,575 | 0,494 |
| Media STS | | 0,696 | 0,832 | 0,850 | 0,797 | 0,768 | 0,846 |
| Media global | | 0,563 | 0,660 | 0,715 | 0,668 | 0,672 | 0,670 |

**Recuperación de documentos largos en japonés (JMTEB-lite)**

| Longitud máx. | Tarea | Freesia-300M | ruri-v3-310m | gemma-300m | granite-311m-r2 | arctic-m-v2.0 | gte-base |
|---|---|---:|---:|---:|---:|---:|---:|
| 512 | MLDR | 0,304 | 0,358 | 0,340 | 0,291 | 0,282 | 0,315 |
| 512 | NLP Journal (resumen→introducción) | 0,861 | 0,944 | 0,888 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM para inferencia: los pesos en fp32 ocupan ~1,17 GB; en fp16 serían ~0,58 GB. Con activaciones y overhead del servidor, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Una RTX 3060, RTX 4060 o superior es suficiente; para lotes grandes, A100 o H100 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1660 6 GB en adelante).
- Despliegue: el repositorio incluye un Dockerfile basado en vLLM v0.34.0 y un plugin `vllm_freesia/` que expone un endpoint `/v1/embeddings` compatible con la API de OpenAI. El plugin calcula la atención con SDPA de PyTorch porque el Bloom gate no se puede expresar con los kernels de atención estándar de vLLM. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JMTEB-lite (global) | MTEB (global) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Freesia-300M | ~292M | 2.048 | 0,607 | 0,563 | Apache 2.0 | Hugging Face |
| ruri-v3-310m | ~310M | ≥2.048 | 0,757 | 0,660 | No disponible en la información | Hugging Face (`cl-nagoya/ruri-v3-310m`) |
| embeddinggemma-300m | ~300M | ≥2.048 | 0,726 | 0,715 | No disponible en la información | Hugging Face (`google/embeddinggemma-300m`) |
| granite-embedding-311m-multilingual-r2 | ~311M | ≥2.048 | 0,684 | 0,668 | No disponible en la información | Hugging Face (`ibm-granite/granite-embedding-311m-multilingual-r2`) |

Freesia-300M queda por debajo de las tres alternativas en la media global de ambos benchmarks, con una diferencia de entre 0,08 y 0,15 puntos en japonés y de entre 0,10 y 0,15 en inglés. Su ventaja es la licencia Apache 2.0 explícita y la transparencia total sobre datos y arquitectura; sus alternativas directas no publican licencia en la información disponible, por lo que conviene verificarla antes de un uso comercial.

## Limitaciones y advertencias

- El propio autor declara que el rendimiento como modelo de embeddings «no es alto» y que se trata de un modelo de investigación entrenado solo con datos abiertos.
- Rendimiento notablemente inferior a alternativas del mismo tamaño: 0,607 frente a 0,757 de ruri-v3-310m en la media global de JMTEB-lite.
- Ventana de contexto limitada a 2.048 tokens; los textos más largos se truncan por la derecha y el plugin sustituye el EOS perdido por el último token, lo que puede degradar la representación de documentos largos.
- Solo japonés e inglés; no se documenta soporte para otras lenguas, incluido el castellano.
- El uso correcto exige pasar las entradas en formato `messages` con el chat template aplicado; si se envía texto plano en el campo `input`, el prefijo de instrucción y el EOS no se añaden y el embedding cambia.
- Las tareas de consulta deben declararse con el nombre correcto (`ja-retrieval`, `en-retrieval`, `ja-sts`, `en-sts`, `ja-classification`, `en-classification`); los documentos no llevan tarea.
- El Bloom gate impide usar los kernels de atención estándar de vLLM, lo que limita el despliegue al plugin incluido y a PyTorch SDPA.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de recuperaciones irrelevantes por la baja calidad del espacio de embeddings.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse solo con Wikipedia y FineWeb, es previsible un sesgo hacia registros enciclopédicos y web.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasutoshi-lab/Freesia-300M
- Dataset del tokenizador: https://huggingface.co/datasets/yasutoshi-lab/freesia-tokenizer-pt
- Dataset de preentrenamiento: https://huggingface.co/datasets/yasutoshi-lab/freesia-pt
- Dataset de aprendizaje contrastivo débil: https://huggingface.co/datasets/yasutoshi-lab/freesia-weak-cl
- Dataset de aprendizaje contrastivo supervisado: https://huggingface.co/datasets/yasutoshi-lab/freesia-supervised-cl
- ruri-v3-310m (comparativa): https://huggingface.co/cl-nagoya/ruri-v3-310m
- embeddinggemma-300m (comparativa): https://huggingface.co/google/embeddinggemma-300m
- granite-embedding-311m-multilingual-r2 (comparativa): https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- snowflake-arctic-embed-m-v2.0 (comparativa): https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- gte-multilingual-base (comparativa): https://huggingface.co/Alibaba-NLP/gte-multilingual-base
