# Xylolabs/bge-m3-QC

## Resumen

bge-m3-QC es una version cuantizada del modelo de embeddings densos BAAI/bge-m3, distribuida en forma de binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo original lo desarrolla el Beijing Academy of Artificial Intelligence (BAAI) y esta version la publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm. El objetivo es llevar un encoder multilingue de 24 capas a hardware de bajo consumo (SoCs como el QCS6490 DragonWing) manteniendo una paridad de coseno de 0,9987 frente a FP32.

La relevancia actual radica en que la inferencia de modelos de embeddings en el borde (edge) exige formatos especificos por acelerador: no basta con convertir a ONNX, sino que se necesitan binarios de contexto compilados para el HTP de Hexagon. Esta ficha documenta una de las pocas conversiones publicas de bge-m3 a ese formato, con cuantizacion W8A16 y una longitud de secuencia fija de 256 tokens.

El modelo resuelve tareas de feature-extraction (generacion de embeddings para busqueda semantica, recuperacion y clustering) en ingles, coreano, chino y multilingue, con licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer denso de 24 capas (base: BAAI/bge-m3) |
| Parametros totales | no disponible (el binario cuantizado W8A16 ocupa 372,9 MB en 2 shards) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fijada en la compilacion QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, zh, multilingual |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); repo de 0,9 GB |
| Biblioteca de inferencia | onnxruntime / onnxruntime-qnn |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en QCS6490 DragonWing) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de BAAI/bge-m3: un encoder transformer denso de 24 capas disenado para producir embeddings de frase y pasaje. Xylolabs no entrena el modelo, sino que lo cuantiza y compila a binarios de contexto QNN con precision W8A16, divididos en 2 shards, para su ejecucion en el Hexagon Tensor Processor (HTP) de Qualcomm en modo `burst`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base empleo RLHF o DPO; esos datos pertenecen a la model card de BAAI/bge-m3 y no se reproducen en la informacion proporcionada. La innovacion tecnica destacable de esta version es la compilacion especifica para QNN con cuantizacion W8A16 y una paridad de coseno de 0,9987 frente a FP32, lo que permite ejecutar el encoder en NPU de bajo consumo con una latencia de 218,5 ms por lote (4,58 embeddings/s) en el hardware de referencia.

## Capacidades

- Generacion de embeddings densos para frases y pasajes (feature-extraction).
- Recuperacion semantica y busqueda vectorial multilingue (en, ko, zh y multilingue).
- Clustering y deduplicacion de documentos mediante similitud coseno.
- Clasificacion de texto por similitud con prototipos.
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime QNN Execution Provider.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de embeddings.
- Longitud de secuencia limitada a 256 tokens por la compilacion QNN.

## Casos de uso

- Busqueda semantica en dispositivos de borde: el modelo genera embeddings de consultas y documentos en la NPU local, permitiendo busqueda vectorial sin conexion en dispositivos con SoC Qualcomm y 256 tokens de contexto por fragmento.
- RAG en edge para asistentes locales: indexacion y recuperacion de fragmentos de documentacion en ingles, coreano y chino directamente en el dispositivo, reduciendo la dependencia de la nube.
- Deduplicacion de registros en aplicaciones moviles: comparacion de embeddings de titulos o descripciones para detectar duplicados con umbral de similitud coseno, aprovechando la paridad de 0,9987 frente a FP32.
- Clasificacion de tickets o correos por similitud: asignacion de categorias comparando el embedding del texto con embeddings de referencia de cada clase, ejecutable en NPU con latencia de ~218 ms por lote.
- Moderacion de contenido multilingue en el dispositivo: deteccion de textos similares a patrones prohibidos mediante similitud vectorial, sin enviar datos a servidores externos.
- Sistemas de recomendacion basados en contenido: calculo de similitud entre descripciones de productos o articulos en tiempo real en hardware de bajo consumo.
- Indexacion offline de corpus pequenos: generacion de embeddings de hasta 256 tokens por fragmento para bibliotecas locales en ingles, coreano y chino.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (2 shards) | QCS6490 DragonWing | W8A16 | 372,9 MB | 218,5 ms (4,58 emb/s) | 0,9987 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing); requiere el Execution Provider `onnxruntime-qnn`.
- VRAM/RAM: el binario cuantizado ocupa 372,9 MB en 2 shards; el repo completo pesa 0,9 GB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Hexagon, no para GPU convencional.
- No cabe en GPU consumer (RTX 4090, etc.) en el formato QNN; para ejecucion en GPU seria necesario usar el modelo base BAAI/bge-m3 en otro formato.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput: 218,5 ms por lote y 4,58 embeddings/s en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-m3-QC | no disponible (binario 372,9 MB W8A16) | 256 tokens | QNN context binaries | MIT | Hugging Face |
| BAAI/bge-m3 | no disponible en la informacion | no disponible en la informacion | safetensors/ONNX (modelo base) | MIT | Hugging Face |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se proporcionan datos de alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- La longitud de contexto esta fijada en 256 tokens por la compilacion QNN; textos mas largos deben fragmentarse.
- El modelo es exclusivamente un encoder de embeddings: no genera texto ni soporta razonamiento, tool calling o agentes.
- La ejecucion requiere hardware Qualcomm Hexagon y el Execution Provider `onnxruntime-qnn`; no es portable a GPU o CPU sin reconvertir el modelo base.
- La paridad de 0,9987 en coseno frente a FP32 implica una ligera perdida de precision respecto al modelo original.
- No se han publicado evaluaciones en benchmarks estandar (MTEB, etc.) para esta version cuantizada.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La licencia MIT se hereda de BAAI/bge-m3; se recomienda revisar el archivo NOTICE del repositorio.
- Riesgo de sesgos y alucinacion: no se documentan analisis especificos en la informacion disponible; al ser un modelo de embeddings, el riesgo se manifiesta como sesgos en la recuperacion y similitud, no como generacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-m3-QC
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Aviso legal: NOTICE (referenciado en la model card del repositorio)
