# SectileLabs/qwen4_35b_a3b_int

## Resumen

Qwen4-35B-A3B, GInfer INT es un paquete de inferencia de un solo archivo distribuido por SectileLabs que empaqueta una version cuantizada a enteros del modelo Qwen/Qwen4-35B-A3B, junto con un drafter BF16 DFlash2 de RadixArk. El paquete esta disenado exclusivamente para ejecutarse en GInfer y GChat, el motor de inferencia de Sectile Labs para GPU NVIDIA, y no es un conjunto de pesos estandar reutilizable en otros runtimes. El repositorio ocupa 38,1 GB y contiene un unico archivo `.ginfer` de 38.080.692.224 bytes.

El modelo base es un Mixture of Experts de 35.000 millones de parametros totales con 3.000 millones activos por token (de ahi el sufijo A3B), lo que lo situa en la categoria de modelos MoE de alta eficiencia computacional. La cuantizacion se realizo con AutoRound a partir del modelo BF16, produciendo pesos enteros por grupos. El drafter BF16 DFlash2 habilita decodificacion especulativa, una tecnica que reduce la latencia de generacion al proponer varios tokens candidatos que el modelo principal verifica en paralelo.

La relevancia de esta ficha es limitada pero concreta: es un ejemplo de empaquetado propietario sobre un modelo abierto, con licencia Apache 2.0 heredada del modelo base y del drafter, pero con dependencia total del motor GInfer. La model card menciona pruebas de texto en GeForce RTX 5090 (32 GB) y RTX PRO 6000 Blackwell (96 GB), y pruebas de imagen solo en la RTX PRO 6000 Blackwell, lo que sugiere capacidades multimodales en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos enteros por grupos (groupwise integer weights), generados con AutoRound; drafter en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base y del drafter) |
| Formato de pesos | `.ginfer` (formato propietario de GInfer; no compatible con safetensors, GGUF ni otros) |
| Tamano del paquete | 38,1 GB (38.080.692.224 bytes) |
| Tensor-parallel size | 1 (una GPU) |
| Drafter incluido | BF16 DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) |
| SHA-256 | `4e8dd8d099dc3f2000853f442dd7e62c7bfced83aa6d0a78d93e40e8d0871689` |
| Libreria | ginfer |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de tipo transformer con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta relacion de aproximadamente 11,7:1 entre parametros totales y activos es la que permite ejecutar un modelo de ese tamano con un coste computacional por token comparable al de un modelo denso de 3.000 millones. La model card del paquete no detalla el numero de expertos, el numero de expertos activos por token, la dimension de las capas ni la composicion del dataset de entrenamiento; todos esos datos corresponden al modelo base Qwen/Qwen4-35B-A3B y no se reproducen en la informacion disponible.

