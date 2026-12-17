# Xylolabs/mxbai-embed-large-v1-QC

## Resumen

mxbai-embed-large-v1-QC es una versión cuantizada del modelo de embeddings de texto mixedbread-ai/mxbai-embed-large-v1, publicada por Xylolabs. Se distribuye como binarios de contexto QNN compilados específicamente para la NPU Hexagon de Qualcomm, lo que permite ejecutar el encoder de embeddings en hardware móvil y de borde (edge) en lugar de en GPU o CPU convencionales.

El modelo subyacente es un encoder BERT de 24 capas orientado a inglés que produce embeddings de 1024 dimensiones mediante pooling CLS, con una longitud de secuencia de 256 tokens. La versión QC compila este encoder en precisión W8A16 (pesos de 8 bits, activaciones de 16 bits) para el backend onnxruntime-qnn, con un tamaño de binario de 372,8 MB repartido en dos shards.

Su relevancia radica en que demuestra la viabilidad de desplegar modelos de recuperación semántica de calidad en dispositivos con NPU Hexagon (como la plataforma QCS6490 DragonWing), un nicho habitualmente desatendido por las herramientas de cuantización estándar. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer de 24 capas) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len configurado) |
| Tipos de cuantización | W8A16 (pesos 8 bits, activaciones 16 bits), binarios QNN |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (onnxruntime-qnn); repo de 0,4 GB |

## Arquitectura y entrenamiento

El modelo base mixedbread-ai/mxbai-embed-large-v1 es un encoder BERT de 24 capas que genera embeddings de 1024 dimensiones mediante pooling CLS. La versión QC mantiene esta arquitectura pero la compila para la NPU Hexagon HTP v68 de Qualcomm mediante el runtime onnxruntime-qnn, con cuantización W8A16. El binario resultante ocupa 372,8 MB y se divide en dos shards para su carga en el dispositivo.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documenta el procedimiento exacto de cuantización más allá de la precisión W8A16 y el backend QNN.

## Capacidades

- Generación de embeddings de texto en inglés (feature-extraction) con pooling CLS y 1024 dimensiones.
- Búsqueda semántica y recuperación de información (retrieval) sobre corpus en inglés.
- Clasificación de texto y agrupamiento (clustering) por similitud de embeddings.
- Ejecución en NPU Hexagon de Qualcomm mediante onnxruntime-qnn, sin necesidad de GPU.
- Longitud de secuencia limitada a 256 tokens.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica en dispositivos móviles: el modelo puede indexar y consultar documentos locales en inglés directamente en la NPU Hexagon, reduciendo el consumo energético frente a ejecutar el encoder en CPU o en la nube.
- Recuperación aumentada en aplicaciones de borde (edge RAG): integrado en asistentes offline que necesitan recuperar fragmentos relevantes de una base documental local antes de pasar el contexto a un LLM.
- Deduplicación y agrupamiento de contenidos: los embeddings de 1024 dimensiones permiten agrupar noticias, tickets o reseñas por similitud semántica en pipelines de procesamiento local.
- Filtrado y moderación de contenido: clasificación de textos por similitud con ejemplos de referencia, ejecutable en hardware embebido sin conexión.
- Sistemas de recomendación basados en contenido: cálculo de similitud entre descripciones de productos o artículos para sugerir elementos relacionados en dispositivos con NPU.
- Indexación de bases de conocimiento internas: generación de embeddings para motores de búsqueda vectorial en entornos con restricciones de conectividad o privacidad, aprovechando la latencia medida de 228,44 ms por embedding en QCS6490.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precisión | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---:|---|---:|
| Encoder (seq=256, 2 shards) | QCS6490 DragonWing | W8A16 | 372,8 MB | 228,44 ms (4,38 emb/s) | cos 0,9695 |

La paridad de coseno de 0,9695 indica una degradación moderada respecto al modelo original en precisión completa. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que se trata de un modelo de embeddings y no de generación.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing); no está pensado para GPU convencional.
- Tamaño del binario: 372,8 MB en dos shards, más el runtime onnxruntime-qnn.
- No cabe ni está orientado a GPU de consumo (RTX 4090, etc.); su despliegue es en SoC con NPU Hexagon.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers y huggingface-hub; el script de ejemplo es `run_bge_m3_qc.py`.
- Latencia medida: 228,44 ms por embedding (4,38 embeddings/s) en QCS6490 en modo burst.
- No se dispone de datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mxbai-embed-large-v1-QC | no disponible | 256 tokens | 4,38 emb/s en QCS6490 (W8A16) | Apache-2.0 | Hugging Face (Xylolabs) |
| mixedbread-ai/mxbai-embed-large-v1 | no disponible | no disponible en la información | referencia en precisión completa | Apache-2.0 | Hugging Face |
| Otros encoders de embeddings para NPU Hexagon | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que esta versión es una cuantización directa. No se dispone de información sobre alternativas comparables específicamente compiladas para NPU Hexagon.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Longitud de contexto limitada a 256 tokens, insuficiente para documentos largos sin troceado previo.
- La cuantización W8A16 introduce una pérdida de paridad de coseno de 0,9695 frente al modelo original, lo que puede afectar a tareas de recuperación de alta precisión.
- El modelo está compilado exclusivamente para NPU Hexagon (QNN); no es portable a GPU o CPU sin reconversión.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los embeddings pueden reflejar sesgos del corpus de entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/mxbai-embed-large-v1-QC
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1/tree/b33106f585b9ce46904ad7443a3b52b7a63e231c
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
