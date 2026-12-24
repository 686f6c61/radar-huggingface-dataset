# Xylolabs/embeddinggemma-2-QC

## Resumen

Xylolabs/embeddinggemma-2-QC es la version cuantizada en QNN y empaquetada como binario de contexto para la NPU Hexagon de Qualcomm de google/embeddinggemma-2, el encoder de texto de Google DeepMind. Se trata de un encoder bidireccional de 24 capas que produce representaciones densas de 768 dimensiones mediante mean pooling, cuantizado en W8A16 y con una longitud de secuencia fija de 512 tokens en esta exportacion. El repositorio ocupa 0,5 GB y la libreria utilizada es onnxruntime con el proveedor onnxruntime-qnn.

Su interes practico es claro: lleva un modelo de embeddings textual a hardware movil y embebido de Qualcomm (Hexagon HTP v68 en la medicion publicada), permitiendo busqueda semantica y RAG en dispositivo sin depender de la nube. Como contrapartida, la exportacion cubre unicamente el backbone de texto: no incluye los encoders de vision (170M) ni de audio (300M) del modelo original multimodal, y reduce la ventana de contexto de 8.192 a 512 tokens.

La model card es una adaptacion comunitaria (Xylolabs) del modelo base google/embeddinggemma-2, con licencia Apache 2.0 heredada y sin afiliacion con Qualcomm Incorporated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional, 24 capas, GQA/MQA (ratio local:global 5:1, 2/1 KV-heads) |
| Parametros totales | No disponible para la exportacion QNN (el modelo base declara 740M totales: 130M backbone + 140M embedder + 170M vision + 300M audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en esta exportacion (8.192 en el modelo base) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits); embedding lookup FP16 memory-mapped en host |
| Idiomas soportados | en, ko, zh, ja, de, fr, es (el modelo base declara mas de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario de contexto QNN para Hexagon NPU (compilee con onnxruntime-qnn); scripts en Python y archivos de tokenizacion asociados |

## Arquitectura y entrenamiento

La exportacion es un encoder de texto bidireccional de 24 capas, con dimension de modelo 512, dimension oculta 2048, 4 cabezas de atencion y atencion GQA/MQA con ratio local:global 5:1 y ventana deslizante de 1024 tokens, mas una capa de proyeccion 512 a 768 que fija la salida nativa en 768 dimensiones. El pooling es mean pooling y la tokenizacion de entrada usa un vocabulario de 262.144 tokens. Todo ello se ha convertido a un grafo QNN con pesos cuantizados W8A16 y secuencia fija de 512 tokens, con la tabla de embeddings en FP16 accesible por memory-map desde el host.

El modelo base google/embeddinggemma-2, desarrollado por Google DeepMind, es un modelo de embeddings multimodal que unifica texto (incluido codigo), imagen, video y audio en un unico espacio vectorial de 768 dimensiones, con soporte de Matryoshka Representation Learning (dimensiones truncables a 128, 256 y 512) y representaciones dirigidas por prefijos de instruccion segun la tarea. La model card del modelo base menciona mejoras de arquitectura respecto a Gemma 4 y una mejora del 14% en tareas de codigo frente a su predecesor. Los detalles de datos de entrenamiento, volumen de tokens, composicion del dataset y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Extraccion de features y generacion de embeddings de texto de 768 dimensiones (pipeline feature-extraction), con pooling por media.
- Matriz de secuencia fija de 512 tokens en esta exportacion QNN (frente a 8.192 tokens en el modelo base).
- Multilingue en los idiomas declarados (en, ko, zh, ja, de, fr, es); el modelo base afirma soporte de mas de 100 idiomas.
- Representaciones truncables a 128, 256 y 512 dimensiones mediante MRL en el modelo base (la exportacion declara salida nativa de 768).
- Representaciones dirigidas por tarea mediante prefijos de instruccion en texto (search, clasificacion, clustering, similitud semantica) segun la documentacion del modelo base.
- Ejecucion sobre NPU Qualcomm Hexagon mediante onnxruntime-qnn y binario de contexto precompilado.
- No incluye en esta exportacion las capacidades de vision, video ni audio del modelo base, que se apoyan en encoders separados (170M y 300M).

## Casos de uso

- Busqueda semantica en dispositivo: indexacion de articulos, notas o correos locales usando embeddings de 768 dimensiones (o truncados a 128/256 con MRL) sobre la NPU de dispositivos Qualcomm, manteniendo los datos en el terminal y sin red.
- RAG embebido en movil o IoT: recuperacion de fragmentos de documentos cortos (hasta 512 tokens por fragmento) en asistentes locales donde el coste de enviar datos a la nube no es aceptable.
- Deduplicacion y agrupamiento de contenido: clustering de noticias, tickets o mensajes por similitud semantica usando representaciones de 128 o 256 dimensiones para reducir memoria e indice.
- Clasificacion semantica de consultas: enrutado de peticiones en un asistente o chatbot local mediante prefijos de instruccion y kNN sobre los embeddings generados.
- Deteccion de plagio o similitud en entornos sin conectividad: comparacion de documentos en aplicaciones de campo, educativas o de auditoria con hardware Qualcomm.
- Filtrado previo de candidatos en sistemas de recomendacion: generacion de embeddings por lotes (el rendimiento medido es bajo, 1,15 emb/s en QCS6490, adecuado para volumenes reducidos en dispositivo) para preseleccionar elementos antes de un ranking mas costoso.

## Benchmarks y rendimiento

| Hardware | Precision | Binario | Latencia mediana | Throughput | RSS / Temperatura |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, burst mode, seq_len=512, 20 ejecuciones tras 3 de calentamiento) | W8A16 | 176,31 MB | 870,46 ms | 1,15 emb/s | 344 MB / 45,7 °C |

