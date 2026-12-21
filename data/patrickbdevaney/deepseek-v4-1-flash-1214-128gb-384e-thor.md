# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-384E-Thor

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-384E-Thor es una cuantización de terceros del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario patrickbdevaney. Se trata de una variante Mixture-of-Experts (MoE) con los 384 expertos por capa disponibles, empaquetada para ejecutarse íntegramente en una única placa NVIDIA Jetson AGX Thor con 128 GB de memoria unificada. El objetivo es acercar el comportamiento del modelo cuantizado al del checkpoint original sin renunciar a la totalidad de los expertos, a cambio de una gestión híbrida de memoria y almacenamiento NVMe.

La propuesta técnica combina cuantización IQ1_M para los expertos residentes en memoria, un overlay NVFP4 con redondeo GPTQ para atención, indexador y experto compartido, y una caché LRU de 16 slots por capa para los expertos que se leen bajo demanda desde disco. El motor de inferencia es un servidor CUDA propio con API compatible con OpenAI, orientado exclusivamente a `sm_110a` (Jetson Thor). El repositorio ocupa aproximadamente 142,3 GB y requiere, además, unos 203 GB adicionales en NVMe para los ficheros de filas Engram, que no se incluyen.

Es relevante porque demuestra una estrategia viable de despliegue de un MoE de gran escala en hardware de borde con memoria unificada, midiendo fidelidad frente al modelo sin podar (KL top-32 de 0,652) y velocidad sostenida (en torno a 23 tok/s en decodificación simple y 29 tok/s con decodificación especulativa a 8K de contexto). No obstante, no se han publicado benchmarks de tareas y el propio autor advierte de que el enrutado no es exacto para los 384 expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 384 expertos por capa, atención con indexador y experto compartido, tablas Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-32 expertos por token según la evaluación de fidelidad) |
| Longitud de contexto | 32K por defecto; 256K configurable (`SEQMAX=262144`) |
| Tipos de cuantizacion | IQ1_M (expertos), NVFP4 con redondeo GPTQ (atención, indexador, experto compartido) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos propietarios del motor CUDA (`tail384/L00..L39.v41tail`); existe variante GGUF IQ1_M en otro repositorio |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repositorio | 142,3 GB |
| Requisitos adicionales de disco | ~203 GB en NVMe para ficheros de filas Engram |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 384 expertos por capa y enrutado top-k (la evaluación de fidelidad se hace con top-32). Esta cuantización no modifica la arquitectura, sino la distribución de los pesos: 297 expertos por capa residen en memoria en IQ1_M; 15 expertos menos usados del build 312E se leen desde NVMe; y 72 expertos por capa que el build 312E podaba se almacenan en `tail384/L00..L39.v41tail` (20,8 GiB, IQ1_M). La atención, el indexador y el experto compartido se sirven desde un overlay NVFP4 con redondeo GPTQ. Las tablas Engram se leen desde NVMe (unos pocos KB por token).

El mecanismo de enrutado no es exacto: si el router solicita un experto ausente en memoria, ese token utiliza los seis mejores expertos disponibles y el experto solicitado se carga en la caché LRU (16 slots por capa) tras el forward pass, quedando disponible para tokens posteriores. El resultado depende, por tanto, del historial de peticiones, pero no de la latencia del disco. Existe un modo exacto (`V41_LF_MODE=sync`) que espera a todos los expertos, pero no está validado: no se midió su velocidad ni su estabilidad y falló una comprobación de consistencia (`C6` en `gates/c384_r16_result.json`).

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La decodificación especulativa está soportada por el motor (`SPEC=0` la desactiva) y aporta entre un 15 % y un 30 % de mejora de velocidad según el contexto.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación de código, matemáticas y prompting agéntico (evaluados en las pruebas de servidor con prompts mixtos).
- Capacidades de visión: lectura de texto en imágenes (verificada a 32K y 256K de contexto).
- Soporte de tool calling / function calling (verificado en las pruebas de servidor: 20 de 20 prompts correctos, 0 bucles).
- Recuperación de información en contextos largos (recuerdo de una palabra en un prompt de 7.300 tokens).
- Decodificación especulativa integrada en el motor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en borde con Jetson AGX Thor: ejecución de un MoE de gran escala en una única placa de 128 GB de memoria unificada, útil en robótica, vehículos o entornos sin acceso a GPU de datacenter, a unos 23 tok/s en decodificación simple.
- Asistente conversacional local con contexto largo: el modelo sostiene conversaciones multi-turno con ventanas de hasta 256K tokens, adecuado para análisis de documentos extensos en local.
- Generación de código asistida en entornos aislados: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en pipelines internos sin salida a internet.
- Procesamiento de documentos con OCR integrado: la capacidad image-text-to-text permite extraer y razonar sobre texto presente en imágenes, combinada con la ventana de 256K para documentos de varias páginas.
- Investigación sobre cuantización extrema: el repositorio documenta fidelidad frente al modelo sin podar (KL top-32 de 0,652), lo que lo convierte en una referencia para estudiar el impacto de IQ1_M y NVFP4 en MoE grandes.
- Evaluación de estrategias de memoria jerárquica: la combinación de expertos en memoria, caché LRU y lectura desde NVMe sirve como banco de pruebas para arquitecturas de serving con memoria limitada.
- Prototipado de agentes multi-paso: el modo especulativo y el soporte de tool calling permiten experimentar con flujos agénticos en hardware de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que solo se han ejecutado comprobaciones de fidelidad, velocidad, memoria y serving.

