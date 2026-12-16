# Xylolabs/gte-large-QC

## Resumen

gte-large-QC es una version cuantizada del modelo de embeddings de texto thenlper/gte-large, publicada por Xylolabs y empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un encoder denso de 24 capas con dimension oculta de 1024, orientado a la extraccion de caracteristicas (feature-extraction) en ingles mediante mean pooling sobre secuencias de hasta 256 tokens.

El aporte de esta variante no es arquitectonico sino de despliegue: convierte el encoder en un grafo ONNX ejecutable con onnxruntime-qnn en hardware Qualcomm, con cuantizacion W8A16 (pesos de 8 bits, activaciones de 16 bits). El repositorio ocupa 0,4 GB y el binario del encoder pesa 372,8 MB.

Es relevante para desarrolladores que necesitan ejecutar busqueda semantica o recuperacion de informacion en dispositivos con NPU Qualcomm (por ejemplo, placas QCS6490) sin depender de GPU dedicada, manteniendo una paridad de coseno de 0,9706 frente al modelo FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso (BERT-like), 24 capas, hidden=1024 |
| Parametros totales | no disponible (modelo base gte-large, no se indica cifra exacta en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256 en la configuracion cuantizada) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base thenlper/gte-large es un encoder transformer denso de 24 capas con dimension oculta de 1024, disenado para generar embeddings de texto en ingles. La variante QC conserva esa arquitectura y aplica mean pooling sobre la salida del encoder para producir un unico vector por secuencia, con una longitud maxima de 256 tokens.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de ajuste como RLHF o DPO (en un encoder de embeddings estos procedimientos no son habituales). La innovacion tecnica de esta publicacion es la conversion a un grafo QNN ejecutable en la NPU Hexagon (HTP v68) mediante onnxruntime-qnn, con cuantizacion W8A16 y modo burst.

## Capacidades

- Generacion de embeddings de texto en ingles para tareas de similitud semantica y recuperacion.
- Extraccion de caracteristicas (pipeline feature-extraction) con mean pooling.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Procesamiento de secuencias de hasta 256 tokens.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un encoder, no un modelo generativo.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en dispositivos edge: el modelo genera embeddings de consultas y documentos en la NPU Hexagon, permitiendo recuperacion por similitud coseno sin GPU dedicada en placas como QCS6490.
- Clasificacion de texto en tiempo real: los embeddings sirven como entrada a un clasificador ligero para moderacion de contenido o enrutado de tickets en ingles.
- Deduplicacion de documentos: comparar embeddings de parrafos de hasta 256 tokens para detectar contenido repetido en pipelines de ingesta.
- Sistemas de recomendacion basados en contenido: representar titulos y descripciones en ingles y calcular similitud para sugerir items relacionados.
- Agrupacion (clustering) de feedback de usuarios: vectorizar resenas o comentarios y agruparlos por tema en un flujo offline.
- RAG en dispositivos con NPU: indexar fragmentos de documentacion en ingles y recuperar los mas relevantes antes de pasarlos a un modelo generativo.
- Filtrado previo en pipelines de datos: calcular embeddings para descartar muestras de baja calidad o duplicadas antes del entrenamiento.

## Benchmarks y rendimiento

Resultados medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 372,8 MB | 227,3 ms (4,40 emb/s) | 0,9706 cos vs FP32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, GLUE, MTEB) para este modelo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para ejecutarse en NPU Qualcomm Hexagon, no en GPU.
- GPU recomendadas: no disponible para esta variante; el modelo base podria ejecutarse en GPU, pero la version QC esta empaquetada para QNN.
- Consumer GPU: no es el objetivo de esta publicacion; el binario QNN no esta disenado para GPU de consumo.
- Hardware objetivo: placas con NPU Qualcomm Hexagon HTP v68, como QCS6490 DragonWing.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn; el script run_gte_qc.py incluido en el repositorio permite ejecutar y medir (`--bench`).
- Latencia y throughput: 227,3 ms por embedding de 256 tokens, aproximadamente 4,40 embeddings por segundo en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gte-large-QC (esta ficha) | no disponible (encoder 24 capas, hidden=1024) | 256 tokens | Embeddings en NPU Qualcomm | MIT | Hugging Face |
| thenlper/gte-large (base) | no disponible en la informacion | no disponible | Embeddings en ingles, FP32 | MIT | Hugging Face |
| Otros encoders de embeddings en ingles | no disponible | no disponible | Embeddings | variable | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos para una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para textos en castellano u otros idiomas.
- Ventana de contexto limitada a 256 tokens; documentos mas largos deben trocearse.
- La cuantizacion W8A16 introduce una perdida de paridad de 0,9706 en similitud coseno frente a FP32, que puede afectar a tareas sensibles a pequenas diferencias semanticas.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero los embeddings pueden reflejar sesgos presentes en el corpus de entrenamiento del modelo base.
- El binario QNN esta ligado a hardware Qualcomm Hexagon; no es portable a GPU o CPU sin reconvertir el modelo.
- Licencia MIT heredada de thenlper/gte-large; se recomienda revisar el fichero NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gte-large-QC
- Modelo base: https://huggingface.co/thenlper/gte-large
- Revision del modelo base citada: https://huggingface.co/thenlper/gte-large/tree/4bef63f39fcc5e2d6b0aae83089f307af4970164
- Benchmarks detallados: BENCHMARKS.md en el repositorio
- Aviso de licencia: NOTICE en el repositorio
