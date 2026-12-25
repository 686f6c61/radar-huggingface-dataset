# SUSSYEATING/Show-o2-1.5B-ConvRot

## Resumen

Show-o2-1.5B-ConvRot es una recopilación de checkpoints cuantizados del modelo multimodal any-to-any showlab/show-o2-1.5B, publicada por el usuario SUSSYEATING en Hugging Face. El modelo base es un sistema unificado de 1.500 millones de parámetros que combina un backbone de lenguaje Qwen2.5-1.5B-Instruct con una cabeza de difusión derivada de Wan2.1, capaz de generar imágenes (flow-matching a 432×432), comprender imágenes y texto en inglés y chino, y generar texto, todo dentro de un único conjunto de pesos.

La aportación específica de esta ficha es la cuantización ConvRot en tres niveles —INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`)— aplicada de forma uniforme a las 276 capas lineales del transformer (196 lineales del backbone Qwen2.5 y 80 de la cabeza de difusión), sin capas mixtas de respaldo. Cada checkpoint se distribuye como un único archivo `.safetensors` compatible con ComfyUI mediante el nodo personalizado `ComfyUI-Show-o` o con Python mediante `showo2_convrot.py` y los kernels CUDA de `comfy-kitchen`.

Es relevante ahora porque demuestra que un modelo multimodal any-to-any de 1.5B puede ejecutarse íntegramente en una GPU de consumo de 12 GB (RTX 5070) con VRAM pico de 4,58 GB en INT4, manteniendo una fidelidad de salida de texto del 94,46–97,97% respecto al baseline BF16 y una similitud de imagen SSIM de 0,84–0,92, lo que facilita el despliegue local de pipelines de difusión y VQA sin infraestructura de datacenter.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any: backbone transformer Qwen2.5-1.5B-Instruct (196 capas lineales) + cabeza de difusión flow-matching derivada de Wan2.1 (80 capas lineales) |
| Parametros totales | 1,5B (modelo base showlab/show-o2-1.5B); 276 capas lineales cuantizadas en el transformer |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), ConvRot; embeddings, capas de normalización, encoders visuales, proyecciones y cabeza de salida sin cuantizar |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivo único, difusión single-file); requiere `Wan2.1_VAE.pth`, tokenizer/config Qwen2.5-1.5B-Instruct y config SigLIP so400m-patch14-384 |

## Arquitectura y entrenamiento

El modelo base Show-o2-1.5B emplea una arquitectura unificada que fusiona un LLM Qwen2.5-1.5B-Instruct con una cabeza de difusión inspirada en Wan2.1, usando flow matching para la generación de imágenes. El backbone procesa tokens de texto y tokens visuales de forma conjunta; a la salida, la cabeza de difusión predice los vectores de flujo para sintetizar la imagen en una rejilla latente de 27×27 (resolución nativa 432×432 con `do_shift=False` y `time_shifting_factor=3.0`). El modelo integra además un encoder visual semántico basado en `google/siglip-so400m-patch14-384` para las tareas de comprensión de imagen.

La cuantización ConvRot aplicada en esta publicación transforma las 276 capas lineales a un ancho de bit único por tier, con rotación de canales para reducir el error de cuantización. Los embeddings con `lm_head` atado, las normalizaciones, los encoders visuales semánticos, las proyecciones y la cabeza de salida final permanecen en BF16. No se proporciona información sobre el conjunto de datos de entrenamiento del modelo base, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva (EN/ZH) con el backbone Qwen2.5-1.5B.
- Generación de imagen a texto mediante flow matching a 432×432 con 50 pasos Euler y CFG 7.5.
- Comprensión multimodal imagen-texto (VQA) con caché KV, bilingüe inglés/chino.
- Generación de texto condicionada por imagen.
- Capacidades any-to-any dentro de un único checkpoint (T2I, VQA, LM).
- Integración con ComfyUI mediante los nodos `Showo2T2I` y `Showo2Understanding`.
- Ejecución mediante Python con `showo2_convrot.py` y kernels CUDA `comfy-kitchen`.
- No se documenta soporte de tool calling, function calling, agentes ni modo "thinking".

## Casos de uso

- Generación de ilustraciones locales en 432×432: usar `pipe.generate_image` o el nodo `Showo2T2I` en ComfyUI para crear imágenes a partir de prompts descriptivos en inglés o chino, aprovechando el checkpoint INT8 para mejores métricas de fidelidad (SSIM 0,9224) o INT4 para menor VRAM (4,58 GB pico).
- VQA sobre captures en aplicaciones de accesibilidad: el nodo `Showo2Understanding` responde preguntas en inglés y chino sobre una imagen con caché KV, lo que permite crear asistentes que describan el contenido visual de una pantalla o fotografía en tiempo real.
- Prototipado de pipelines de difusión en entornos con GPU de consumo: con 4,58 GB de VRAM pico en INT4 y 7,79 s por imagen en RTX 5070, caben despliegues de demostración en estaciones de trabajo con 8–12 GB.
- Subtitulado automático de imágenes en catalogos bilingües: usar la tarea MMU con prompts en inglés y chino para etiquetar imágenes de un dataset o catálogo comercial antes de entrenar clasificadores propios.
- Generación de texto y descripciones en aplicaciones editoriales: el backbone Qwen2.5-1.5B mantiene un 97,83% de acuerdo Top-1 con el BF16 en INT8, suficiente para redactar descripciones, resumir o completar prompts almacenados.
- Evaluación de técnicas de cuantización: el paquete de métricas JSON (`metrics/showo2_1_5b_eval_report.json`) y los scripts incluidos sirven para comparar SSIM, PSNR, LPIPS y KL entre tiers en nuevas GPUs o variantes.
- Integración en flujos de ComfyUI existentes: el nodo personalizado se registra bajo la categoría Show-o tras copiar la carpeta `ComfyUI-Show-o/` en `custom_nodes`, lo que permite encadenar generación y comprensión en un mismo grafo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre NVIDIA RTX 5070 de 12 GB, generación T2I a 432×432 con 50 pasos Euler, frente al baseline BF16:

| Tier | VRAM pico | Tiempo/imagen | T2I Cos | T2I SSIM | T2I PSNR | T2I LPIPS |
|---|---|---|---|---|---|---|
| BF16 Baseline | 7,66 GB | 10,73 s | referencia | referencia | referencia | referencia |
| INT8 ConvRot | 5,58 GB | 7,53 s (1,42×) | 0,9921 | 0,9224 | 28,81 dB | 0,0338 |
| INT6 ConvRot | 5,13 GB | 7,83 s (1,37×) | 0,9919 | 0,9177 | 27,22 dB | 0,0354 |
| INT4 ConvRot | 4,58 GB | 7,79 s (1,38×) | 0,9795 | 0,8418 | 21,68 dB | 0,0908 |

Resultados de comprensión multimodal (MMU) y lenguaje (LM) en inglés y chino frente a BF16:

| Tier | MMU KL | MMU Top-1 Agreement | LM KL | LM Top-1 Agreement |
|---|---|---|---|---|
| INT8 ConvRot | 0,00132 | 97,86% | 0,00148 | 97,83% |
| INT6 ConvRot | 0,00229 | 97,97% | 0,00331 | 97,29% |
| INT4 ConvRot | 0,01338 | 94,46% | 0,02493 | 95,62% |

Tamaño de archivo de cada checkpoint (baseline BF16: 5,66 GB):

| Tier | Archivo | Tamaño | Reducción | Formato |
|---|---|---|---|---|
| INT8 | show-o2-1.5B-int8-convrot.safetensors | 3,50 GB | -38,3% | int8_tensorwise (276/276) |
| INT6 | show-o2-1.5B-int6-convrot.safetensors | 3,09 GB | -45,4% | w6a8_int8 (276/276) |
| INT4 | show-o2-1.5B-int4-convrot.safetensors | 2,55 GB | -55,0% | asym_w4a8_int8 (276/276) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (T2I 432×432, según la model card): 5,58 GB en INT8, 5,13 GB en INT6, 4,58 GB en INT4 y 7,66 GB en BF16.
- GPU recomendadas: NVIDIA RTX 5070 de 12 GB es la plataforma de referencia; cualquier GPU con 8 GB o más debería acomodar los tiers INT, y 12 GB o más para BF16.
- Cabe en GPU de consumo: sí, en toda la gama RTX 30/40/50 con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4070, RTX 5070).
- Opciones de despliegue: ComfyUI con el nodo personalizado `ComfyUI-Show-o`; Python directo con `showo2_convrot.py`; requisitos `comfy-kitchen`, `transformers`, `safetensors`, `timm`, `einops`, `huggingface_hub`. No se documenta soporte para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 7,53 s/imagen en INT8, 7,83 s/imagen en INT6 y 7,79 s/imagen en INT4 en RTX 5070 a 50 pasos Euler y 432×432; aproximadamente 1,37–1,42× más rápido que el baseline BF16.
- Dependencias adicionales descargadas automáticamente la primera vez: `Wan2.1_VAE.pth` (Wan-AI/Wan2.1-T2V-1.3B), tokenizer/config de Qwen/Qwen2.5-1.5B-Instruct y config de google/siglip-so400m-patch14-384.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| showlab/show-o2-1.5B (BF16) | 1,5B | no disponible | any-to-any: T2I, MMU, LM (EN/ZH) | Apache 2.0 | Hugging Face (modelo base) |
| SUSSYEATING/Show-o2-1.5B-ConvRot (INT8/INT6/INT4) | 1,5B | no disponible | any-to-any: T2I, MMU, LM (EN/ZH) | Apache 2.0 | Hugging Face (este modelo) |
| show-o2-1.5B-HQ | 1,5B (mencionado) | no disponible | T2I 512×512 / 1024×1024 | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría (por ejemplo, otros any-to-any de 1–2B) en la información proporcionada.

## Limitaciones y advertencias

- Resolución nativa estricta: Show-o2-1.5B solo opera a 432×432 (rejilla latente 27×27) con `do_shift=False` y `time_shifting_factor=3.0`; para 512×512 o 1024×1024 es necesario el modelo separado show-o2-1.5B-HQ.
- Idiomas limitados a inglés y chino; no hay soporte documentado para castellano.
- Riesgo de degradación en INT4: la fidelidad T2I cae a SSIM 0,8418 y PSNR 21,68 dB frente a 0,9921 de coseno en INT8; para aplicaciones sensibles al detalle conviene usar INT6 o INT8.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base depende de Qwen2.5-1.5B-Instruct (Qwen License) y Wan2.1-VAE (Wan AI License) y de SigLIP so400m (Apache 2.0); se deben revisar esas licencias aguas abajo.
- Falta de información sobre sesgos del modelo base y sobre datos de entrenamiento (composición, seguridad, número de tokens).
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse para flujos que los requieran.
- Requiere `comfy-kitchen` con kernels CUDA; no se documenta soporte para CPU, ROCm u otros backends.
- El repositorio pesa 9,1 GB y solo tiene 425 descargas, con 0 likes: el soporte de la comunidad es escaso y el mantenimiento no está garantizado.
- Riesgo de alucinación en VQA y generación de texto propio de un modelo de 1,5B; en producción conviene validar salidas críticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o2-1.5B
- Tokenizer/config Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- VAE Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Informe de métricas: `./metrics/showo2_1_5b_eval_report.json` (en el repo del modelo)
- Nodo ComfyUI incluido: `./ComfyUI-Show-o/` (en el repo del modelo)
- Script Python de inferencia: `./showo2_convrot.py` (en el repo del modelo)
- Comparativas visuales T2I: `./comparisons/showo2_1_5b_t2i_part1_4way.png` y `./comparisons/showo2_1_5b_t2i_part2_4way.png` (en el repo del modelo)
