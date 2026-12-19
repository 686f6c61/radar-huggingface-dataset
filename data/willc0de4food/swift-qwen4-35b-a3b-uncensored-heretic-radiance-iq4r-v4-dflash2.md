# willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ4R-V4-DFlash2

## Resumen

`willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ4R-V4-DFlash2` es un contenedor de inferencia en formato Radiance (`.rad`) del modelo `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, publicado por el usuario willc0de4food el 18 de diciembre de 2026. Se trata de un derivado cuantizado en 4 bits de un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos (35B-A3B), de la familia Qwen4, con las capas de rechazo eliminadas mediante tecnicas de abliteration y etiquetado como "uncensored" y "heretic". El pipeline declarado es `image-text-to-text`, por lo que el modelo base admite entrada de imagen ademas de texto.

El contenedor ocupa 39,4 GiB en un unico fichero (`swift-qwen4-heretic-iq4r-v4-df2.rad`) y esta disenado para servirse en una sola GPU Radeon AI PRO R9700 de 32 GB con tensor parallelism 1, usando ROCm y la pila Radiance 2.9.0 sobre arquitectura RDNA4. Incluye un drafter DFlash2 para decodificacion especulativa, lo que eleva el rendimiento a entre 172 y 222 tokens por segundo segun el tipo de contenido. La relevancia actual reside en que demuestra que un MoE de 35B en 4 bits puede ejecutarse integramente en una GPU de consumo profesional de 32 GB con una ventana de contexto efectiva de casi un millon de tokens en cache KV.

La ficha describe el contenedor tal como lo presenta su autor; los benchmarks disponibles corresponden a los modelos padre (Swift y Qwen4 stock), no a este fichero concreto, que solo fue verificado en carga, velocidad y pruebas puntuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (mezcla de atencion y capas SSM; se observan proyecciones `attn_output`, `ssm_out` y `ffn_down_shexp`) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 524.288 tokens por secuencia (2 secuencias concurrentes); 948.844 tokens en cache KV compartida |
| Tipos de cuantizacion | IQ4R-V4 (expertos en 4 bits), 24 expertos enrutados en 8 capas protegidos en BF16, proyecciones de salida en int8 round-to-nearest, cache KV en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance (`.rad`, contenedor propietario de Radiance 2.9.0); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales y 3B activos de la familia Qwen4, con una arquitectura hibrida que combina capas de atencion con capas de tipo SSM (`ssm_out` aparece en 16 capas del diff frente al modelo stock). El checkpoint `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` se diferencia de `ukisai/Swift-Qwen4-35B-A3B` en 44 proyecciones de salida de las capas 18 a 39, sin cambios en los expertos enrutados; esas 44 proyecciones son las que aplican la modificacion "heretic/abliterated" que elimina los mecanismos de rechazo del modelo original.

La cuantizacion de este contenedor no requirio calibracion: partiendo del contenedor IQ4R-V4 DFlash2 de dbstraffin (`dbstraffin/Swift-Qwen4-35B-A3B-Radiance`, revision `2fe0c8b5`), se sustituyeron las 44 proyecciones modificadas por versiones int8 round-to-nearest y se copiaron los otros 21.641 pesos byte a byte. Las recetas de cuantizacion de dbstraffin incluyen 24 reglas `cast dtype=bf16` que mantienen 24 expertos enrutados en 8 capas en precision BF16; el resto de expertos enrutados quedan en 4 bits. El contenedor incorpora ademas el drafter `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificacion especulativa con ventana adaptativa.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ni en la model card del contenedor ni en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con esfuerzo configurable (`low`, `xhigh`), con las etiquetas think separadas de la respuesta final en los endpoints OpenAI y Anthropic.
- Generacion y reparacion de codigo: el autor reporta el uso en tareas reales de Elixir/Phoenix con bucle de compilacion y correccion de hasta 3 turnos.
- Entrada de imagen: el pipeline declarado es `image-text-to-text`, aunque el autor indica explicitamente que la entrada de imagen no fue probada en este fichero.
- Tool calling y function calling: verificado por el autor en los endpoints OpenAI y Anthropic.
- Razonamiento multi-paso y uso como agente: el bucle de reparacion con salida de compilador o tests demuestra capacidad de iteracion con feedback externo.
- Contexto largo: lectura correcta de un prompt de 123.289 tokens; la cache KV admite 948.844 tokens compartidos por dos secuencias de hasta 524.288.
- Comportamiento "uncensored": una prueba puntual de cinco preguntas sobre temas que Qwen4 stock rechaza fueron respondidas, sin verificacion de exactitud.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion con bucle de compilacion y correccion: el modelo puede ejecutarse como agente que recibe errores de compilador o tests y corrige el codigo en hasta 3 turnos; el autor reporta 127 de 150 tareas resueltas tras 3 reparaciones con el modelo Swift en IQ4R-V4, con 3.394 tokens de razonamiento por tarea en esfuerzo bajo.
- Servicio de chat con contexto muy largo en una sola GPU de 32 GB: la cache KV de 948.844 tokens permite atender dos conversaciones concurrentes de hasta 524.288 tokens, adecuado para analisis de repositorios completos o documentos extensos sin fragmentar.
- Agente con tool calling en pipelines internos: el soporte verificado de function calling en endpoints OpenAI y Anthropic permite integrarlo en orquestadores de agentes que invocan herramientas externas (busqueda, ejecucion de codigo, APIs).
- Generacion de codigo en produccion con requisitos de velocidad: 205-222 tok/s en codigo con DFlash2 en una R9700 permiten respuestas de 1.000 tokens en unos 5 segundos, viable para autocompletado asistido y revision de codigo interactiva.
- Analisis de imagenes y documentos con texto: al declarar pipeline `image-text-to-text`, puede emplearse en extraccion de informacion de capturas o diagramas, aunque esta capacidad no fue verificada en este contenedor y requeriria validacion previa.
- Investigacion sobre modelos sin filtros de rechazo: util para estudios de seguridad, evaluacion de sesgos y analisis de comportamiento de modelos abliterated en entornos controlados, dado el etiquetado "uncensored/heretic".
- Despliegue en hardware AMD RDNA4: es uno de los pocos contenedores optimizados para ROCm y Radeon AI PRO R9700, lo que permite montar inferencia local de un MoE de 35B sin GPUs NVIDIA.

