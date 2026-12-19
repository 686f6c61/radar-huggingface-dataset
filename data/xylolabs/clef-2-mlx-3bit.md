# Xylolabs/clef-2-MLX-3bit

## Resumen

clef-2-MLX-3bit es una cuantización de 3 bits en formato MLX affine del modelo Cloudflare/clef-2, un modelo multimodal image-text-to-text con arquitectura MoE (etiquetada como `qwen4_moe` en los tags) y un cabezal de decisión específico (`joint_head`). Lo publica el usuario Xylolabs y el modelo base es Cloudflare/clef-2, del que hereda la licencia Apache 2.0. El repositorio ocupa 30,6 GB, frente a los 113,87 GB en BF16 del modelo original, lo que supone una reducción de aproximadamente 3,7x.

La cuantización es mixta: los expertos enrutados del MoE usan 3 bits affine con `group_size=64` (con `down_proj` en 4 bits en 24 de las 40 capas externas), los shards PLE de n-gramas usan 4 bits, y `lm_head`, embeddings, atención y expertos compartidos usan 8 bits. El cabezal de decisión (`joint_head.safetensors`), el `joint_schema_model.py`, el `vision_tower`, los routers y las normas se mantienen en BF16 exacto del modelo original. Está pensado para ejecutarse en Apple Silicon mediante `mlx-vlm`.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware Apple con memoria unificada, manteniendo una fidelidad alta frente al BF16 original según las métricas publicadas por el autor (86,06% de Top-1 en el backbone y 100% en el cabezal de decisión sobre 114 preguntas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), multimodal image-text-to-text con vision tower y cabezal de decisión (`joint_head`) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits affine (`group_size=64`) en expertos enrutados; 4 bits en `down_proj` de 24 de 40 capas externas y en shards PLE n-gram; 8 bits en `lm_head`, embeddings, atención y expertos compartidos; BF16 exacto en cabezal de decisión, vision tower, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribución en NOTICE, coincidente con Cloudflare/clef-2) |
| Formato de pesos | MLX safetensors (formato affine de `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un transformer MoE multimodal con torre de visión y un cabezal de decisión adicional (`joint_head`) integrado mediante `joint_schema_model.py`. La cuantización de Xylolabs preserva en BF16 exacto precisamente los componentes sensibles a la precisión: el cabezal de decisión, el vision tower, los routers de enrutamiento de expertos y las capas de normalización. Los expertos enrutados, que concentran la mayor parte de los parámetros, se comprimen a 3 bits con cuantización affine por grupos de 64, con una excepción de 4 bits en las proyecciones `down_proj` de 24 de las 40 capas externas. Los shards PLE de n-gramas se cuantizan a 4 bits y los componentes de mayor impacto en la salida (`lm_head`, embeddings, atención y expertos compartidos) se mantienen a 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La evaluación publicada por el autor se realizó en una GPU NVIDIA H200 SXM comparando la cuantización frente al BF16 original (commit `0fe0dd34811c`), con métricas de divergencia KL y acuerdo Top-1 en el backbone, el cabezal de decisión y tareas multimodales.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Razonamiento con cabezal de decisión dedicado (`joint_head`), evaluado con 114 preguntas y 100% de acuerdo Top-1 frente al BF16.
- Procesamiento de imágenes mediante el vision tower mantenido en BF16 exacto.
- Capacidades de decisión estructurada mediante `joint_schema_model.py` y `joint_head_config.json`.
- Soporte de tokenizador y procesador Qwen4 incluidos en el repositorio.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia multimodal local en Apple Silicon: cargando el modelo con `mlx-vlm` (`load_model("Xylolabs/clef-2-MLX-3bit")`) se pueden procesar pares imagen-texto en un Mac con memoria unificada suficiente, aprovechando la reducción de 113,87 GB a 30,58 GB.
- Clasificación y decisión estructurada: el cabezal de decisión en BF16 exacto permite usar el modelo para tareas de decisión con esquema definido (`joint_schema_model.py`), manteniendo el 100% de acuerdo Top-1 con el modelo original en las 114 preguntas evaluadas.
- Prototipado de pipelines VLM en investigación: al estar cuantizado a 3 bits con métricas de fidelidad publicadas (KL media de 0,1724 en el backbone), es adecuado para experimentar con modelos MoE multimodales sin requerir hardware de datacenter.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles como referencia para estudiar el impacto de la cuantización mixta 3/4/8 bits en modelos MoE.
- Aplicaciones de visión y lenguaje en entornos con memoria limitada: el vision tower en BF16 y los componentes de salida en 8 bits preservan calidad en la entrada visual y la generación, mientras los expertos comprimidos reducen el peso total.
- Despliegue en estaciones de trabajo Mac para demos y pruebas de concepto: la librería `mlx` y el formato affine de `mlx-vlm` simplifican la carga sin necesidad de conversión adicional.

## Benchmarks y rendimiento

Evaluación publicada por el autor en NVIDIA H200 SXM frente a Cloudflare/clef-2 BF16 (commit `0fe0dd34811c`):

| Precisión | Tamaño | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (mixto 3/4/8 bits) | 30,58 GB | 0,1724 | 86,06% | 114/114 (100,00%) | 0,000708 | 0,00244 | 5/5 (100,00%) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 30,58 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de ejecución (KV cache y buffers de activación).
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (la librería es `mlx` y la carga se realiza con `mlx-vlm`); no está pensado para GPUs NVIDIA en inferencia, aunque la evaluación se hizo en H200 SXM.
- GPU consumer: no disponible para CUDA; en Apple Silicon, requiere un Mac con al menos ~32 GB de memoria unificada como mínimo teórico, y se recomienda más para margen de contexto y activaciones.
- Opciones de despliegue: `mlx-vlm` (`load_model("Xylolabs/clef-2-MLX-3bit")`) junto con `joint_head.safetensors`, `joint_head_config.json`, `joint_schema_model.py` y los ficheros del tokenizador/procesador Qwen4 incluidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-MLX-3bit (este) | no disponible (repo 30,58 GB) | no disponible | Backbone Top-1 86,06%; Joint-Head 100% (114 Qs) | Apache 2.0 | Hugging Face, formato MLX |
| Cloudflare/clef-2 (BF16) | no disponible (repo 113,87 GB) | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de clef-2 | no disponible | no disponible | El repo incluye `accuracy-by-size.csv` con comparativas por tamaño | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce divergencia respecto al BF16: la KL media del backbone es 0,1724 y el Top-1 baja al 86,06%, por lo que tareas sensibles a la precisión del backbone pueden degradarse.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- El modelo está empaquetado para `mlx`/`mlx-vlm` (Apple Silicon); no es directamente ejecutable en vLLM, llama.cpp, Ollama o TGI sin conversión.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La evaluación multimodal se limita a 5 preguntas, una muestra demasiado pequeña para conclusiones robustas.
- Licencia Apache 2.0 con obligación de atribución (NOTICE); verificar los términos del modelo base Cloudflare/clef-2 para uso comercial.
- El modelo base incluye un cabezal de decisión con esquema propio (`joint_schema_model.py`); su uso fuera de ese esquema no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-3bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/clef-2-MLX-3bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/clef-2-MLX-3bit/blob/main/accuracy-by-size.csv
