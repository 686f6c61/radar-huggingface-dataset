# Xylolabs/Qwen3.5-27B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-27B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen3.5-27B de Qwen (Alibaba), publicada por Xylolabs. El pipeline declarado es image-text-to-text, por lo que el modelo base maneja tanto texto como imagenes, y la cuantizacion esta pensada para ejecucion en Apple Silicon mediante la libreria MLX (mlx-lm y oMLX).

El problema que resuelve es el de desplegar un modelo de 27.000 millones de parametros en equipos con memoria unificada limitada: el repositorio ocupa 16,0 GB, lo que permite cargarlo en Mac con 24 GB de memoria unificada (con contexto de 8K) y con 32K de contexto a partir de 36 GB. La cuantizacion se situa por debajo de 4,5 bits por peso (bpw), lo que la hace adecuada para entornos con restricciones de memoria.

La relevancia actual radica en que ofrece una alternativa de inferencia local en Mac para un modelo de la familia Qwen3.5 con capacidades multimodales, con metricas de fidelidad publicadas frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2, chat y prosa reservada), y con soporte de decodificacion especulativa MTP en oMLX >= 0.8.6rc1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32K segun memoria unificada (8K en 24 GB; 32K desde 36 GB) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw); la familia incluye variantes 3-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 16,0 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3.5-27B (commit 81a287ca) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-27B: no se especifica si emplea atencion lineal, atencion completa, capas MoE ni el numero de capas o dimensiones. Lo unico confirmado es que se trata de un modelo multimodal con pipeline image-text-to-text, es decir, capaz de procesar entradas de imagen y texto y generar texto.

Respecto al proceso de cuantizacion, la model card indica que se trata de una cuantizacion MLX de 4 bits (por debajo de 4,5 bpw) realizada por Xylolabs sobre el checkpoint Qwen/Qwen3.5-27B. No se documentan los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas del entrenamiento. Si se menciona una innovacion en inferencia: soporte de decodificacion especulativa MTP (multi-token prediction) en oMLX >= 0.8.6rc1, activable mediante `mtp_enabled = true`.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): el pipeline declarado admite entradas de imagen y texto.
- Razonamiento y generacion de codigo: capacidades propias del modelo base Qwen3.5-27B, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas no estan listados).
- Decodificacion especulativa MTP en oMLX >= 0.8.6rc1, que puede mejorar el rendimiento de generacion.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con mlx_lm o oMLX en equipos Apple Silicon con 24 GB o mas de memoria unificada, gestionando conversaciones multi-turno con hasta 32K de contexto en configuraciones de 36 GB o superiores.
- Analisis de imagenes y documentos con texto: al ser un modelo image-text-to-text, puede emplearse para describir imagenes, extraer informacion de capturas o documentos escaneados y responder preguntas sobre ellos, todo en local.
- Prototipado de aplicaciones multimodales sin GPU dedicada: desarrolladores con Mac pueden integrar el modelo via mlx-lm para validar flujos de vision-lenguaje antes de desplegar en infraestructura mayor.
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse en local, el modelo permite autocompletado y explicacion de codigo sin enviar datos a servicios externos, sujeto a las capacidades del modelo base.
- Procesamiento por lotes de texto y prosa en local: con 16 GB de pesos, es viable ejecutar tareas de resumen, reescritura o clasificacion en Mac Studio con 64 GB o mas, aprovechando el contexto de 32K.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16, lo que permite usar esta variante como referencia para medir el impacto de la cuantizacion 4-bit en tareas propias antes de elegir entre 3, 4, 6 u 8 bits.
- Inferencia acelerada con decodificacion especulativa: en oMLX >= 0.8.6rc1, activando MTP, se puede reducir la latencia en generacion interactiva en Mac.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1) en WikiText-2, chat y prosa reservada, junto con una comprobacion de respuestas ("Answer check"):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 15,995 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% | 7/7 |
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% | 7/7 |
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% | 7/7 |
| Xylolabs MLX 3-bit | 11,990 | 0,072723 | 88,45% | 0,059633 | 90,39% | 0,089828 | 88,05% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 16,0 GB; la model card indica los siguientes requisitos de memoria unificada en Apple Silicon:
  - 24 GB: cabe con contexto de 8K.
  - 36 GB: cabe con contexto de 32K.
  - 48 GB, 64 GB, 128 GB y 256 GB: cabe con contexto de 32K.
- GPU recomendadas: exclusivamente Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra) mediante MLX. No se menciona soporte para GPUs NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 24 GB o mas de memoria unificada; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-4bit --prompt "Hello"`) y oMLX (`omlx serve --model-dir ./models`), con soporte de MTP en oMLX >= 0.8.6rc1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B (no verificado) | Hasta 32K (segun memoria) | 16,0 GB | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B (no verificado) | No disponible | 29,1 GB | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B (no verificado) | No disponible | 23,0 GB | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B (no verificado) | No disponible | 12,0 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-27B (BF16) | 27B (no verificado) | No disponible | No disponible | Apache-2.0 (segun modelo base) | Hugging Face |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. Dentro de la familia, la variante 4-bit ofrece el mejor compromiso entre tamano (16 GB) y fidelidad (KL ~0,018 en WikiText-2) para equipos con memoria limitada, mientras que la 8-bit alcanza KL ~0,0023 a costa de 29 GB.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad frente a BF16: acuerdo top-1 del 93,84% en WikiText-2 y 95,18% en chat, con divergencia KL de 0,018 y 0,013 respectivamente. Para tareas sensibles a la precision puede ser preferible la variante 6-bit u 8-bit.
- El contexto maximo practico depende de la memoria unificada: en equipos de 24 GB queda limitado a 8K, frente a 32K en configuraciones de 36 GB o superiores.
- Exclusividad de plataforma: el formato MLX solo es ejecutable en Apple Silicon; no es portable a GPUs NVIDIA ni a CPUs x86 sin conversion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos de este tamano.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-27B.
- El recuento de parametros de 27B proviene del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card no documenta la arquitectura interna, los datos de entrenamiento ni el soporte de tool calling o agentes, lo que limita la evaluacion para casos de uso avanzados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
