# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-Thor

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-Thor es una compilación podada y cuantizada del modelo MoE DeepSeek-V4.1-Flash-1214 (aproximadamente 763B parámetros totales) preparada por el usuario patrickbdevaney para ejecutarse en una única placa NVIDIA Jetson AGX Thor de 128 GB de memoria unificada. El objetivo es demostrar que un modelo de esa escala puede servirse en hardware de borde con una ventana de contexto de hasta 200K tokens, mediante una combinación de poda de expertos, cuantización mixta agresiva, una ruta densa en NVFP4 y tablas Engram almacenadas en NVMe.

La build conserva 312 de los 384 expertos enrutados por capa (denominada U312g), con un pool de expertos a unos 1,77 bits por peso de media, y mantiene las capacidades del modelo base: torre de visión, parser de tool calling, renderizador de prompt y capas especulativas DSpark/MTP. Se sirve mediante un motor CUDA propio con API compatible con OpenAI, y se publica también una variante GGUF para llama.cpp.

Su relevancia radica en que documenta de forma transparente el compromiso entre fidelidad al modelo base (KL top-32 de 0,7511 y acuerdo top-1 de 0,7278 en texto retenido) y velocidad (24,1 tok/s en decodificación plana a 8K, 32,1 tok/s con decodificación especulativa), además de publicar las puertas de aceptación registradas antes de medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 40 capas, 384 expertos enrutados por capa en el base (312 conservados tras poda), más expertos compartidos, torre de visión y capas especulativas DSpark/MTP |
| Parametros totales | Aproximadamente 763B en el modelo base; la build podada y cuantizada ocupa 108,3 GiB de pesos más 3,42 GiB de overlay NVFP4 |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 200K tokens medidos en el motor CUDA; configuración de arranque por defecto a 32K |
| Tipos de cuantizacion | Pool de expertos mixto a ~1,77 bits/peso: IQ1_M (12.368 de 12.480 slots), IQ2_XXS, IQ2_XS, Q3_K y MXFP4 en 77 super-expertos; ruta densa en NVFP4 con redondeo GPTQ |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pesos propietarios del motor CUDA (108,3 GiB + overlay NVFP4 de 3,42 GiB); variante GGUF de 104,8 GB en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa, donde reside la práctica totalidad de los 763B parámetros, junto con dos tablas de búsqueda n-grama Engram de unos 203 GB. Esta build no entrena el modelo: aplica cuatro transformaciones sobre el checkpoint base. Primero, poda de expertos a 312 de 384 por capa, seleccionados por saliencia (masa de enrutamiento y norma de salida medidas por dominio sobre un corpus de calibración) mediante un solver que elige conjuntamente el conjunto de expertos a conservar y la precisión de cada uno bajo un presupuesto fijo de bytes. Segundo, un pool de expertos en precisión mixta de aproximadamente 1,77 bits por peso, con IQ1_M en la mayoría de slots, IQ2_XXS, IQ2_XS o Q3_K en los sensibles y MXFP4 original en los 77 super-expertos con activaciones desproporcionadas. Tercero, una ruta densa en NVFP4 (atención, indexador disperso y experto compartido) servida desde un overlay de 3,42 GiB con redondeo GPTQ, ya que estos componentes se ejecutan en cada token y determinan la velocidad de decodificación. Cuarto, las tablas Engram permanecen en NVMe: al ser una búsqueda de tabla y no una multiplicación de matrices, cada token lee solo unos pocos KB de filas con `O_DIRECT`, de modo que sus ~203 GB nunca entran en RAM.

Se conservan del modelo base el renderizador de prompt, el parser de tool calling (incluidas llamadas en paralelo), la torre de visión y las capas especulativas DSpark/MTP. No se documenta en la información disponible el proceso de entrenamiento original del base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno con ventana de hasta 200K tokens.
- Razonamiento y matemáticas (capacidades heredadas del modelo base; sin benchmarks de tarea publicados aún).
- Generación de código y uso de herramientas: parser de tool calling propio del modelo base, con llamadas en paralelo, y acuerdo top-1 de 0,979 con el modelo sin podar en los tokens de nombre y parámetros de llamada.
- Entrada de imagen: pipeline `image-text-to-text` con torre de visión conservada.
- Decodificación especulativa nativa mediante las capas DSpark/MTP del modelo base (2,71 tokens por paso de verificación).
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en el borde con Jetson AGX Thor: despliegue de un modelo de 763B parámetros en una única placa de 128 GB de memoria unificada, útil en robótica, vehículos o entornos sin centro de datos, con 24,1 tok/s de decodificación plana y 32,1 tok/s con especulación.
- Asistentes con contexto largo: conversaciones multi-turno o análisis de documentos extensos aprovechando los 200K tokens medidos, con 22,4 tok/s sostenidos a esa longitud.
- Agentes con tool calling: integración en flujos agénticos que requieren llamadas a funciones en paralelo, con fidelidad del 0,979 en tokens de llamada respecto al modelo sin podar.
- Atención al cliente automatizada: servicio conversacional con API compatible con OpenAI, streaming e imágenes, desplegable en hardware local sin dependencia de la nube.
- Análisis de imágenes con texto: preguntas y respuestas sobre imágenes mediante la torre de visión conservada, en el mismo servidor que el resto de capacidades.
- Evaluación de técnicas de compresión: uso como referencia reproducible para estudiar poda de expertos, cuantización mixta a ~1,77 bits y offload de tablas a NVMe, con puertas de aceptación y métricas de fidelidad documentadas.
- Prototipado en entornos con presupuesto de memoria: alternativa a servidores GPU de gama alta para experimentar con un MoE de gran escala antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (código, matemáticas, conocimiento, uso de herramientas) en la información disponible. Lo medido es fidelidad al modelo base y velocidad en Jetson AGX Thor de 128 GB:

