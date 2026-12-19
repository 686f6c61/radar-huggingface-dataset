# Xylolabs/clef-2-MLX-6bit

## Resumen

clef-2-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Cloudflare/clef-2, un modelo multimodal de tipo imagen-texto a texto con arquitectura MoE (mezcla de expertos) etiquetada como `qwen4_moe`. La cuantización la ha realizado Xylolabs, y reduce el peso original en BF16 de 113,87 GB a 48,18 GB, manteniendo en BF16 exacto la cabeza de decisión (`joint_head.safetensors`), el codificador de visión, los routers y las capas de normalización.

El modelo base está pensado como "decision-model": genera decisiones estructuradas a partir de entradas de texto e imagen, con una cabeza conjunta específica (`joint_schema_model.py`) que se evalúa por separado del backbone. La cuantización emplea 6 bits afines (`group_size=64`) en los expertos enrutados y en los shards PLE de n-gramas, 8 bits en `lm_head`, embeddings, atención y expertos compartidos, y 8 bits en `down_proj` de 18 de las 40 capas externas. Su relevancia actual radica en que permite ejecutar un modelo de 113,87 GB en hardware Apple Silicon con una pérdida de fidelidad muy baja respecto al BF16 original (KL media del backbone de 0,0426 y concordancia top-1 del 92,68 %).

La licencia es Apache 2.0, igual que el modelo base, y el repositorio se distribuye en formato safetensors para la librería `mlx` / `mlx-vlm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (etiqueta `qwen4_moe`), multimodal imagen-texto a texto |
| Parametros totales | no disponible (el tamaño del repo es de 48,2 GB, pero no se indica el recuento de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines (`group_size=64`) y 8 bits (`group_size=64`); BF16 exacto en cabeza de decisión, codificador de visión, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX afín, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura MoE con 40 capas externas, expertos enrutados, expertos compartidos y shards PLE de n-gramas. La cuantización de Xylolabs aplica 6 bits afines con `group_size=64` a los expertos enrutados y a los shards PLE, 8 bits a `lm_head`, embeddings, atención y expertos compartidos, y 8 bits al `down_proj` de 18 de las 40 capas externas. La cabeza de decisión (`joint_head.safetensors`), el esquema `joint_schema_model.py`, el `vision_tower`, los routers y las normas permanecen en BF16 exacto del modelo original.

La evaluación se realizó en una GPU NVIDIA H200 SXM comparando contra el modelo BF16 de referencia (`Cloudflare/clef-2` @ `0fe0dd34811c`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Salida de decisiones estructuradas mediante la cabeza conjunta (`joint_head.safetensors`) y el esquema `joint_schema_model.py`.
- Procesamiento multimodal: el codificador de visión se mantiene en BF16 exacto.
- Soporte de tokenizador y procesador Qwen4 incluidos en el repositorio.
- Ejecución en Apple Silicon mediante `mlx-vlm`.
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni modo de razonamiento en la información disponible.

## Casos de uso

- Clasificación y decisión estructurada multimodal: usar la cabeza conjunta para emitir decisiones tipadas a partir de pares imagen-texto, aprovechando que la cabeza se mantiene en BF16 exacto.
- Inferencia local en Apple Silicon: desplegar el modelo en Macs con `mlx-vlm` para tareas de visión-lenguaje sin depender de GPUs NVIDIA, gracias a la reducción de 113,87 GB a 48,18 GB.
- Evaluación de fidelidad de cuantizaciones: servir como referencia para medir el impacto de la cuantización 6/8 bits frente al BF16 original en tareas de decisión y backbone.
- Procesamiento de documentos con imagen: extraer decisiones o etiquetas estructuradas de capturas, formularios o figuras combinando texto e imagen.
- Investigación en modelos MoE multimodales: analizar el comportamiento de expertos enrutados y shards PLE bajo cuantización afín de 6 bits.
- Prototipado de pipelines de decisión automatizada: integrar el modelo en flujos donde se requiere una salida estructurada validada por esquema, usando `joint_schema_model.py`.

## Benchmarks y rendimiento

Evaluación medida en NVIDIA H200 SXM frente al modelo BF16 de referencia (`Cloudflare/clef-2` @ `0fe0dd34811c`):

| Precisión | Tamaño | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (mixto 6/8 bits) | 48,18 GB | 0,0426 | 92,68 % | 114/114 (100,00 %) | 0,000397 | 0,00200 | 5/5 (100,00 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 48,2 GB; se requiere memoria unificada suficiente para cargar los pesos en Apple Silicon (del orden de 48 GB o más).
- GPU recomendadas: no aplica para MLX (orientado a Apple Silicon); la evaluación de fidelidad se realizó en NVIDIA H200 SXM.
- Compatibilidad con GPU de consumo: no disponible para CUDA; en Apple Silicon depende de la memoria unificada del equipo.
- Opciones de despliegue: `mlx-vlm` (`load_model("Xylolabs/clef-2-MLX-6bit")`), junto con `joint_head.safetensors`, `joint_head_config.json`, `joint_schema_model.py` y los archivos de tokenizador/procesador Qwen4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-MLX-6bit (este) | no disponible | no disponible | Backbone Top-1 92,68 %, Joint-Head Top-1 100 % | Apache 2.0 | Hugging Face, formato MLX |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una divergencia medible frente al BF16: KL media del backbone de 0,0426 y concordancia top-1 del 92,68 %.
- El modelo está orientado a MLX y Apple Silicon; no se documenta soporte para CUDA, vLLM, llama.cpp ni Ollama.
- No se especifican idiomas soportados ni longitud de contexto.
- No se documentan sesgos conocidos ni tasas de alucinación.
- La evaluación multimodal se limita a 5 preguntas, por lo que la evidencia es reducida.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Licencia Apache 2.0 con atribución en `NOTICE`; se debe conservar la atribución en usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-6bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/accuracy-by-size.csv
- Gráfica Mean KL: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfica Top-1: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/NOTICE
