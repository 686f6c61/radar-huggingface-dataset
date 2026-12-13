# Xylolabs/Qwen4-35B-A3B-MLX-3bit

## Resumen

Qwen4-35B-A3B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura hibrida de atencion lineal y atencion dispersa, disenado para inferencia eficiente en secuencias largas. Esta version elimina el codificador de vision y el modulo MTP del modelo original, por lo que es exclusivamente de texto.

La cuantizacion reduce el peso de 55.518.000.128 parametros totales a un repositorio de 27,8 GB, lo que permite ejecutar el modelo en equipos con memoria unificada de 48 GB o superior, como un MacBook Pro o un Mac mini con chip M4/M5 Max. Es relevante para desarrolladores que quieren desplegar localmente un modelo de gran tamano en hardware de consumo Apple sin depender de GPUs dedicadas ni de servicios en la nube.

El modelo conserva la licencia Apache 2.0 del original y se distribuye con la libreria MLX, lo que lo hace adecuado para prototipado, experimentacion y despliegues locales en macOS. La ventana de contexto nativa del modelo base es de hasta 1.000.000 de tokens, aunque en esta cuantizacion el contexto practico depende de la memoria disponible: 32K en equipos de 48-64 GB y hasta 256K en un Mac Studio M5 Ultra con 256 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal + dispersa), n-gram embeddings |
| Parametros totales | 55.518.000.128 |
| Parametros activos | no disponible (el nombre indica A3B, es decir, aproximadamente 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 1.000.000 de tokens nativa en el modelo base; en esta cuantizacion, 32K con 48-64 GB de memoria unificada, 128K con 128 GB y 256K con 256 GB |
| Tipos de cuantizacion | 3 bits (MLX); la familia Xylolabs ofrece tambien 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, disenada para reducir la huella de cache y acelerar la inferencia en secuencias largas. Incorpora n-gram embeddings, que mejoran la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador. Es un modelo MoE, lo que implica que solo una fraccion de los parametros se activa por token, si bien el dato exacto de parametros activos no se detalla en la informacion disponible. El modelo original incluye un codificador de vision y un modulo MTP (multi-token prediction), ambos omitidos en esta cuantizacion de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del modelo base menciona mejoras en eficiencia de tokens, capacidad agentica de largo horizonte y generacion de codigo para entregables visuales y creativos, pero no detalla el proceso de entrenamiento. La cuantizacion de Xylolabs se realizo convirtiendo los pesos de texto a MLX y aplicando cuantizacion a 3 bits, con evaluacion de divergencia KL frente a la referencia BF16 en WikiText-2, Chat y un conjunto reservado de coreano, codigo y prosa.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento de multiples pasos y capacidad agentica de largo horizonte, segun las mejoras declaradas del modelo base.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling / function calling (el modelo base se sirve en Qwen Cloud con herramientas integradas oficiales).
- Modo de razonamiento con niveles de esfuerzo configurables (etiquetas think), segun la model card del modelo base.
- Capacidades multilingues: no se detalla la lista de idiomas, pero la evaluacion incluye un conjunto reservado de coreano.
- Capacidad de texto unicamente: esta cuantizacion omite el codificador de vision, por lo que no procesa imagenes.
- Ventana de contexto larga: hasta 1.000.000 de tokens en el modelo base, limitada por la memoria del hardware en esta version.

## Casos de uso

- Asistente de desarrollo local en macOS: el modelo puede ejecutarse en un MacBook Pro con 48 GB de memoria unificada y generar codigo, explicar fragmentos o revisar cambios sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de agentes autonomos: gracias a su capacidad agentica de largo horizonte y a la ventana de contexto extendida (hasta 256K en un Mac Studio M5 Ultra), se puede usar para tareas de varios pasos que requieren mantener estado durante sesiones largas.
- Generacion de codigo frontend y creativo: el modelo base declara mejoras en desarrollo frontend, modelado 3D y videojuegos, por lo que esta cuantizacion sirve para generar componentes, scripts y prototipos en un flujo de trabajo local.
- Automatizacion de documentacion tecnica: con 32K de contexto en equipos de 48-64 GB, puede resumir repositorios, generar READMEs o extraer APIs de archivos de codigo extensos.
- Analisis de textos largos: la ventana de contexto nativa de 1M de tokens permite procesar libros, informes o transcripciones completas, aunque en la practica el limite lo marca la memoria del equipo (32K-256K).
- Chat de atencion al cliente autoalojado: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar bases de datos o sistemas internos, desplegado en un Mac Studio como servidor local.
- Experimentacion e investigacion: al ser una cuantizacion de 3 bits con licencia Apache 2.0, es util para estudiar el impacto de la cuantizacion agresiva en la calidad (divergencia KL, acuerdo top-1) sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

La model card de Xylolabs incluye metricas de fidelidad de cuantizacion frente a la referencia BF16, medidas en mlx-lm sobre WikiText-2 (80 fragmentos), Chat (40 fragmentos) y un conjunto reservado de coreano, codigo y prosa (40 fragmentos):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 59,35 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| Xylolabs MLX-6bit | 46,17 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| Xylolabs MLX-4bit | 34,81 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| Xylolabs MLX-3bit | 27,76 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,8 GB para los pesos en 3 bits; se recomienda al menos 48 GB de memoria unificada para dejar margen a la cache KV y al contexto.
- Hardware Apple Silicon recomendado: MacBook Pro o Mac mini con M4/M5 Max y 48 GB (contexto de 32K); MacBook Pro o Mac Studio con M4/M5 Max y 64 GB (32K); Mac Studio M5 Max con 128 GB (128K); Mac Studio M5 Ultra con 256 GB (256K).
- No cabe en GPUs de consumo con menos de 24 GB de VRAM, y al ser formato MLX esta pensado para Apple Silicon, no para CUDA.
- Opciones de despliegue: mlx-lm (requiere mlx >= 0.32.5 y la PR #2140 de mlx-lm con soporte para Qwen4); comando de ejemplo: `mlx_lm.generate --model Xylolabs/Qwen4-35B-A3B-MLX-3bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-3bit | 55,5B totales (MoE) | 1M nativo; 32K-256K segun memoria | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen4-35B-A3B-MLX-4bit | 55,5B totales (MoE) | 1M nativo; limitado por memoria | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales (MoE) | 1M | Apache 2.0 | Hugging Face, transformers/vLLM/SGLang |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad respecto a BF16: la divergencia KL en WikiText-2 es de 0,116015 y el acuerdo top-1 baja al 86,54%, frente al 93,37% del 8 bits. Puede producir mas errores en tareas sensibles a la precision.
- El modelo es solo de texto: se han omitido el codificador de vision y el modulo MTP, por lo que no procesa imagenes ni aprovecha la prediccion multi-token.
- La ventana de contexto practica esta limitada por la memoria del hardware: 32K en equipos de 48-64 GB, muy por debajo del 1M nativo del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgos en la informacion disponible.
- La lista de idiomas soportados no esta disponible; la evaluacion incluye coreano, pero no se detalla la cobertura multilingue.
- Requiere mlx >= 0.32.5 y una version de mlx-lm con soporte para Qwen4 (PR #2140), lo que puede implicar inestabilidad al usar una rama de desarrollo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base y las condiciones de la cuantizacion.
- Al estar orientado a Apple Silicon, no es desplegable en GPUs NVIDIA con vLLM, SGLang o TGI sin reconvertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- mlx-lm (PR #2140): https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/accuracy-by-size.csv
