# scottlowry/Ornith-1.5-122B-oQ6e-fp16-mtp

## Resumen

Ornith-1.5-122B-oQ6e-fp16-mtp es una cuantizacion mixta de precision del modelo base ornith-ai/Ornith-1.5-122B, publicada por el usuario scottlowry. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que redistribuye los pesos del modelo original en distintos formatos de almacenamiento (afin 6 bits, afin 8 bits, FP16 y FP32) para reducir el espacio en disco manteniendo una calidad cercana al original. El resultado ocupa 104,7 GB en el repositorio, con un promedio efectivo de 6,695 bits por peso.

El modelo base emplea la arquitectura qwen3_5_moe, segun los metadatos del checkpoint, lo que sugiere un transformer con mezcla de expertos (MoE) y, por la presencia de una cabeza MTP (multi-token prediction), capacidades de decodificacion especulativa. El checkpoint incluye tres componentes diferenciados: el modelo de lenguaje (122,112B parametros logicos), un modulo de vision (0,451B) y la cabeza MTP (2,524B), lo que indica soporte multimodal de imagen y prediccion multi-token.

La relevancia de esta ficha radica en que documenta una distribucion practica para ejecucion en Apple Silicon mediante MLX, con cuantizacion de 6 bits en la mayor parte de los pesos (94,6%) y capas sensibles preservadas en 8 bits, FP16 o FP32. Es util para desarrolladores que quieran desplegar un modelo de 125B parametros en hardware con memoria unificada de gama alta sin recurrir a GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer con mezcla de expertos, segun metadatos del checkpoint) |
| Parametros totales | 125.086.497.008 (125,086B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afin 6 bits grupo 64 (94,639% de los pesos), afin 8 bits grupo 128 (0,370%), afin 8 bits grupo 64 (4,583%), FP16 (0,048%), FP32 (0,361%); promedio efectivo 6,695 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva de ornith-ai/Ornith-1.5-122B, cuyo identificador de arquitectura en los metadatos es qwen3_5_moe. Esto apunta a un transformer con capas de mezcla de expertos, aunque no se dispone de informacion sobre el numero de expertos, el ratio de activacion ni la dimension de las capas. La presencia de una cabeza MTP de 2,524B parametros logicos confirma que el modelo base incorpora prediccion multi-token, una tecnica que permite generar varios tokens por paso y acelera la decodificacion mediante especulacion interna.

El proceso de cuantizacion se realizo con oQ (oMLX v0.7.4.dev1), una herramienta de cuantizacion de precision mixta. La distribucion de bits no es uniforme: el 94,6% de los pesos se almacena en afin 6 bits con grupo de 64, mientras que un 4,6% se preserva en afin 8 bits con grupo de 64 y un 0,37% en afin 8 bits con grupo de 128. Ademas, un 0,36% de los pesos queda en FP32 (1,681 GiB) y un 0,048% en FP16 (0,111 GiB), presumiblemente correspondientes a capas sensibles como normalizaciones o embeddings. El modulo de vision (0,451B) se almacena integramente en FP32, lo que explica su peso desproporcionado de 1,805 GB. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo de lenguaje de 122,112B parametros logicos soporta tareas generativas generales, aunque no hay datos publicados sobre su rendimiento especifico.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,451B parametros, lo que habilita entrada de imagenes y tareas multimodales.
- Prediccion multi-token (MTP): la cabeza dedicada de 2,524B parametros permite decodificacion especulativa y generacion de varios tokens por paso.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon de gama alta: el formato MLX y la cuantizacion de 6 bits permiten ejecutar un modelo de 125B parametros en equipos con memoria unificada de 128 GB o superior, como Mac Studio con M3 Ultra, sin necesidad de GPUs de centro de datos.
- Prototipado de aplicaciones multimodales: la inclusion del modulo de vision permite construir demos de descripcion de imagenes, extraccion de informacion de documentos escaneados o respuesta a preguntas sobre capturas, todo en local.
- Aceleracion de inferencia mediante MTP: la cabeza de prediccion multi-token puede aprovecharse en pipelines que requieran baja latencia, como asistentes interactivos o autocompletado, al generar varios tokens por paso de decodificacion.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio para evaluar como afecta una distribucion de 6/8/16/32 bits a la calidad del modelo base en tareas concretas.
- Evaluacion comparativa de tecnicas de compresion: al conservar una proporcion pequena de pesos en FP32 y FP16, permite analizar el impacto de preservar capas sensibles frente a cuantizaciones uniformes.
- Generacion de codigo asistida en entornos sin conexion: si el modelo base tiene capacidades de codigo, el checkpoint puede integrarse en editores o terminales locales para autocompletado y explicacion de fragmentos, aunque no hay datos que confirmen su rendimiento en HumanEval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint completo ocupa 97,487 GiB (104,676 GB) en disco. Para cargarlo en memoria se necesita al menos esa cantidad mas el overhead de ejecucion, por lo que se recomienda un minimo de 110-120 GB de memoria unificada o VRAM.
- GPU recomendadas: en el ecosistema MLX, Apple Silicon con memoria unificada de 128 GB o mas (M3 Ultra, M4 Max con 128 GB). No se ha validado en GPUs NVIDIA segun la informacion disponible, aunque el formato safetensors podria adaptarse a otros runners.
- Cabe en consumer GPU: no en GPUs de consumo convencionales (RTX 4090 con 24 GB, RTX 5090 con 32 GB). Solo es viable en equipos Apple con memoria unificada de gama alta.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), potencialmente llama.cpp u Ollama si se convierte a GGUF, y vLLM o TGI solo si se dispone de una version compatible con la arquitectura qwen3_5_moe y suficiente VRAM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-122B-oQ6e-fp16-mtp | 125,086B | no disponible | 6,695 bits/peso promedio | no disponible | safetensors (MLX) |
| ornith-ai/Ornith-1.5-122B (base) | 125,086B | no disponible | sin cuantizar | no disponible | no disponible |
| Qwen3-235B-A22B (referencia de arquitectura MoE) | 235B totales, 22B activos | 128K | multiples | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 405B (referencia de escala) | 405B | 128K | multiples | Llama 3.1 Community | safetensors, GGUF |

