# orv-ai28439/quiet-distilbert-base-uncased

## Resumen

`quiet-distilbert-base-uncased` es un fork publicado por el usuario `orv-ai28439` del modelo `distilbert/distilbert-base-uncased` de Hugging Face. Se trata de una copia de la revisión `12040accade4e8a0f71eabdb258fecc2e7e948be` del checkpoint original, con los pesos reempaquetados y expuestos en múltiples formatos (PyTorch, TensorFlow, JAX, Rust y safetensors).

DistilBERT es un transformer encoder destilado de BERT-base que conserva aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión (GLUE) con un 40 % menos de parámetros y una velocidad de inferencia del orden de 1,6 veces superior. La variante `-uncased` normaliza el texto a minúsculas y elimina acentos, lo que la orienta a tareas de clasificación, extracción de características y embeddings para inglés.

La relevancia de esta ficha es limitada: el repositorio no aporta model card descriptiva, no declara idiomas ni pipeline, no incluye datos de entrenamiento propios ni resultados de evaluación, y presenta cero descargas y cero likes en el momento de la consulta. Debe tratarse, por tanto, como un espejo del modelo base y no como un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT-base); 6 capas, 12 cabezas de atención, dimensión oculta 768 |
| Parametros totales | 66.985.530 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base DistilBERT admite hasta 512 tokens posicionales) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors, PyTorch, TF, JAX y Rust; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (el checkpoint base está entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), más artefactos PyTorch, TensorFlow, JAX y Rust |
| Modelo base | distilbert/distilbert-base-uncased (revisión 12040accade4e8a0f71eabdb258fecc2e7e948be) |
| Tamaño del repositorio | 1,5 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de DistilBERT: un transformer encoder de tipo BERT-base reducido a 6 capas mediante destilación de conocimiento desde BERT-base. Los parámetros de los embeddings y del encoder conservan las dimensiones de BERT-base (vocabulario de ~30 000 tokens WordPiece, dimensión oculta 768, 12 cabezas de atención), lo que lleva el total a unos 66,9 millones de parámetros.

El repositorio no documenta entrenamiento adicional, ajuste fino ni procedimiento de destilación propio. Los detalles del proceso original de DistilBERT (destilación con pérdida combinada de KD + MLM + pérdida coseno de estados ocultos y embeddings, sobre corpus en inglés) proceden del modelo base y no de este fork. No se declaran técnicas adicionales como RLHF, DPO, decodificación especulativa ni atención lineal.

## Capacidades

- Extracción de características y generación de embeddings de frase en inglés (uso natural de un encoder).
- Clasificación de secuencias y de tokens: análisis de sentimiento, moderación de contenido, NER, etiquetado POS.
- Respuesta a preguntas extractiva (SQuAD) y tareas de inferencia textual (MNLI, SST-2) tras ajuste fino.
- Relleno de máscaras (masked language modeling) para representaciones contextuales.
- No es un modelo generativo autoregresivo: no produce texto libre ni soporta chat.
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- No se declaran capacidades multimodales (visión, audio) ni multilingües verificadas en la información disponible.

## Casos de uso

- Clasificación de tickets de soporte en inglés: ajustar una cabeza de clasificación sobre el encoder y servir en lote con `transformers`; la ventana de 512 tokens permite procesar descripciones completas de incidencia a bajo coste por inferencia.
- Moderación de contenido en comentarios cortos: el tamaño de 67 M permite ejecutar el modelo en CPU y filtrar volumen alto antes de pasar a modelos mayores.
- Extracción de entidades (NER) en contratos o correos: ajuste fino etiquetando tokens sobre textos de hasta 512 tokens con un throughput muy superior al de BERT-base.
- Búsqueda semántica y deduplicación de documentos: usar los embeddings del encoder (mean pooling o token CLS) para indexar en una base vectorial en inglés.
- Clasificación de sentimiento en reseñas: modelo de referencia rápido frente a BERT-base, adecuado para prototipado y validación de pipelines.
- Detección de spam o fraude textualmente simple: cabezas de clasificación binaria servidas con FastAPI o TF Serving, con coste computacional reducido.
- Respuesta a preguntas sobre FAQs: ajuste extractivo (estilo SQuAD) que localiza el span relevante en la pregunta más documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye mediciones de MMLU, GLUE, SQuAD ni similares para este fork, y no se han comparado métricas frente al modelo base más allá de la ausencia de datos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo de pesos (67 M × 4 bytes), más overhead de activaciones; cabe holgadamente en cualquier GPU con 1 GB o más.
- VRAM estimada en fp16/bf16: alrededor de 0,14 GB de pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650) e incluso CPU; en A100/H100 el modelo está sobredimensionado para la capacidad y el cuello de botella pasa a ser el preprocesado.
- Cabe en consumer GPU: sí, sin cuantización específica ni necesidad de una GPU dedicada.
- Opciones de despliegue: `transformers` con PyTorch o TensorFlow, exportación a ONNX Runtime, TorchScript y FastAPI; las variantes Rust del repo abren la puerta a `candle`/`rust-tokenizers`. No se publican pesos GGUF, por lo que llama.cpp/Ollama no son directamente aplicables.
- Throughput y latencia estimados: no disponibles en la información proporcionada; el modelo base distilBERT-base suele procesar cientos de secuencias por segundo en GPU, pero no se ofrecen mediciones para este fork.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Comentario |
|---|---|---|---|---|
| quiet-distilbert-base-uncased (este) | 66,9 M | No disponible (base: 512) | Apache 2.0 | Fork sin documentación ni evaluación; pipel ine no disponible; 0 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | Apache 2.0 | Modelo base original con model card completa y benchmarks GLUE publicados |
| bert-base-uncased | 110 M | 512 | Apache 2.0 | Referencia de calidad superior a DistilBERT a cambio de mayor coste |
| MiniLM-L6-v2 | 33,4 M | 512 | Apache 2.0 | Alternativa más ligera y muy usada en embeddings y búsqueda semántica |

## Limitaciones y advertencias

- Repositorio sin model card descriptiva: no se documentan datos de entrenamiento, idiomas, pipeline, evaluación ni método de uso; el autor no ofrece soporte ni garantías.
- Es un fork del modelo base; cualquier limitación de DistilBERT-base se hereda (sesgos de género y raza en el corpus inglés, sesgo hacia inglés, ausencia de cobertura multilingüe).
- Riesgo de alucinación en tareas generativas: aunque el modelo no es generativo, sus salidas de clasificación pueden ser erróneas en entradas ambiguas o fuera de dominio; conviene validar con datos propios.
- Dependencia de tokenización WordPiece `-uncased`: pierde información de mayúsculas y acentos, lo que degrada tareas donde estos son señal (por ejemplo, entidades con nombres propios).
- Ventana de contexto heredada de 512 tokens: no apta para documentos largos sin segmentación previa.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución y conservación del aviso de licencia; no restringe el uso comercial, pero implica renunciar a garantías.
- Poca tracción en el Hub (0 descargas, 0 likes) y contenido duplicado de 1,5 GB: para producción se recomienda referenciar el modelo base original y no este fork.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/orv-ai28439/quiet-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Revisión exacta del modelo base: https://huggingface.co/distilbert/distilbert-base-uncased/tree/12040accade4e8a0f71eabdb258fecc2e7e948be
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