## Benchmarks y rendimiento

El autor indica que no se ejecutaron benchmarks sobre este fichero concreto, solo pruebas de carga, velocidad y verificaciones puntuales. Los datos siguientes pertenecen a los modelos padre (Swift y Qwen4 stock en IQ4R-V4 + DFlash2) y se incluyen como referencia; el autor advierte que dos ejecuciones del mismo setup difieren en unas 9 tareas tras 3 turnos de reparacion, por lo que la tabla no distingue entre filas.

Bucle de compilacion y correccion (150 tareas Elixir/Phoenix, semilla 7):

| Modelo | Radiance | Esfuerzo | Limite de salida | Tareas concurrentes | Una pasada | Tras 3 reparaciones |
|---|---|---|---|---|---|---|
| Qwen4 stock IQ4R-V4 + DFlash2 | 2.5.0 | low | 24.000 | 4 | 74 | 131 |
| Qwen4 stock IQ4R-V4 + DFlash2 | 2.9.0 | low | 24.000 | 16 | 57 | 125 |
| Qwen4 stock IQ4R-V4 + DFlash2 | 2.9.0 | low | 64.000 | 12 | 65 | 129 |
| Swift IQ4R-V4 + DFlash2 | 2.9.0 | low | 24.000 | 16 | 59 | 127 |
| Swift IQ4R-V4 + DFlash2 | 2.9.0 | xhigh | 24.000 | 16 | 75 | 126 |
| Swift IQ4R-V4 + DFlash2 | 2.9.0 | xhigh | 64.000 | 12 | 80 | 134 |

Datos adicionales de eficiencia reportados para Swift en esfuerzo bajo: 3.394 tokens de razonamiento por tarea frente a 10.440 de Qwen4 stock (ambos con limite de 24.000), y 21 min 45 s de ejecucion frente a 46 min 20 s.

Rendimiento de decodificacion en una Radeon AI PRO R9700 de 32 GB (210 W, CachyOS, Radiance 2.9.0, `tp: 1`, cache KV int8, DFlash2 con ventana adaptativa, respuestas de 1.000 tokens, temperatura 1.0, esfuerzo bajo):

