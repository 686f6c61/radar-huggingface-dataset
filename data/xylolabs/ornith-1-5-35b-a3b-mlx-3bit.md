# Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit

## Resumen

Ornith-1.5-35B-A3B-MLX-3bit es una cuantizacion en 3 bits del modelo Ornith-1.5-35B-A3B, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por ornith-ai. Esta version concreta la publica Xylolabs, que aplica su tecnica propietaria de cuantizacion Full-Hessian MoE Block-OBS para reducir el modelo a un tamano de repositorio de 16,7 GB, pensado para entornos con memoria limitada y para ejecucion sobre el framework MLX de Apple.

El modelo base activa aproximadamente 3.000 millones de parametros por token sobre un total de 34.660 millones, lo que lo situa en la categoria de MoE de tamano medio con coste de inferencia reducido. Segun la model card, Ornith-1.5 se construye sobre Qwen3.5 y Gemma4 mediante preentrenamiento continuado, mid-training y post-entrenamiento, e incorpora un bucle de auto-mejora que genera tareas nuevas y optimiza estrategias de resolucion mediante aprendizaje por refuerzo.

La relevancia de esta ficha radica en que combina dos elementos: un modelo base orientado a codigo y tareas agenticas con un esquema de cuantizacion agresivo (menos de 4,5 bits por peso) que conserva una fidelidad medible frente al modelo en BF16. La model card reporta una divergencia KL media de 0,101668 y una tasa de acierto de 38/40 en comprobaciones de respuesta, con cero regresiones respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida (qwen3_5_moe) |
| Parametros totales | 34.660.608.768 |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (gs=64) para MLP de expertos; 8-bit affine (gs=64) para atencion, shared expert y embeddings; BF16/F32 para Conv1d, A_log, dt_bias y RMSNorms |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 16,7 GB |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con atencion lineal hibrida, heredada de Qwen3.5 (licencia Apache-2.0) con aportaciones de Gemma4. La model card del modelo base describe un proceso de preentrenamiento continuado, mid-training y post-entrenamiento sobre esas arquitecturas, seguido de un bucle de auto-mejora que optimiza conjuntamente la generacion de tareas, la construccion de andamiajes (scaffolds) y las trayectorias de solucion mediante aprendizaje por refuerzo. El numero de tokens de entrenamiento y la composicion exacta del dataset no se detallan en la informacion disponible.

La cuantizacion de Xylolabs aplica un esquema diferenciado por grupos de capas. Las proyecciones de los expertos (gate, up y down) se cuantizan a 3 bits con un procedimiento de dos pasadas Full-Hessian MoE OBS mas cuatro barridos de reajuste de escala y sesgo. El resto de componentes lineales (atencion lineal, self-attention, shared expert, embeddings y lm_head) se mantienen a 8 bits, y los elementos sensibles a la precision (Conv1d, A_log, dt_bias y normalizaciones RMS) se conservan en BF16 o F32 sin perdida. Las mediciones de fidelidad se realizaron en una NVIDIA H200 con PyTorch 2.15.0+cu132 y referencia BF16 completa, y las pruebas de generacion con mlx-lm 0.32.3 sobre el backend CUDA de MLX.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento de multiples pasos y resolucion de tareas agenticas.
- Generacion y comprension de codigo, con enfasis declarado en benchmarks de programacion.
- Razonamiento matematico.
- Soporte de modo thinking (etiquetas think), con evaluacion separada de prompts con thinking activado y desactivado.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y revisar codigo en un equipo Apple Silicon gracias al formato MLX y a su tamano de 16,7 GB, adecuado para flujos de trabajo sin conexion.
- Prototipado de agentes de codigo: su entrenamiento orientado a tareas agenticas y su modo thinking lo hacen util para pipelines que requieren planificacion multi-paso antes de ejecutar acciones.
- Despliegue en portatiles con memoria unificada: la cuantizacion a 3 bits reduce el peso del modelo lo suficiente para ejecutarse en Mac con 24-32 GB de memoria unificada, algo inviable con el modelo en BF16.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL y acuerdo top-1 publicados permiten usar esta version como referencia para estudiar el impacto de la cuantizacion agresiva en tareas de chat y texto general.
- Generacion de codigo en entornos con restricciones de memoria: en servidores con GPU de gama media donde no cabe una version de 4 o 8 bits, la variante de 3 bits ofrece un compromiso medido entre tamano y fidelidad.
- Investigacion en auto-mejora de modelos: al derivar de Ornith-1.5, cuyo entrenamiento se basa en generacion automatica de tareas y RL, sirve para reproducir y analizar comportamientos de modelos entrenados con ese paradigma.
- Educacion y experimentacion: su licencia MIT y su formato MLX facilitan su uso en cursos y laboratorios sin restricciones comerciales.

