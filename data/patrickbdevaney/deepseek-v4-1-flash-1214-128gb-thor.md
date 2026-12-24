# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-Thor

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-Thor es una cuantizacion agresiva del modelo MoE deepseek-ai/DeepSeek-V4.1-Flash-1214 (763B parametros) publicada por patrickbdevaney, disenada para ejecutarse integramente en una unica placa NVIDIA Jetson AGX Thor de 128 GB de memoria unificada. El autor aplica poda de expertos (312 de 384 expertos por capa), un pool de expertos en precision mixta de unos 1,77 bits por peso (mayoritariamente IQ1_M), una ruta densa en NVFP4 y mantiene las tablas Engram en NVMe para que no ocupen RAM.

El resultado es un build de 108,3 GiB mas un overlay NVFP4 de 3,42 GiB que alcanza 24,1 tok/s en decodificacion plana a 8K de contexto y 32,1 tok/s con decodificacion especulativa (capas DSpark/MTP del modelo base), con hasta 200K de contexto medido. La relevancia practica es que permite servir un modelo de 763B parametros en hardware de borde con memoria unificada, a costa de una perdida de fidelidad frente al modelo sin podar (KL top-32 de 0,7511 y acuerdo top-1 de 0,7278 en texto reservado).

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face. No hay resultados de benchmarks de tareas publicados todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 40 capas, 384 expertos enrutados por capa en el modelo base; 312 expertos conservados por capa tras poda (build U312g); incluye torre de vision y capas especulativas DSpark/MTP |
| Parametros totales | 763B en el modelo base; el build cuantizado conserva 12.480 slots de experto (12.368 en IQ1_M) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 200K medido en el motor CUDA; configuracion de arranque por defecto 32K |
| Tipos de cuantizacion | IQ1_M (mayoria), IQ2_XXS, IQ2_XS, Q3_K para expertos sensibles; MXFP4 para 77 slots de super-experto; NVFP4 con redondeo GPTQ para ruta densa; GGUF IQ1M en repo alternativo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo principal, 123,7 GB) y GGUF (repo alternativo) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 384 expertos enrutados por capa, mas dos tablas de lookup n-gram Engram de unos 203 GB. El autor no ha reentrenado el modelo: ha realizado una cuantizacion y poda post-entrenamiento en cuatro pasos. Primero, poda de expertos por saliencia (masa de enrutamiento y norma de salida medidas por dominio sobre un corpus de calibracion), con un solver que elige conjuntamente el conjunto de expertos a conservar y la precision de cada uno bajo un presupuesto fijo de bytes. Segundo, pool de expertos en precision mixta de unos 1,77 bits por peso. Tercero, ruta densa (atencion, indexador disperso y experto compartido) servida desde un overlay NVFP4 de 3,42 GiB con redondeo GPTQ. Cuarto, las tablas Engram se leen bajo demanda desde NVMe con `O_DIRECT`, ya que son lookup y no multiplicacion de matrices.

El sistema de inferencia es un motor CUDA propio (solo `sm_110a`, CUDA 13 y liburing) con API compatible con OpenAI, streaming, tool calls e entrada de imagen. Soporta decodificacion especulativa con las capas DSpark/MTP del modelo base (K=3), logrando 2,71 tokens por paso de verificacion. Se indica que el renderer de prompt y el parser de tool calls del modelo 1214 original se conservan, incluidas llamadas paralelas. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 200K tokens.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base; sin benchmarks publicados que las cuantifiquen).
- Vision: pipeline image-text-to-text, con la torre de vision del modelo base conservada.
- Tool calling / function calling con parser del modelo 1214, incluidas llamadas paralelas; acuerdo top-1 del 0,979 con el modelo sin podar en tokens de nombre y parametros de tool call.
- Decodificacion especulativa mediante capas DSpark/MTP integradas.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en dispositivo de borde: desplegar un modelo de 763B en una Jetson AGX Thor de 128 GB permite atencion conversacional sin conexion a la nube, con 24,1 tok/s a 8K y 22,4 tok/s a 200K.
- Agentes con tool calling en produccion: el parser de tool calls del modelo 1214 y el acuerdo top-1 del 0,979 en tokens de llamada lo hacen apto para pipelines de agentes que invocan APIs y herramientas en varios pasos.
- Analisis de documentos largos: la ventana de 200K permite resumir, extraer y razonar sobre contratos, informes o codebases completos en una sola pasada.
- Procesamiento de imagenes con texto: la torre de vision conservada habilita tareas de image-text-to-text, como descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados.
- Generacion de codigo asistida en entornos aislados: integrable mediante API compatible con OpenAI en editores o pipelines de CI/CD donde no se permite salida a servicios externos.
- Prototipado e investigacion en cuantizacion extrema: el repo incluye gates registrados y metricas de fidelidad (KL top-32, acuerdo top-1) utiles para estudiar el efecto de la poda de expertos a 1,77 bits por peso.
- Servicio de inferencia con memoria unificada: el motor CUDA con streaming y API OpenAI permite sustituir un endpoint en la nube por uno local en hardware de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (codigo, matematicas, conocimiento, uso de herramientas) en la informacion disponible. Las metricas publicadas son de fidelidad frente al modelo base sin podar y de velocidad:

| Metrica (Jetson AGX Thor, 128 GB) | Motor CUDA (este repo) | llama.cpp fork (GGUF) |
|---|---|---|
| Decodificacion plana | 24,1 tok/s @ 8K; 22,4 tok/s @ 200K | ~8,1 tok/s (16K) |
| Decodificacion especulativa | 32,1 tok/s @ 8K (2,71 tokens por paso) | ~9,1 tok/s (DSpark) |
| Prefill | 311 tok/s @ 8K | lento en prompts largos |
| KL top-32 al modelo base | 0,7511 | 0,7406 |
| Acuerdo top-1 | 0,7278 | 0,7295 |
| Memoria libre minima | 10,1 GiB plana; 4,6 GiB especulativa | 11,6 GiB plana; 3,8 GiB con drafter |
| Pesos | 108,3 GiB + overlay NVFP4 de 3,42 GiB | 104,8 GB GGUF |

Acuerdo top-1 del 0,979 (KL 0,034) con el modelo 1214 sin podar en tokens de nombre y parametros de tool call sobre filas reservadas.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 108,3 GiB de pesos mas 3,42 GiB de overlay NVFP4; memoria libre minima medida de 10,1 GiB en decodificacion plana y 4,6 GiB con especulativa.
- GPU objetivo: NVIDIA Jetson AGX Thor de 128 GB (unica placa probada; el motor compila solo para `sm_110a`, requiere CUDA 13 y liburing).
- Otras maquinas de 128 GB (DGX Spark, AMD Strix Halo 128 GB, Apple Silicon 128 GB): plausibles pero no probadas; requieren el repo GGUF y el fork de llama.cpp.
- Almacenamiento: unos 124 GB para el repo (incluye ambos overlays) mas unos 203 GB en NVMe local para los ficheros de filas Engram.
- Despliegue: motor CUDA propio con API compatible con OpenAI (puerto 8000, streaming, tool calls, imagen); alternativa GGUF con llama.cpp fork, aproximadamente 3x mas lento.
- Latencia y throughput: 24,1 tok/s plana y 32,1 tok/s especulativa a 8K; 22,4 tok/s plana a 200K; prefill de 311 tok/s a 8K.
- Advertencia: no arrancar junto a otro proceso que cargue modelos, ya que en memoria unificada puede provocar un reinicio forzado de la placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-Thor (este) | 763B base, 312/384 expertos por capa | hasta 200K | 24,1 tok/s plana, 32,1 especulativa en Thor | MIT | Hugging Face, motor CUDA propio |
| DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF (mismo autor) | 763B base, misma poda | 16K medido | ~8,1 tok/s plana, ~9,1 especulativa | MIT | Hugging Face, llama.cpp fork |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | 763B | no disponible | no disponible | no disponible | Hugging Face (referenciado como base_model) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad frente al modelo base: KL top-32 de 0,7511 y acuerdo top-1 de 0,7278 en texto reservado; puede degradar tareas sensibles a la precision de los expertos podados.
- Cuantizacion extrema de 1,77 bits por peso en el pool de expertos (mayoria IQ1_M): riesgo de artefactos y menor robustez en dominios poco representados en el corpus de calibracion.
- Sin benchmarks de tareas publicados; el autor indica que se publicaran mas adelante, incluidas las metricas desfavorables.
- Hardware muy especifico: el motor CUDA solo se ha probado en Jetson AGX Thor (128 GB) con `sm_110a`; otras maquinas de 128 GB no estan verificadas.
- Dependencia de NVMe: las tablas Engram (unos 203 GB) se leen de disco con `O_DIRECT`; el rendimiento depende de la latencia del almacenamiento.
- Riesgo de reinicio forzado de la placa si se carga junto a otro proceso que use memoria unificada.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Licencia MIT en este repo de cuantizacion; la licencia del modelo base no esta indicada en la informacion disponible.
- Riesgo de alucinacion: no disponible como dato especifico; aplican las limitaciones habituales de modelos de lenguaje sin benchmarks de verificacion publicados.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-Thor
- Repo GGUF alternativo: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de codigo y motor CUDA: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Directorio del motor CUDA: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/cuda
