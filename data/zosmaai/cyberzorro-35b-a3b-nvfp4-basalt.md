# zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt

## Resumen

CyberZorro-35B-A3B-NVFP4-Basalt es un empaquetado del modelo Blackfrost-AI/Cyber-Frost-35B-NVFP4 (a su vez un fine-tune de Qwen/Qwen4-35B-A3B) realizado por Zosma AI para su motor de inferencia Basalt. No se trata de un nuevo fine-tune, sino de los mismos pesos en un contenedor distinto: un pack de un solo archivo `.basalt` de 46,2 GB que incluye una cabeza drafter DFlash 2 para decodificacion especulativa. El objetivo declarado es ejecutar un MoE de 35B totales y 3B activos en una unica GPU de consumo.

El modelo subyacente es un MoE con atencion hibrida, tabla de embeddings n-gram por capa (Per-Layer Embedding), hyper-connections y torre de vision dinamica, con una ventana de contexto de 262.144 tokens. El pack esta cuantizado en NVFP4 (4 bits) y esta afinado para tareas de ciberseguridad y red-team, segun las etiquetas del repositorio.

Su relevancia actual radica en que el checkpoint NVFP4 original, segun la model card, requiere vLLM o SGLang y entre dos y cuatro B300 de datacenter, mientras que este empaquetado se ejecuta en una sola RTX 5090 con 19 GiB de VRAM y sin desbordamiento a RAM del sistema. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida, Per-Layer Embedding n-gram, hyper-connections y torre de vision dinamica |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens por sesion (2M tokens agrupados en 8 slots) |
| Tipos de cuantizacion | NVFP4 (4 bits); no se documentan otras en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack de un solo archivo para el motor Basalt); no disponible en safetensors ni GGUF |
| Tamano del repositorio | 46,2 GB |
| VRAM de inferencia | 19 GiB (RTX 5090) |
| Slots concurrentes | 8 |
| Cabeza drafter | DFlash 2 (decodificacion especulativa) |
| Libreria | basalt |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales con 3B activos por token, que combina atencion hibrida con una tabla de embeddings n-gram por capa (Per-Layer Embedding), hyper-connections y una torre de vision dinamica. Cyber-Frost es el fine-tune de Blackfrost AI sobre esa base, orientado a ciberseguridad y red-team, con licencia Apache 2.0.

CyberZorro no reentrena los pesos: los reempaqueta en el formato `.basalt` del motor homonimo y anade una cabeza drafter DFlash 2 para decodificacion especulativa, ademas de soporte MTP (multi-token prediction). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune original; esos datos no estan disponibles en la informacion proporcionada. El pack se organiza en 18 secciones dentro de un unico archivo.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens por sesion.
- Razonamiento y respuestas estructuradas (la model card reporta 1.020 tok/s en decodificacion estructurada, el modo mas rapido medido).
- Generacion de codigo (636 tok/s en la clase "code").
- Capacidades de vision gracias a la torre de vision dinamica del modelo base.
- Especializacion en ciberseguridad y red-team (etiquetas del repositorio).
- Decodificacion especulativa mediante cabeza drafter DFlash 2 y soporte de MTP.
- Servicio concurrente: 8 slots con 2M tokens de contexto agrupado.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking ni capacidades de audio.
- Idiomas: unicamente ingles declarado.

## Casos de uso