La innovacion tecnica del paquete es la combinacion de dos elementos: cuantizacion a enteros por grupos mediante AutoRound, que reduce el peso en memoria respecto al BF16 original, y decodificacion especulativa mediante el drafter BF16 DFlash2 de RadixArk. La decodificacion especulativa usa un modelo pequeno que propone secuencias de tokens candidatos y el modelo principal las verifica en una sola pasada, lo que reduce el numero de pasos de decodificacion necesarios. La model card no indica el factor de aceleracion ni la tasa de aceptacion del drafter. Tampoco se detalla si el modelo base recibio RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generacion de texto en espanol e ingles, segun las pruebas realizadas por el autor en RTX 5090 y RTX PRO 6000 Blackwell.
- Procesamiento de imagenes: la model card indica que se probaron peticiones de imagen, aunque solo en la RTX PRO 6000 Blackwell. La naturaleza exacta de la capacidad multimodal (entrada de imagen, salida, etc.) no se detalla.
- Decodificacion especulativa integrada mediante el drafter BF16 DFlash2, que acelera la generacion de tokens.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la model card, pero esperable en un modelo Qwen4 de 35B; no disponible como dato verificado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Despliegue en GPU Blackwell de un solo nodo: el paquete esta pensado para ejecutarse en una sola GPU Blackwell con tensor-parallel size 1. Es adecuado para entornos donde se quiere un modelo MoE de 35B sin infraestructura multi-GPU, aceptando la dependencia del motor GInfer.
- Chat multi-sesion en una RTX 5090: la model card documenta pruebas con ocho slots de chat simultaneos en una RTX 5090 de 32 GB, con parte de los expertos en memoria de sistema y en disco. Es un caso realista para prototipos o entornos de desarrollo con un unico consumidor.
- Servicio de inferencia en RTX PRO 6000 Blackwell (96 GB): con 96 GB de VRAM el modelo y el drafter caben sin necesidad de descargar expertos a RAM del sistema, lo que permite servir peticiones de texto e imagen con menor latencia que en tarjetas de 32 GB.
- Evaluacion comparativa de cuantizacion: el paquete sirve para medir el impacto de la cuantizacion AutoRound a enteros por grupos frente al modelo base BF16 en tareas de texto, siempre que se disponga de GInfer para ejecutar ambos.
- Integracion en GChat: el paquete esta disenado para ejecutarse en GChat, la interfaz de chat de Sectile Labs, por lo que un caso de uso directo es desplegar un asistente conversacional interno sobre esa plataforma.
- Pruebas de decodificacion especulativa: el drafter DFlash2 incluido permite evaluar el rendimiento de la decodificacion especulativa en GPUs Blackwell, comparando throughput con y sin drafter si el motor lo permite configurar.
- Verificacion de integridad de artefactos: el SHA-256 publicado en la model card permite validar la descarga del archivo `.ginfer` antes de cargarlo en produccion, un paso recomendable en pipelines de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta datos cualitativos de rendimiento: en la RTX 5090 (32 GB) con ocho slots de chat, GInfer almacena parte de los expertos en memoria de sistema y en disco, lo que ralentiza las respuestas; en la RTX PRO 6000 Blackwell (96 GB) no se menciona ese comportamiento. No se publican tasas de tokens por segundo, latencias ni resultados de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete pesa 38,1 GB, por lo que en una GPU con al menos 40-48 GB de VRAM cabe completo en memoria grafica. En tarjetas de 32 GB (RTX 5090) o menos, GInfer descarga parte de los expertos a RAM del sistema y a disco, con la consiguiente penalizacion de latencia.
- GPU recomendadas: cualquier GPU Blackwell. La model card cita pruebas en GeForce RTX 5090 (32 GB) y RTX PRO 6000 Blackwell (96 GB). No se mencionan GPUs Ampere (A100) ni Hopper (H100) como soportadas, aunque la model card solo afirma "any Blackwell GPU".
- Cabe en consumer GPU: si, en la GeForce RTX 5090 (32 GB), pero con expertos descargados a RAM del sistema y disco, lo que ralentiza las respuestas. No se indica soporte en tarjetas consumer anteriores.
- Opciones de despliegue: exclusivamente GInfer y GChat. No hay soporte para vLLM, llama.cpp, Ollama, TGI ni otros runtimes, y el formato `.ginfer` no es convertible con las herramientas habituales.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras; solo indica que la descarga de expertos a RAM y disco ralentiza las respuestas en tarjetas de menos de 32 GB.
- Tensor-parallel size: 1, es decir, una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B, GInfer INT (este paquete) | 35B | 3B | no disponible | Apache 2.0 | `.ginfer` (propietario) | Solo GInfer / GChat |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B | 3B | no disponible | Apache 2.0 | safetensors (segun repo upstream) | Hugging Face, cualquier runtime compatible |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | Apache 2.0 | BF16 | Hugging Face |

La comparativa relevante es frente al modelo base Qwen/Qwen4-35B-A3B: este paquete anade cuantizacion a enteros y un drafter de decodificacion especulativa, pero restringe la ejecucion a GInfer y GChat. El modelo base, en safetensors, es portable a vLLM, TGI y otros runtimes, a cambio de un mayor peso en memoria. No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico de ambas variantes.

## Limitaciones y advertencias

- Dependencia total de GInfer y GChat: el formato `.ginfer` solo lo carga el motor de Sectile Labs. No es posible usar el paquete con vLLM, llama.cpp, Ollama, TGI ni transformers. Esto es un riesgo de lock-in para produccion.
- Restriccion de hardware: solo GPUs Blackwell. No se documenta soporte en Ampere (A100) ni Hopper (H100).
- Rendimiento degradado en tarjetas de menos de 32 GB: GInfer descarga expertos a RAM del sistema y a disco, lo que ralentiza las respuestas. Con ocho slots de chat en una RTX 5090 (32 GB) el autor confirma que ocurre.
- Pruebas de imagen solo en RTX PRO 6000 Blackwell: no hay evidencia de que las capacidades de imagen funcionen en tarjetas de 32 GB.
- Falta de datos de evaluacion: no se publican benchmarks, longitud de contexto, idiomas soportados, numero de expertos ni composicion del dataset de entrenamiento. La evaluacion en produccion requiere medir el modelo directamente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos de lenguaje.
- Sesgos: no documentados en la model card.
- Licencia: Apache 2.0 heredada del modelo base y del drafter, por lo que el uso comercial esta permitido en los terminos de esa licencia. No obstante, la licencia del motor GInfer y de GChat es independiente y no se detalla en la informacion disponible; conviene revisarla antes de un despliegue comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o de correccion de errores por terceros.
- Fecha de creacion del repositorio: 18 de diciembre de 2026, con ultima actualizacion el 24 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SectileLabs/qwen4_35b_a3b_int
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Drafter RadixArk/Qwen4-35B-A3B-Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Licencia Apache 2.0 del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8/LICENSE
