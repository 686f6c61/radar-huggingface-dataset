# TernaryNet/T-Inkling2-Mini-GGUF

## Resumen

T-Inkling2-Mini-GGUF es una cuantizacion ternaria en formato GGUF del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por TernaryNet para su uso con llama.cpp. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26.072.434.176 parametros totales de pesos segun los metadatos del Hub, y una longitud de contexto nativa de 1.048.576 tokens. La cuantizacion reduce el checkpoint original en NVFP4 (unos 20 GB) a un unico fichero GGUF de 7,78 GB (8,2 GB de tamano total del repositorio), lo que permite ejecutar un modelo de 26.000 millones de parametros en hardware de consumo y de gama profesional con requisitos de memoria muy reducidos.

La relevancia de esta publicacion radica en su esquema de cuantizacion mixta: aproximadamente la mitad de los expertos enrutados se almacenan en formato ternario T3_1 (codigos {-1, 0, 1} con una escala fp16 cada 128 pesos, 1,75 bits por peso) y la otra mitad en formato de cinco niveles P5_1 (codigos {-2..2}, 2,50 bits por peso), mientras que atencion, cabeza de salida y embeddings usan Q5_0 (5,5 bits por peso). El modelo incorpora ademas un modo de razonamiento configurable mediante el campo `reasoning_effort`, soporte de tool calling y un cabezal de borrador DSpark para decodificacion especulativa.

Es importante senalar que este fichero no es compatible con llama.cpp estandar: requiere el fork de TernaryNet (rama `inkling`, release inkling-v1.2-c653d2e), ya que los tipos de peso T3_1 y P5_1 no forman parte del proyecto upstream. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos enrutados) con pesos ternarios y de cinco niveles; incluye bucle iterativo (loop) y pesos de posicion relativa |
| Parametros totales | 26.072.434.176 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa); el servidor dimensiona la cache segun el valor de `-c` |
| Tipos de cuantizacion | T3_1 ternario (1,75 bits/peso), P5_1 cinco niveles (2,50 bits/peso), Q5_0 (5,5 bits/peso); pesos originales en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `T-Inkling2-Mini.gguf`, 7,78 GB; sha256 `1f933abc966868a8599554066e30ff24f8b371991364d69a1eee7f8b6a25dcfa`) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini de Thinking Machines Lab es un transformer de mezcla de expertos con un mecanismo de bucle iterativo (loop), segun se desprende de la presencia de pesos de "loop" y "relative-position" que se conservan sin cuantizar en el fichero GGUF. En esta version cuantizada, los expertos enrutados se reparten en dos esquemas: aproximadamente la mitad en T3_1 (ternario con una escala fp16 por cada 128 pesos) y la otra mitad en P5_1 (cinco niveles con la misma granularidad de escala). Las capas de atencion, la cabeza de salida y los embeddings se mantienen en Q5_0, y las normas, el router, los pesos de bucle y de posicion relativa se conservan en el formato original del checkpoint.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovaciones tecnicas destacables del ecosistema de ejecucion, el fork de llama.cpp anade kernels fusionados para los formatos ternarios densos, un mecanismo opcional LoopCD que contrasta la pasada final del bucle con la primera para acortar el razonamiento entre un 10 y un 25 % (a costa de un 9-14 % de decodificacion mas lenta y un 12,5 % mas de cache de atencion), y decodificacion especulativa mediante el cabezal DSpark del propio modelo, que redacta 3 o 4 tokens por paso para su verificacion.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas adicionales no disponibles).
- Razonamiento multi-paso con modo de pensamiento configurable: el campo `reasoning_effort` acepta `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh` y `max`. El valor `none` acorta el razonamiento pero no lo elimina.
- Tool calling / function calling compatible con la API OpenAI (`/v1/chat/completions`), sin necesidad de flag de plantilla de chat.
- Soporte de agentes y razonamiento multi-paso, con respuestas largas en tareas de razonamiento dificiles (se recomienda reservar al menos 64k tokens de salida).
- Decodificacion especulativa mediante el cabezal DSpark (`inkling2mini_dspark_q8_0.gguf`), con 3-4 tokens redactados por paso.
- Modo LoopCD opcional para reducir la longitud del razonamiento.
- Capacidad multimodal: no. Esta release es solo texto y no incluye fichero de proyector de imagen.
- Capacidad de audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens nativos) gracias a su ventana de contexto, lo que permite mantener el historial completo de un cliente y documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tool calling sobre la API OpenAI y puede integrarse en pipelines de CI/CD para generacion de tests, revision de codigo o correccion automatica, con el campo `reasoning_effort` ajustable para equilibrar latencia y calidad.
- Agentes autonomos de razonamiento multi-paso: el modelo combina tool calling, modo de pensamiento configurable y contexto de un millon de tokens, lo que lo hace adecuado para tareas que requieren planificacion, uso de herramientas y memoria de trabajo extensa.
- Analisis de documentos largos: con 1.048.576 tokens de contexto nativo, es posible procesar libros completos, expedientes legales o bases de codigo enteras en una sola pasada, sin necesidad de tecnicas de recuperacion.
- Despliegue en hardware de consumo: al ocupar 7,78 GB en GGUF, el modelo cabe en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) y en equipos con memoria unificada, lo que permite ejecutar un MoE de 26.000 millones de parametros en estaciones de trabajo locales.
- Servicio de inferencia de bajo coste: la cuantizacion ternaria reduce el ancho de banda de memoria y el espacio en disco frente al checkpoint NVFP4 original (20 GB), lo que abarata el despliegue en entornos con VRAM limitada.
- Razonamiento con presupuesto de latencia ajustable: el campo `reasoning_effort` permite degradar el esfuerzo de razonamiento en produccion (por ejemplo, `low` o `minimal`) para reducir latencia en tareas sencillas y subirlo a `xhigh` o `max` en tareas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de velocidad de inferencia con el fork de llama.cpp:

