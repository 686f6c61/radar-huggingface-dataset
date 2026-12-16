# Xylolabs/paraphrase-MiniLM-L3-v2-QC

## Resumen

`Xylolabs/paraphrase-MiniLM-L3-v2-QC` es una compilacion de binarios de contexto QNN (Qualcomm Neural Network) del encoder de frases `sentence-transformers/paraphrase-MiniLM-L3-v2`, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo original es un transformer MiniLM de 3 capas que produce embeddings de frases de 384 dimensiones mediante mean pooling, con una longitud maxima de secuencia de 256 tokens.

El objetivo de esta variante es el despliegue en el borde (edge): en lugar de un checkpoint en safetensors para GPU, se distribuyen binarios compilados en precision W8A16 (pesos de 8 bits, activaciones de 16 bits) que se ejecutan con `onnxruntime-qnn` sobre el Hexagon Tensor Processor (HTP). Segun la model card, el encoder ocupa 10,3 MB y alcanza 11,62 ms por inferencia (86,04 embeddings por segundo) en un QCS6490 DragonWing en modo `burst`, con una paridad coseno de 0,9646 frente al modelo de referencia.

Su relevancia radica en que permite ejecutar busqueda semantica, deduplicacion y recuperacion de documentos directamente en dispositivos Snapdragon sin depender de la nube ni de una GPU dedicada. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM de 3 capas (encoder de embeddings de frases, mean pooling) |
| Parametros totales | no disponible (el modelo base MiniLM-L3-v2 ronda los 22,7 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Qualcomm Hexagon NPU, ejecutados via `onnxruntime-qnn`; tamano del encoder 10,3 MB |

## Arquitectura y entrenamiento

El modelo base `paraphrase-MiniLM-L3-v2` es un encoder transformer MiniLM de 3 capas entrenado por Sentence Transformers para generar embeddings de frases mediante similitud coseno. Produce vectores de 384 dimensiones a partir de mean pooling sobre las representaciones de los tokens, con una ventana maxima de 256 tokens.

Esta variante no reentrena el modelo: cuantiza y compila el grafo a binarios de contexto QNN en precision W8A16 para el Hexagon HTP v68. La model card no detalla el dataset de entrenamiento original, el numero de tokens ni si hubo tecnicas de alineacion como RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui. La innovacion tecnica de esta ficha es exclusivamente el pipeline de compilacion para NPU y la medicion de paridad coseno (0,9646) frente al modelo sin cuantizar.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones (feature-extraction).
- Similitud semantica y busqueda por similitud coseno entre textos.
- Deteccion de parafrasis y deduplicacion de contenido.
- Clustering y agrupacion de documentos por similitud.
- Recuperacion semantica (retrieval) para pipelines RAG basicos.
- Ejecucion en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`.
- No soporta generacion de texto, tool calling, agentes ni vision: es un encoder puro.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en dispositivos moviles: el modelo indexa fragmentos de texto de hasta 256 tokens y permite recuperar documentos por similitud coseno sin conexion a la nube, aprovechando los 86 embeddings por segundo en el QCS6490.
- Deduplicacion de contenidos en el borde: al comparar embeddings de 384 dimensiones se pueden detectar articulos o mensajes duplicados en aplicaciones de noticias o foros ejecutadas en hardware Snapdragon.
- Clasificacion de tickets de soporte: agrupar consultas de usuarios por similitud semantica antes de enrutarlas, con latencia de 11,62 ms por embedding en la NPU.
- RAG ligero en dispositivos: generar embeddings de consulta y de fragmentos de una base documental local para recuperar los pasajes mas relevantes antes de pasarlos a un LLM remoto.
- Moderacion de contenido basica: comparar mensajes entrantes contra una lista de patrones conocidos mediante similitud coseno.
- Filtrado de candidatos en sistemas de recomendacion: calcular embeddings de titulos o descripciones de productos para recuperar items similares en tiempo real en el dispositivo.
- Deteccion de parafrasis en herramientas de escritura: comparar frases del usuario con una base de referencia para sugerir reformulaciones.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`) | QCS6490 DragonWing | W8A16 | 10,3 MB | 11,62 ms (86,04 emb/s) | cos 0,9646 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, STS) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en el caso medido, SoC QCS6490 DragonWing).
- No requiere GPU dedicada; el despliegue es en el borde sobre Snapdragon.
- Tamano del binario del encoder: 10,3 MB, por lo que cabe holgadamente en memoria de dispositivos moviles.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers` y `huggingface-hub`.
- Latencia medida: 11,62 ms por embedding a `seq_len=256`; throughput de 86,04 embeddings por segundo.
- No se dispone de datos de latencia en CPU, GPU ni en otros SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Xylolabs/paraphrase-MiniLM-L3-v2-QC | no disponible (base MiniLM-L3-v2) | 256 tokens | 384 | Apache-2.0 | NPU Hexagon (QNN) |
| sentence-transformers/paraphrase-MiniLM-L3-v2 | no disponible en la informacion | 256 tokens | 384 | Apache-2.0 | CPU/GPU (PyTorch) |
| Otros encoders de frases de la familia MiniLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de alternativas comparables.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Ventana de contexto de 256 tokens: textos mas largos deben truncarse o fragmentarse.
- La paridad coseno de 0,9646 implica una degradacion medible frente al modelo sin cuantizar; puede afectar a tareas sensibles a pequenas diferencias de similitud.
- Depende de hardware Qualcomm Hexagon; no es ejecutable directamente en GPU o CPU sin el runtime QNN.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en deduplicacion o recuperacion.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/paraphrase-MiniLM-L3-v2-QC
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L3-v2
- Repositorio de assets y utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face.
