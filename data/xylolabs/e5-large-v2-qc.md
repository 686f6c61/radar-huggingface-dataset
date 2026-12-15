# Xylolabs/e5-large-v2-QC

## Resumen

e5-large-v2-QC es una versión cuantizada y empaquetada como binarios de contexto QNN del modelo de embeddings intfloat/e5-large-v2, publicada por Xylolabs para su ejecución sobre la NPU Hexagon de Qualcomm. Se trata de un encoder de texto de 24 capas con dimensión oculta de 1024 y una longitud de secuencia fija de 256 tokens, orientado a extracción de características (feature-extraction) en inglés.

El modelo resuelve el problema de desplegar un encoder de embeddings de calidad en hardware de borde con aceleración NPU, algo poco habitual con los formatos estándar de Hugging Face. La cuantización W8A16 (pesos de 8 bits, activaciones de 16 bits) reduce el binario del encoder a 372,8 MB y permite inferencia a 225,6 ms por secuencia de 256 tokens (4,43 embeddings por segundo) en un QCS6490 DragonWing, con una paridad de 0,9940 de similitud coseno frente al modelo FP32.

Es relevante ahora porque los embeddings son la base de búsqueda semántica, RAG y clasificación, y este paquete demuestra que un encoder de 335 millones de parámetros puede ejecutarse de forma local y acelerada en un SoC Qualcomm sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: intfloat/e5-large-v2), 24 capas, hidden=1024 |
| Parametros totales | No disponible en la model card (el modelo base e5-large-v2 tiene ~335 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija en el binario QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (onnxruntime-qnn); repo de 0,4 GB |
| Pooling | Mean pooling |
| Hardware objetivo | Qualcomm Hexagon NPU (QNN) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de intfloat/e5-large-v2, un transformer encoder de 24 capas con dimensión oculta de 1024, entrenado para producir representaciones de texto mediante mean pooling sobre la secuencia de salida. El paquete de Xylolabs no reentrena el modelo: toma el checkpoint `f169b11e22de` del modelo base y lo convierte en binarios de contexto QNN compatibles con la NPU Hexagon, cuantizando a W8A16.

La innovación técnica del paquete está en el despliegue: los binarios QNN permiten ejecutar el encoder en la NPU en modo `burst`, con una ventana fija de 256 tokens y una pérdida de calidad medida de 0,9940 de similitud coseno frente a FP32. No se dispone de información sobre los datos de entrenamiento originales, el número de tokens, ni si hubo RLHF o DPO en el modelo base, ya que la model card de este repositorio no los detalla.

## Capacidades

- Generación de embeddings de texto en inglés para tareas de similitud semántica, búsqueda y clasificación.
- Extracción de características (feature-extraction) con pooling por media sobre secuencias de hasta 256 tokens.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No incluye generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling, function calling ni agentes.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica local en dispositivos de borde: el modelo genera embeddings de consultas y documentos en la NPU de un SoC Qualcomm, permitiendo recuperación semántica sin conexión a la nube en aplicaciones móviles o industriales.
- RAG en dispositivos con recursos limitados: el encoder indexa fragmentos de hasta 256 tokens y vectoriza consultas en 225,6 ms, adecuado para asistentes locales con corpus pequeños o medianos.
- Clasificación de texto en tiempo real: embeddings de reseñas, tickets o mensajes se pasan a un clasificador ligero para enrutamiento o moderación en el propio dispositivo.
- Deduplicación y agrupamiento de documentos: la similitud coseno entre embeddings permite detectar duplicados o agrupar noticias y registros en pipelines de datos en el borde.
- Detección de anomalías y similitud en logs: vectorización de mensajes de registro para identificar patrones repetidos o anómalos en sistemas embebidos.
- Sistemas de recomendación basados en contenido: representación de ítems y perfiles de usuario para recomendaciones locales sin exponer datos a servicios externos.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 | 372,8 MB | 225,6 ms (4,43 emb/s) | 0,9940 cos vs FP32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario del encoder ocupa 372,8 MB; el repo completo 0,4 GB. No se especifica memoria adicional de trabajo.
- GPU recomendadas: no aplica; el paquete está orientado a NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- No cabe en GPU consumer en el sentido habitual: requiere onnxruntime-qnn y hardware Qualcomm compatible.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye `run_e5_qc.py` con modo `--bench`.
- Latencia y throughput medidos: 225,6 ms por secuencia de 256 tokens, 4,43 embeddings por segundo en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/e5-large-v2-QC | ~335 M (base) | 256 tokens | QNN / Hexagon NPU | MIT | Hugging Face |
| intfloat/e5-large-v2 | ~335 M | 512 tokens (modelo base) | PyTorch / safetensors | MIT | Hugging Face |
| intfloat/e5-base-v2 | ~110 M | 512 tokens | PyTorch / safetensors | MIT | Hugging Face |

El paquete QC sacrifica la ventana de 512 tokens del modelo base por una ventana fija de 256 tokens a cambio de ejecución en NPU con cuantización W8A16. No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe documentado.
- Ventana de contexto fija de 256 tokens, inferior a los 512 tokens del modelo base; los textos más largos deben truncarse o dividirse.
- Cuantización W8A16 con paridad de 0,9940 de similitud coseno frente a FP32: existe una pérdida menor de calidad que puede afectar a tareas sensibles.
- Dependencia de hardware Qualcomm Hexagon y de onnxruntime-qnn; no es ejecutable en GPU o CPU convencionales sin reconversión.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.
- Sin descargas ni likes registrados en el momento de la consulta; madurez y soporte comunitario no verificables.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero los embeddings pueden reflejar sesgos del corpus de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/e5-large-v2-QC
- Modelo base: https://huggingface.co/intfloat/e5-large-v2
- Checkpoint base referenciado: https://huggingface.co/intfloat/e5-large-v2/tree/f169b11e22de13617baa190a028a32f3493550b6
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