| Métrica | Motor CUDA (este repo) | llama.cpp fork (repo GGUF) |
|---|---|---|
| Decodificación plana | 24,1 tok/s @ 8K; 22,4 tok/s @ 200K | ~8,1 tok/s (contexto 16K) |
| Decodificación especulativa | 32,1 tok/s @ 8K (2,71 tokens por paso de verificación) | ~9,1 tok/s (drafter DSpark) |
| Prefill | 311 tok/s @ 8K | lento en prompts largos |
| KL top-32 al modelo base / acuerdo top-1 | 0,7511 / 0,7278 | 0,7406 / 0,7295 |
| Memoria libre mínima durante las ejecuciones | 10,1 GiB plana; 4,6 GiB especulativa | 11,6 GiB plana; 3,8 GiB con drafter |
| Pesos | 108,3 GiB build + 3,42 GiB overlay NVFP4 | 104,8 GB GGUF |

## Requisitos de hardware

- GPU objetivo: NVIDIA Jetson AGX Thor de 128 GB de memoria unificada; el motor apunta solo a `sm_110a` y requiere CUDA 13 y liburing. Es el único dispositivo en el que se ha ejecutado esta build.
- Otras máquinas de 128 GB (DGX Spark, AMD Strix Halo 128 GB, Apple Silicon de 128 GB): deben usar la variante GGUF y el fork de llama.cpp; son plausibles pero no están probadas.
- Almacenamiento: unos 124 GB para el repositorio (incluye ambos overlays) y unos 203 GB adicionales en NVMe local para los dos ficheros de filas Engram.
- Memoria: 108,3 GiB de pesos más 3,42 GiB de overlay NVFP4; memoria libre mínima observada de 10,1 GiB en modo plano y 4,6 GiB en especulativo.
- No cabe en GPU de consumo: el tamaño de pesos supera ampliamente la VRAM de cualquier RTX 4090 o similar.
- Despliegue: motor CUDA propio con API compatible con OpenAI (streaming, tool calls y entrada de imagen) en el repositorio `cuda/`; alternativa GGUF con llama.cpp, aproximadamente 3 veces más lenta.
- Advertencia operativa: no arrancar el servidor junto a otro proceso que cargue modelos, ya que en la memoria unificada de Thor puede provocar un reinicio forzado de la placa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-Thor (esta build) | ~763B totales (312/384 expertos por capa) | Hasta 200K medidos | 24,1 tok/s plana, 32,1 tok/s especulativa en Thor | MIT | Hugging Face (repo CUDA) y GGUF |
| DeepSeek-V4.1-Flash-1214-128GB-GGUF | Misma base podada y cuantizada | 16K en las pruebas | ~8,1 tok/s plana, ~9,1 tok/s con drafter | MIT | Hugging Face (repo GGUF) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base sin podar) | ~763B totales, 384 expertos por capa | No disponible | No disponible en esta build | No disponible | Hugging Face (modelo base) |

No hay datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La poda elimina 72 de 384 expertos por capa, lo que introduce una divergencia medible respecto al modelo base (KL top-32 de 0,7511 y acuerdo top-1 de 0,7278 en texto retenido); el impacto en tareas concretas aún no se ha publicado.
- No existen benchmarks de tarea (código, matemáticas, conocimiento, uso de herramientas) contra el modelo base; las puntuaciones están pendientes de publicación, incluidas las que resulten desfavorables.
- Una de las puertas de aceptación falló tal como estaba registrada y se aceptó mediante una enmienda documentada, según indica el autor.
- El motor CUDA solo se ha ejecutado en Jetson AGX Thor con `sm_110a`, CUDA 13 y liburing; el despliegue en otras máquinas de 128 GB no está probado.
- Riesgo de reinicio forzado de la placa si se arranca junto a otro proceso de carga de modelos en memoria unificada.
- Requiere unos 203 GB adicionales en NVMe para las tablas Engram, que se leen de disco en cada token; un almacenamiento lento degradará la latencia.
- Idiomas soportados no disponibles; sesgos conocidos y riesgo de alucinación no documentados en la información proporcionada.
- La licencia MIT se declara en el repositorio, pero no se detallan restricciones adicionales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-Thor
- Variante GGUF: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-GGUF
- Repositorio del motor y scripts: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Servidor CUDA: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/cuda
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card; sin URL directa en la información proporcionada)
