# vogel61/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es una cuantizacion mixta del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario vogel61 mediante la herramienta oQ (oMLX v0.8.5). El modelo base pertenece a la familia Qwen4 de Alibaba, con una arquitectura MoE (mixture of experts) de aproximadamente 35 mil millones de parametros nominales y 3 mil millones activos por token, segun la nomenclatura del identificador. Esta version cuantizada esta pensada para ejecucion en hardware Apple Silicon mediante la libreria MLX.

La particularidad de esta ficha es que el checkpoint conserva tres componentes diferenciados: el modelo de lenguaje (7.599B de pesos logicos), una tabla de embeddings N-gram de gran tamano (20.480B, que representa casi el 70% de los pesos logicos pero solo el 36% del almacenamiento), un codificador de vision (0.447B) y una cabeza MTP (multi-token prediction) de 0.859B. La cuantizacion es de precision mixta: combina capas en 4, 6 y 8 bits con grupos de 32, 64 y 128, ademas de tensores en BF16 y U32.

El resultado es un checkpoint de 35.2 GB en disco con un promedio efectivo de 9.578 bits por peso considerando el total, o 20.110 bits por peso excluyendo la tabla de embeddings N-gram. Es relevante para desarrolladores que quieran desplegar un modelo multimodal con soporte de decodificacion especulativa (la cabeza MTP) en equipos Apple con memoria unificada suficiente, sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe) con cabeza MTP |
| Parametros totales | 29.384.309.395 (segun safetensors) |
| Parametros activos | no disponible (el identificador sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit (grupo 32 y 64), 6-bit (grupo 64), 8-bit (grupo 64 y 128), BF16, U32, N-gram affine 4-bit (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), ~9.578 bits/peso efectivos en el checkpoint completo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, tal como indica el pipeline image-text-to-text. Esta version cuantizada conserva cuatro bloques funcionales: el modelo de lenguaje con 7.599B de pesos logicos almacenados en 20.978 GB, una tabla de embeddings N-gram de 20.480B de pesos logicos en 12.800 GB, un codificador de vision de 0.447B en 0.893 GB y una cabeza MTP de 0.859B en 0.510 GB. La presencia de la cabeza MTP indica soporte para decodificacion especulativa o prediccion multi-token, una tecnica que permite generar varios tokens por paso de inferencia.

La cuantizacion se realizo con oQ (oMLX v0.8.5), una herramienta de cuantizacion de precision mixta que asigna bits por tensor segun su sensibilidad. La mayor parte de los pesos logicos (69.699%) corresponde a la tabla N-gram en affine 4-bit con grupo 32, con un coste efectivo de 5.00 bits/peso. El resto se reparte entre affine 4-bit grupo 64 (2.741%), affine 6-bit grupo 64 (1.731%), affine 8-bit grupo 128 (0.439%), affine 8-bit grupo 64 (7.548%), BF16 (3.312%) y U32 (14.531%). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje subyacente.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con un codificador de vision dedicado de 0.447B de parametros.
- Prediccion multi-token mediante la cabeza MTP, que puede habilitar decodificacion especulativa para acelerar la generacion.
- Soporte de conversaciones multi-turno, sujeto a la ventana de contexto del modelo base (no disponible en la informacion proporcionada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 35.2 GB permiten ejecutar el modelo en equipos Mac con memoria unificada de 48 GB o superior, sin necesidad de GPU dedicada.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales para extraer informacion estructurada.
- Prototipado de asistentes multimodales: util para validar flujos de conversacion que combinan entrada visual y textual antes de migrar a infraestructura de produccion.
- Aceleracion de generacion con MTP: la cabeza de prediccion multi-token permite experimentar con decodificacion especulativa para reducir la latencia en tareas de generacion larga.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de asignar 4, 6 y 8 bits a distintos componentes (lenguaje, vision, embeddings N-gram) en la calidad final.
- Evaluacion comparativa de modelos MoE multimodales: permite medir el comportamiento de un MoE con tabla N-gram grande en tareas de recuperacion o memorizacion, dado que el 69.7% de los pesos logicos corresponden a dicha tabla.
- Despliegue en entornos con memoria limitada: al ocupar 32.766 GiB en almacenamiento, es viable en estaciones de trabajo con 64 GB de RAM unificada, aunque el rendimiento dependera del ancho de banda de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 32.766 GiB en disco; para inferencia en MLX se recomienda al menos 48 GB de memoria unificada para dejar margen a la cache KV y a los buffers de activacion.
- GPU recomendadas: Apple Silicon (series M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) con memoria unificada de 48 GB o superior. No es compatible de forma nativa con CUDA sin conversion previa del formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no en GPUs NVIDIA de consumo con 24 GB o menos por el tamano del checkpoint.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), mlx-lm y herramientas derivadas de oMLX. Para otros backends seria necesaria una conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. La presencia de la cabeza MTP sugiere que el modelo base esta disenado para decodificacion especulativa, lo que podria mejorar el throughput respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vogel61/Qwen4-35B-A3B-oQ4h-mtp | 29.384B (checkpoint cuantizado) | no disponible | no disponible | safetensors MLX | Cuantizacion mixta con MTP y vision |
| Qwen/Qwen4-35B-A3B (base) | ~35B nominales, ~3B activos | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion proporcionada; antes de un uso comercial debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B y la del checkpoint cuantizado.
- Al ser una cuantizacion mixta con componentes en 4 bits, es esperable cierta degradacion de calidad respecto al modelo base en tareas sensibles a la precision numerica, aunque no se aportan mediciones.
- La tabla de embeddings N-gram representa el 69.7% de los pesos logicos; su cuantizacion a 4 bits con grupo 32 puede afectar a tareas que dependan de recuperacion exacta o memorizacion.
- El checkpoint esta en formato MLX y no es directamente utilizable en vLLM, TGI o llama.cpp sin conversion.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creacion (2026-12-04) y el identificador Qwen4 sugieren que se trata de un modelo reciente; la ausencia de benchmarks publicados limita cualquier evaluacion de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/vogel61/Qwen4-35B-A3B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