| Contenido | Este fichero (IQ4R-V4) | dbstraffin IQ4R-V4 |
|---|---|---|
| Codigo | 205-222 tok/s | 192 tok/s |
| Prosa | 172-176 tok/s | 177 tok/s |

El autor senala que la variacion entre pasadas es amplia y que ambos ficheros deben leerse como equivalentes en velocidad.

## Requisitos de hardware

- VRAM en inferencia: 15,25 GiB para expertos, 3,51 GiB para el resto de pesos y 9,94 GiB para cache KV, total aproximado de 28,7 GiB; el fichero pesa 39,4 GiB en disco.
- GPU probada: una Radeon AI PRO R9700 de 32 GB (RDNA4) limitada a 210 W, sin spill a memoria compartida.
- Compatibilidad con GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con esta configuracion de cache KV; requeriria reducir el contexto o la precision de la cache. No hay datos de ejecucion en GPUs NVIDIA en la informacion proporcionada.
- Opciones de despliegue: Radiance 2.9.0 (imagen oficial) con `radiance-tp1.yaml` y `tp: 1`; el contenedor `.rad` es especifico de Radiance y no hay versiones GGUF, safetensors ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 205-222 tok/s en codigo y 172-176 tok/s en prosa en decodificacion de un solo flujo con DFlash2; el tiempo de procesamiento de un prompt de 123.289 tokens fue correcto pero no se reporta su latencia.
- Presupuesto de razonamiento: el servidor de pruebas aplicaba un limite de 32.000 tokens de thinking en las ejecuciones de Radiance 2.9.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (Swift-Qwen4-35B-A3B-Uncensored-Heretic IQ4R-V4) | 35B totales, 3B activos | Hasta 524.288 por secuencia | IQ4R-V4 + int8 + BF16 parcial | Apache 2.0 | Radiance `.rad`, 39,4 GiB |
| dbstraffin/Swift-Qwen4-35B-A3B-Radiance (IQ4R-V4) | 35B totales, 3B activos | No disponible | IQ4R-V4 | No disponible | Radiance `.rad` |
| davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | 35B totales, 3B activos | No disponible | IQ4R-V4 | No disponible | Radiance `.rad` |
| willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ5R-V4-DFlash2 | 35B totales, 3B activos | 602.220 tokens en cache KV (frente a 948.844 de este) | IQ5R-V4 | Apache 2.0 | Radiance `.rad` |

Este fichero se diferencia del contenedor de dbstraffin solo en las 44 proyecciones modificadas por OS-Software; el impacto de ese cambio en los benchmarks no fue medido. Frente a la variante IQ5R-V4 del mismo autor, este IQ4R-V4 usa expertos mas pequenos y sacrifica algo de precision a cambio de mayor contexto en cache KV.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": las 44 proyecciones modificadas eliminan los mecanismos de rechazo del modelo original. No hay evaluacion de seguridad ni de calidad de las respuestas en temas sensibles; las cinco preguntas de prueba no fueron verificadas en exactitud.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para este fichero ni para el modelo Swift modificado.
- Benchmarks no aplicables directamente: las puntuaciones reportadas pertenecen a los modelos padre; el autor advierte que la variacion entre ejecuciones (unas 9 tareas de 150) impide distinguir las filas de la tabla.
- Entrada de imagen no verificada: aunque el pipeline es `image-text-to-text`, el autor indica explicitamente que no se probo la entrada de imagen en este fichero.
- Formato propietario: el contenedor `.rad` solo es utilizable con Radiance 2.9.0 y esta optimizado para ROCm/RDNA4; no hay conversion a GGUF ni a safetensors publicada.
- Requisitos de memoria: con la configuracion probada ocupa unos 28,7 GiB de VRAM, por lo que no cabe en GPUs de 24 GB sin reducir contexto o precision de cache KV.
- Idiomas no declarados: la model card no lista idiomas soportados; el comportamiento multilingue no esta documentado.
- Licencia Apache 2.0 heredada del modelo base: el autor no anade restricciones, pero la modificacion abliterated puede afectar al cumplimiento de politicas de uso en entornos corporativos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el fichero.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ4R-V4-DFlash2
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Contenedor de referencia de dbstraffin: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Variante IQ5R-V4 del mismo autor: https://huggingface.co/willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ5R-V4-DFlash2
- Contenedor Qwen4 stock de referencia: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
