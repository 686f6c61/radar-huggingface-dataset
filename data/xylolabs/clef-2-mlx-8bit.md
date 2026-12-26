# Xylolabs/clef-2-MLX-8bit

## Resumen

clef-2-MLX-8bit es una cuantización de 8 bits en formato MLX affine del modelo Cloudflare/clef-2, un modelo multimodal de tipo image-text-to-text con arquitectura MoE (etiquetada como qwen4_moe) y un cabezal de decisión específico (decision-model) pensado para tareas de decisión estructurada. Lo publica Xylolabs y reduce el peso del modelo original de 113,87 GB en BF16 a 62,12 GB manteniendo en BF16 exacto el cabezal de decisión, el codificador de visión, los routers, las normas, los embeddings y las diez capas de self-attention.

El modelo está orientado a entornos Apple Silicon mediante la librería MLX y mlx-vlm, aunque el autor indica que la versión de 3 bits se ha ejecutado también sobre una GPU NVIDIA H200 con la build CUDA de MLX. La evaluación publicada frente al BF16 original muestra una degradación muy baja: KL medio del backbone de 0,0385, coincidencia top-1 del 93,14 % en el backbone y 114/114 en el cabezal conjunto.

Es relevante ahora porque demuestra que una cuantización selectiva (8 bits solo en expertos enrutados, shards PLE, linear_attn, shared_expert y lm_head, con atención y embeddings intactos) permite servir un modelo MoE multimodal de gran tamaño en hardware de consumo o en una sola GPU de gama alta sin perder fidelidad en la cabeza de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe) con linear_attn, shared_expert, PLE n-gram y hyper-connections; incluye vision_tower y cabezal de decisión (joint_head) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits affine MLX (group_size=64) en expertos enrutados, shards PLE, linear_attn, shared_expert y lm_head; BF16 exacto en embed_tokens, 10 capas self_attn, proyecciones hyper-connection, proyecciones clave/valor PLE, routers, normas, vision_tower y joint_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribución en NOTICE) |
| Formato de pesos | safetensors (MLX); repo de 62,1 GB; incluye model-mtp.safetensors de 913 MB para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef-2, un transformer de mezcla de expertos con atención lineal (linear_attn) en parte de las capas, expertos compartidos (shared_expert), representaciones PLE basadas en n-gramas y proyecciones de hyper-connection. Diez capas mantienen self-attention clásica y se conservan en BF16 en esta cuantización. Además del backbone de lenguaje, incorpora un codificador de visión (vision_tower) para entrada image-text-to-text y un cabezal de decisión (joint_head.safetensors, junto con joint_schema_model.py) que produce salidas estructuradas de decisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La cuantización de Xylolabs aplica 8 bits affine con group_size=64 únicamente a los módulos de mayor coste (expertos enrutados, shards PLE, linear_attn, shared_expert, lm_head) y deja en BF16 exacto todo lo sensible a la precisión: embeddings, atención, routers, normas, torre de visión y cabezal de decisión. El repo añade un drafter MTP (oMLX) de 913 MB con 76 tensores mtp.* para decodificación especulativa, añadido el 20 de diciembre de 2026.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Clasificación y decisión estructurada mediante el cabezal conjunto (joint_head) y su esquema (joint_schema_model.py).
- Procesamiento de imágenes a través del vision_tower conservado en BF16.
- Soporte de decodificación especulativa con el drafter MTP incluido en el repositorio.
- Ejecución en Apple Silicon vía MLX y mlx-vlm; también en CUDA con la build MLX (probado en H200 con la variante de 3 bits).
- Capacidades multilingües: no disponible.
- Tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Decisión estructurada sobre entradas multimodales: el cabezal conjunto permite mapear imagen y texto a una decisión con esquema fijo, útil en moderación de contenido o enrutado de tickets con adjuntos; el cabezal se mantiene en BF16 exacto, por lo que la fidelidad de decisión es del 100 % top-1 en las 114 preguntas evaluadas.
- Inferencia local en Mac con Apple Silicon: al estar en formato MLX affine de 8 bits (62,12 GB), el modelo se puede cargar con mlx-vlm en equipos con memoria unificada amplia (Mac Studio de 96 GB o superior), algo inviable con el BF16 de 113,87 GB.
- Servicio en una sola GPU de gama alta: con la build CUDA de MLX el modelo cabe en una H200 (141 GB HBM3e) y, presumiblemente, en A100/H100 de 80 GB si se combina con cuantizaciones menores del mismo repo (el autor cita la variante de 3 bits en H200).
- Extracción de información de documentos con imagen: el pipeline image-text-to-text con vision_tower en BF16 permite transcribir y estructurar contenido de capturas o formularios escaneados.
- Evaluación comparativa de cuantizaciones: el repositorio publica BENCHMARKS.md y accuracy-by-size.csv con KL medio, top-1 y brecha de probabilidad, útiles como referencia metodológica para validar cuantizaciones propias.
- Prototipado de agentes con decodificación especulativa: el drafter MTP permite reducir latencia en generaciones largas antes de integrar el modelo en un pipeline mayor.

