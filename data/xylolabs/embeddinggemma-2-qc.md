# Xylolabs/embeddinggemma-2-QC

## Resumen

`Xylolabs/embeddinggemma-2-QC` es una cuantizacion en formato contexto binario QNN del modelo de embeddings `google/embeddinggemma-2` de Google DeepMind, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El artefacto es un encoder de texto bidireccional de 24 capas en precision W8A16 con longitud de secuencia fija de 512 tokens, salida agrupada de 768 dimensiones y una tabla de embeddings FP16 mapeada en memoria en el host. Esta pensado para despliegue en dispositivos con acelerador HTP, como placas basadas en QCS6490.

El modelo base es un encoder multimodal que proyecta texto (incluido codigo), imagenes, video y audio en un unico espacio vectorial de 768 dimensiones, con 740 millones de parametros totales y ventana de contexto de 8192 tokens. Esta version concreta solo cubre la rama de texto y reduce el contexto efectivo a 512 tokens, lo que la hace adecuada para tareas de recuperacion y clasificacion en el borde con baja latencia.

Su relevancia radica en que permite ejecutar un encoder de calidad de produccion en hardware movil de Qualcomm sin GPU dedicada, con un binario de 176,31 MB y un consumo de memoria residente de 344 MB medido en placa. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (encoder de texto) de 24 capas con GQA/MQA y FFN con compuerta GELU |
| Parametros totales | No disponible para el artefacto cuantizado; el modelo base declara 740M totales (130M backbone, 140M embedder, 170M vision, 300M audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en este artefacto (8192 tokens en el modelo base) |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits); lookup de embeddings en FP16 en host |
| Idiomas soportados | en, ko, zh, ja, de, fr, es (el modelo base declara mas de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX / contexto binario QNN para onnxruntime-qnn (tamano de repo 0,5 GB) |
| Dimension de salida | 768 (pooling por media, proyeccion 512 a 768) |
| Sliding window | 1024 tokens en el modelo base |
| Vocabulario | 262144 tokens en el modelo base |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68 en QCS6490) |

## Arquitectura y entrenamiento

El artefacto es un contexto binario QNN generado a partir de la revision `f9972ac22e69` de `google/embeddinggemma-2`. La rama de texto corresponde a un encoder bidireccional de 24 capas con dimension de modelo 512, dimension oculta 2048, 4 cabezas de atencion y 2/1 cabezas KV locales/globales con proporcion local:global de 5:1, atencion GQA/MQA, activacion GELU con compuerta y pooling por media seguido de una capa de proyeccion de 512 a 768 dimensiones. En este artefacto la secuencia esta fijada a 512 tokens y la precision es W8A16, con la tabla de embeddings en FP16 mapeada en memoria en el host.

El modelo base, desarrollado por Google DeepMind, combina un backbone de texto de 270M parametros (130M transformer mas 140M embedder) con encoders modulares de vision (170M) y audio (300M) que se pueden cargar de forma selectiva. Emplea Matryoshka Representation Learning para truncar embeddings a 128, 256 y 512 dimensiones, y prefijos de instruccion en texto para orientar las representaciones a tareas concretas (busqueda, clasificacion, clustering, similitud semantica). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada no los incluye.

## Capacidades

- Generacion de embeddings de texto para similitud semantica, recuperacion y clasificacion.
- Codificacion de codigo con mejora declarada de aproximadamente un 14 % en tareas de codigo respecto al predecesor (dato del modelo base).
- Truncado de embeddings mediante MRL a 128, 256 y 512 dimensiones, con reduccion de hasta 6x en coste de almacenamiento vectorial.
- Representaciones guiadas por tarea mediante prefijos de instruccion en texto.
- Soporte multilingue en el modelo base para mas de 100 idiomas; este artefacto declara en, ko, zh, ja, de, fr y es.
- En el modelo base, codificacion nativa de imagenes, video y audio en el mismo espacio de 768 dimensiones; no disponible en este artefacto cuantizado, limitado a texto.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas, no un modelo generativo.

## Casos de uso

