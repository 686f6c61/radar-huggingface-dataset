# Xylolabs/all-MiniLM-L12-v2-QC

## Resumen

all-MiniLM-L12-v2-QC es una version cuantizada en formato de contexto QNN (Qualcomm Neural Network) del modelo de embeddings de frases sentence-transformers/all-MiniLM-L12-v2, publicada por Xylolabs. Se trata de un encoder MiniLM de 12 capas con dimension oculta de 384 y longitud de secuencia de 256, pensado para generar representaciones vectoriales (embeddings) de texto en ingles mediante mean pooling. El problema que resuelve es la ejecucion de este encoder en la NPU Hexagon de Qualcomm (HTP v68) mediante ONNX Runtime con el proveedor de ejecucion QNN, en lugar de en CPU o GPU.

La relevancia del modelo es de nicho: permite desplegar busqueda semantica, similitud de frases y recuperacion de informacion en dispositivos con SoC Qualcomm (por ejemplo, QCS6490 DragonWing) con una latencia medida de 38,8 ms por embedding a longitud de secuencia 256, lo que equivale a unas 25,76 embeddings por segundo. El binario del encoder ocupa 40,9 MB en precision W8A16 y mantiene una paridad de similitud coseno de 0,9301 frente al modelo FP32 original.

El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MiniLM de 12 capas (hidden=384, mean pooling) |
| Parametros totales | no disponible (modelo base all-MiniLM-L12-v2; el binario QNN ocupa 40,9 MB en W8A16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en contexto QNN |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Context binaries QNN para Qualcomm Hexagon NPU; se ejecuta con onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo deriva de sentence-transformers/all-MiniLM-L12-v2 (revision a50ef00143b4), un encoder basado en la arquitectura MiniLM con 12 capas transformer, dimension oculta de 384 y una ventana maxima de 256 tokens. La representacion de frase se obtiene mediante mean pooling sobre las salidas del encoder. No se dispone de informacion sobre el proceso de entrenamiento original en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La innovacion de esta publicacion concreta no esta en la arquitectura sino en el empaquetado: Xylolabs ha generado context binaries QNN cuantizados en W8A16 para la NPU Hexagon (HTP v68) de Qualcomm, ejecutables mediante onnxruntime-qnn. El modelo base se distribuye como ONNX dentro de un flujo de inferencia con tokenizers y numpy. La cuantizacion reduce el tamano del encoder a 40,9 MB con una perdida de paridad moderada (0,9301 de similitud coseno frente a FP32).

## Capacidades

- Generacion de embeddings de frases en ingles (feature-extraction), con vector de 384 dimensiones por texto.
- Similitud semantica y busqueda vectorial mediante distancia coseno o producto escalar.
- Ejecucion acelerada en NPU Qualcomm Hexagon (HTP v68) a traves de onnxruntime-qnn.
- Procesamiento de secuencias de hasta 256 tokens con mean pooling.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas: es exclusivamente un encoder de embeddings.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del modelo.

## Casos de uso

- Busqueda semantica en dispositivos edge con SoC Qualcomm: el modelo genera embeddings de consultas y documentos en la NPU Hexagon con 38,8 ms de latencia por embedding a 256 tokens, adecuado para busqueda local sin conexion en moviles, camaras o dispositivos industriales con QCS6490.
- Deduplicacion y agrupacion de textos: calcular embeddings de articulos, tickets o registros y agrupar por similitud coseno; el modelo cabe en 40,9 MB y se ejecuta en la NPU sin consumir CPU.
- Sistemas de recomendacion basados en contenido: representar descripciones de productos o contenidos y recuperar los mas similares mediante indices vectoriales, aprovechando el throughput de 25,76 embeddings por segundo.
- Clasificacion de texto por similitud con prototipos: comparar embeddings de entradas contra frases de referencia etiquetadas para enrutamiento de tickets o moderacion basica en ingles.
- Recuperacion aumentada (RAG) en edge: indexar fragmentos de documentacion en ingles y recuperar los mas relevantes en local antes de pasar el contexto a un LLM, reduciendo el trafico de red.
- Filtrado de contenido y deteccion de duplicados en pipelines de ingesta: procesar lotes de textos cortos en la NPU mientras la CPU queda libre para otras tareas del dispositivo.
- Evaluacion de calidad de respuestas: medir la similitud semantica entre una respuesta generada y una referencia en pipelines de evaluacion automatica en ingles.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---:|---|---:|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 40,9 MB | 38,8 ms (25,76 emb/s) | 0,9301 cos vs FP32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo se ejecuta en la NPU Hexagon. El binario del encoder ocupa 40,9 MB en W8A16.
- GPU recomendadas: no aplica; el objetivo es la NPU Qualcomm Hexagon (HTP v68), validada en QCS6490 DragonWing.
- Compatibilidad con GPU de consumo: no es el caso de uso; no hay datos de ejecucion en RTX 4090 u otras GPU.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn (proveedor QNN) sobre dispositivos Qualcomm; el modelo base sentence-transformers/all-MiniLM-L12-v2 puede ejecutarse en CPU/GPU con ONNX Runtime o sentence-transformers si se necesita una alternativa fuera de la NPU.
- Latencia y throughput estimados: 38,8 ms por embedding y 25,76 embeddings por segundo a seq_len=256 en QCS6490 DragonWing en modo burst.
- Dependencias de ejecucion indicadas por el autor: onnxruntime, onnxruntime-qnn, numpy, tokenizers y huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/all-MiniLM-L12-v2-QC | no disponible (binario 40,9 MB W8A16) | 256 tokens | 38,8 ms/emb en QCS6490; 0,9301 cos vs FP32 | Apache-2.0 | Hugging Face, onnxruntime-qnn |
| sentence-transformers/all-MiniLM-L12-v2 | no disponible en la informacion | 256 tokens | no disponible en la informacion | Apache-2.0 | Hugging Face, sentence-transformers / ONNX |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible en la informacion | 256 tokens | no disponible en la informacion | Apache-2.0 | Hugging Face, sentence-transformers / ONNX |

La diferencia clave frente al modelo base es el empaquetado para NPU Qualcomm Hexagon y la cuantizacion W8A16; fuera de ese hardware, el modelo base es la alternativa natural. No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; los textos en otros idiomas produciran embeddings de baja calidad.
- Ventana de contexto limitada a 256 tokens: textos mas largos se truncan, lo que degrada la representacion de documentos extensos.
- La cuantizacion W8A16 introduce una perdida medible de fidelidad (0,9301 de similitud coseno frente a FP32); para tareas sensibles a pequenas diferencias de similitud conviene validar el impacto.
- Riesgo de alucinacion no aplica en sentido generativo, pero los embeddings pueden producir recuperaciones erroneas en dominios muy especializados o con jerga no vista en entrenamiento.
- El modelo esta atado a hardware Qualcomm Hexagon (HTP v68); no es portable a GPU o CPU sin usar el modelo base en otro formato.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; revisar el archivo NOTICE del repositorio.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso en produccion.
- No se han publicado datos de entrenamiento ni evaluaciones estandar (MTEB u otras), lo que limita la comparacion objetiva con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/all-MiniLM-L12-v2-QC
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Revision del modelo base citada: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2/tree/a50ef00143b4d5391434df20ae11632588ac25be
- Repositorio del proyecto (assets y referencia a tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia: NOTICE dentro del repositorio de Hugging Face
