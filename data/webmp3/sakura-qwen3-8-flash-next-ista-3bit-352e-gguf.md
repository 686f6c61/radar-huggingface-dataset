# webmp3/Sakura-Qwen3.8-Flash-Next-ISTA-3bit-352E-GGUF

## Resumen

Sakura-Qwen3.8-Flash-Next-ISTA-3bit-352E-GGUF es una build comunitaria experimental en formato GGUF del modelo Qwen3.8-Flash-Next, obtenida a partir de la cuantizacion GSQ-RCO de ISTA-DASLab y sometida a una poda de expertos que conserva 352 de los 512 expertos enrutados por capa. La publica el usuario webmp3 bajo la coleccion Sakura, y no es una release oficial ni de Qwen ni de ISTA-DASLab.

El objetivo es hacer viable un modelo de arquitectura MoE (`qwen4exp`, 48 capas, 10 expertos activos) de unos 139.175.502.720 parametros de pesos completos en una unica maquina con memoria unificada de 64 GB, concretamente un AMD Strix Halo con Radeon 8060S. Con la cuantizacion IQ3_XXS y la poda, el build ocupa unos 31,3 GiB de pesos residentes en GPU, lo que lo descarta para tarjetas de 32 GB pero permite inferencia local sin GPU dedicada de gran formato.

Es relevante ahora como ejemplo de optimizacion agresiva para hardware de consumo: cuantizacion de 3 bits, poda selectiva de expertos guiada por estadisticas de router en aleman e ingles, carga perezosa (`lazy loading`) de la tabla de tokens por capa y soporte de llama.cpp sobre Vulkan. Su publico objetivo son desarrolladores que quieren ejecutar modelos MoE grandes en equipos con memoria unificada, aceptando las contrapartidas de calidad de una poda sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer, arch `qwen4exp`, 48 capas, 512 expertos, 10 activos por capa |
| Parametros totales | 139.175.502.720 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (10 expertos activos por capa; total de parametros activos no publicado) |
| Longitud de contexto | no especificado oficialmente; en pruebas del autor se ejecuta con 32k (`-c 32768`) |
| Tipos de cuantizacion | GGUF IQ3_XXS (cuantizacion de 3 bits del tier GSQ-RCO); KV cache q8_0 en las pruebas |
| Idiomas soportados | aleman y ingles (objetivo del build; la poda se calibro con mezcla DE+EN) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0, con clausula de Model-as-a-Service / AI Work Assistant) |
| Formato de pesos | GGUF en dos shards (`00001-of-00002`, `00002-of-00002`) |

## Arquitectura y entrenamiento

La base es un modelo MoE densamente disperso de arquitectura `qwen4exp`: 48 capas, 512 expertos por capa y 10 expertos activos en cada paso. Sobre el modelo original Qwen3.8-Flash-Next, ISTA-DASLab aplico una cuantizacion de 3 bits del tier IQ3_XXS mediante los metodos GSQ y RCO, cuyos papers se citan en `NOTICE.md` del repositorio de origen.

La intervencion principal de este build es la poda de expertos enrutados: se eliminan 160 de los 512 expertos por capa sin recuantizar, conservando 352 (`kept_experts_K352.json`). La seleccion se hizo con estadisticas de router (masa de enrutamiento) sobrante de una mezcla de calibracion en aleman e ingles; se conserva un experto si es "caliente" en cualquiera de los dos idiomas. El autor empleo `llama-expert-stats`, una herramienta que ejecuta el modelo y cuenta el uso del router, mas rapida que `llama-imatrix`.

No consta un proceso de entrenamiento adicional, RLHF ni DPO: es un build base sin fine-tune, con solo la modificacion de recorte de expertos. Respecto al mecanismo de inferencia, el modelo dispone de una cabeza de prediccion de multiples tokens (MTP) para decodificacion especulativa, pero este recorte no se probo con ella; requiere una bifurcacion (`fork`) de llama.cpp y llama.cpp oficial ejecuta el archivo sin especulacion. La tabla de tokens por capa (26,82 GiB) es identica al archivo de origen y se recomienda cargarla de forma perezosa con `-lm dio --lazy-mode on`.

## Capacidades

