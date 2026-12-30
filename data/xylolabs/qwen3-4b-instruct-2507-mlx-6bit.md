# Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen3-4B-Instruct-2507, publicado por Xylolabs. Se trata de un transformer causal de 4.000 millones de parametros (3.600 millones sin contar embeddings) pensado para ejecutarse en Apple Silicon mediante la libreria ml-explore/mlx-lm, con pesos afinados a 6 bits por grupo de 64 y un tamano de 3,366 GB (6,69 bits por peso, 3,4 GB en el repositorio).

El modelo base, desarrollado por Alibaba Qwen, es la version "non-thinking" de Qwen3-4B con fecha 2507: incorpora mejoras en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, ademas de una ventana de contexto nativa de 262.144 tokens. La cuantizacion emplea el metodo OBS/GPTQ para reducir el error frente a una cuantizacion round-to-nearest y mantiene capas de embeddings y LM head en 8 bits y las RMSNorm en BF16.

Su relevancia practica es que permite desplegar localmente en Macs con Apple Silicon un modelo de 4.000 millones de parametros con rendimiento cercano al BF16 (97,09 % de acuerdo top-1 en WikiText-2 y 97,57 % en datos de chat, con kl de 0,0025 frente al modelo original) ocupando una fraccion de la memoria del peso en BF16, lo que encaja en portatiles y equipos de sobremesa de 16-32 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 6-bit affine, group size 64 (OBS/GPTQ) para proyecciones de atencion y MLP; 8-bit affine en embeddings y LM head; BF16 en RMSNorms |
| Idiomas soportados | no disponible (el modelo base declara mejoras en cobertura multilingue, sin listado en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 3,366 GB, 6,69 bpw |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-4B-Instruct-2507 original, un transformer causal denso de 36 capas con atencion de consulta agrupada (32 cabezas Q, 8 cabezas KV) y 4.000 millones de parametros totales, de los cuales 3.600 millones corresponden a pesos no de embedding. El modelo base se entreno en las etapas de preentrenamiento y post-entrenamiento por Qwen; la informacion disponible no detalla el numero de tokens ni la composicion del dataset ni si se uso RLHF o DPO.

La innovacion especifica de este repositorio es el proceso de cuantizacion: en lugar de una cuantizacion afin simple round-to-nearest, aplica OBQ/GPTQ con grupos de 64 pesos para las proyecciones q/k/v/o del bloque de atencion y gate/up/down del MLP, mantiene los embeddings y la LM head (atados) en 8 bits y deja las RMSNorm en BF16. Segun la model card, el resultado a 6 bits es de 3,366 GB con 6,69 bpw y un kl de 0,002537 frente al BF16, lo que se traduce en un acuerdo top-1 del 97,09 % en WikiText-2.

## Capacidades

- Generacion de texto e instrucciones en modo no-thinking; el modelo no emite bloques con etiquetas think y no requiere configurar `enable_thinking=False`.
- Razonamiento logico, matematicas, ciencia, comprension de texto y generacion de codigo, con mejoras declaradas frente a la version anterior de Qwen3-4B.
- Uso de herramientas y function calling, segun las mejoras que la model card del modelo base atribuye a Qwen3-4B-Instruct-2507.
- Comprension de contexto largo: la arquitectura soporta 262.144 tokens de forma nativa, lo que habilita tareas sobre documentos extensos.
- Capacidades multilingues con mejoras en cobertura de conocimiento de cola larga; no se listan los idiomas concretos.
- Alineacion con preferencias del usuario en tareas subjetivas y abiertas, segun la model card del modelo base.
- Inferencia local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistente local en un Mac: ejecucion de un modelo de 4.000 millones de parametros con 3,366 GB de pesos en un portatil Apple Silicon de 16 GB de memoria unificada, con privacidad total al no enviar prompts a la nube. Adecuado por el tamano reducido de los pesos en MLX y la compatibilidad con mlx-lm.
- Procesamiento de documentos largos: el contexto nativo de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre libros, informes o bases de codigo extensas en una unica pasada.
- Desarrollo asistido en local: generacion y explicacion de codigo mediante `mlx_lm.generate` o integracion en herramientas de edicion en Apple Silicon, aprovechando las mejoras en codigo declaradas para la version 2507.
- Atencion al cliente offline: despliegue de un asistente multilingue en un equipo local para respuestas multi-turno, con la cuantizacion de 6 bits a 97,57 % de acuerdo top-1 en datos de chat respecto al BF16.
- Extraccion estructurada y tool calling: integracion del modelo en flujos locales de automatizacion que requieren invocar funciones (calendario, busqueda, base de datos) mediante function calling, con el nivel de instrucciones del modelo base.
- Prototipado e investigacion: evaluacion rapida de prompts y tecnicas de prompting en un entorno de laboratorio con Apple Silicon, usando los pesos en MLX sin necesidad de GPU NVIDIA ni compilacion de kernels CUDA.
- Piplelines de datos en macOS: generacion de texto y clasificacion por lotes en scripts de escritorio para modelos de analisis de logs o resumenes periodicos consumiendo memoria por debajo de 4 GB en pesos.

## Benchmarks y rendimiento

El autor publica un experimento de fidelidad de la cuantizacion (kl y acuerdo top-1 frente al BF16 de Qwen3-4B-Instruct-2507, step=1024). No se han publicado resultados de benchmarks de tareas como MMLU o HumanEval especificos de esta cuantizacion; los datos de tareas pertenecen al modelo base.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,000614 | 98,63 | 0,000708 | 98,69 | 0,000567 | 98,96 |
| Xylolabs MLX 6-bit | 3,366 | 0,002537 | 97,09 | 0,002420 | 97,57 | 0,002365 | 97,41 |
| Xylolabs MLX 4-bit | 2,318 | 0,061853 | 87,95 | 0,051801 | 88,94 | 0,055271 | 88,92 |
| Xylolabs MLX 3-bit | 2,039 | 0,115213 | 85,83 | 0,116386 | 85,57 | 0,104573 | 86,02 |

Comparativa del modelo base con otros modelos, segun la model card del upstream:

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |

## Requisitos de hardware

- Pesos de 3,366 GB (6-bit, 6,69 bpw) en formato MLX; la memoria total necesaria anade la cache KV para el contexto elegido, no cuantificada en el repositorio.
- Diseñado para Apple Silicon; la model card y las etiquetas apuntan a mlx y apple-silicon, sin menciones a GPUs NVIDIA.
- Cabe en equipos Apple con 8 a 16 GB de memoria unificada con contextos moderados; para aprovechar los 262.144 tokens de contexto conviene disponer de 16 a 32 GB o mas por la cache KV.
- Despliegue con mlx-lm (`pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit`), o en formatos alternativos 8-bit (4,274 GB), 4-bit (2,318 GB) y 3-bit (2,039 GB) del mismo autor.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Fidelidad frente a BF16 |
|---|---|---|---|---|---|
| Xylolabs MLX 6-bit (este) | 4,0B | 262.144 | 6-bit affine, 3,366 GB, MLX | Apache 2.0 | top-1 97,09 % WikiText-2 |
| Xylolabs MLX 8-bit | 4,0B | 262.144 | 8-bit affine, 4,274 GB, MLX | Apache 2.0 | top-1 98,63 % WikiText-2 |
| Xylolabs MLX 4-bit | 4,0B | 262.144 | 4-bit affine, 2,318 GB, MLX | Apache 2.0 | top-1 87,95 % WikiText-2 |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | BF16, formato original | Apache 2.0 | referencia |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | API | propietaria | no disponible |

La cuantizacion de 6 bits se posiciona como compromiso entre la de 8 bits, mas fiel pero un 27 % mas grande, y la de 4 bits, cerca de 1 GB menor pero con una caida notable de fidelidad (kl de 0,0619 frente a 0,0025 en WikiText-2). No se dispone de datos de latencia comparativa entre las distintas variantes.

## Limitaciones y advertencias

- El modelo base no genera razonamiento extendido: es una version non-thinking y no emite bloques con etiquetas think, por lo que no debe usarse cuando se requiera modo de razonamiento largo.
- La cuantizacion a 6 bits introduce un kl de 0,0025 y un 2,91 % de discrepancia top-1 en WikiText-2 frente al BF16; para tareas de evaluacion estricta conviene usar la variante de 8 bits o el BF16.
- Riesgo de alucinacion inherente a los modelos de 4.000 millones de parametros; no hay datos de mitigacion especificos en la informacion disponible.
- No se listan los idiomas soportados en el repositorio; la mejora multilingue se declara solo de forma cualitativa en el modelo base.
- La ejecucion depende de Apple Silicon y de mlx-lm; no hay pesos GGUF ni soporte documentado para GPU NVIDIA en este repositorio.
- La model card del autor apunta a una licencia Apache 2.0 con archivos LICENSE y NOTICE adicionales que conviene revisar antes de uso comercial.
- El modelo se publico el 5 de diciembre de 2026 con 979 descargas y datos de evaluacion basados en fidelidad de cuantizacion, no en benchmarks de tarea completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Blog de Qwen: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