## Benchmarks y rendimiento

La model card de esta cuantizacion reporta metricas de fidelidad frente al modelo BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles de la tabla de precision.

| Metrica | 3-bit (esta version) | 4-bit | 6-bit | 8-bit |
|---|---:|---:|---:|---:|
| Tamano (GB) | 16,696 | 21,393 | 28,169 | 36,828 |
| WikiText-2 KL | 0,108708 | 0,045724 | 0,026272 | 0,022047 |
| WikiText-2 top-1 | 86,13% | 90,73% | 92,89% | 93,62% |
| Chat KL | 0,082174 | 0,035178 | 0,018060 | 0,013537 |
| Chat top-1 | 89,66% | 93,41% | 95,30% | 95,94% |
| Held-out KL | 0,114123 | 0,043632 | 0,020137 | 0,016231 |
| Held-out top-1 | 86,49% | 91,73% | 93,98% | 94,55% |
| Comprobacion de respuesta | 38/40 (BF16: 38/40, 0 regresiones) | 7/7 | 7/7 | 7/7 |

La KL media de esta version (0,101668) es 1,265 veces la de la cuantizacion estandar Q4_K_M de llama.cpp (0,080389) sobre las mismas tres particiones. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card del modelo base menciona una figura comparativa frente a Qwen 3.6-35B, Gemma 4-31B y Muse Glimmer-30B, pero los valores numericos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17 GB para los pesos en 3 bits, mas overhead de contexto y cache KV; en la practica se recomienda disponer de 20-24 GB.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de fidelidad), A100, H100 para despliegue en servidor; en Apple Silicon, Mac con memoria unificada de 24 GB o superior.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB (RTX 3090, RTX 4090) y en Mac con 24-32 GB de memoria unificada. En GPUs de 16 GB queda muy justo o no cabe con contexto amplio.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`), backend CUDA de MLX; otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este formato MLX en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no reporta cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-3bit (esta version) | 34,66B totales, ~3B activos | no disponible | MIT | Hugging Face | Cuantizacion MLX de 3 bits, 16,7 GB |
| Ornith-1.5-35B-A3B (BF16) | 34,66B totales, ~3B activos | no disponible | MIT | Hugging Face | Modelo base sin cuantizar |
| Xylolabs MLX 4-bit | 34,66B totales, ~3B activos | no disponible | MIT | Hugging Face | 21,4 GB, mayor fidelidad (KL 0,0457 en WikiText-2) |
| Qwen 3.6-35B | no disponible | no disponible | no disponible | no disponible | Referencia citada en la model card del modelo base; superado por Ornith-1.5 en benchmarks de codigo y agenticos segun el autor |

La comparativa de rendimiento frente a Qwen 3.6-35B, Gemma 4-31B y Muse Glimmer-30B se menciona cualitativamente en la model card del modelo base, pero sin valores numericos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma notable frente a 4, 6 y 8 bits: la KL media es 1,265 veces la de Q4_K_M de llama.cpp, y el acuerdo top-1 en WikiText-2 cae al 86,13%.
- Las mediciones de fidelidad se realizaron en una NVIDIA H200 con backend CUDA de MLX, no en Apple Silicon; el rendimiento real en Mac puede diferir.
- No se han publicado datos de sesgos, alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan documentados; no se debe asumir un contexto largo sin verificacion.
- El soporte de tool calling y function calling no esta confirmado explicitamente en la informacion disponible.
- Aunque la licencia es MIT, el modelo base deriva de Qwen3.5 (Apache-2.0) y Gemma4; conviene revisar los avisos UPSTREAM_QWEN_LICENSE y NOTICE del repositorio antes de un uso comercial.
- El modelo base se entrena con un bucle de auto-mejora y RL sobre tareas generadas automaticamente, lo que puede introducir sesgos hacia ciertos estilos de solucion; no hay evaluacion independiente publicada.
- El repositorio tiene cero descargas y pocos indicios de validacion externa; tratar los resultados reportados por el autor con cautela hasta que existan evaluaciones de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Version MLX 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Version MLX 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Blog de Ornith: https://ornith.ai/ornith_1_5.html
- Blog alternativo citado en la model card: https://deep-reinforce.com/ornith.html
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (dentro del repositorio): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit/blob/main/BENCHMARKS.md
