# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-312E-Thor es una cuantización agresiva del modelo base DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos (MoE) de aproximadamente 763.000 millones de parámetros, publicada por el usuario patrickbdevaney. El objetivo es ejecutar el modelo completo en una única placa NVIDIA Jetson AGX Thor con 128 GB de memoria unificada, mediante poda de expertos (se conservan 312 de los 384 expertos por capa), cuantización mixta de los expertos a unos 1,77 bits por peso, una ruta densa en NVFP4 y el almacenamiento de las tablas Engram en disco NVMe.

El repositorio incluye pesos, superposiciones NVFP4 y tokenizador, y se sirve con un motor CUDA propio con API compatible con OpenAI, decodificación especulativa (capas DSpark/MTP del modelo base) y soporte de visión, tool calling e imagen en la entrada. El rendimiento medido en Jetson AGX Thor es de 24,1 tok/s en decodificación simple a 8K de contexto, 22,4 tok/s a 200K y 32,1 tok/s con decodificación especulativa. Es relevante porque demuestra que un MoE de este tamaño puede caber y funcionar en hardware de borde con memoria unificada de 128 GB, algo que normalmente exige múltiples aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión, capas especulativas DSpark/MTP y tablas Engram de n-gramas |
| Parametros totales | ~763.000 millones en el modelo base; build podado con 312 de 384 expertos por capa |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 200K medido en el motor CUDA (32K por defecto en el script de arranque) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q3_K (expertos); MXFP4 (77 super-expertos); NVFP4 con redondeo GPTQ (ruta densa); GGUF en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos safetensors del repo (108,3 GiB de build + 3,42 GiB de superposición NVFP4); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa, más dos tablas de búsqueda Engram de n-gramas de unos 203 GB. Esta versión aplica cuatro transformaciones para encajar en 128 GB: poda de expertos a 312 de 384 por capa, seleccionados por saliencia (masa de enrutamiento y norma de salida medidas por dominio sobre un corpus de calibración) con un solver que elige el conjunto a conservar y la precisión de cada experto dentro de un presupuesto de bytes fijo (build denominado U312g); grupo de expertos en precisión mixta a unos 1,77 bits por peso (12.368 de los 12.480 slots conservados en IQ1_M, unos pocos sensibles en IQ2_XXS, IQ2_XS o Q3_K, y 77 super-expertos con activaciones desproporcionadas que mantienen sus bytes MXFP4 originales); ruta densa en NVFP4 (atención, indexador disperso y experto compartido) con redondeo GPTQ en una superposición de 3,42 GiB; y Engram en NVMe, ya que es una búsqueda en tabla y no una multiplicación de matrices, de modo que cada token lee solo unos pocos KB de filas con O_DIRECT y sus ~203 GB nunca entran en RAM.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación destacable de esta publicación es el propio proceso de compresión y el motor CUDA de servicio, que soporta decodificación especulativa con las capas DSpark/MTP del modelo base (K=3, 2,71 tokens por paso de verificación) y está orientado exclusivamente a `sm_110a` con CUDA 13 y liburing.

## Capacidades

- Generación de texto conversacional y razonamiento en el modelo base.
- Entrada de imagen: el pipeline es image-text-to-text y se conserva la torre de visión del modelo base.
- Tool calling y function calling: se mantienen el renderizador de prompts y el analizador de llamadas a herramientas del modelo 1214, incluidas llamadas en paralelo.
- API compatible con OpenAI con streaming, llamadas a herramientas y entrada de imagen.
- Decodificación especulativa mediante las capas DSpark/MTP del modelo base.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en el borde: el modelo puede gestionar diálogos multi-turno con hasta 200K de contexto en una sola Jetson AGX Thor, útil en entornos sin conectividad o con requisitos de privacidad donde no se puede enviar tráfico a la nube.
- Agentes con tool calling: al conservar el analizador de llamadas a herramientas del modelo base (incluidas llamadas en paralelo) y mantener una concordancia top-1 de 0,979 con el modelo sin podar en los tokens de nombre y parámetros de llamadas a herramientas, es adecuado para flujos agénticos de varios pasos en local.
- Análisis de documentos e imágenes: la torre de visión y el pipeline image-text-to-text permiten describir imágenes, extraer información de capturas o documentos escaneados y responder preguntas sobre ellos en el mismo dispositivo.
- Generación de código asistida en estación de trabajo: con 32K de contexto por defecto y API compatible con OpenAI, se puede integrar en editores o scripts locales que consuman el endpoint `/v1/chat/completions`.
- Procesamiento de contextos largos: los 22,4 tok/s medidos a 200K de contexto permiten tareas de resumen o búsqueda sobre documentos extensos en una sola pasada, sin fragmentar en trozos.
- Investigación y evaluación de técnicas de compresión: el repositorio documenta puertas de calidad registradas antes de ver los datos (incluida una que falló y se aceptó con una enmienda documentada), lo que lo convierte en una referencia reproducible para estudiar poda de expertos y cuantización extrema en MoE.
- Despliegue en hardware de memoria unificada: para DGX Spark, AMD Strix Halo de 128 GB o Apple Silicon de 128 GB existe el repositorio GGUF hermano con un fork de llama.cpp, aunque esos dispositivos están sin probar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (código, matemáticas, conocimiento, uso de herramientas) en la información disponible. Lo medido es la fidelidad respecto al modelo base sin podar y la velocidad en Jetson AGX Thor:

| Metrica | Motor CUDA (este repo) | llama.cpp fork (repo GGUF) |
|---|---|---|
| Decodificacion simple | 24,1 tok/s a 8K; 22,4 tok/s a 200K | ~8,1 tok/s a 16K |
| Decodificacion especulativa | 32,1 tok/s a 8K (2,71 tokens por paso de verificacion) | ~9,1 tok/s (DSpark) |
| Prefill | 311 tok/s a 8K | lento en prompts largos |
| KL top-32 al modelo base | 0,7511 | 0,7406 |
| Concordancia top-1 | 0,7278 | 0,7295 |
| Memoria libre minima | 10,1 GiB simple; 4,6 GiB especulativa | 11,6 GiB simple; 3,8 GiB con drafter |
| Pesos | 108,3 GiB build + 3,42 GiB NVFP4 | 104,8 GB GGUF |

Además, en los tokens de nombre y parámetros de llamadas a herramientas de filas reservadas, la concordancia top-1 con el modelo 1214 sin podar es de 0,979 (KL 0,034).

## Requisitos de hardware

- GPU: NVIDIA Jetson AGX Thor con 128 GB de memoria unificada. El motor CUDA apunta solo a `sm_110a` y requiere CUDA 13 y liburing; es el único dispositivo en el que se ha ejecutado este build.
- Otras máquinas de 128 GB (DGX Spark, AMD Strix Halo 128 GB, Apple Silicon 128 GB) deben usar el GGUF y el fork de llama.cpp; son plausibles pero no están probadas. Hay recetas de portabilidad en el directorio PORTING del repositorio.
- Disco: unos 124 GB para este repositorio (incluye ambas superposiciones) y, por separado, unos 203 GB en NVMe local para los dos ficheros de filas de Engram.
- VRAM estimada: no disponible como cifra independiente; la memoria libre mínima medida durante la ejecución fue de 10,1 GiB en modo simple y 4,6 GiB en modo especulativo sobre los 128 GB unificados.
- Despliegue: motor CUDA propio con API compatible con OpenAI; alternativa GGUF con llama.cpp fork (unas 3 veces más lento).
- Latencia y throughput: 24,1 tok/s de decodificación simple a 8K, 22,4 tok/s a 200K, 32,1 tok/s con especulación, 311 tok/s de prefill a 8K.
- Advertencia de operación: no arrancar el servidor junto a otro proceso que cargue modelos, porque en la memoria unificada de Thor puede provocar un reinicio forzado de la placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-312E-Thor (este) | ~763B base, 312 de 384 expertos por capa | hasta 200K | 24,1 tok/s simple, 32,1 tok/s especulativa en Jetson AGX Thor; KL top-32 0,7511 | MIT | Hugging Face, motor CUDA propio |
| DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-Hybrid-Quant-GGUF | mismo base podado | 16K medido | ~8,1 tok/s simple, ~9,1 tok/s con drafter; KL top-32 0,7406 | MIT | Hugging Face, llama.cpp fork |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base sin podar) | ~763B | no disponible | referencia de fidelidad; sin datos de velocidad en esta información | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No hay puntuaciones de benchmarks de tareas frente al modelo base; solo se ha medido fidelidad (KL y concordancia top-1) y velocidad. El autor indica que los benchmarks de tareas están pendientes.
- La poda de expertos y la cuantización a ~1,77 bits por peso implican pérdida de calidad respecto al modelo sin podar; la concordancia top-1 global medida es de 0,728, aunque en tokens de llamadas a herramientas sube a 0,979.
- El motor CUDA solo se ha probado en Jetson AGX Thor (`sm_110a`, CUDA 13, liburing); en otras máquinas de 128 GB hay que usar el GGUF, que es unas 3 veces más lento y no está probado en esos dispositivos.
- Requiere unos 203 GB adicionales en NVMe local para los ficheros de filas de Engram, que deben construirse una vez a partir del checkpoint base 1214.
- No arrancar el servidor junto a otro proceso de carga de modelos en Thor: puede reiniciar la placa por la memoria unificada.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe concreta.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada; como todo modelo generativo, existe riesgo de alucinación, agravado por la cuantización agresiva.
- Licencia MIT según la model card; el modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214 y no se detallan restricciones adicionales de uso comercial en la información disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor
- Repositorio GGUF hermano: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-Hybrid-Quant-GGUF
- Repositorio del motor CUDA y scripts: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
