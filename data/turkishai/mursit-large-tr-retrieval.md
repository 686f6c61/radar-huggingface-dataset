# turkishai/Mursit-Large-TR-Retrieval

## Resumen

Mursit-Large-TR-Retrieval es un modelo de embeddings en castellano (sentence-transformers) de tipo encoder, basado en la arquitectura ModernBERT-large con 403.629.056 parámetros, entrenado para recuperación densa (dense retrieval) y similitud semántica, con especial orientación al dominio jurídico turco. Lo desarrolla NewMindAI y esta ficha corresponde a un espejo comunitario de turkishai que no altera los pesos originales.

El modelo destaca por haberse preentrenado desde cero (no partió de un checkpoint inglés generalista) sobre aproximadamente 112.700 millones de tokens de un corpus de dominancia turca, que incluye 13.150 millones de tokens de fuentes legales turcas (Yargıtay, Danıştay y tesis YÖKTEZ) y 96.170 millones de tokens de fuentes generales turcas (FineWeb2 y CulturaX). Posteriormente se afinó con aprendizaje contrastivo sobre 920.106 tripletas de MS MARCO-TR.

Es relevante ahora porque cubre el hueco de modelos de embedding de alta calidad en turco con contexto de 2.048 tokens, vocabulario específico de 59.008 tokens adaptado a documentos legales y una licencia Apache 2.0 permisiva para uso comercial, lo que lo hace apto para sistemas RAG y búsqueda semántica en producción sobre corpus turcos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer, atención alterna local/global, RoPE theta=20.000, RMSNorm pre-norm, GeGLU) |
| Parametros totales | 403.629.056 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (safetensors y ONNX disponibles; no se detallan formatos cuantizados) |
| Idiomas soportados | tr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

Datos adicionales de arquitectura: 28 capas, dimensión oculta 1.024, tamaño de FFN 2.624, 16 cabezas de atención de 64 dimensiones, ventana deslizante de 128 en capas locales, dimensión del embedding 1.024 y vocabulario de 59.008 tokens.

## Arquitectura y entrenamiento

El modelo emplea ModernBERT-large, con atención que alterna capas locales de ventana deslizante (128 tokens) y globales, normalización RMSNorm previa a cada capa, activaciones GeGLU en las capas MLP y codificación posicional rotatoria (RoPE) con theta=20.000. Tiene 28 capas encoder y produce representaciones de dimensión 1.024.

El preentrenamiento se realizó con enmascaramiento de lenguaje (MLM) al 15% con estrategia 80-10-10 usando MosaicML Composer y el optimizador Decoupled StableAdamW (tasa de aprendizaje 8x10^-4, esquema warmup_stable_decay, BF16). Se ejecutó en el MareNostrum 5 ACC del Barcelona Supercomputing Center con 128 GPU NVIDIA Hopper H100 de 64 GB repartidas en 32 nodos (4 GPU por nodo conectadas por NVLink) y red InfiniBand de 800 Gb/s. El corpus se deduplicó semánticamente con SemHash y se filtró con criterios de calidad FineWeb y filtrado por URL.

El postentrenamiento para el objetivo de embedding usó 920.106 tripletas de MS MARCO-TR con la función de pérdida CachedGISTEmbedLoss guiada por el modelo BGE-M3 (568M parámetros, embeddings de 1.024 dimensiones), mediante Sentence Transformers y AdamW (lr 2x10^-5, weight decay 0.01) en 4 GPU H100. El tokenizador es personalizado y se entrenó sobre documentos legales turcos. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de embeddings de 1.024 dimensiones aptos para similitud semántica y recuperación densa (dense retrieval).
- Recuperación en contexto jurídico turco, entrenado sobre jurisprudencia del Tribunal de Casación (Yargıtay), el Consejo de Estado (Danıştay) y tesis académicas (YÖKTEZ).
- Soporte bilingüe turco-inglés (tr, en).
- Extracción de características (feature-extraction) además de similitud entre frases.
- Ventana de contexto de 2.048 tokens, adecuada para pasajes y párrafos legales de longitud media.
- No es un modelo generativo: no produce texto, no hace razonamiento generativo, no soporta tool calling ni agentes, ni visión, audio o modo de pensamiento.

## Casos de uso

