# Xylolabs/granite-embedding-125m-english-QC

## Resumen

`Xylolabs/granite-embedding-125m-english-QC` es una version cuantizada y compilada del modelo de embeddings `ibm-granite/granite-embedding-125m-english` de IBM, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el backend QNN de ONNX Runtime. El modelo original es un encoder RoBERTa de 12 capas y 125 millones de parametros que produce vectores de 768 dimensiones a partir de la representacion CLS, con una longitud de secuencia fija de 256 tokens.

El artefacto publicado no contiene pesos en safetensors ni GGUF, sino binarios de contexto QNN divididos en dos shards (126,9 MB en total) compilados en precision W8A16. Su proposito es habilitar busqueda semantica, recuperacion y clasificacion por similitud en dispositivos con SoC Qualcomm (por ejemplo, QCS6490 DragonWing), donde no es viable ejecutar el encoder en CPU con latencia aceptable.

Es relevante para desarrolladores que despliegan pipelines RAG o motores de busqueda vectorial en edge computing, ya que ofrece una alternativa de inferencia acelerada por NPU con una licencia permisiva (Apache-2.0) y una paridad coseno de 0,9454 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa encoder, 12 capas |
| Parametros totales | 125 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | W8A16 (binarios QNN); el modelo base admite cuantizacion adicional no especificada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (2 shards, 126,9 MB) para onnxruntime-qnn; el modelo base en safetensors/ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder transformer tipo RoBERTa de 12 capas con 125 millones de parametros, entrenado por IBM para generar embeddings de frases y documentos en ingles. La salida es un vector de 768 dimensiones extraido de la representacion CLS con una ventana fija de 256 tokens.

La version publicada por Xylolabs no reentrena el modelo: toma el checkpoint `4ab61ffd423b` de `ibm-granite/granite-embedding-125m-english` y lo compila a binarios de contexto QNN en precision W8A16 para la NPU Hexagon (HTP v68). La compilacion se divide en dos shards para ajustarse a las restricciones de memoria del dispositivo. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens utilizados ni si hubo fases de RLHF o DPO, ya que la model card de esta variante no los detalla.

## Capacidades

- Generacion de embeddings de texto en ingles para frases y documentos de hasta 256 tokens.
- Extraccion de caracteristicas (pipeline `feature-extraction`) con vector CLS de 768 dimensiones.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Soporte de busqueda semantica y similitud coseno entre vectores.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en dispositivos edge: el encoder de 125M y 256 tokens permite indexar y consultar corpus locales en un SoC Qualcomm sin depender de la nube, con 13,86 embeddings por segundo en QCS6490.
- Recuperacion aumentada (RAG) en movilidad: generar embeddings de fragmentos de documentos en el propio dispositivo para alimentar un indice vectorial local antes de enviar solo los resultados relevantes al LLM.
- Deduplicacion y agrupacion de documentos: calcular similitud coseno entre vectores CLS para detectar duplicados o clusterizar noticias y tickets en tiempo real.
- Clasificacion de texto por similitud: comparar la representacion de una consulta con prototipos etiquetados para enrutar tickets de soporte o moderar contenido sin entrenar un clasificador adicional.
- Filtrado previo en pipelines de moderacion: descartar rapido contenido irrelevante o repetido antes de invocar modelos generativos mas costosos.
- Sistemas de recomendacion basados en contenido: representar articulos o productos como vectores de 768 dimensiones y recuperar los mas similares en un catalogo local.
- Autocompletado de busqueda en aplicaciones moviles: usar la NPU para calcular embeddings de consultas parciales con latencia de decenas de milisegundos (72,14 ms por lote de 256 tokens).

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`, 2 shards) | QCS6490 DragonWing | W8A16 | 126,9 MB | 72,14 ms (13,86 emb/s) | cos 0,9454 |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el binario QNN ocupa 126,9 MB en dos shards; se requiere memoria adicional para el runtime de ONNX Runtime QNN y los buffers de entrada/salida (no cuantificada en la model card).
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing); no se documenta compatibilidad con otras generaciones de Hexagon.
- No cabe en GPU consumer convencionales porque el formato es especifico de QNN; para ejecucion en CPU/GPU habria que usar el modelo base `ibm-granite/granite-embedding-125m-english` en safetensors u ONNX.
- Despliegue: `onnxruntime` + `onnxruntime-qnn` + `numpy` + `tokenizers` + `huggingface-hub`; script de ejemplo `run_bge_m3_qc.py`.
- Latencia y throughput: 72,14 ms por inferencia de secuencia 256 y 13,86 embeddings por segundo en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-embedding-125m-english-QC | 125M | 256 | 768 | Apache-2.0 | QNN para Hexagon |
| ibm-granite/granite-embedding-125m-english | 125M | 256 (segun model card base) | 768 | Apache-2.0 | safetensors/ONNX, CPU/GPU |
| Modelos de embeddings tipo BGE-small-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de terceros no esta respaldada por datos en la informacion proporcionada; solo se dispone de la relacion directa con el modelo base de IBM.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para corpus multilingues.
- Ventana de contexto fija de 256 tokens: los documentos mas largos deben fragmentarse antes de generar embeddings.
- La cuantizacion W8A16 reduce la paridad frente al modelo original a una similitud coseno de 0,9454, lo que puede degradar tareas de recuperacion fina.
- Dependencia fuerte de hardware Qualcomm Hexagon HTP v68; no es portable a GPU o CPU sin usar el modelo base.
- Riesgo de sesgos heredados del corpus de entrenamiento original de IBM, no documentado en esta variante.
- Proyecto comunitario no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar el archivo NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-125m-english-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-125m-english
- Checkpoint base referenciado: https://huggingface.co/ibm-granite/granite-embedding-125m-english/tree/4ab61ffd423be45cd932b21a7c696063d82bf45f
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
