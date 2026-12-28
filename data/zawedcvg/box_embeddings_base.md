# Zawedcvg/box_embeddings_base

## Resumen

`box_embeddings_base` es un modelo de embeddings de frases y similitud semántica publicado por el usuario Zawedcvg en Hugging Face, obtenido mediante ajuste fino de `microsoft/mpnet-base`. Se distribuye con el pipeline `sentence-similarity` de la librería `sentence-transformers` y está concebido para tareas de recuperación y comparación semántica de texto, con un enfoque particular: el autor reporta métricas específicas de "box intersection" y "box entailment", lo que indica que el modelo está entrenado para representar cada frase como una región (caja) en el espacio de embeddings en lugar de un único vector puntual.

El modelo parte de una arquitectura MPNet (Masked and Permuted Pre-training for Language Understanding) de tipo transformer codificador, con 109.486.464 parámetros totales según los metadatos del Hub y un repositorio de 0,5 GB en formato safetensors. Se entrenó con el dataset `BAAI/Infinity-Instruct` (172.205 ejemplos, según las etiquetas de la model card) y la función de pérdida `CachedMultipleNegativesRankingLoss`, lo que apunta a un ajuste orientado a ranking contrastivo de embeddings.

Su relevancia actual es limitada pero concreta: es un modelo pequeño y desplegable en hardware modesto (compatible con Text Embeddings Inference y `endpoints_compatible`), útil como pieza experimental de sistemas de búsqueda semántica o evaluación de relaciones de implicación textual. La model card no documenta la licencia, el tamaño de contexto ni las cuantizaciones disponibles, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador MPNet (base: `microsoft/mpnet-base`) |
| Parametros totales | 109.486.464 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Otros datos del Hub: tamaño del repositorio de 0,5 GB, 57 descargas, 1 like, creado el 2026-02-26 y actualizado el 2026-12-24, etiquetado como `feature-extraction`, `generated_from_trainer` y `endpoints_compatible`.

## Arquitectura y entrenamiento

La base es `microsoft/mpnet-base`, un transformer codificador entrenado con preentrenamiento combinado de machine learning con enmascarado (MLM) y permutación predictiva de tokens, que corrige la brecha de rendimiento entre BERT y RoBERTa. Sobre este backbone, Zawedcvg realizó un ajuste fino supervisado con `CachedMultipleNegativesRankingLoss`, una variante de pérdida contrastiva de múltiples negativos que reduce el consumo de memoria durante el entrenamiento mediante caché de embeddings, típica en el ajuste de modelos de recuperación densa.

El dataset de entrenamiento declarado es `BAAI/Infinity-Instruct` con 172.205 muestras, según las etiquetas del repositorio. Este corpus contiene pares de instrucción y respuesta de dominios diversos (programación, matemáticas, química, análisis de textos largos), como se refleja en los ejemplos del widget de la model card. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es el uso de representaciones mediante cajas (box embeddings) en lugar de vectores puntuales, reflejado en las métricas de la model card: `pearson_box_intersection`, `spearman_box_intersection` y `box_entailment_accuracy`. No se documenta el mecanismo de decodificación ni detalles de la capa de salida.

## Capacidades

- Generación de embeddings de frases y párrafos para comparación de similitud semántica.
- Extracción de características (`feature-extraction`) a partir de texto.
- Representación de frases como cajas (box embeddings) para medir intersección entre regiones semánticas.
- Evaluación de relaciones de implicación textual (box entailment), según las métricas reportadas.
- Soporte bilingüe declarado: inglés (en) y chino (zh).
- Capacidad de manejar textos de instrucción largos y técnicos, incluyendo expresiones matemáticas LaTeX, según los ejemplos del widget.
- Integración con `sentence-transformers`, `text-embeddings-inference` y endpoints compatibles.
- No se documenta soporte de tool calling, agentes, multi-step reasoning, visión ni audio.

## Casos de uso