- Busqueda semantica en dispositivo: el modelo genera embeddings de 768 dimensiones (o truncados a 128/256/512) para indexar y recuperar documentos localmente en placas QCS6490, con 870,46 ms de latencia mediana por embedding de 512 tokens.
- RAG en el borde: integrado como recuperador en pipelines de generacion aumentada con un LLM local, aprovechando el bajo consumo de memoria residente (344 MB) para convivir con otros componentes en el mismo SoC.
- Clasificacion de texto y enrutamiento de tickets: los embeddings por pooling de media permiten entrenar clasificadores ligeros sobre las representaciones sin necesidad de un modelo generativo.
- Deduplicacion y clustering de documentos: la similitud coseno sobre vectores truncados a 128 o 256 dimensiones reduce el almacenamiento hasta 6x con impacto minimo en calidad, segun el modelo base.
- Moderacion y filtrado de contenido en tiempo real en dispositivos moviles: la latencia subsegundo y el uso de la NPU Hexagon permiten procesar flujos de texto sin descargar a la nube.
- Recuperacion de codigo en herramientas de desarrollo locales: el modelo base declara mejoras en tareas de codigo, util para indexar repositorios y sugerir fragmentos relevantes en asistentes de IDE.
- Procesamiento de consultas multilingues en mercados con varios idiomas (es, de, fr, ja, zh, ko, en) dentro de una misma aplicacion movil.

## Benchmarks y rendimiento

Medido por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `seq_len=512`, 20 ejecuciones tras 3 de calentamiento):

| Hardware | Precision | Binario | Latencia mediana | Throughput | RSS / Temperatura |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 176,31 MB | 870,46 ms | 1,15 emb/s | 344 MB / 45,7 °C |

No se han publicado resultados de benchmarks de calidad (MTEB u otros) en la informacion disponible para este artefacto cuantizado. La model card remite a `BENCHMARKS.md` para la verificacion completa de precision, pero los datos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: 344 MB de memoria residente (RSS) medidos en QCS6490 con el binario de 176,31 MB; el repositorio ocupa 0,5 GB.
- GPU recomendadas: no aplica; el artefacto esta compilado para la NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Cabe en consumer GPU: no esta pensado para GPU; en CPU/GPU convencionales habria que usar el modelo base `google/embeddinggemma-2` en otro formato, no disponible en esta informacion.
- Opciones de despliegue: `onnxruntime` con el proveedor de ejecucion `onnxruntime-qnn`; el repositorio incluye el script `run_embeddinggemma2_qcs6490.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 870,46 ms por embedding y 1,15 embeddings/s en QCS6490 con `seq_len=512` y modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/embeddinggemma-2-QC | No disponible (base: 740M) | 512 tokens (base: 8192) | Contexto binario QNN (W8A16) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| google/embeddinggemma-2 | 740M totales (270M texto) | 8192 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos de embeddings de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables adicionales en la busqueda proporcionada.

## Limitaciones y advertencias

- El artefacto esta limitado a la rama de texto: no incluye los encoders de vision ni de audio del modelo base.
- La longitud de contexto efectiva se reduce de 8192 a 512 tokens, por lo que entradas mas largas deben truncarse o dividirse.
- La salida es un embedding, no texto generado; no sirve para generacion, razonamiento conversacional ni tool calling.
- La cuantizacion W8A16 puede introducir perdida de precision frente al modelo base; no se incluyen datos de verificacion de precision en la informacion disponible.
- Dependencia estricta de hardware Qualcomm Hexagon (HTP v68 en QCS6490); no es portable a GPU o CPU sin recompilar el modelo.
- El modelo base declara mas de 100 idiomas, pero este artefacto solo lista siete; el rendimiento en otros idiomas no esta verificado.
- Riesgo de sesgos heredados del modelo base de Google DeepMind; no se documentan analisis de sesgo en la informacion disponible.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Licencia Apache 2.0 heredada de `google/embeddinggemma-2`; consultar `LICENSE` y `NOTICE` del repositorio para obligaciones de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/embeddinggemma-2-QC
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/embeddinggemma-2-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentacion: https://ai.google.dev/gemma/docs/embeddinggemma
- Informe tecnico: https://arxiv.org/abs/2610.37364
- Licencia del modelo base: https://ai.google.dev/gemma/docs/gemma_4_license
