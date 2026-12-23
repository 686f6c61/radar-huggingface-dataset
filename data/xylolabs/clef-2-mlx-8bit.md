# Xylolabs/clef-2-MLX-8bit

## Resumen

clef-2-MLX-8bit es una cuantización en 8 bits del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs en formato MLX affine (`mlx-vlm`) para su ejecución en Apple Silicon. El modelo base es un Mixture-of-Experts con arquitectura Qwen4 (según las etiquetas de la model card) orientado a tareas de imagen-texto-a-texto y a la toma de decisiones estructurada mediante una "decision head" específica (`joint_head`).

La cuantización reduce el tamaño del repositorio de 113,87 GB en BF16 a 62,12 GB, manteniendo en BF16 exacto el codificador visual, los routers, las normas, las proyecciones de atención y las proyecciones clave/valor de PLE, mientras que los expertos enrutados del MoE, los shards de n-gramas PLE, `linear_attn`, `shared_expert` y `lm_head` se cuantizan a 8 bits con `group_size=64`. Según las mediciones del autor en una GPU NVIDIA H200 SXM, la pérdida de fidelidad frente al modelo BF16 original es muy baja (KL media del backbone de 0,0385 y 93,14 % de acuerdo top-1).

Su relevancia radica en que permite ejecutar localmente en equipos Apple un modelo de más de 100 GB en BF16 con una degradación mínima y una licencia permisiva Apache 2.0, algo útil para desarrolladores que necesitan prototipar o desplegar modelos multimodales de decisión sin infraestructura de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`, familia Qwen4) con atención lineal (`linear_attn`), codificador visual y "decision head" (`joint_head`) |
| Parámetros totales | No disponible (el recuento de parámetros de la ficha de HF está sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit affine MLX (`group_size=64`) en expertos MoE, shards PLE, `linear_attn`, `shared_expert` y `lm_head`; BF16 exacto en `embed_tokens`, 10 capas `self_attn`, proyecciones hyper-connection, proyecciones clave/valor PLE, routers, normas, codificador visual y decision head |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con atribución en NOTICE, coincidente con Cloudflare/clef-2) |
| Formato de pesos | Safetensors (formato MLX affine), con `joint_head.safetensors` separado y un drafter MTP adicional (`model-mtp.safetensors`, 913 MB) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un modelo de mezcla de expertos (MoE) de la familia Qwen4 con capacidades multimodales (imagen-texto-a-texto). La cuantización de Xylolabs conserva en precisión BF16 original las partes más sensibles del modelo: el codificador visual (`vision_tower`), los routers del MoE, las normas, las 10 capas de auto-atención (`self_attn`), las proyecciones de hyper-connection, las proyecciones clave/valor de PLE y la decision head (`joint_head`). Solo los expertos enrutados, los shards de n-gramas PLE, `linear_attn`, `shared_expert` y `lm_head` se cuantizan a 8 bits con `group_size=64`.

La model card menciona además la incorporación (2026-12-20) de un drafter MTP en 8 bits (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*`), lo que sugiere soporte de decodificación especulativa mediante predicción multi-token. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto-a-texto (pipeline declarado `image-text-to-text`).
- Toma de decisiones estructurada mediante la decision head (`joint_head`), con un esquema definido en `joint_schema_model.py`.
- Razonamiento de múltiples pasos y soporte de agentes (implícito en el diseño de decision head y en el drafter MTP).
- Decodificación especulativa mediante el drafter MTP en 8 bits.
- Capacidades multilingües: no disponibles (no se indican idiomas soportados).
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local de modelos multimodales en Apple Silicon: gracias a la cuantización 8-bit MLX, un modelo de 113,87 GB en BF16 puede cargarse en un Mac con memoria unificada suficiente mediante `mlx-vlm`, permitiendo experimentar con el modelo sin GPU dedicada.
- Sistemas de decisión estructurada: la decision head (`joint_head`) con su esquema (`joint_schema_model.py`) permite generar salidas estructuradas y verificables, adecuada para enrutamiento, clasificación o selección entre opciones en pipelines automatizados.
- Análisis de imágenes con salida textual: el pipeline `image-text-to-text` y el codificador visual en BF16 exacto permiten tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útil para investigadores que quieran medir el impacto de distintas precisiones frente al modelo BF16 original.
- Inferencia acelerada con decodificación especulativa: el drafter MTP de 913 MB permite reducir la latencia en generación autoregresiva en entornos Apple Silicon.
- Integración en flujos de agentes con razonamiento multi-paso: el diseño MoE con expertos enrutados y la decision head facilitan tareas de planificación y selección de acciones en pipelines de agentes.

## Benchmarks y rendimiento

Mediciones del autor en una GPU NVIDIA H200 SXM frente al modelo BF16 original (`Cloudflare/clef-2` @ `0fe0dd34811c`):

| Precisión | Tamaño | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 preguntas) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 preguntas) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (con attn/embed en BF16) | 62,12 GB | 0,0385 | 93,14 % | 114/114 (100,00 %) | 0,000567 | 0,00207 | 5/5 (100,00 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 62,12 GB en 8 bits; se requiere memoria unificada o VRAM en torno a esa cifra más overhead de ejecución (no se especifica un valor exacto).
- GPU recomendadas: el autor midió la fidelidad en una NVIDIA H200 SXM, pero el formato MLX está orientado a Apple Silicon (memoria unificada de Mac con al menos ~64 GB para cargar el modelo completo).
- Compatibilidad con GPU de consumo: no disponible; el formato MLX no está pensado para GPUs NVIDIA/AMD de consumo.
- Opciones de despliegue: `mlx-vlm` (carga con `load_model("Xylolabs/clef-2-MLX-8bit")`) en Apple Silicon; no se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/clef-2-MLX-8bit | 62,12 GB (8-bit) | No disponible | Apache 2.0 | MLX safetensors | Cuantización 8-bit para Apple Silicon |
| Cloudflare/clef-2 (BF16) | 113,87 GB | No disponible | Apache 2.0 | Safetensors BF16 | Modelo base original, mayor precisión y tamaño |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una degradación medible frente al BF16 original (KL media del backbone de 0,0385 y 93,14 % de acuerdo top-1), aunque pequeña; para aplicaciones sensibles a la precisión conviene validar frente al modelo base.
- El formato MLX está restringido a Apple Silicon; no es directamente desplegable en GPUs NVIDIA ni en servidores Linux estándar sin conversión.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base.
- El recuento de parámetros de la ficha de Hugging Face está sin verificar y no debe usarse para inferir tamaño de pesos o VRAM.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución indicada en el archivo NOTICE.
- El modelo base es de Cloudflare y la cuantización de un tercero (Xylolabs); la responsabilidad sobre el comportamiento del modelo recae en el modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