- Búsqueda semántica sobre documentación técnica: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes mediante similitud coseno o intersección de cajas, con buen comportamiento en dominios mixtos gracias al dataset de instrucciones empleado.
- Deduplicación de preguntas en plataformas de soporte: comparar la similitud entre tickets en inglés o chino para agrupar consultas equivalentes y reducir costes de atención humana.
- Sistemas de respuesta a preguntas con recuperación previa (RAG): usar el modelo como retriever sobre fragmentos de documentación o bases de conocimiento en inglés y chino.
- Filtrado de contenidos y detección de implicación: aplicar la métrica de box entailment para determinar si un enunciado implica otro, útil en verificación de hechos o moderación asistida.
- Clasificación zero-shot por prototipos: construir embeddings de etiquetas y asignar documentos a la etiqueta más cercana sin entrenamiento adicional, gracias a la naturaleza contrastiva del ajuste.
- Evaluación de modelos en investigación: servir como baseline experimental para comparar representaciones de cajas frente a embeddings vectoriales clásicos en tareas de STS.
- Clustering de corpus de instrucciones: agrupar prompts y respuestas del dataset de entrenamiento por similitud semántica para analizar cobertura temática.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Similitud semántica | sts dev | Pearson box intersection | 0,6970 |
| Similitud semántica | sts dev | Spearman box intersection | 0,6941 |
| Triplet / entailment | entailment val | Box entailment accuracy | 0,8914 |
| Triplet / entailment | entailment followbench | Box entailment accuracy | 0,7646 |

El campo `verified` de todas las métricas es `false`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,45 GB solo de pesos (109,5 M de parámetros), más overhead de activaciones y tokenizer.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,11–0,15 GB; en 4 bits, menos de 0,1 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre; RTX 3060, RTX 4090, A100 y H100 son más que suficientes.
- Cabe holgadamente en GPU de consumo, incluso en GPUs integradas o CPU, dado el tamaño del backbone.
- Opciones de despliegue: `sentence-transformers` (librería nativa), Text Embeddings Inference (TGI) y endpoints compatibles según las etiquetas del Hub; no se documenta soporte de llama.cpp ni Ollama por ser un modelo de embedding.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| box_embeddings_base | 109,5 M | no disponible | no disponible | Base MPNet, box embeddings, en/zh, STS dev Pearson 0,6970 |
| all-mpnet-base-v2 (Sentence Transformers) | ~109 M | 384 tokens (MPNet) | Apache 2.0 | Referencia estándar de embeddings MPNet, solo vectorial |
| multi-qa-mpnet-base-dot-v1 | ~109 M | 512 tokens | Apache 2.0 | Optimizado para recuperación QA densa |
| paraphrase-multilingual-mpnet-base-v2 | ~278 M | 128 tokens | Apache 2.0 | Multilingüe (50+ idiomas) |

Nota: los datos de los modelos comparables provienen de sus respectivas fichas conocidas; el modelo sujeto no publica datos equivalentes de contexto ni licencia, y sus métricas no son directamente comparables con las de MNRL estándar al usar métricas de intersección de cajas.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, lo que impide confirmar si el uso comercial está permitido.
- Las métricas de benchmarks son declaradas por el autor y no están verificadas (`verified: false`).
- El modelo solo declara soporte para inglés y chino; el rendimiento en castellano u otros idiomas no está documentado.
- No se publica la longitud máxima de contexto, lo que dificulta estimar el comportamiento con textos largos.
- El dataset de entrenamiento es sintético en parte (varios ejemplos del widget contienen la etiqueta "synthesized"), lo que puede introducir sesgos y reducir la generalización a texto real.
- Los box embeddings son una técnica experimental; su uso requiere librerías o capas específicas que no están documentadas en la model card, por lo que la integración directa en pipelines estándar de `sentence-transformers` puede no funcionar sin adaptaciones.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluación de sesgos.
- Riesgo de alucinación no aplica en el sentido generativo (es un modelo de embeddings), pero sí existe riesgo de recuperaciones erróneas si la representación en cajas no está calibrada para el dominio objetivo.
- El repositorio tiene 57 descargas y 1 like: no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Zawedcvg/box_embeddings_base
- Modelo base: https://huggingface.co/microsoft/mpnet-base
- Dataset de entrenamiento: https://huggingface.co/datasets/BAAI/Infinity-Instruct
- Paper MPNet (arXiv:2004.09297 referenciado por el tag arxiv:1908.10084 y arxiv:2101.06983 en los metadatos): https://arxiv.org/abs/1908.10084 y https://arxiv.org/abs/2101.06983
- Librería sentence-transformers: https://sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