- Búsqueda semántica sobre jurisprudencia turca: indexar sentencias de Yargıtay y Danıştay como embeddings y recuperar pasajes relevantes mediante similitud coseno, aprovechando el entrenamiento específico sobre esas fuentes legales.
- RAG para asistentes jurídicos: recuperar fragmentos de leyes y sentencias para alimentar a un modelo generativo que redacte respuestas fundamentadas, con contexto de 2.048 tokens por pasaje.
- Búsqueda documental en tesis académicas (YÖKTEZ): el modelo se preentrenó con 21,1 millones de secuencias de tesis, por lo que puede servir como motor de recuperación sobre un corpus académico turco.
- Sistemas de preguntas y respuestas en banca legal interna: clasificación y enlazado de consultas a expedientes y normativa mediante recuperación densa con embeddings de 1.024 dimensiones.
- Deduplicación y clustering de documentos legales: agrupar expedientes o sentencias semánticamente similares usando la representación vectorial, útil para gestión documental masiva.
- Búsqueda multiplataforma tr/en: por ser bilingüe, permite consultas en inglés sobre corpus en turco o viceversa, escenario típico de equipos internacionales que operan en Turquía.
- Ordenación y re-ranking inicial de resultados en motores de búsqueda legales: como modelo de recuperación de primera etapa con embeddings rápidos, combinado con un re-ranking más costoso.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| MTEB-Turkish (17 tareas, 5 tipos de tarea) | MTEB Score | 56,87 |
| Conjunto legal turco | Legal Score | 46,56 |

La model card indica que estos resultados lo sitúan entre los mejores modelos de embedding en turco en el momento del entrenamiento. No se publican cifras desglosadas por tarea (MMLU, HumanEval, GSM8K no aplican a un modelo de embedding). Para el detalle comparativo se incluye una visualización (model_performance_2d.png) que contrasta Legal Score frente a MTEB Score con modelos de embedding y MLM, pero no se proporcionan los números exactos de cada competidor.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 1,6 GB de VRAM (403M parámetros a 4 bytes).
- Inferencia en BF16/FP16: aproximadamente 0,8 GB de VRAM.
- Caben holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de menor capacidad; también se pueden ejecutar en CPU para lotes pequeños.
- Entrenamiento del modelo se realizó con 128 H100 64GB (preentrenamiento) y 4 H100 (postentrenamiento), datos relevantes para quien quiera reproducir el pipeline.
- Opciones de despliegue: compatible con Hugging Face Text Embeddings Inference (TEI), sentence-transformers, vLLM (soporte de embeddings), endpoints compatibles del Hub; la model card menciona también formas ONNX para entornos sin framework PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 403M y contexto de 2.048, el coste es comparable a ModernBERT-large en TEI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio/Idioma | Licencia |
|---|---|---|---|---|
| Mursit-Large-TR-Retrieval | 403M | 2.048 | Turco/inglés, jurídico | Apache 2.0 |
| BGE-M3 (guía usada en entrenamiento) | 568M | 8.192 | Multilingüe general | MIT (según release pública) |
| Modelos MLM turcos de MTEB-Turkish | no disponible | no disponible | Turco | no disponible |

La model card indica que los modelos de embedding superan a los modelos MLM en MTEB-Turkish según su visualización, y sitúa a Mursit-Large-TR-Retrieval entre los mejores de esta categoría. No se ofrecen números exactos de los competidores en la información disponible, por lo que la comparación cuantitativa detallada no está disponible.

## Limitaciones y advertencias

- Es un modelo de embedding, no generativo: no debe esperarse generación de texto, razonamiento en múltiples pasos ni uso como base de chat.
- Sesgos: entrenado sobre corpus predominantemente turco y jurídico; puede tener menor rendimiento en otros dominios (conversacional, código, técnico no legal) o en el subconjunto literario o coloquial.
- Riesgo de alucinación: aunque no genera texto, los vectores pueden no distinguir matices legales finos si los documentos superan 2.048 tokens o si la terminología es muy especializada fuera del corpus.
- Contexto limitado a 2.048 tokens: documentos más largos deben trocearse y gestionarse con estrategias de chunking.
- Soporte de idiomas limitado a turco e inglés; otros idiomas (castellano, por ejemplo) no están garantizados.
- Licencia Apache 2.0: permisiva para uso comercial; no obstante, la ficha indica que este repositorio es un espejo y los créditos y la obligación de citar al autor original (NewMindAI) deben respetarse.
- En producción, validar el rendimiento con un conjunto de evaluación propio del dominio objetivo, ya que las métricas publicadas son sobre MTEB-Turkish y no garantizan resultados en otros corpus.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/turkishai/Mursit-Large-TR-Retrieval
- Repositorio original: https://huggingface.co/newmindai/Mursit-Large-TR-Retrieval
- Versión concreta original: https://huggingface.co/newmindai/Mursit-Large-TR-Retrieval/tree/eb97c09f1dc97d531f8a42e9e8bb966f84e12768
- Repositorio GitHub: https://github.com/newmindai/mecellem-models
- Demo Hugging Face Space (Mizan): https://huggingface.co/spaces/newmindai/Mizan
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Artículo referenciado: arxiv:2601.16018
- Artículo referenciado: arxiv:2402.03216
- Dataset MS MARCO-TR: https://huggingface.co/datasets/newmindai/ms-marco-turkish-triplets
- Dataset EuroHPC-Legal: https://huggingface.co/datasets/newmindai/EuroHPC-Legal
