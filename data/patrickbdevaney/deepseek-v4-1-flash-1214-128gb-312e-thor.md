# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor

## Resumen
DeepSeek-V4.1-Flash-1214-128GB-312E-Thor es una compilación cuantizada y podada del modelo MoE DeepSeek-V4.1-Flash-1214 de deepseek-ai, publicada por el usuario patrickbdevaney. El objetivo es ejecutar un modelo de aproximadamente 763.000 millones de parámetros en una única placa NVIDIA Jetson AGX Thor con 128 GB de memoria unificada, mediante poda de expertos, cuantización mixta y una capa de atención y experto compartido en NVFP4.

La versión final conserva 312 de los 384 expertos enrutados por capa (de ahí el sufijo 312E), reduce el pool de expertos a unos 1,77 bits por peso con mezcla de IQ1_M, IQ2_XXS, IQ2_XS, Q3_K y MXFP4, y mantiene las tablas Engram fuera de la memoria (en NVMe). El motor CUDA propietario incluido en el repositorio del autor reporta 24,1 tokens por segundo en decodificación normal a 8K de contexto y 32,1 tokens por segundo con decodificación especulativa DSpark/MTP.

El interés actual radica en la frontera de despliegue: inferencia de un MoE de más de 700.000 millones de parámetros en un dispositivo de 128 GB de memoria unificada, con API compatible con OpenAI y soporte de llamadas a herramientas e imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con 40 capas, 384 expertos enrutados por capa (podados a 312), experto compartido, indexador disperso y torre de visión; capas especulativas DSpark/MTP; tablas de búsqueda Engram |
| Parametros totales | ~763.000 millones en el modelo base; el build publicado no indica el recuento exacto tras la poda |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 200K medido en el motor CUDA (8K en el arranque por defecto) |
| Tipos de cuantizacion | IQ1_M (12.368 de 12.480 ranuras de experto), IQ2_XXS, IQ2_XS, Q3_K, MXFP4 (77 ranuras super-expert), NVFP4 con redondeo GPTQ para ruta densa; variante GGUF IQ1M aparte |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Motor CUDA propio (108,3 GiB de pesos + 3,42 GiB de overlay NVFP4); GGUF IQ1M en repositorio separado (104,8 GB) |

## Arquitectura y entrenamiento
El modelo base es un MoE con 40 capas y 384 expertos enrutados por capa, además de un experto compartido, un indexador disperso y dos tablas Engram de n-gramas de unos 203 GB. Esta compilación aplica cuatro transformaciones: poda de expertos por saliencia (masa de enrutamiento y norma de salida medidas por dominio en un corpus de calibración, con un solver que elige el conjunto de expertos y su precisión bajo un presupuesto de bytes fijo, denominado build U312g); cuantización mixta del pool de expertos a unos 1,77 bits por peso; un overlay NVFP4 de 3,42 GiB para atención, indexador disperso y experto compartido; y lectura de las tablas Engram desde NVMe con O_DIRECT, sin cargarlas en RAM.

El autor indica que las puertas de calidad se registraron antes de la evaluación, incluida una que falló tal como se registró y fue aceptada bajo una enmienda documentada. La fidelidad al modelo base sin podar se midió con KL top-32 de 0,7511 y acuerdo top-1 de 0,7278 sobre texto retenido en modo teacher-forced; en los tokens de nombre y parámetros de llamadas a herramientas, el acuerdo top-1 con el modelo base es de 0,979 (KL 0,034). El modelo conserva el renderizador de prompts, el parser de llamadas a herramientas (incluidas llamadas en paralelo), la torre de visión y las capas especulativas del modelo base.

## Capacidades
- Generación de texto y conversación multi-turno, con renderizador de prompts y parser de herramientas propios del modelo base.
- Llamadas a herramientas y funciones, incluido soporte de llamadas en paralelo, con alta fidelidad al modelo base en nombres y parámetros de herramienta (acuerdo top-1 de 0,979).
- Entrada de imagen (pipeline image-text-to-text) mediante la torre de visión heredada.
- Decodificación especulativa con las capas DSpark/MTP del modelo base (2,71 tokens por paso de verificación).
- Contexto largo de hasta 200K en el motor CUDA.
- API compatible con OpenAI con streaming.
- Idiomas soportados: no disponible.

