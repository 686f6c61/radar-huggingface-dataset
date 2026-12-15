# Xylolabs/snowflake-arctic-embed-m-v1.5-QC

## Resumen

`snowflake-arctic-embed-m-v1.5-QC` es una cuantizacion en formato QNN context binary del modelo de embeddings de recuperacion `Snowflake/snowflake-arctic-embed-m-v1.5` (commit `e58a8f756156`), publicada por Xylolabs para su ejecucion en la NPU Hexagon de Qualcomm. Se trata de un encoder de texto de 12 capas con dimension oculta 768, ventana de secuencia de 256 tokens y pooling CLS, cuantizado en esquema W8A16 y empaquetado para el runtime `onnxruntime-qnn`.

El modelo resuelve la necesidad de generar embeddings de recuperacion (retrieval) en dispositivos edge con aceleracion NPU, sin depender de GPU ni de servidores en la nube. Su relevancia practica radica en que ofrece una latencia de 70,4 ms por secuencia de 256 tokens (14,21 embeddings por segundo) en un SoC QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`, manteniendo una similitud coseno de 0,9873 frente al modelo FP32 original.

El repositorio ocupa 0,2 GB, incluye el binario del encoder de 126,6 MB y un script de ejecucion (`run_arctic_embed_qc.py`) con modo de benchmark. Es un proyecto comunitario independiente, sin afiliacion con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 12 capas (text embedding encoder), pooling CLS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens (seq_len) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), QNN context binary |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binary (onnxruntime-qnn); binario del encoder de 126,6 MB |
| Dimension oculta | 768 |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, probado en QCS6490 DragonWing) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `Snowflake/snowflake-arctic-embed-m-v1.5`: un encoder transformer de 12 capas con `hidden=768`, orientado a generacion de embeddings de recuperacion de texto, con pooling sobre el token CLS y una longitud de secuencia de 256 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base; la model card de esta variante no los detalla.

La innovacion tecnica de esta publicacion es la conversion a QNN context binary con cuantizacion W8A16 para ejecucion en la NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`. El proceso de cuantizacion mantiene una fidelidad alta respecto al modelo FP32: la similitud coseno medida es de 0,9873. El binario resultante del encoder ocupa 126,6 MB. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal, ya que el modelo es un encoder de embeddings y no un modelo generativo.

## Capacidades

- Generacion de embeddings de texto para tareas de recuperacion (feature-extraction).
- Representacion de documentos y consultas para busqueda semantica y ranking.
- Pooling CLS con secuencias de hasta 256 tokens.
- Ejecucion en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`.
- Soporte de benchmark integrado mediante el script `run_arctic_embed_qc.py --bench`.
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling, agentes y razonamiento multi-paso: no aplica (es un encoder, no un modelo generativo).
- Vision, audio o modo de razonamiento: no disponible.

## Casos de uso

- Busqueda semantica en dispositivos edge: el modelo genera embeddings de consultas y documentos localmente en la NPU Hexagon, con 14,21 embeddings por segundo en QCS6490, lo que permite busqueda semantica offline sin conexion a la nube.
- Recuperacion aumentada en asistentes embebidos: integrado en un asistente local, indexa una base documental pequena (hasta 256 tokens por fragmento) y recupera pasajes relevantes antes de pasarlos a un LLM, todo dentro del dispositivo.
- Clasificacion y agrupamiento de textos cortos: los embeddings CLS de 768 dimensiones sirven para clustering de tickets, correos o resenas en aplicaciones de campo con conectividad limitada.
- Deduplicacion y deteccion de near-duplicates: comparando similitud coseno entre embeddings generados en local, se pueden detectar documentos repetidos en flujos de ingestion en dispositivos industriales o IoT.
- Filtrado previo en pipelines de RAG: como primera etapa de recuperacion de bajo coste en NPU, reduce el numero de candidatos que se envian a un modelo mayor en GPU o en servidor.
- Evaluacion de latencia y paridad en prototipos: el modo `--bench` permite validar el rendimiento (70,4 ms, paridad 0,9873 cos vs FP32) antes de desplegar en produccion sobre hardware Qualcomm.
- Indexacion local en aplicaciones moviles: con 126,6 MB de binario y ejecucion en NPU, es viable embeber un corpus pequeno en un telefono o dispositivo empotrado sin consumir bateria de GPU.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`) | QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) | W8A16 | 126,6 MB | 70,4 ms (14,21 emb/s) | 0,9873 cos vs FP32 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, metricas de recuperacion como nDCG o Recall) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecutarse en NPU Hexagon, no en GPU.
- GPU recomendadas: no disponible (el formato QNN context binary es especifico de Qualcomm Hexagon).
- Cabe en consumer GPU: no disponible; el artefacto esta empaquetado para `onnxruntime-qnn` y no se documenta ejecucion en GPU de consumo.
- Hardware probado: QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- Opciones de despliegue: `onnxruntime` junto con `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`; descarga con `hf download` y ejecucion con `run_arctic_embed_qc.py`.
- Latencia y throughput: 70,4 ms por secuencia de 256 tokens y 14,21 embeddings por segundo en QCS6490 DragonWing.
- Tamano en disco: repositorio de 0,2 GB; binario del encoder de 126,6 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snowflake-arctic-embed-m-v1.5-QC | no disponible (encoder 12 capas, hidden 768) | 256 tokens | QNN context binary, Hexagon NPU | Apache-2.0 | Hugging Face (Xylolabs) |
| Snowflake/snowflake-arctic-embed-m-v1.5 | no disponible | no disponible en esta ficha | safetensors / PyTorch (modelo base) | Apache-2.0 | Hugging Face (Snowflake) |
| Otras variantes cuantizadas de arctic-embed | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | no disponible |

La comparativa se limita al modelo base y a esta variante cuantizada; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se garantiza rendimiento en otros idiomas.
- Ventana de contexto limitada a 256 tokens: los documentos mas largos deben fragmentarse antes de generar embeddings.
- Es un encoder de embeddings, no un modelo generativo: no soporta generacion de texto, tool calling ni razonamiento multi-paso.
- La cuantizacion W8A16 introduce una perdida de fidelidad respecto a FP32 (similitud coseno 0,9873); en tareas sensibles a pequenas diferencias de similitud conviene validar el impacto.
- El artefacto es especifico de la NPU Hexagon de Qualcomm (HTP v68); no es portable a GPU NVIDIA/AMD ni a CPU sin reconversion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Licencia Apache-2.0 heredada del modelo base; se debe consultar el fichero NOTICE del repositorio para obligaciones de atribucion.
- No se han publicado metricas de calidad de recuperacion (nDCG, Recall) en la informacion disponible; solo se reporta latencia y paridad coseno.
- Riesgo de alucinacion: no aplica directamente al ser un encoder, pero los embeddings pueden producir recuperaciones erroneas si el corpus excede la ventana de 256 tokens o si el texto no esta en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/snowflake-arctic-embed-m-v1.5-QC
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v1.5
- Commit del modelo base referenciado: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v1.5/tree/e58a8f756156a1293d763f17e3aae643474e9b8a
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Aviso de licencia: NOTICE (en el repositorio de Hugging Face)
