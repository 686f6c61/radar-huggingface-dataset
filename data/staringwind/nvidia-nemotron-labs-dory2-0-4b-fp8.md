# staringwind/NVIDIA-Nemotron-Labs-Dory2.0-4B-FP8

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-FP8 es una version cuantizada en MXFP8 + BF16 del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario staringwind en Hugging Face. El checkpoint aplica una asignacion mixta de precision (esquema mxfp8-400) que convierte 400 de las 774 matrices y tensores originales a MXFP8 y mantiene los 374 restantes en BF16, reduciendo el peso del modelo de 8,23 GB a 4,675 GB sin errores de reconstruccion no finitos.

El modelo base pertenece a la familia Nemotron Labs Dory 2.0 de NVIDIA, con 4.230.970.688 parametros, orientada a generacion de texto y conversacion en ingles. La publicacion de esta variante FP8 es relevante porque permite ejecutar un modelo de mas de 4.000 millones de parametros en GPUs con soporte de FP8 y en entornos de inferencia con menor huella de memoria, manteniendo un error relativo L2 medio de dequantizacion de 0,026592 frente al original BF16.

La ficha se centra en las especificaciones disponibles del checkpoint cuantizado; los datos de arquitectura interna, entrenamiento y evaluaciones del modelo base no se detallan en la informacion proporcionada y se remiten a la model card de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según model card del modelo base; detalles internos no disponibles) |
| Parametros totales | 4.230.970.688 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (float8_e4m3fn con escalas uint8 E8M0, bloque 32) + BF16 mixto |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (2 shards, 4.674.601.600 bytes) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion mixta del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. La asignacion mxfp8-400 parte de las 774 matrices y tensores originales: 400 (208 anotadas como NVFP4 y 192 como MXFP8 en el mapa de asignacion) se convierten directamente desde BF16 a MXFP8, y los 374 restantes se conservan sin cambios en BF16. La codificacion MXFP8 sigue el formato OCP Microscaling FP8 compatible con modelopt.torch.quantization.qtensor.MXFP8QTensor: los pesos se almacenan como float8_e4m3fn de forma [M, K], las escalas como exponentes E8M0 en uint8 con sesgo 127 y bloque de 32 a lo largo de la ultima dimension [M, K // 32], y las activaciones se mantienen en bfloat16.

El proceso de cuantizacion reporta un error relativo L2 medio de 0,026592 y maximo de 0,027559 (en model.layers.39.loop_conditioning.gamma_head.weight), con cero valores no finitos (NaN/Inf). El mapa completo por tensor esta en quantization_allocation.json del repositorio NVFP4 de NVIDIA. No se ha detallado en la informacion proporcionada la arquitectura interna del modelo base ni la composicion de sus datos de entrenamiento, aunque los tags del Hub referencian los conjuntos nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3.

## Capacidades

- Generacion de texto y conversacion en ingles (pipeline_tag: text-generation, tag "conversational").
- Razonamiento y generacion de codigo: solo indicado por la categoria generica de modelos de lenguaje; no hay evaluaciones disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles segun el campo language.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints del Hub (tag endpoints_compatible) y uso con transformers/vLLM segun la model card upstream.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno con un coste de memoria reducido (4,7 GB de pesos frente a 8,2 GB en BF16), adecuado para despliegues con presupuesto de VRAM ajustado. La longitud maxima de contexto no esta documentada en esta ficha.
- Generacion de codigo en entornos de desarrollo: al ser un modelo de 4,23B de parametros en MXFP8, cabe en GPUs de consumo y puede integrarse en asistentes de autocompletado o revision de codigo mediante transformers o vLLM.
- Clasificacion y resumen de documentos en ingles: se puede usar como base para extraer resumenes o etiquetas en pipelines de procesamiento de texto, aprovechando el formato safetensors y la compatibilidad con endpoints.
- Chatbot interno autoalojado: el checkpoint cuantizado permite desplegar un asistente conversacional en una GPU unica sin depender de APIs externas, con licencia OpenMDW-1.1 que permite uso comercial bajo sus terminos.
- Prototipado de investigacion en cuantizacion: el error L2 reportado (0,0266 medio) y la asignacion por tensor lo convierten en un caso de estudio para evaluar tecnicas MXFP8 en modelos de 4B.
- Evaluacion comparativa de inferencia FP8 en GPUs con soporte nativo: util para medir throughput y latencia frente al modelo BF16 en aplicaciones de generacion de texto.
- Generacion de contenido en ingles para sitios web o documentacion: el modelo puede redactar textos conversacionales en un despliegue ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de reconstruccion de la cuantizacion:

| Metrica | Valor |
|---|---|
| Error relativo L2 medio (dequantizacion vs BF16, 400 tensores) | 0,026592 |
| Error relativo L2 maximo | 0,027559 |
| Valores no finitos (NaN/Inf) | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 4,675 GB en disco (safetensors, 2 shards); en memoria se requiere espacio para los pesos mas los estados de activacion y KV cache, no cuantificados en la informacion disponible.
- GPU recomendadas: se necesita soporte de FP8/MXFP8 para aprovechar la cuantizacion; en GPUs sin soporte, las operaciones float8 se dequantizaran a BF16, con mayor uso de memoria. No se detallan modelos concretos en la informacion proporcionada.
- GPU de consumo: el tamaño de 4,7 GB indica que el checkpoint cabe en GPUs con 8 GB o superiores siempre que el runtime soporte MXFP8; no hay confirmacion especifica en la ficha.
- Opciones de despliegue: la model card upstream menciona vllm y per_tensor_quantization; el checkpoint incluye tags transformers y endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staringwind/NVIDIA-Nemotron-Labs-Dory2.0-4B-FP8 | 4,23B | no disponible | MXFP8 + BF16 | OpenMDW-1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,23B | no disponible | BF16 | OpenMDW-1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 | 4,23B | no disponible | NVFP4 | OpenMDW-1.1 | Hugging Face |

La comparativa se limita a las variantes de la misma familia Dory 2.0 4B, ya que no se dispone de datos sobre modelos alternativos de otros autores en la informacion proporcionada. El checkpoint FP8 ocupa 4,675 GB frente a los 8,23 GB del BF16, a costa de un error relativo L2 medio de 0,026592. No se han publicado metricas de calidad (MMLU, HumanEval, GSM8K) que permitan comparar el rendimiento funcional entre variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto de 4B; no hay evaluaciones de fiabilidad en la ficha.
- Limites de contexto: la longitud de contexto no esta disponible; el modelo esta entrenado solo en ingles.
- Restricciones de licencia: OpenMDW-1.1, con la etiqueta "other" en el Hub; es necesario revisar los terminos del licencia antes de uso comercial.
- Caveat de cuantizacion: el uso de pesos float8_e4m3fn con escalas E8M0 bloque 32 requiere runtimes que soporten MXFP8; en caso contrario la inferencia puede caer a BF16 y perder la ventaja de memoria.
- Repositorio de terceros: el checkpoint no lo publica NVIDIA sino el usuario staringwind; conviene validar la fidelidad frente al modelo base oficial.
- No se han publicado evaluaciones de calidad ni de seguridad en la informacion disponible.

## Enlaces

- Checkpoint: https://huggingface.co/staringwind/NVIDIA-Nemotron-Labs-Dory2.0-4B-FP8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Mapa de asignacion de cuantizacion: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4/blob/main/quantization_allocation.json
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