La model card menciona que la verificacion completa de precision y los detalles adicionales estan en el archivo BENCHMARKS.md del repositorio; no se han publicado resultados de benchmarks de calidad (por ejemplo, MMLU o HumanEval, no aplicables a un encoder) en la informacion disponible. Tampoco se han publicado numeros de comparacion con otros backends en la informacion proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, en concreto HTP v68 (plataforma QCS6490 DragonWing en las mediciones publicadas). No es un modelo ejecutable en GPU convencionales ni en CPU en su forma de binario QNN.
- Memoria: RSS medido de 344 MB y temperatura de 45,7 °C en QCS6490; el binario de contexto ocupa 176,31 MB y el repositorio completo 0,5 GB.
- GPU recomendadas: no aplica; para el modelo base google/embeddinggemma-2 se utilizaria una GPU con soporte de transformers (no se especifican requisitos en la informacion disponible).
- Cabe en consumer GPU: no aplica a esta exportacion; el modelo base de 740M parametros puede ejecutarse en GPUs de consumo, pero no hay datos de VRAM en la informacion proporcionada.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn sobre dispositivos Qualcomm; el script incluido es run_embeddinggemma2_qcs6490.py. Para otros entornos habria que usar el modelo base en formato de transformers o convertir a otros runtimes, lo cual no esta documentado en la ficha.
- Latencia y throughput: 870,46 ms por embedding y 1,15 embeddings por segundo en QCS6490 con secuencia de 512 tokens en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/embeddinggemma-2-QC (esta ficha) | No disponible en la exportacion (base: 740M) | 512 tokens | Texto | Apache 2.0 | Hugging Face (repo comunitario, 0 descargas, 0 likes en la fecha de consulta) |
| google/embeddinggemma-2 | 740M totales (130M backbone, 140M embedder, 170M vision, 300M audio) | 8.192 tokens | Texto, imagen, video y audio | Apache 2.0 | Hugging Face, Google DeepMind |
| Otros encoders textuales de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de calidad comparativos entre esta exportacion y el modelo base ni con otros encoders similares.

## Limitaciones y advertencias

- Secuencia fija de 512 tokens: los textos mas largos deben trocearse con solapamiento, lo que afecta a la recuperacion de documentos extensos.
- Solo texto: no incluye los encoders de vision y audio del modelo base, por lo que no puede generar embeddings de imagenes, video ni audio.
- Confusion potencial por nombre: el sufijo QC remite a Qualcomm, pero el proyecto es comunitario y no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated.
- Hardware muy especifico: el binario QNN solo es valido para el entorno QNN y la generacion de HTP para la que se compilo; no se puede desplegar en GPU, CPU o NPUs de otros fabricantes sin recompilar o conversion.
- Rendimiento modesto: 1,15 embeddings por segundo a 512 tokens en QCS6490 indica que la exportacion esta pensada para volumenes bajos en dispositivo, no para servidores.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los embeddings pueden producir recuperaciones erroneas en dominios muy alejados de los datos de entrenamiento; no hay datos de evaluacion de precision en la informacion proporcionada.
- Consideraciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso correspondiente; consultar LICENSE y NOTICE del repositorio, asi como la licencia y terminos del modelo base google/embeddinggemma-2.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: conviene revisar el codigo del script y la verificacion de BENCHMARKS.md antes de usarlo en produccion.
- No se especifican sesgos conocidos ni datos de evaluacion sobre los idiomas declarados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/embeddinggemma-2-QC
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/embeddinggemma-2-qc/
- Repositorio de benchmarks de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio relacionado de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de EmbeddingGemma: https://ai.google.dev/gemma/docs/embeddinggemma
- Blog de lanzamiento de EmbeddingGemma 2: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.37364
- Organizacion Google Gemma en GitHub: https://github.com/google-gemma
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
