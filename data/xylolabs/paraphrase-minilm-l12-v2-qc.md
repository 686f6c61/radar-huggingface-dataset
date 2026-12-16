# Xylolabs/paraphrase-MiniLM-L12-v2-QC

## Resumen

paraphrase-MiniLM-L12-v2-QC es una version cuantizada del codificador de frases en ingles sentence-transformers/paraphrase-MiniLM-L12-v2, publicada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un transformer MiniLM de 12 capas que genera embeddings de frases de 384 dimensiones mediante mean pooling, con una longitud de secuencia fija de 256 tokens. Esta variante ha sido compilada para ejecutarse en el acelerador HTP v68 de Qualcomm en precision W8A16.

Su relevancia radica en que permite ejecutar extraccion de caracteristicas (feature-extraction) directamente en hardware de borde con NPU, sin depender de GPU ni de servidores en la nube. El repositorio ocupa aproximadamente 0,1 GB y la libreria empleada es onnxruntime junto con el backend onnxruntime-qnn. Es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM de 12 capas (encoder de frases, mean pooling) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer MiniLM-L12 de 12 capas orientado a generar embeddings de frases en ingles, con una dimension de salida de 384 tras aplicar mean pooling sobre la secuencia de hasta 256 tokens. Esta version QC no reentrena el modelo: toma el checkpoint original (commit `2b9058918c3d`) y lo compila a binarios de contexto QNN para la NPU Hexagon HTP v68 de Qualcomm, cuantizando a W8A16.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original, el numero de tokens empleados, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta variante es la compilacion especifica para NPU Hexagon con el backend onnxruntime-qnn, orientada a inferencia de baja latencia en dispositivos de borde.

## Capacidades

- Generacion de embeddings de frases en ingles de 384 dimensiones para tareas de similitud semantica y recuperacion.
- Extraccion de caracteristicas (feature-extraction) como pipeline principal.
- Adecuado para busqueda semantica, agrupamiento y deteccion de parafrasis.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No soporta tool calling ni function calling (es un encoder, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en dispositivos de borde: el modelo genera embeddings de 384 dimensiones que pueden indexarse localmente para recuperar documentos similares sin conexion a la nube, aprovechando la ejecucion en NPU Hexagon.
- Deteccion de parafrasis y duplicados: comparando la similitud coseno entre embeddings de frases, se identifican textos equivalentes en ingles en pipelines de moderacion o deduplicacion.
- Clasificacion de texto por similitud: usando embeddings como caracteristicas de entrada para clasificadores ligeros en tareas de enrutamiento de tickets o etiquetado.
- Agrupamiento de documentos: clustering de grandes colecciones de textos en ingles mediante embeddings generados en lote, con la ventaja de ejecutarse en hardware de bajo consumo.
- Sistemas de recomendacion basados en contenido: calculo de similitud entre descripciones de productos o articulos en ingles para sugerir elementos relacionados.
- RAG en el borde: generacion de embeddings de consultas y fragmentos de contexto en dispositivos con NPU Qualcomm, reduciendo la dependencia de infraestructura cloud.
- Filtrado previo en pipelines de recuperacion: primera fase de recuperacion rapida basada en embeddings antes de un reranker mas costoso.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256, 1 shard) | QCS6490 DragonWing | W8A16 | 40,9 MB | 38,73 ms (25,82 emb/s) | cos 0,9372 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es un encoder de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo esta compilado para NPU Hexagon (HTP v68). El binario del encoder ocupa 40,9 MB.
- GPU recomendadas: no aplica; el objetivo es la NPU Qualcomm Hexagon. No se proporcionan requisitos para GPU.
- Cabe en consumer GPU: no disponible (el formato QNN esta orientado a NPU Qualcomm).
- Opciones de despliegue: onnxruntime con onnxruntime-qnn sobre hardware Qualcomm compatible (QCS6490 DragonWing con Hexagon HTP v68).
- Latencia y throughput estimados: 38,73 ms por lote de inferencia con seq=256, equivalente a 25,82 embeddings por segundo en QCS6490 en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paraphrase-MiniLM-L12-v2-QC | no disponible | 256 tokens | 25,82 emb/s en QCS6490 (W8A16, cos 0,9372) | Apache-2.0 | Hugging Face (Xylolabs) |
| sentence-transformers/paraphrase-MiniLM-L12-v2 | no disponible | 256 tokens | no disponible en la informacion | Apache-2.0 | Hugging Face (sentence-transformers) |
| Otros encoders MiniLM cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base sin cuantizar, del que esta variante es una compilacion cuantizada para NPU. No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para tareas multilingues.
- Longitud de contexto fija de 256 tokens; textos mas largos deben truncarse o dividirse.
- Es un encoder de embeddings, no un modelo generativo: no produce texto ni razonamiento.
- La cuantizacion W8A16 introduce una perdida de paridad con el modelo original (similitud coseno de 0,9372), lo que puede afectar a tareas sensibles a la precision del embedding.
- Requiere hardware Qualcomm Hexagon compatible (HTP v68); no es portable a GPU o CPU sin reconversion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.
- Riesgo de alucinacion no aplica directamente por ser un encoder, pero los embeddings pueden reflejar sesgos del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial con las obligaciones de atribucion correspondientes; consultar NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/paraphrase-MiniLM-L12-v2-QC
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L12-v2
- Commit del modelo base: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L12-v2/tree/2b9058918c3d228389532ccf813578658e4af706
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/paraphrase-MiniLM-L12-v2-QC/blob/main/BENCHMARKS.md
