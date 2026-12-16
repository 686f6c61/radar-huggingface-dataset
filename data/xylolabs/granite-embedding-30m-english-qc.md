# Xylolabs/granite-embedding-30m-english-QC

## Resumen

`Xylolabs/granite-embedding-30m-english-QC` es una version cuantizada y compilada para NPU de Qualcomm del modelo de embeddings `ibm-granite/granite-embedding-30m-english` de IBM. Se distribuye como binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre el Hexagon NPU mediante `onnxruntime-qnn`, con el objetivo de llevar la generacion de embeddings de texto a dispositivos con aceleracion NPU de bajo consumo (por ejemplo, SoCs de la gama Dragonwing de Qualcomm).

El modelo base es un encoder RoBERTa de 6 capas y 30 millones de parametros, especializado en ingles, que produce embeddings de 384 dimensiones a partir de la representacion CLS con una longitud de secuencia de 256 tokens. La version QC conserva esa arquitectura pero la compila en precision W8A16 (pesos de 8 bits, activaciones de 16 bits) para el Hexagon HTP, reduciendo el binario del encoder a 20,5 MB.

Su relevancia radica en que demuestra un flujo de despliegue de embeddings en NPU para casos de busqueda semantica, RAG o clasificacion en el borde (edge), donde no hay GPU disponible y el consumo energetico es critico. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa encoder, 6 capas (modelo base `granite-embedding-30m-english`) |
| Parametros totales | 30 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256` en la compilacion QC) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) para QNN/Hexagon |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries); libreria `onnxruntime` / `onnxruntime-qnn` |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder de tipo RoBERTa con 6 capas y 30 millones de parametros, disenado para extraccion de caracteristicas (`feature-extraction`) y generacion de embeddings de frases. Produce un vector de 384 dimensiones a partir del token CLS. La version QC no reentrena el modelo: cuantiza y compila los pesos del modelo base de IBM en un grafo QNN para el Hexagon HTP, en precision W8A16, con una longitud de secuencia fijada en 256.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO), ya que la model card de esta version cuantizada no los incluye. La innovacion tecnica destacable de esta ficha es el propio pipeline de compilacion a binarios QNN para NPU, que permite inferencia de embeddings en hardware Hexagon con un unico shard de 20,5 MB.

## Capacidades

- Generacion de embeddings de texto en ingles (vectores de 384 dimensiones, salida CLS).
- Extraccion de caracteristicas para similitud semantica, busqueda vectorial y recuperacion.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Ejecucion en modo `burst` sobre Hexagon HTP v68 (segun los benchmarks publicados).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder de embeddings, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en el borde: indexar y consultar documentos en dispositivos con NPU Qualcomm sin conexion a la nube, usando los embeddings de 384 dimensiones para calcular similitud coseno localmente.
- RAG en dispositivos moviles o embebidos: generar embeddings de fragmentos de contexto en el propio dispositivo para alimentar un recuperador local antes de invocar a un LLM remoto.
- Clasificacion de texto en tiempo real: usar los embeddings como entrada de un clasificador ligero (por ejemplo, regresion logistica) para moderacion o enrutado de tickets en hardware de bajo consumo.
- Deduplicacion y agrupamiento de documentos: calcular embeddings de lotes de textos (hasta 256 tokens) y agrupar por similitud para eliminar duplicados en pipelines de ingestion.
- Deteccion de similitud en sistemas de recomendacion: comparar descripciones o consultas de usuario con un catalogo mediante embeddings generados en NPU.
- Filtrado previo en pipelines de seguridad: puntuar la similitud de entradas de usuario frente a patrones conocidos antes de enviarlas a un modelo mayor, reduciendo coste y latencia.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`, 1 shard) | QCS6490 DragonWing | W8A16 | 20,5 MB | 21,00 ms (47,62 emb/s) | cos 0,9120 |

La paridad se reporta como similitud coseno de 0,9120 frente al modelo base en precision completa. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) para esta version cuantizada.

## Requisitos de hardware

- VRAM/espacio: el binario del encoder ocupa 20,5 MB; el repositorio completo pesa aproximadamente 0,1 GB.
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en el benchmark publicado, SoC QCS6490 DragonWing). No esta pensado para GPU convencional.
- GPU consumer: no aplica; el modelo se distribuye como binarios QNN para NPU, no como pesos para CUDA/ROCm.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con `numpy`, `tokenizers` y `huggingface-hub`. El script de ejemplo es `run_bge_m3_qc.py` con opcion `--bench --iters 30`.
- Latencia y throughput: 21,00 ms por lote de secuencia 256 y 47,62 embeddings por segundo en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| `Xylolabs/granite-embedding-30m-english-QC` | 30 M | 256 tokens | Ingles | Apache-2.0 | Binarios QNN (NPU Hexagon) |
| `ibm-granite/granite-embedding-30m-english` | 30 M | no disponible en la informacion | Ingles | Apache-2.0 | Pesos originales (safetensors/transformers) |
| Otros encoders de embeddings de ~30 M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para textos en castellano u otros idiomas.
- Longitud de contexto fijada en 256 tokens en la compilacion QC; textos mas largos deben truncarse o dividirse.
- La cuantizacion W8A16 introduce una perdida de paridad medida en coseno 0,9120 frente al modelo base; para tareas sensibles a la precision conviene validar el impacto.
- Depende de hardware Qualcomm Hexagon y de `onnxruntime-qnn`; no es portable a GPU o CPU sin recompilar o usar el modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinacion no aplica en el sentido generativo (es un encoder), pero si existe riesgo de recuperaciones erroneas por similitud en dominios fuera del entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-30m-english-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-30m-english
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio)
- Aviso de licencia: NOTICE (referenciado en la model card del repositorio)