| Metrica | 384E (este repo) | 312E (mismo motor y sesion) |
|---|---|---|
| Decodificacion simple, 8K | 22,9 tok/s | 24,5 tok/s |
| Decodificacion especulativa, 8K | 28,5 tok/s | 31,9 tok/s |
| Decodificacion simple, 200K | 21,7 tok/s | 22,6 tok/s |
| Decodificacion especulativa, 200K | 24,7 tok/s | 27,7 tok/s |
| KL top-32 frente al modelo base | 0,652 | 0,751 |
| Acuerdo top-1 con el modelo base | 0,744 | 0,728 |

Datos adicionales: medianas de tres ejecuciones de 256 tokens. En seis prompts mixtos (chat, código, matemáticas, agéntico, documento largo), la media fue de 23,3 tok/s en simple y 31,9 tok/s en especulativo (rango 26-39). El prefill fue de aproximadamente 320 tok/s a 8K y 348 tok/s a 200K, de modo que un prompt de 200K tarda unos 9,5 minutos. Memoria libre mínima del servidor: 5,9 GiB a 32K y 5,4 GiB con 256K asignado.

## Requisitos de hardware

- GPU: NVIDIA Jetson AGX Thor con 128 GB de memoria unificada (obligatorio para este repositorio; el motor apunta solo a `sm_110a`).
- Almacenamiento: NVMe local con al menos ~142 GB para el repositorio y ~203 GB adicionales para los ficheros de filas Engram.
- Software: CUDA 13, liburing, toolchain de Rust (`cargo`) y checkout de NVIDIA CUTLASS en `~/cutlass`.
- No cabe en GPU de consumo (RTX 4090, etc.); para otras máquinas existe la variante GGUF IQ1_M del mismo autor.
- No debe cargarse ningún otro modelo en la GPU: el autor advierte de que puede provocar un reinicio forzado de la placa.
- Despliegue: motor CUDA propio con API compatible con OpenAI (`start.sh`, puerto 8000); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: ~23 tok/s en decodificación simple y ~29 tok/s con especulativa a 8K; ~21,7 y ~24,7 tok/s a 200K; prefill de ~320-348 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-384E-Thor (este repo) | MoE 384E, total no disponible | 32K por defecto, 256K configurable | KL top-32 0,652; 22,9 tok/s simple a 8K | MIT | Hugging Face, motor CUDA propio |
| DeepSeek-V4.1-Flash-1214-128GB-312E-Thor | MoE 312E | 32K/256K | KL top-32 0,751; 24,5 tok/s simple a 8K | MIT | Hugging Face, mismo motor |
| DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF | MoE 384E | no disponible | no disponible | MIT (según repo base) | Hugging Face, formato GGUF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | MoE 384E | no disponible | referencia de fidelidad | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El enrutado no es exacto para los 384 expertos: un experto ausente en memoria se omite para el token que lo solicita y se carga para tokens posteriores, por lo que la salida depende del historial de peticiones.
- El modo exacto (`V41_LF_MODE=sync`) no está validado: no se midió su velocidad ni estabilidad y falló una comprobación de consistencia (`C6`).
- No hay benchmarks de tareas publicados; solo se han verificado fidelidad, velocidad, memoria y serving.
- Requiere hardware muy específico (Jetson AGX Thor, `sm_110a`) y no es portable a GPU de consumo sin recurrir a la variante GGUF.
- Los ficheros de filas Engram no se incluyen y deben construirse desde el checkpoint base (shards 47 y 48, ~203 GB); los ficheros generados desde la versión 1017 no son compatibles.
- Riesgo de reinicio forzado de la placa si se carga otro modelo en la GPU simultáneamente.
- Idiomas soportados no disponibles; sesgos conocidos no documentados.
- Licencia MIT, sin restricciones comerciales indicadas, pero el modelo base tiene su propia licencia no detallada en la información disponible.
- Riesgo de alucinación no cuantificado; el autor no reporta tasas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-384E-Thor
- Variante 312E: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor
- Variante GGUF IQ1_M: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor CUDA: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Script de filas Engram: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/ops/s09_engram_rowfile.py