- Generacion de texto conversacional en aleman e ingles, con control de idioma medido (proporcion de palabras en idioma incorrecto de 0,004 en DE y 0,0 en EN sobre 28 prompts).
- Razonamiento multi-paso con presupuesto de "thinking" configurable (en las pruebas del autor, 6000 tokens de presupuesto, hasta 12288 tokens generados).
- Programacion: resolucion de tareas tipo LeetCode/AtCoder, con 8 de 8 tareas ancla superadas.
- Capacidad multimodal de vision heredada del modelo original, aunque este build no incluye `mmproj`; el autor indica usar el proyector BF16 del repositorio de ISTA-DASLab.
- Enrutamiento de expertos con comportamiento estable: 0 bucles y 0 respuestas en CJK en las pruebas del autor.
- Soporte de inferencia vía llama.cpp (endpoints compatibles, segun tags del Hub).

## Casos de uso

- Asistentes conversacionales en aleman e ingles sobre hardware de una sola maquina: el modelo cabe en 31,3 GiB residentes y usa una ventana de 32k en las pruebas del autor, lo que permite sesiones multi-turno largas en un Strix Halo de 64 GB.
- Generacion de codigo asistida en local: con un presupuesto de razonamiento de 6000 tokens resuelve tareas de programacion de nivel entrevista (8 de 8 en el conjunto ancla), util para entornos sin conexion a APIs externas.
- Prototipado de agentes y cadenas de razonamiento multi-paso en un equipo de desarrollo: el formato GGUF permite integracion en `llama-server` con endpoints compatibles y controlar contexto y cache KV desde la linea de comandos.
- Evaluacion comparativa de tecnicas de poda de expertos: el build incluye el conjunto de calibracion y las estadisticas del router, útil para investigadores que quieran reproducir o contrastar recortes alternativos.
- Despliegues privados con requisitos de confidencialidad en paises germanoparlantes: al ejecutarse integramente en local con hardware AMD, evita el envio de datos a terceros y mantiene el sesgo idiomatico aleman medido.
- Inferencia en servidores de un solo nodo sin GPU dedicada: sobre Strix Halo con Vulkan rinde 22,7 tok/s en decodificacion y 186 tok/s en prefill sobre un prompt de unas 1700 tokens, suficiente para tareas interactivas no criticas en latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones son propias del autor y no constituyen una suite de benchmarks:

| Medicion | Resultado |
|---|---|
| Control de idioma (14 prompts DE + 14 EN), proporcion de palabras en idioma incorrecto | DE 0,004 / EN 0,0 (umbral <= 0,06) |
| Bucles / respuestas en CJK | 0 / 0 |
| Perplejidad en textos retenidos (mezcla DE / mezcla EN) | 2,0155 / 1,8087 |
| Velocidad de decodificacion / prefill | 22,7 tok/s / 186 tok/s (llama.cpp b11259 Vulkan, sin especulacion) |
| Tareas de programacion (8 tareas propias tipo LeetCode/AtCoder) | 8/8 superadas (29.345 tokens generados, ~23,6 min) |

La perplejidad se midio con `llama-perplexity`, contexto 512, 40 fragmentos, y para orientacion: el hermano Swift 1.5 a 3 bits obtiene 2,0514 / 1,8231 y a 2,5 bits 2,0681 / 1,8229. Todas las pruebas se hicieron en un solo equipo, con una ejecucion por tarea: son indicadores, no una comparativa rigurosa.

## Requisitos de hardware