La comparativa con Qwen3 y Llama 3.1 es orientativa por escala y arquitectura, no por rendimiento medido, ya que no se dispone de benchmarks del modelo Ornith. La licencia del modelo base no aparece en la informacion proporcionada, lo que impide confirmar si el uso comercial esta permitido.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la model card del modelo base ornith-ai/Ornith-1.5-122B antes de desplegarlo en produccion.
- Riesgo de degradacion por cuantizacion: aunque el 94,6% de los pesos se mantiene en 6 bits, no se han publicado evaluaciones que comparen la calidad del checkpoint cuantizado con el modelo base original.
- Requisitos de memoria elevados: con 97,5 GiB de pesos, el checkpoint no cabe en GPUs de consumo y exige hardware Apple Silicon de gama alta o servidores con memoria suficiente.
- Idiomas no documentados: se desconoce que lenguas soporta el modelo base y con que calidad, lo que limita su uso en aplicaciones multilingues sin validacion previa.
- Contexto desconocido: no se ha publicado la longitud de contexto del modelo base, un dato critico para aplicaciones de documentos largos o conversaciones multi-turno.
- Riesgo de alucinacion: al no haber benchmarks ni evaluaciones publicadas, no se puede estimar la tasa de alucinacion ni la fiabilidad en tareas factuales.
- Dependencia del ecosistema MLX: el checkpoint esta empaquetado para MLX, lo que puede requerir conversion adicional para otros runners y limitar la portabilidad.
- Actualizacion reciente: la model card indica que el checkpoint se recuantizo el 2026-11-11 con oMLX v0.7.4.dev1, por lo que versiones anteriores pueden presentar diferencias.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Ornith-1.5-122B-oQ6e-fp16-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