| Dispositivo | Prompt (tok/s) | Decode (tok/s) | Decode con LoopCD | Decode con cabezal de borrador |
|---|---|---|---|---|
| NVIDIA RTX PRO 6000 | 8.609 | 234 | 202 | 344 |
| NVIDIA H100 | 6.044 | 219 | 192 | 280 |
| NVIDIA L40S | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 7,78 GB; una ranura de 262.144 tokens de contexto consume 23,2 GB en una RTX PRO 6000, pesos incluidos. El consumo real depende del valor de `-c` y del numero de ranuras (`-np`).
- GPU recomendadas: NVIDIA RTX PRO 6000 (referencia de las mediciones), NVIDIA H100, NVIDIA L40S. El fork admite compilacion con `-DGGML_CUDA=ON` y `-DGGML_METAL=ON` en Mac.
- Cabe en GPU de consumo: si, el fichero de 7,78 GB cabe en GPUs de consumo de gama alta con 16-24 GB de VRAM (por ejemplo, RTX 4090 de 24 GB) siempre que se ajuste el contexto con `-c`. No se dispone de mediciones de velocidad en GPUs de consumo.
- Opciones de despliegue: llama-server del fork de TernaryNet (rama `inkling`, release inkling-v1.2-c653d2e, solo codigo fuente, sin binarios precompilados). llama.cpp estandar no puede cargar el fichero porque los tipos T3_1 y P5_1 no son parte de upstream. La API expuesta es compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`. No se menciona soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: segun la tabla anterior, entre 219 y 234 tokens/s de decodificacion en H100 y RTX PRO 6000, y entre 280 y 344 tokens/s con el cabezal de borrador DSpark.
- Muestreo de referencia: temperatura 1.0, top-p 1.0, top-k desactivado, min-p 0 (los valores por defecto de llama-server difieren).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Inkling2-Mini-GGUF (esta ficha) | 26.072.434.176 | 1.048.576 | GGUF ternario (T3_1, P5_1, Q5_0) | Apache 2.0 | Hugging Face, requiere fork de llama.cpp |
| Inkling 2 Mini (base) | no disponible | 1.048.576 | NVFP4 (unos 20 GB) | Apache 2.0 | Hugging Face |
| Cabezal DSpark (`inkling2mini_dspark_q8_0.gguf`) | no disponible (452.934.304 bytes) | no aplica | GGUF Q8_0 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Requiere el fork de TernaryNet de llama.cpp (rama `inkling`): llama.cpp estandar no puede cargar el fichero. No hay binarios precompilados; es necesario compilar desde codigo fuente.
- La release inkling-v1.2-c653d2e corrige un fallo de las etiquetas anteriores por el que una peticion con herramientas y `tool_choice` "auto" podia terminar en HTTP 500 si el modelo empezaba el nombre de una herramienta no ofrecida. En versiones anteriores, hay que ofrecer las mismas herramientas en cada turno.
- La release inkling-v1.1-93375f4 corrige un fallo de inkling-v1-036fa84 por el que el muestreo del backend (`-bs`) con varias ranuras podia reutilizar una extraccion aleatoria obsoleta y provocar repeticiones en respuestas largas. En inkling-v1-036fa84 hay que actualizar a v1.1 o definir `LLAMA_SCHED_SLOTS=0`.
- Es obligatorio pasar `-c`: el servidor dimensiona la cache segun ese valor, y el contexto nativo es de 1.048.576 tokens.
- El modo de pensamiento no se puede desactivar por completo: `reasoning_effort` con valor `none` acorta el razonamiento pero no lo elimina.
- Las respuestas en tareas de razonamiento dificiles son largas; se recomienda reservar al menos 64k tokens de salida.
- Esta release es solo texto: no incluye proyector de imagen ni capacidad multimodal.
- La salida con el cabezal de borrador DSpark no siempre es identica token a token a la salida sin el, porque la verificacion cambia la forma del lote.
- El uso de LoopCD anade un 9-14 % de latencia de decodificacion y un 12,5 % mas de cache de atencion.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el fork de ejecucion pueden tener condiciones adicionales no documentadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama.cpp: https://github.com/TernaryNet/llama.cpp (rama `inkling`)
- Release del fork: https://github.com/TernaryNet/llama.cpp/releases/tag/inkling-v1.2-c653d2e
- Documentacion del fork: https://github.com/TernaryNet/llama.cpp/blob/inkling/docs/inkling2.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
