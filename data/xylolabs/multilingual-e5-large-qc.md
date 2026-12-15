# Xylolabs/multilingual-e5-large-QC

## Resumen

multilingual-e5-large-QC es una versión cuantizada y empaquetada para NPU de Qualcomm del modelo de embeddings de texto intfloat/multilingual-e5-large, publicado por Xylolabs. Se trata de un encoder multilingüe basado en XLM-RoBERTa de 24 capas que genera representaciones vectoriales de texto (feature-extraction) con pooling medio, orientado a búsqueda semántica, recuperación de información y sistemas RAG.

La particularidad de esta variante es su formato de despliegue: en lugar de pesos estándar en safetensors o GGUF, distribuye binarios de contexto QNN (Qualcomm Neural Network) para la NPU Hexagon de Qualcomm, ejecutables mediante onnxruntime-qnn. El modelo se cuantiza en W8A16 (pesos de 8 bits, activaciones de 16 bits) y se divide en dos shards, con una longitud de secuencia fija de 256 tokens.

Es relevante porque permite ejecutar un encoder multilingüe de calidad en hardware de borde con NPU Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing), con una latencia medida de 229,0 ms por inferencia (4,37 embeddings por segundo) y una paridad de 0,9953 de similitud coseno frente al modelo FP32 original. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, 24 capas) |
| Parametros totales | no disponible (modelo base intfloat/multilingual-e5-large; tamano del repo 0,9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija en esta exportacion) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | binarios de contexto QNN para NPU Hexagon, ejecutados con onnxruntime-qnn (2 shards) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 24 capas derivado de intfloat/multilingual-e5-large, que a su vez se basa en la arquitectura XLM-RoBERTa. La tarea es feature-extraction: produce embeddings de texto mediante pooling medio sobre la salida del encoder. En esta exportación concreta, la secuencia de entrada está fijada a 256 tokens y el grafo se divide en dos shards para su despliegue en la NPU Hexagon.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO, etc.). La innovación técnica de esta variante es el empaquetado y la cuantización W8A16 específicos para el backend QNN de Qualcomm, con una paridad de 0,9953 de similitud coseno respecto al modelo FP32. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto multilingües (feature-extraction) con pooling medio.
- Soporte de idiomas: inglés, coreano, chino, japonés y multilingüe en general.
- Recuperación semántica y búsqueda vectorial (uso típico de modelos E5).
- Ejecución en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Búsqueda semántica en aplicaciones de borde: el modelo genera embeddings de consultas y documentos en dispositivos con NPU Qualcomm, permitiendo búsqueda por similitud local sin conexión a la nube, con 256 tokens de contexto por fragmento.
- Sistemas RAG en dispositivos empotrados: se usa como encoder de recuperación para indexar y consultar bases de conocimiento locales en hardware como QCS6490, con una latencia de 229 ms por embedding.
- Clasificación y agrupamiento de textos multilingües: los embeddings sirven para clustering, deduplicación y clasificación zero-shot en inglés, coreano, chino y japonés.
- Detección de duplicados y moderación de contenido: comparación por similitud coseno entre textos para identificar contenido repetido o similar en plataformas multilingües.
- Enrutamiento de consultas en asistentes: embeddings de la consulta del usuario para dirigirla a la herramienta o base de datos adecuada en un pipeline de atención al cliente.
- Indexación de documentación técnica multilingüe: generación de vectores para manuales y documentación en varios idiomas y su consulta posterior por similitud.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---:|---|---:|
| Encoder (2 shards) | QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 | 372,8 MB | 229,0 ms (4,37 emb/s) | 0,9953 cos vs FP32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para NPU Qualcomm Hexagon. El binario cuantizado ocupa 372,8 MB (2 shards) y el repositorio completo 0,9 GB.
- GPU recomendadas: no disponible; el despliegue objetivo es la NPU Hexagon (HTP v68 en QCS6490 DragonWing).
- ¿Cabe en GPU consumer? No está documentado para GPU; el formato QNN es específico de Qualcomm.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn (backend QNN para Hexagon), más numpy, tokenizers y huggingface-hub para la descarga y ejecución del script incluido.
- Latencia y throughput: 229,0 ms por inferencia y 4,37 embeddings por segundo en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/multilingual-e5-large-QC | no disponible (base E5-large) | 256 tokens | QNN (NPU Hexagon) | MIT | Cuantizado W8A16, 372,8 MB, 229 ms en QCS6490 |
| intfloat/multilingual-e5-large | no disponible | 512 tokens (modelo base) | safetensors | MIT | Modelo base FP32/FP16, sin cuantizar |
| Otros modelos E5 multilingües | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas ni generar texto; solo produce embeddings.
- La longitud de contexto está fijada a 256 tokens en esta exportación, inferior a la del modelo base, lo que limita el tamaño de los fragmentos indexados.
- La cuantización W8A16 introduce una pérdida de precisión (paridad de 0,9953 de similitud coseno frente a FP32), aceptable para recuperación pero no idéntica al modelo original.
- El formato QNN está atado al hardware Qualcomm Hexagon; no es portable a GPU o CPU sin reconversión.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento de XLM-RoBERTa, no documentados en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/multilingual-e5-large-QC
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Repositorio de assets y código relacionado: https://github.com/XylolabsInc/tensix-bfp-gptq
