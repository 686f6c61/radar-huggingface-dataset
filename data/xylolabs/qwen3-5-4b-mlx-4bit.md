# Xylolabs/Qwen3.5-4B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-4B, preparada por el usuario Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es un modelo de la familia Qwen3.5 con pipeline image-text-to-text, lo que indica que acepta imagen y texto como entrada y genera texto como salida. El repositorio ocupa 2,6 GB e incluye pesos en safetensors adaptados al formato MLX, con un drafter MTP de 8 bits anadido en diciembre de 2026 para decodificacion especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B parametros con capacidades de vision y modo de razonamiento (thinking) en equipos Apple Silicon con memoria unificada, sin necesidad de GPUs dedicadas. La cuantizacion a 4 bits reduce el peso a 2,56 GB manteniendo una fidelidad reportada del 89,99% de top-1 en WikiText-2 respecto a la referencia BF16, lo que lo hace adecuado para prototipado, despliegue local y aplicaciones de privacidad donde no se quiere enviar datos a la nube.

El modelo hereda la licencia Apache 2.0 del modelo base Qwen/Qwen3.5-4B, lo que permite uso comercial. No obstante, la informacion disponible sobre el modelo base (contexto, arquitectura exacta, datos de entrenamiento, benchmarks) es limitada en esta ficha, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de la arquitectura base no disponibles |
| Parametros totales | 4B (segun el nombre del modelo base Qwen/Qwen3.5-4B); recuento sin verificar |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); incluye drafter MTP en safetensors |
| Tamano del repositorio | 2,6 GB (pesos 4-bit: 2,56 GB) |
| Libreria | mlx-lm |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen/Qwen3.5-4B mas alla de su naturaleza multimodal (pipeline image-text-to-text) y de que el modelo "piensa por defecto", lo que sugiere un modo de razonamiento con etiquetas think. El repositorio es una cuantizacion de 4 bits realizada con el formato MLX de Apple, orientada a la ejecucion en Apple Silicon mediante mlx-lm. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que estos campos se consideran no disponibles.

La innovacion tecnica destacable del repositorio es la inclusion de un drafter MTP (multi-token prediction) de 8 bits en `model-mtp.safetensors` (140 MB, 29 tensores `language_model.mtp.*`), que permite decodificacion especulativa en oMLX >= 0.8.6rc1. Ademas, el autor publica una tabla de fidelidad frente a la referencia BF16 con metricas de divergencia KL y acuerdo top-1 en WikiText-2 y en un conjunto held-out, lo que permite evaluar el impacto de la cuantizacion. La model card indica que el 4-bit fue reemplazado el 2026-12-01, mejorando la KL de WikiText-2 de 0,074396 a 0,036317.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text): el modelo acepta imagenes como entrada junto con texto.
- Modo de razonamiento (thinking) activado por defecto; se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` en mlx_lm.generate.
- Decodificacion especulativa mediante drafter MTP en oMLX >= 0.8.6rc1.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo thinking sugiere capacidad de razonamiento extendido.

## Casos de uso

- Asistente local en Apple Silicon: el modelo se ejecuta con mlx-lm en equipos con memoria unificada (la model card recomienda 128 GB o mas, aunque el peso de 2,56 GB permite configuraciones inferiores). Es adecuado para prototipos de chat privado sin enviar datos a la nube.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, puede recibir una imagen y generar descripciones, resumenes o respuestas sobre su contenido, util en aplicaciones de accesibilidad o catalogacion.
- Razonamiento asistido con modo thinking: para tareas que requieren cadena de razonamiento (explicaciones tecnicas, resolucion de problemas), el modo thinking por defecto permite obtener respuestas mas elaboradas; se puede desactivar para respuestas directas.
- Generacion de codigo y explicaciones tecnicas: el modelo base Qwen3.5-4B esta orientado a tareas de lenguaje y codigo; la cuantizacion 4-bit mantiene un 89,99% de top-1 en WikiText-2, suficiente para asistencia de codigo en local.
- Despliegue con decodificacion especulativa: en oMLX >= 0.8.6rc1, activando `mtp_enabled = true`, se puede reducir la latencia de generacion usando el drafter MTP de 8 bits incluido en el repositorio.
- Evaluacion de cuantizacion: el repositorio incluye `accuracy-by-size.csv` y `BENCHMARKS.md` con metricas de KL y top-1 para 3, 4, 6 y 8 bits, lo que lo convierte en un caso de uso para investigadores que quieran comparar el impacto de la cuantizacion en un modelo multimodal de 4B.
- Integracion en pipelines de investigacion con MLX: al estar en formato MLX y safetensors, se integra directamente en flujos de mlx-lm y oMLX para experimentacion en macOS.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,56 GB | 0,036317 | 89,99% | 0,041188 | 90,05% |
| Xylolabs MLX 8-bit | 4,610075069 GB | 0,001834 | 97,71% | 0,000964 | 98,19% |
| Xylolabs MLX 6-bit | 3,718 GB | 0,002671 | 97,22% | 0,002062 | 97,76% |
| Xylolabs MLX 3-bit | 2,389 GB | 0,095749 | 85,72% | 0,097673 | 85,25% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos 4-bit ocupan 2,56 GB; el repositorio completo ocupa 2,6 GB. La model card recomienda Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K, aunque el peso reducido permite ejecucion en configuraciones menores no listadas.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no se indican GPUs NVIDIA en la model card.
- Cabe en consumer GPU: si, en equipos Apple Silicon; no se proporcionan datos para GPUs NVIDIA/AMD.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`) y oMLX >= 0.8.6rc1 para decodificacion especulativa MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B (sin verificar) | 32K | 4-bit MLX | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B (sin verificar) | 32K | 8-bit MLX | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B (sin verificar) | 32K | 6-bit MLX | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-4B-MLX-3bit | 4B (sin verificar) | 32K | 3-bit MLX | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-4B | 4B | No disponible | BF16 (referencia) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion de Qwen3.5-4B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se proporcionan datos especificos; el modo thinking por defecto puede aumentar la verbosidad y el riesgo de razonamientos erroneos si no se supervisa.
- Limitaciones de contexto o idioma: el contexto se indica como 32K en la tabla de hardware; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial; los cambios respecto al modelo base se listan en `NOTICE`.
- Caveats para produccion: la cuantizacion 4-bit reduce la fidelidad (top-1 89,99% en WikiText-2 frente a 97,71% del 8-bit); para tareas sensibles a precision se recomienda la variante 6-bit u 8-bit. El modelo esta orientado a MLX/Apple Silicon; no se garantiza compatibilidad con otros runtimes. El drafter MTP requiere oMLX >= 0.8.6rc1. El recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