## Casos de uso
- Inferencia local en el borde con un modelo de más de 700.000 millones de parámetros en una sola Jetson AGX Thor, para prototipar asistentes que no pueden salir a la nube.
- Asistentes de programación con llamadas a herramientas: el modelo conserva el parser de llamadas a herramientas del base y logra un acuerdo top-1 de 0,979 en los tokens de nombre y parámetro de herramienta, lo que permite integrarlo en flujos de edición y automatización de tareas sobre repositorios.
- Atención al cliente automatizada con contexto largo: el motor mide 22,4 tok/s en decodificación normal a 200K de contexto, suficiente para diálogos con historial extenso o documentos largos adjuntos.
- Análisis de documentos con imagen: la torre de visión heredada permite describir o extraer información de capturas, diagramas o páginas escaneadas dentro del mismo servicio OpenAI-compatible.
- Agentes multi-paso: la decodificación especulativa DSpark eleva el rendimiento a 32,1 tok/s a 8K, útil en bucles de planificación y ejecución con varias llamadas a herramientas por tarea.
- Evaluación e investigación de técnicas de compresión: el repositorio documenta poda por saliencia, presupuestos de precisión y puertas de calidad, útil para reproducir y comparar métodos de compresión extrema de MoE.
- Servicios de generación de texto en entornos aislados con un único dispositivo de 128 GB, usando la variante GGUF en llama.cpp cuando el motor CUDA no está disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas en la información disponible. El autor indica explícitamente que aún no hay puntuaciones de tareas (código, matemáticas, conocimiento, uso de herramientas) frente al modelo base y que se publicarán en la model card.

| Métrica (Jetson AGX Thor, 128 GB) | Motor CUDA (este repo) | Fork de llama.cpp (GGUF) |
|---|---|---|
| Decodificación normal | 24,1 tok/s a 8K; 22,4 tok/s a 200K | ~8,1 tok/s a 16K de contexto |
| Decodificación especulativa | 32,1 tok/s a 8K (2,71 tokens por paso de verificación) | ~9,1 tok/s (borrador DSpark) |
| Prefill | 311 tok/s a 8K | lento en prompts largos |
| KL top-32 frente al base / acuerdo top-1 | 0,7511 / 0,7278 | 0,7406 / 0,7295 |
| Memoria libre mínima durante las pruebas | 10,1 GiB normal; 4,6 GiB especulativa | 11,6 GiB normal; 3,8 GiB con borrador |
| Pesos | 108,3 GiB build + 3,42 GiB overlay NVFP4 | 104,8 GB GGUF |

## Requisitos de hardware
- VRAM o memoria unificada: 128 GB en total; el repositorio ocupa unos 124 GB en disco (incluye ambos overlays) y requiere además unos 203 GB en un NVMe local para los dos ficheros de filas Engram.
- GPU objetivo: NVIDIA Jetson AGX Thor (128 GB) exclusivamente. El motor apunta a `sm_110a` y necesita CUDA 13 y liburing; es el único dispositivo donde se ha ejecutado este build.
- Otras máquinas de 128 GB (DGX Spark, AMD Strix Halo 128 GB, Apple Silicon de 128 GB): requieren la variante GGUF y el fork de llama.cpp; el autor las describe como plausibles pero no probadas, con recetas en el directorio PORTING del repositorio.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamaño del modelo (más de 100 GB de pesos).
- Despliegue: servidor CUDA propio incluido en `cuda/` con API compatible con OpenAI, streaming, llamadas a herramientas y entrada de imagen; alternativa GGUF con el fork de llama.cpp del autor.
- Rendimiento: 24,1 tok/s en decodificación normal a 8K, 22,4 tok/s a 200K, 32,1 tok/s con decodificación especulativa, 311 tok/s de prefill a 8K.
- Advertencia operativa: no iniciar el servidor junto a otro proceso que cargue modelos, ya que la memoria unificada de Thor puede provocar un reinicio forzado de la placa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-312E-Thor | ~763.000 millones en base; 312 expertos por capa | Hasta 200K (CUDA) | 24,1 tok/s simple y 32,1 tok/s especulativa en Jetson AGX Thor | MIT | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF | misma poda, formato GGUF de 104,8 GB | 16K en las pruebas (~8,1 tok/s) | ~8,1 tok/s simple, ~9,1 tok/s con borrador | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base, deepseek-ai) | ~763.000 millones; 384 expertos por capa | no disponible | referencia de fidelidad | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias
- No existen puntuaciones de benchmarks de tareas publicadas; el rendimiento real en código, matemáticas y conocimiento frente al modelo base está sin medir.
- Una de las puertas de calidad falló tal como se registró y fue aceptada bajo una enmienda documentada; conviene revisar los detalles en la model card.
- La poda a 312 expertos y la cuantización a IQ1_M degradan la fidelidad: KL top-32 de 0,7511 y acuerdo top-1 de 0,7278 frente al base en texto retenido.
- El motor CUDA solo está probado en Jetson AGX Thor con CUDA 13 y `sm_110a`; en otras máquinas de 128 GB debe usarse la variante GGUF, descrita como plausible pero no probada.
- Requiere unos 203 GB adicionales en NVMe para los ficheros Engram, que se construyen una vez a partir del checkpoint base de 1214.
- Riesgo de reinicio forzado de la placa si se carga otro modelo en paralelo por la memoria unificada.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1214 antes de producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor
- Variante GGUF: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
- Repositorio del motor CUDA y scripts: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Directorio PORTING (recetas para otras máquinas de 128 GB): https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Directorio del servidor CUDA: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/cuda
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card)