- Analisis de seguridad y red-team: el modelo esta afinado para tareas de ciberseguridad, por lo que puede emplearse en la generacion de hipotesis de ataque, revision de configuraciones y redaccion de informes tecnicos dentro de un entorno controlado.
- Procesamiento de documentos largos: con 262.144 tokens por sesion y 2M agrupados en 8 slots, permite analizar expedientes, logs extensos o bases de codigo completas sin fragmentar el contexto.
- Asistente de codigo en produccion: los 636 tok/s en generacion de codigo y la decodificacion especulativa lo hacen adecuado para autocompletado y generacion en entornos de desarrollo sobre una sola GPU.
- Extraccion de datos estructurados: la clase "structured" alcanza 1.020 tok/s, lo que lo hace idoneo para convertir texto libre en JSON, tablas o registros normalizados a gran volumen.
- Atencion al cliente automatizada en ingles: la ventana de contexto larga permite mantener conversaciones multi-turno con historial extenso y documentacion de referencia incluida en el prompt.
- Analisis de imagenes tecnicas: la torre de vision permite procesar capturas, diagramas de red o interfaces como parte de un flujo de diagnostico.
- Despliegue en estaciones de trabajo con una sola GPU: al caber en 19 GiB de VRAM, permite prototipar cargas de un MoE de 35B en hardware de consumo antes de escalar a datacenter.

## Benchmarks y rendimiento

La model card reporta velocidades de decodificacion medidas por el propio servidor (`tg=… t/s`), con `reasoning_effort: "none"`, respuestas de 600 tokens, tres ejecuciones por clase de prompt y servidor recien iniciado. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Configuracion | Prosa (tok/s) | Estructurado (tok/s) | Codigo (tok/s) | Chat (tok/s) | 8 concurrentes agregado (tok/s) |
|---|---|---|---|---|---|
| 1x RTX 5090 32 GB | 397 | 1.020 | 636 | 437 | 938 |
| 3 GPU (5090 + 2x 5060 Ti, MTP) | 196 | 324 | 257 | 208 | no disponible |

## Requisitos de hardware

- VRAM: 19 GiB para el pack completo en NVFP4, sin desbordamiento a RAM del sistema.
- GPU recomendada: RTX 5090 de 32 GB (Blackwell), unica tarjeta validada en la model card.
- Configuracion multi-GPU documentada: 1x RTX 5090 + 2x RTX 5060 Ti con MTP, con velocidades inferiores a la de una sola 5090.
- No cabe en GPUs de consumo con menos de 19 GiB de VRAM utilizables; no se documenta soporte para tarjetas de gama media.
- Despliegue: exclusivamente mediante el motor Basalt (repositorio github.com/jesdga95/basalt). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: hasta 1.020 tok/s en decodificacion estructurada y 938 tok/s agregados con 8 sesiones concurrentes de 262K en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware de referencia |
|---|---|---|---|---|---|
| CyberZorro-35B-A3B-NVFP4-Basalt | 35B totales / 3B activos | 262.144 | NVFP4 | Apache 2.0 | 1x RTX 5090 (19 GiB) |
| Blackfrost-AI/Cyber-Frost-35B-NVFP4 (upstream) | 35B totales / 3B activos | 262.144 | NVFP4 | Apache 2.0 | 2-4x B300 (vLLM/SGLang) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 262.144 | no disponible | no disponible en la informacion proporcionada | no disponible |

La comparativa se limita a los tres modelos mencionados en la informacion proporcionada. No se dispone de datos de rendimiento de calidad que permitan comparar capacidades con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Es un reempaquetado, no un fine-tune nuevo: hereda los sesgos y limitaciones de Cyber-Frost y de Qwen4-35B-A3B, que no se detallan en la model card.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fiabilidad.
- La especializacion en ciberseguridad y red-team implica riesgos de uso dual; conviene aplicar politicas de uso aceptable y supervision humana.
- El formato `.basalt` ata el modelo al motor Basalt: no hay pesos en safetensors ni GGUF, lo que limita la portabilidad a otros stacks de inferencia.
- El rendimiento medido corresponde a una RTX 5090; en configuraciones multi-GPU las velocidades caen aproximadamente a la mitad (196 tok/s en prosa frente a 397).
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los modelos base en la cadena de derivacion.
- No se documentan resultados de benchmarks de calidad, por lo que la evaluacion en produccion requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt
- Modelo base intermedio: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Organizacion Zosma AI: https://huggingface.co/zosmaai
- Licencia: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt/blob/main/LICENSE
