# Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-NVFP4-Basalt es una distribucion cuantizada y "abliterated" del checkpoint oficial Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Lo publica el usuario Shockem en Hugging Face y combina tres intervenciones sobre el modelo base: la eliminacion de la direccion de rechazo mediante Heretic 2, la cuantizacion de los expertos enrutados a NVFP4 y el empaquetado en el formato propietario Basalt (version 2), que no es un formato estandar de safetensors ni GGUF.

El modelo resuelve un problema concreto: ofrecer una variante del Qwen4-35B-A3B que responde a practicamente cualquier peticion sin rechazos, con un peso de fichero de 32,023 GiB (34.384.266.047 bytes) que cabe en una GPU Blackwell de gama alta y con decodificacion especulativa integrada (DFlash 2 y el MTP del checkpoint oficial) para acelerar la generacion. La relevancia actual viene dada por dos factores: el auge de los modelos abliterated para investigacion de alineamiento y el interes en cuantizaciones NVFP4 optimizadas para la arquitectura Blackwell de NVIDIA.

La abliteracion se realizo sobre el checkpoint BF16 oficial con Heretic 2 en su modo Arbitrary-Rank Ablation, ensayo 98, actuando sobre las capas 18 a 27. Segun la model card, el checkpoint oficial rechazaba 91 de cada 100 prompts y esta version rechaza 3 de cada 100, con una divergencia KL de 0,0482 respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, base Qwen4-35B-A3B, con torre de vision y drafter MTP |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 por fila (proyecciones densas y cabeza de salida), FP8 E4M3 (hyper-connections), IQ4_NL (tabla de n-gramas), Q2_0 (expertos del drafter MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | `.basalt` (formato Basalt version 2), no compatible con safetensors ni GGUF estandar |
| Tamano del fichero | 32,023 GiB (34.384.266.047 bytes) |
| Tamano del repositorio | 127,4 GB |
| Libreria de inferencia | Basalt (github.com/jesdga95/basalt) |
| Hardware soportado | GPUs NVIDIA Blackwell |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B oficial: un transformer con capas MoE en las que solo se activan una fraccion de los expertos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total. La model card menciona explicitamente capas de atencion, proyecciones GDN (probablemente un mecanismo de atencion lineal o gated) y proyecciones de expertos compartidos, ademas de una torre de vision (`model.visual.*`) y un drafter MTP (Multi-Token Prediction) propio del checkpoint oficial.

La intervencion de abliteracion se aplico con Heretic 2, Arbitrary-Rank Ablation, ensayo 98 (trial id 97), sobre las capas 18 a 27. Los parametros del estudio fueron: `preserve_good_behavior_weight` 0,5270541286614236, `steer_bad_behavior_weight` 0,00027009805261119765, `overcorrect_relative_weight` 0,8715139571132481 y `neighbor_count` 7. El resultado declarado es una reduccion de rechazos de 91/100 a 3/100 con una divergencia KL de 0,0482 respecto al checkpoint BF16.

La cuantizacion es mixta: los expertos enrutados se redondearon a NVFP4 desde los pesos BF16 sin fichero de calibracion de entrada, usando codigos E2M1, una escala UE4M3 por cada 16 valores (la de menor error cuadratico) y una escala FP32 por matriz. Las proyecciones densas (atencion, GDN y expertos compartidos) y la cabeza de salida se guardan en int8 por fila con una escala FP32 por fila (amax/127). Las hyper-connections usan E4M3 con escala BF16 por fila. La tabla de n-gramas usa IQ4_NL con 160.003.584 filas de 128 elementos. El paquete incluye ademas el drafter DFlash 2 de RadixArk (0,512 GiB, cinco capas, tamano de bloque 8, leyendo las capas objetivo 19, 23, 27, 31 y 35), el drafter MTP oficial y la torre de vision (0,841 GiB).

## Capacidades

- Generacion de texto multilingue y conversacion multi-turno (idiomas concretos no disponibles en la informacion).
- Razonamiento y respuesta a instrucciones, con la salvedad de que la abliteracion altera el comportamiento de rechazo.
- Procesamiento de vision: la torre de vision del checkpoint oficial se incluye en el paquete, por lo que el modelo admite entradas de imagen.
- Decodificacion especulativa integrada: DFlash 2 como drafter de bloques y MTP como drafter multi-token, seleccionables por CLI.
- Comportamiento sin rechazos ("uncensored"): segun la model card, solo rechaza 3 de cada 100 prompts de prueba.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidad de modo "thinking": no confirmada en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando la tasa de rechazo (91/100 frente a 3/100) y la divergencia KL (0,0482) con el checkpoint original, en un entorno controlado.
- Despliegue en una unica GPU Blackwell: con 32,023 GiB de peso, el modelo cabe en una GPU de 48 GB o superior y el comando `basalt serve` lo levanta directamente con DFlash 2 como drafter por defecto.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o contenido que el modelo base rechazaria por sus politicas de seguridad, siempre que el operador asuma la responsabilidad legal y etica.
- Prototipado de asistentes conversacionales: el modelo mantiene conversaciones multi-turno y, al ser MoE con 3.000 millones de parametros activos, ofrece un coste por token bajo en comparacion con modelos densos de 35.000 millones.
- Tareas de vision-lenguaje: la inclusion de la torre de vision permite describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados, aunque la model card no detalla el rendimiento en estas tareas.
- Aceleracion de inferencia con decodificacion especulativa: en despliegues multi-GPU se puede seleccionar `--drafter dflash2` o `--drafter mtp` para reducir la latencia, y `--spec 0` para desactivarla y medir el impacto.
- Evaluacion de cuantizacion NVFP4: el paquete sirve como referencia para medir la perdida de calidad de NVFP4 sin calibracion de entrada frente al checkpoint BF16, usando la KL de 0,0482 como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de abliteracion (tasa de rechazo y divergencia KL), no resultados de MMLU, HumanEval, GSM8K ni similares.

| Metrica | Checkpoint oficial | Esta version |
|---|---|---|
| Rechazos sobre 100 prompts | 91 | 3 |
| Divergencia KL respecto al BF16 | 0 (por definicion) | 0,0482 |

## Requisitos de hardware

- VRAM estimada: el fichero `.basalt` ocupa 32,023 GiB; se necesita al menos una GPU con 48 GB de memoria para cargarlo completo, y mas si se quiere margen para el contexto y los estados de atencion.
- GPU recomendadas: exclusivamente NVIDIA Blackwell segun la model card (por ejemplo, B200 o RTX 50). No se garantiza funcionamiento en arquitecturas anteriores.
- Cabe en GPU de consumo: no confirmado; las GPU Blackwell de consumo con 48 GB o mas son las unicas candidatas plausibles, pero la model card no lo verifica.
- Opciones de despliegue: Basalt (`basalt serve models/Qwen4-35B-A3B-Abliterated-NVFP4.basalt`). No compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario.
- Aceleracion: DFlash 2 por defecto en una GPU; en varias GPU el MTP es el drafter por defecto y se puede forzar con `--drafter dflash2` o `--drafter mtp`. `--spec 0` desactiva la decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt | 35B totales / 3B activos | no disponible | `.basalt` (Basalt v2) | Apache 2.0 | Hugging Face, requiere Basalt y GPU Blackwell |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, ecosistema estandar |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (pack anterior reemplazado por este) |
| Integral-Inference/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (origen del pack anterior) |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con otras familias. La diferencia clave frente al checkpoint oficial es el formato (`.basalt` propietario frente a safetensors), la cuantizacion (NVFP4/int8 frente a BF16) y la abliteracion.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo de forma deliberada: el modelo respondera a peticiones que el checkpoint oficial bloquearia. Esto puede incluir contenido danino, ilegal o eticamente cuestionable; el operador asume la responsabilidad legal.
- La divergencia KL de 0,0482 indica una alteracion medible de la distribucion de salida respecto al BF16, lo que puede degradar capacidades generales (razonamiento, codigo, matematicas) de forma no cuantificada.
- La cuantizacion NVFP4 de los expertos se hizo sin fichero de calibracion de entrada, lo que puede introducir un error adicional frente a una cuantizacion calibrada.
- El formato `.basalt` es propietario y solo lo soporta la libreria Basalt; no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni transformers sin conversion, que no esta documentada.
- Requiere GPU NVIDIA Blackwell; no hay soporte declarado para Ampere, Hopper ni hardware AMD.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la abliteracion puede aumentar la confianza en respuestas incorrectas al eliminar la cautela del modelo base.
- La licencia Apache 2.0 se hereda del checkpoint oficial, pero el uso comercial de un modelo abliterated puede entrar en conflicto con las politicas de los proveedores cloud y con la legislacion aplicable (por ejemplo, la Ley de IA de la UE).
- El repositorio ocupa 127,4 GB aunque el fichero final sea de 32,023 GiB, lo que implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack anterior (reemplazado): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantizacion NVFP4 de origen del pack anterior: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Repositorio de Basalt: https://github.com/jesdga95/basalt
