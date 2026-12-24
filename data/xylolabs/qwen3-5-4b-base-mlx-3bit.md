# Xylolabs/Qwen3.5-4B-Base-MLX-3bit

## Resumen

Qwen3.5-4B-Base-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs. Se trata de una conversión orientada a Apple Silicon que reduce el peso del modelo a 1,97 GB manteniendo la arquitectura híbrida Gated DeltaNet más atención dispersa del original, lo que permite ejecutar un modelo multimodal de 4.000 millones de parámetros en equipos con memoria unificada limitada.

El modelo hereda del base la naturaleza de modelo preentrenado (no instruido) con capacidades de visión y lenguaje, y añade una cuantización mixta por capas: 3 bits en las proyecciones de atención y MLP, 4 bits en embeddings, 8 bits en las proyecciones `in_proj_a` e `in_proj_b` de la atención lineal, y BF16/FP32 en normalizaciones y parámetros de GatedDeltaNet. El repositorio incluye además un drafter MTP de 8 bits para decodificación especulativa en oMLX.

Su relevancia actual radica en que demuestra que un modelo multimodal moderno de 4B puede caber en menos de 2 GB con una degradación controlada (KL de 0,11 frente a la referencia BF16 en WikiText-2), lo que abre la puerta a inferencia local en Macs con 8-16 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + atención dispersa (Mixture-of-Experts según el base) |
| Parametros totales | 4B (según model card del base; recuento sin verificar en el repo cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MLX (mixta: 3/4/8-bit affine por grupo de capas, group_size 64 y 128) |
| Idiomas soportados | no disponible (el base declara 201 idiomas y dialectos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), más `model-mtp.safetensors` de 140 MB |

## Arquitectura y entrenamiento

La cuantización parte de Qwen/Qwen3.5-4B-Base (commit `1001bb4d826a`), un modelo preentrenado y postentrenado con arquitectura híbrida: Gated Delta Networks combinadas con atención dispersa y Mixture-of-Experts disperso, según la model card del base. El modelo original incorpora un codificador de visión con fusión temprana de tokens multimodales y fue entrenado con RL escalado en entornos de millones de agentes. No se detallan el número de tokens de entrenamiento ni la composición del dataset en la información disponible.

La cuantización emplea OBS/GPTQ en MLX con un mapa de precisión por capas: `embed_tokens` (con `lm_head` atado) a 4 bits affine con group_size 128; `in_proj_a` e `in_proj_b` de la atención lineal a 8 bits con group_size 64; el resto de proyecciones de atención (`self_attn.*`, `in_proj_qkv`, `in_proj_z`, `out_proj`) a 3 bits con group_size 64; y las proyecciones MLP (`gate`, `up`, `down`) a 3 bits con group_size 128. Los pesos de normalización y los parámetros específicos de GatedDeltaNet (`A_log`, `dt_bias`, `conv1d`) se mantienen en BF16/FP32. El repositorio añade un drafter MTP de 8 bits (29 tensores `language_model.mtp.*`) para decodificación especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generación de texto y modelado de lenguaje causal (modelo base, no instruido).
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con codificador de visión integrado.
- Razonamiento, código, matemáticas y comprensión visual heredados del base Qwen3.5, aunque el ajuste de instrucciones no está incluido.
- Soporte de plantilla de chat mediante tokens de control (`<|im_start|>`, `<|im_end|>`) pensados para PEFT/LoRA eficiente.
- Capacidad multilingüe amplia (el base declara 201 idiomas y dialectos).
- Decodificación especulativa mediante el drafter MTP incluido en el repo.
- No se documenta soporte explícito de tool calling ni de agentes en esta cuantización; el base lo menciona a nivel de benchmarks pero no hay detalles verificables aquí.

## Casos de uso

- Fine-tuning con LoRA en Apple Silicon: el modelo base con tokens de control permite ajustar adaptadores PEFT sin reentrenar embeddings, y la cuantización de 3 bits reduce el requisito de memoria para experimentos de ajuste en Macs de 16 GB.
- Experimentos de aprendizaje en contexto (in-context learning): su tamaño reducido permite cargar muchos ejemplos en el prompt y evaluar capacidades de few-shot en tareas de clasificación o extracción.
- Investigación sobre cuantización extrema: el repo publica métricas KL y top-1 frente a BF16, lo que lo convierte en una referencia útil para estudiar el impacto de 3 bits en modelos multimodales.
- Prototipado de pipelines visión-lenguaje en local: descripción de imágenes, VQA básica o generación condicionada por imagen en entornos de desarrollo sin GPU dedicada.
- Evaluación de decodificación especulativa: el drafter MTP incluido permite medir aceleraciones de throughput en oMLX frente a decodificación greedy estándar.
- Despliegue en dispositivos con memoria unificada limitada: 1,97 GB de pesos permiten ejecutar el modelo junto a otras aplicaciones en un Mac de 8 GB.
- Base para destilación o generación de datos sintéticos en investigación: al ser un modelo preentrenado, puede usarse para muestrear texto y filtrar después.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a la referencia PyTorch BF16 (evaluada en fp16), medidas en WikiText-2 (`80x512`) y prosa reservada (`40x512`), con decodificación greedy en `mlx-lm` (BF16 = 7/7 en la comprobación de respuestas):

| Cuantización | Tamaño (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,973 | 0,110838 | 82,93% | 0,118319 | 82,63% | 6/7 |
| Xylolabs MLX 4-bit | 2,508 | 0,033138 | 89,56% | 0,035189 | 89,90% | 7/7 |
| Xylolabs MLX 6-bit | 3,559 | 0,002718 | 96,88% | 0,002808 | 96,92% | 7/7 |
| Xylolabs MLX 8-bit | 4,610 | 0,000744 | 97,96% | 0,000733 | 98,17% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2 GB para los pesos en 3 bits; con overhead de KV cache y runtime, entre 3 y 4 GB en la práctica.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en adelante) con memoria unificada de 8 GB o superior; el formato MLX no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; no aplica a GPUs NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa, y el Model Zoo de Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-3bit | 4B (sin verificar) | no disponible | MLX safetensors, 3-bit | apache-2.0 | Hugging Face, 348 descargas |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4B (sin verificar) | no disponible | MLX safetensors, 4-bit | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4B (sin verificar) | no disponible | MLX safetensors, 8-bit | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Transformers safetensors | apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un base preentrenado, no instruido: no sigue instrucciones de forma fiable sin ajuste o plantilla de chat adecuada.
- La cuantización a 3 bits implica una degradación medible: KL de 0,11 y top-1 del 82,93% frente a BF16, con 6/7 en la comprobación de respuestas (frente a 7/7 en 4, 6 y 8 bits).
- Riesgo de alucinación presente como en cualquier modelo base; no se ha aplicado alineación específica en esta cuantización.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución y avisos, pero conviene revisar los términos del modelo base Qwen3.5-4B-Base.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es directamente compatible con vLLM, TGI ni llama.cpp.
- El recuento de parámetros no está verificado en el repo cuantizado; el tamaño real de pesos debe inferirse del repo (2,0 GB), no del campo de parámetros.
- No se documentan sesgos específicos, longitud de contexto ni idiomas soportados en esta ficha; los datos de idiomas provienen del base y no están verificados para la versión cuantizada.
- El drafter MTP requiere oMLX >= 0.8.6rc1 y está pensado solo para decodificación especulativa; su uso fuera de ese runtime no está soportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-3bit/blob/main/BENCHMARKS.md
