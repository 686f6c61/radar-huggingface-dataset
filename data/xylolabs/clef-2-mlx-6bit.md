# Xylolabs/clef-2-MLX-6bit

## Resumen

clef-2-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Cloudflare/clef-2, un modelo de decisión multimodal de arquitectura MoE (etiquetada como qwen4_moe) desarrollado originalmente por Cloudflare y adaptado por Xylolabs para su ejecución en Apple Silicon mediante la librería mlx-vlm. El modelo original en BF16 ocupa 113,87 GB y esta versión lo reduce a 48,18 GB manteniendo en precisión exacta el cabezal de decisión, el codificador visual, los routers y las capas de normalización.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware Apple con memoria unificada, algo inviable con los pesos originales en BF16. La cuantización es mixta: los expertos enrutados usan 6 bits con group_size=64 (y 8 bits en down_proj en 18 de las 40 capas externas), mientras que lm_head, embeddings, atención y expertos compartidos usan 8 bits. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiquetada qwen4_moe), multimodal image-text-to-text |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (group_size=64) en expertos enrutados y shards PLE n-gram; 8-bit (group_size=64) en lm_head, embeddings, atencion, expertos compartidos y down_proj de 18/40 capas; BF16 exacto en cabezal de decision, vision_tower, routers y norms |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx / mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un modelo de decisión multimodal con arquitectura MoE de tipo qwen4_moe. Incluye un vision_tower para procesar imágenes, un cabezal de decisión (joint_head.safetensors) con su propio esquema (joint_schema_model.py), routers para el enrutamiento de expertos, shards PLE n-gram y un tokenizador/procesador Qwen4. La cuantización de Xylolabs preserva en BF16 exacto el cabezal de decisión, el codificador visual, los routers y las normas, y aplica cuantización affine de 6 y 8 bits al resto de componentes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta cuantización no detalla innovaciones de entrenamiento, únicamente el esquema de cuantización y los resultados de evaluación frente al BF16 upstream (commit 0fe0dd34811c).

## Capacidades

- Procesamiento multimodal image-text-to-text: el modelo recibe imágenes y texto y produce decisiones o respuestas estructuradas.
- Modelo de decisión: incluye un cabezal de decisión específico (joint_head) con esquema propio, orientado a tareas de decisión.
- Enrutamiento MoE con expertos compartidos y expertos enrutados.
- Shards PLE n-gram para representaciones de n-gramas.
- Ejecución en Apple Silicon mediante mlx-vlm.
- No se dispone de información sobre soporte de tool calling, agentes, modo thinking, audio ni capacidades multilingües específicas.

## Casos de uso

- Clasificación y decisión multimodal en local: el modelo puede evaluar pares imagen-texto y emitir decisiones estructuradas mediante el joint_head, adecuado para entornos donde los datos no deben salir del dispositivo Apple.
- Automatización de revisiones visuales: dado su pipeline image-text-to-text, puede usarse para inspeccionar imágenes y producir etiquetas o decisiones de aprobación/rechazo en flujos internos.
- Prototipado en Apple Silicon: permite experimentar con un modelo MoE multimodal de gran tamaño sin GPU NVIDIA, gracias a la reducción de 113,87 GB a 48,18 GB.
- Evaluación de cuantizaciones: útil como referencia para comparar el impacto de la cuantización 6/8 bits frente al BF16 upstream en tareas de decisión (Top-1 del joint-head del 100% en 114 preguntas).
- Investigación en modelos de decisión: el esquema joint_schema_model.py y el cabezal en BF16 exacto facilitan estudiar el comportamiento del cabezal de decisión sin degradación por cuantización.
- Despliegue en estaciones de trabajo con memoria unificada: para equipos Mac con memoria suficiente (el repo pesa 48,2 GB) que necesiten inferencia multimodal local.

## Benchmarks y rendimiento

Evaluación medida en una GPU NVIDIA H200 SXM frente al modelo BF16 upstream (Cloudflare/clef-2 @ 0fe0dd34811c):

| Precision | Tamano | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (mixto 6/8-bit) | 48,18 GB | 0,0426 | 92,68% | 114/114 (100,00%) | 0,000397 | 0,00200 | 5/5 (100,00%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamano del repositorio: 48,2 GB, por lo que la inferencia requiere al menos esa cantidad de memoria unificada o VRAM.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (la model card indica ejecución en Apple Silicon con mlx-vlm).
- No se dispone de estimaciones de VRAM para GPU NVIDIA en esta cuantización; la evaluación se realizó en H200 SXM pero no se indica el requisito de inferencia en esa plataforma.
- Opciones de despliegue: mlx-vlm (load_model("Xylolabs/clef-2-MLX-6bit")) junto con joint_head.safetensors, joint_head_config.json, joint_schema_model.py y los ficheros del tokenizador/procesador Qwen4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Xylolabs/clef-2-MLX-6bit | 48,18 GB | no disponible | apache-2.0 | safetensors MLX | Cuantización 6/8-bit del base |
| Cloudflare/clef-2 (BF16) | 113,87 GB | no disponible | apache-2.0 | safetensors | Modelo base upstream |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información de alternativas en la búsqueda |

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: Backbone Mean KL de 0,0426 y Backbone Top-1 del 92,68% frente al BF16, aunque el joint-head y la evaluación multimodal mantienen el 100%.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo está orientado a Apple Silicon y la librería mlx; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0 con atribución (NOTICE); permite uso comercial, pero debe respetarse la atribución a Cloudflare y Xylolabs.
- El número de descargas y likes es muy bajo (1 descarga, 0 likes), lo que sugiere poca validación comunitaria.
- El modelo es un modelo de decisión con esquema propio (joint_schema_model.py); su uso fuera de ese esquema puede requerir adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-6bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/NOTICE