- VRAM estimada: unos 31,3 GiB de pesos residentes en GPU (shard 1: 31,28 GiB de pesos densos y expertos conservados; shard 2: 26,82 GiB de tabla de tokens por capa, cargada de forma perezosa desde disco o RAM).
- GPU recomendadas: AMD Strix Halo con 64 GB de memoria unificada (Radeon 8060S), configuracion objetivo del autor. No cabe en tarjetas de 32 GB; para esas el autor recomienda el hermano de 2,5 bits (`Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF`, unos 26 GiB de pesos en GPU).
- GPU de consumo: no es viable en RTX 4090 ni en tarjetas de 32 GB; solo en equipos de memoria unificada de 64 GB o GPU de datacenter de 40 GB o mas (no medido).
- Opciones de despliegue: llama.cpp (build oficial b11259, backend Vulkan; `llama-server` con `--jinja -fa on -ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -b 512 -ub 512 -lm dio --lazy-mode on`). No se documenta soporte en vLLM, Ollama ni TGI.
- ROCm: no recomendado por el autor; en Windows la decodificacion cae a unos 4,9 tok/s cuando los pesos residentes (unos 31 GiB) exceden la memoria dedicada de GPU.
- Latencia y throughput estimados: 22,7 tok/s de decodificacion y 186 tok/s de prefill sobre un prompt de ~1700 tokens, contexto 32k, KV cache q8_0, sin especulacion. Con la cabeza MTP en la bifurcacion de llama.cpp el hermano Swift alcanza unos 34 tok/s, pero no se midio este recorte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad | Rendimiento medido |
|---|---|---|---|---|---|---|
| Sakura-Qwen3.8-Flash-Next-ISTA-3bit-352E-GGUF | 139.175.502.720 (10 expertos activos por capa; total de activos no disponible) | no especificado (32k en pruebas) | IQ3_XXS, GGUF, 352/512 expertos | qwen-community-1.0 | Hugging Face (webmp3) | PPL DE/EN 2,0155/1,8087; 22,7 tok/s decodificacion en Strix Halo |
| Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF | misma arquitectura base | no disponible | 2,5 bits, GGUF, 352/512 expertos | qwen-community-1.0 | Hugging Face (webmp3) | PPL DE/EN 2,0681/1,8229; unos 26 GiB de pesos en GPU |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | misma base sin poda (512 expertos) | no disponible | GSQ-RCO 3 bits, GGUF | qwen-community-1.0 | Hugging Face (ISTA-DASLab) | no disponible |
| Qwen/Qwen3.8-Flash-Next (original) | misma base sin poda ni cuantizar | no disponible | BF16 y otros | qwen-community-1.0 | Hugging Face (Qwen) | no disponible |

La diferencia clave entre el build Sakura 3 bits y su hermano de 2,5 bits es el calificativo de memoria: 31,3 GiB frente a unos 26 GiB de pesos residentes, a cambio de una perplejidad ligeramente mejor en 3 bits. Frente a los modelos sin poda, sacrifica potencial calidad no cuantificada en benchmarks estandar por un tamano que cabe en hardware de consumo.

## Limitaciones y advertencias

- La poda de expertos sin reentrenamiento degrada la calidad; el autor solo midio este coste en textos en alemany ingles y en un conjunto pequeno de tareas de codigo.
- La decodificacion especulativa con la cabeza MTP compartida no se midio para este recorte y necesita una bifurcacion de llama.cpp; llama.cpp oficial no especula con este archivo.
- La ventana de contexto no esta especificada oficialmente; 32k es la configuracion usada en las pruebas, no un maximo confirmado.
- Cobertura linguistica limitada a aleman e ingles: la poda y la calibracion se hicieron solo con esos dos idiomas, por lo que no se garantiza calidad en castellano ni en otros idiomas.
- Vision no probada en este build: no incluye `mmproj` y requiere usar el proyector BF16 del repositorio de ISTA-DASLab.
- Licencia Qwen Community License 1.0 con clausula de Model-as-a-Service y AI Work Assistant: revisar antes de cualquier uso comercial o de despliegue como servicio.
- Build experimental y comunitario: no es una release oficial de Qwen ni de ISTA-DASLab, el repositorio tiene 2 likes y 1179 descargas, y las mediciones provienen de una unica maquina y ejecucion por tarea.
- Riesgo habitual de alucinacion inherente a un modelo cuantizado a 3 bits y podado; ademas, la perplejidad medida en textos retenidos es propia del autor, sin validacion independiente.
- Requiere parametrizacion especifica (`--lazy-mode on`, carga solo del shard 1) para no cargar en memoria los 26,82 GiB de la tabla de tokens; un uso incorrecto puede provocar fugas de memoria o┬فته latencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-ISTA-3bit-352E-GGUF
- Hermano de 2,5 bits para tarjetas de 32 GB: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF
- Comparativa de todos los builds Sakura Flash-Next: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Overview
- Coleccion Sakura: https://huggingface.co/collections/webmp3/sakura-6aba73f6376c82b665cf2ea2
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo original Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Papers de GSQ y RCO: referenciados en `NOTICE.md` del repositorio del modelo