## Benchmarks y rendimiento

Medido en una NVIDIA H200 SXM frente al modelo BF16 original (Cloudflare/clef-2 @ 0fe0dd34811c):

| Precisión | Tamaño | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (con attn/embed BF16) | 62,12 GB | 0,0385 | 93,14 % | 114/114 (100,00 %) | 0,000567 | 0,00207 | 5/5 (100,00 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad frente al modelo original, no de capacidad absoluta.

## Requisitos de hardware

- VRAM estimada: unos 62,12 GB de pesos en 8 bits; en la práctica se necesita algo más para caché KV y activaciones, por lo que se recomienda memoria unificada o VRAM de 80 GB o superior.
- GPUs recomendadas: NVIDIA H200 (validado con la variante de 3 bits en MLX CUDA 0.33.0); H100/A100 de 80 GB como mínimo probable; no hay datos publicados de consumo en RTX 4090, que con 24 GB no puede cargar el modelo completo.
- Apple Silicon: viable en Mac Studio con 96 GB o más de memoria unificada; un MacBook Pro de 64 GB queda muy justo.
- Despliegue: mlx-vlm 0.8.6 (comando `python -m mlx_vlm.generate --trust-remote-code`), build CUDA de MLX 0.33.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requiere `--trust-remote-code` para ejecutar processing_qwen4.py y tokenization_qwen4.py del repositorio.
- Latencia y throughput: no disponibles; el drafter MTP de 913 MB está pensado para reducir latencia mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/clef-2-MLX-8bit | 62,12 GB (8 bits) | no disponible | KL 0,0385, top-1 93,14 % frente a BF16 | Apache 2.0 | Hugging Face, MLX |
| Cloudflare/clef-2 (BF16) | 113,87 GB | no disponible | Referencia | Apache 2.0 | Hugging Face |
| Variante 3 bits de Xylolabs (mismo repo) | no disponible (menor que 8 bits) | no disponible | Inferior al 8 bits, ejecutada en H200 | Apache 2.0 | Hugging Face, MLX |
| Otros MoE multimodales comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización solo cubre partes del modelo: los expertos enrutados y el lm_head están en 8 bits, lo que introduce una pérdida no nula (KL medio de 0,0385 en el backbone).
- Los benchmarks publicados miden fidelidad frente al original, no capacidad en tareas estándar; el rendimiento absoluto del modelo no está documentado en la información disponible.
- Los idiomas soportados no están indicados, por lo que conviene verificar el comportamiento en castellano antes de producción.
- No hay documentación sobre sesgos, riesgo de alucinación ni comportamiento fuera de dominio.
- Requiere `--trust-remote-code`, lo que implica ejecutar código Python del repositorio; conviene auditar processing_qwen4.py y tokenization_qwen4.py.
- La ejecución por defecto con mlx_vlm.generate no usa el cabezal de decisión; para tareas de decisión hay que cargar joint_head.safetensors y joint_schema_model.py explícitamente.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución indicada en NOTICE.
- El tamaño de 62 GB excluye su uso en GPUs de consumo de 24 GB como la RTX 4090.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/clef-2-MLX-8bit/blob/main/NOTICE
