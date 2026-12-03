# Rumiii/bge-small-en-v1.5-instruction-aware

## Resumen

bge-small-en-v1.5-instruction-aware es un modelo de embeddings densos para recuperación de información, desarrollado por el usuario Rumiii sobre la base de BAAI/bge-small-en-v1.5. Su objetivo es resolver un fallo habitual de los retrievers densos estándar: cuando una consulta incluye restricciones explícitas o exclusiones (por ejemplo, "portátiles ligeros para estudiantes, excluye portátiles gaming"), los modelos convencionales tienden a recuperar documentos que violan dichas restricciones porque solo capturan similitud temática. Este modelo incorpora sensibilidad a restricciones positivas, negativas y a instrucciones con polaridad invertida.

Arquitectónicamente es un transformer BERT de 33,4 millones de parámetros con embeddings de 384 dimensiones, pooling del token CLS y ventana de contexto de 512 tokens, idéntico en forma al modelo base, lo que permite sustituirlo directamente en pipelines existentes sin reindexar ni cambiar la configuración de búsqueda. Mantiene el prefijo de consulta de BGE y la normalización L2 de los embeddings.

Su relevancia actual radica en que mejora de forma sustancial la precisión ante restricciones (del 74,15 % al 93,35 % en el conjunto InF-IR) sin degradar la recuperación general zero-shot (nDCG@10 de 0,5252 frente a 0,5241 en NanoBEIR), un equilibrio poco frecuente en modelos de este tamaño. Está publicado con licencia Apache 2.0 y pensado para despliegues de producción ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (base: BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (recomendado hasta 256 para latencia óptima) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión de embedding | 384 |
| Estrategia de pooling | CLS token pooling |
| Métrica de similitud | similitud coseno (embeddings normalizados L2) |
| Prefijo de consulta | `Represent this sentence for searching relevant passages: ` |
| Prefijo de documento | ninguno (texto crudo del pasaje) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT de 33,4 millones de parámetros y 384 dimensiones de embedding, derivado por fine-tuning de BAAI/bge-small-en-v1.5. Conserva la configuración de pooling (token CLS), la normalización L2 y la ventana de 512 tokens del modelo base, de modo que es intercambiable sin cambios en la infraestructura de recuperación. La similitud se calcula mediante producto escalar sobre embeddings normalizados, equivalente a similitud coseno.

El ajuste se realizó sobre el dataset InF-IR, orientado a consultas con restricciones e instrucciones de exclusión, y se evaluó sobre un split held-out libre de fuga de datos (MS MARCO) y sobre cinco benchmarks zero-shot de NanoBEIR (NFCorpus, SciFact, FiQA-2018, ArguAna y SCIDOCS). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

## Capacidades

- Generación de embeddings densos de 384 dimensiones para búsqueda semántica y recuperación de pasajes.
- Sensibilidad a restricciones positivas en la consulta (requisitos que el documento debe cumplir).
- Sensibilidad a exclusiones y negaciones (documentos que deben descartarse).
- Manejo de instrucciones con polaridad invertida (distinguir entre "incluir X" y "excluir X").
- Recuperación general zero-shot en dominios diversos sin degradación respecto al modelo base.
- Compatibilidad con el prefijo de consulta de BGE y con el ecosistema sentence-transformers.
- Integración con Text Embeddings Inference (endpoints compatibles) para despliegue en producción.
- Soporte de function calling: no disponible (es un modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda en catálogos de producto con filtros en lenguaje natural: el modelo distingue entre requisitos ("ligero, buena autonomía") y exclusiones ("sin tarjeta gráfica dedicada"), lo que permite recuperar artículos que cumplen las restricciones sin post-filtrado manual.
- RAG sobre documentación técnica con restricciones: en preguntas del tipo "configuración de despliegue que no requiera Kubernetes", el retriever descarta pasajes que mencionan Kubernetes como requisito y prioriza alternativas válidas.
- Atención al cliente y bases de conocimiento: permite consultas con condiciones ("devoluciones fuera de plazo, excluyendo productos personalizados") y recupera solo artículos aplicables, reduciendo respuestas incorrectas en el pipeline generativo posterior.
- Búsqueda legal o de cumplimiento normativo: consultas con criterios de inclusión y exclusión (por ejemplo, cláusulas aplicables a un sector pero no a otro) se resuelven con mayor precisión gracias a la sensibilidad a la polaridad.
- Deduplicación y filtrado semántico en pipelines de datos: uso de los embeddings para agrupar documentos y aplicar criterios de exclusión semántica antes de la indexación.
- Sistemas de recomendación basados en restricciones: emparejamiento de perfiles de usuario con ítems que cumplen requisitos y evitan categorías excluidas, con embeddings de 384 dimensiones que caben en memoria y permiten búsqueda ANN de baja latencia.
- Evaluación de motores de búsqueda: servir como retriever de referencia en pruebas A/B para medir el impacto de instrucciones explícitas frente a retrievers temáticos convencionales.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Métrica | Base (BAAI/bge-small-en-v1.5) | Instruction-Aware | Delta |
|---|---|---|---|
| Overall Constraint Accuracy (InF-IR, split MS MARCO) | 74,15 % | 93,35 % | +19,20 % |
| Positive Constraint Accuracy | 61,80 % | 88,90 % | +27,10 % |
| Polarity-Flipped Accuracy | 86,50 % | 97,80 % | +11,30 % |
| NanoBEIR mean nDCG@10 | 0,5241 | 0,5252 | +0,0011 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (33,4 M de parámetros, unos 134 MB de pesos); en FP16 aproximadamente 67 MB. El consumo real depende del tamaño de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas y su uso típico es en CPU o GPU de gama baja.
- Cabe en cualquier GPU de consumo actual e incluso en entornos sin GPU; la inferencia en CPU es viable para volúmenes moderados.
- Opciones de despliegue: sentence-transformers, Hugging Face Transformers, Text Embeddings Inference (TEI), y cualquier servidor compatible con endpoints de embeddings. No se documentan integraciones específicas con vLLM, llama.cpp u Ollama (son motores orientados a modelos generativos).
- Latencia y throughput: no disponibles en la información proporcionada; la model card recomienda secuencias de hasta 256 tokens para latencia óptima.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Rumiii/bge-small-en-v1.5-instruction-aware | 33,4 M | 384 | 512 | Apache 2.0 | Sensible a restricciones y negaciones; nDCG@10 0,5252 en NanoBEIR |
| BAAI/bge-small-en-v1.5 | 33,4 M | 384 | 512 | MIT | Modelo base; nDCG@10 0,5241 en NanoBEIR; menor precisión ante restricciones |
| BAAI/bge-base-en-v1.5 | 109 M | 768 | 512 | MIT | Mayor capacidad general, mayor coste de inferencia y almacenamiento |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 384 | 256 | Apache 2.0 | Muy ligero y popular; sin entrenamiento específico para restricciones |

No se dispone de comparaciones directas con otros retrievers instruction-aware en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; las consultas en otros idiomas no están cubiertas por el entrenamiento declarado.
- Ventana de contexto de 512 tokens; los documentos más largos se truncan, lo que puede perder información relevante en pasajes extensos.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de recuperación incorrecta cuando las restricciones son ambiguas o están implícitas.
- El entrenamiento sobre InF-IR puede introducir sesgos hacia el formato de instrucciones de ese dataset; el comportamiento ante restricciones redactadas de forma muy distinta no está documentado.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- El modelo tiene 47 descargas y 0 likes en el momento de la ficha; su adopción y validación comunitaria son aún muy limitadas.
- Para producción se recomienda evaluar el modelo sobre el dominio concreto antes de sustituir al base, dado que la mejora en restricciones no garantiza mejoras en todos los tipos de consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/bge-small-en-v1.5-instruction-aware
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Dataset InF-IR: https://huggingface.co/datasets/InF-IR/InF-IR
- NanoBEIR (MTEB): https://huggingface.co/datasets/mteb/nanobeir
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
