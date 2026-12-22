# SUSSYEATING/Show-o-512x512-ConvRot

## Resumen

Show-o 512x512 ConvRot es un checkpoint cuantizado del modelo multimodal Show-o de 512x512 desarrollado originalmente por el laboratorio showlab. Se trata de un modelo "any-to-any" que unifica generación de texto, generación de imágenes, edición de imágenes (inpainting y outpainting) y comprensión visual (VQA) en una única arquitectura transformer que combina un backbone Phi-1.5 con un tokenizador visual MAGVIT-v2.

La contribución de este repositorio, publicado por el usuario SUSSYEATING, es la aplicación de cuantización ConvRot sobre las 144 capas lineales del transformer Phi-1.5 en tres niveles estrictos de precisión (INT8, INT6 e INT4), sin capas mixtas de respaldo. Los checkpoints resultantes reducen el tamaño del modelo entre un 41,6% y un 59,9% respecto a BF16 (de 2,70 GB a 1,57 GB / 1,36 GB / 1,08 GB), manteniendo las cuatro capacidades del modelo original en un único archivo `.safetensors`.

Es relevante ahora porque permite ejecutar un modelo multimodal completo de generación y comprensión de imágenes en GPUs de consumo (el autor reporta 2,90-3,43 GB de VRAM pico en una RTX 5070 de 12 GB), con integración directa en ComfyUI mediante un nodo personalizado incluido y kernels CUDA nativos de `comfy-kitchen`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado: backbone Phi-1.5 (24 capas) + tokenizador visual MAGVIT-v2 |
| Parametros totales | No disponible de forma explícita; el repo ocupa 4,3 GB y el BF16 base 2,70 GB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (un único archivo por tier) |

## Arquitectura y entrenamiento

El modelo base Show-o combina un transformer de lenguaje Phi-1.5 (24 capas, con proyecciones `q_proj`, `k_proj`, `v_proj`, `dense`, `mlp.fc1` y `mlp.fc2`) con un tokenizador visual discreto MAGVIT-v2 que trabaja con un vocabulario de 8.192 tokens visuales. La generación de imágenes emplea muestreo MaskGIT multinomial estocástico sobre esos tokens discretos, lo que explica que las composiciones de texto-a-imagen varíen de forma natural entre ejecuciones ante pequeñas diferencias en los logits. El modelo unifica en una sola red las tareas de texto-a-imagen, inpainting, extrapolación (outpainting) y comprensión multimodal (VQA).

El entrenamiento original del modelo base corresponde a showlab; los detalles de dataset, número de tokens y si hubo RLHF/DPO no están disponibles en la información proporcionada. La innovación técnica de este repositorio es la cuantización ConvRot aplicada de forma estricta a las 144 capas lineales del transformer Phi-1.5 (24 capas × 6 proyecciones), sin capas de respaldo en precisión mixta. Las embeddings, normas, QK-LayerNorms, `lm_head` y el tokenizador MAGVIT-v2 permanecen sin cuantizar. La inferencia se realiza mediante kernels CUDA nativos de `comfy-kitchen`.

## Capacidades

- Generación de texto a imagen en resolución 512x512 con muestreo MaskGIT (50 pasos, CFG 5.0 en los ejemplos del autor).
- Edición de imágenes: inpainting (relleno de regiones enmascaradas) y extrapolación/outpainting (extensión del lienzo, con ejemplo a 512x768).
- Comprensión multimodal y respuesta visual a preguntas (VQA) con caché KV.
- Integración con ComfyUI mediante nodos personalizados (`ShowoT2I`, `ShowoInpaint`, `ShowoExtrapolate`, `ShowoUnderstanding`).
- Uso directo en Python mediante el módulo `showo_convrot.py` y la función `load_showo_512_pipeline`.
- Capacidad "any-to-any" en un único checkpoint: las cuatro tareas se sirven con el mismo archivo de pesos.
- Soporte de cuantización en tres niveles con degradación controlada respecto al baseline BF16.

## Casos de uso

- Generación de imágenes en producción con presupuesto de VRAM ajustado: el tier INT4 ocupa 1,08 GB en disco y 2,90 GB de VRAM pico, lo que permite servir texto-a-imagen 512x512 en GPUs de consumo de 8-12 GB con un tiempo de 6,09 s/imagen a 50 pasos en RTX 5070.
- Edición de imágenes en flujos de diseño gráfico: el modo inpainting mantiene SSIM de 0,9101-0,9259 frente al baseline BF16, adecuado para rellenar regiones enmascaradas en activos publicitarios o retoque fotográfico.
- Extensión de lienzo (outpainting) para adaptar composiciones a formatos panorámicos: el autor demuestra extrapolación a 512x768 con SSIM de 0,7959-0,8411 según tier, útil para generar banners o fondos ampliados.
- Automatización de VQA en pipelines de inspección visual: el modo de comprensión con caché KV alcanza hasta un 96,98% de acuerdo Top-1 con el baseline BF16 en el tier INT8, lo que permite clasificar o describir imágenes en lote.
- Integración en ComfyUI para artistas y flujos nodales: el paquete `ComfyUI-Show-o` expone las cuatro tareas como nodos, permitiendo encadenar generación, edición y descripción en un mismo grafo.
- Prototipado de asistentes multimodales en Python: la API `load_showo_512_pipeline` permite cargar un checkpoint y alternar entre `generate_image`, `inpaint_image` y `understand_image` en el mismo proceso, útil para investigación en modelos any-to-any.
- Despliegue en entornos con memoria limitada: el tier INT6 (1,36 GB, 3,21 GB de VRAM pico) ofrece un equilibrio entre calidad (SSIM 0,9259 en inpainting, 96,97% de acuerdo Top-1 en VQA) y huella de memoria.

## Benchmarks y rendimiento

Resultados reportados por el autor en NVIDIA RTX 5070 de 12 GB, comparados con el baseline BF16:

| Tier | VRAM pico | T2I 50 pasos | Inpaint SSIM / LPIPS | Extrap SSIM | MMU KL | MMU Top-1 Agreement |
|---|---|---|---|---|---|---|
| BF16 Baseline | 4,51 GB | 8,58 s/img | referencia | referencia | referencia | referencia |
| INT8 ConvRot | 3,43 GB | 5,95 s/img (1,44x) | 0,9210 / 0,0538 | 0,8411 | 0,0022 | 96,98% |
| INT6 ConvRot | 3,21 GB | 6,13 s/img (1,40x) | 0,9259 / 0,0476 | 0,8157 | 0,0026 | 96,97% |
| INT4 ConvRot | 2,90 GB | 6,09 s/img (1,41x) | 0,9101 / 0,0566 | 0,7959 | 0,0094 | 94,16% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son métricas de fidelidad frente al baseline BF16 y no comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,90 GB (INT4), 3,21 GB (INT6) y 3,43 GB (INT8) en pico, medidos en RTX 5070 de 12 GB; el baseline BF16 requiere 4,51 GB.
- GPU recomendadas: el autor valida sobre NVIDIA RTX 5070 de 12 GB; por huella de VRAM, cualquier GPU NVIDIA con al menos 4-5 GB libres debería ser suficiente para los tiers cuantizados, aunque no se proporcionan pruebas en otras tarjetas.
- Cabe en GPU de consumo: sí, los tres tiers caben en GPUs de 8-12 GB; el tier INT4 (2,90 GB pico) es el más adecuado para tarjetas de 6-8 GB.
- Opciones de despliegue: ComfyUI mediante el paquete `ComfyUI-Show-o`, o Python directo con `comfy-kitchen`, `transformers`, `safetensors` y `huggingface_hub`; requiere GPU CUDA.
- Latencia y throughput: 5,95-6,13 s por imagen 512x512 a 50 pasos en RTX 5070 según tier (frente a 8,58 s del BF16), es decir, una mejora de 1,40x-1,44x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Show-o 512x512 ConvRot (este) | No disponible (base BF16 2,70 GB) | No disponible | T2I, inpainting, outpainting, VQA | Apache 2.0 | Hugging Face, ComfyUI, Python |
| showlab/show-o-512x512 (base) | No disponible (BF16 2,70 GB) | No disponible | T2I, inpainting, outpainting, VQA | Apache 2.0 | Hugging Face |
| Modelos alternativos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos any-to-any en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés (`en`); no hay soporte multilingüe documentado.
- Alucinación: no se han publicado evaluaciones de alucinación; el muestreo MaskGIT estocástico implica variabilidad natural en las composiciones de texto-a-imagen entre ejecuciones.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar tareas de contexto largo.
- Calidad en INT4: el tier INT4 reduce el acuerdo Top-1 en VQA al 94,16% (frente al 96,98% del INT8) y el SSIM de extrapolación a 0,7959; para aplicaciones sensibles a la fidelidad conviene INT8 o INT6.
- Dependencia de hardware: la inferencia requiere GPU CUDA y los kernels `comfy-kitchen`; no hay soporte documentado para CPU ni para backends alternativos como llama.cpp u Ollama.
- Dependencias externas: se descargan `microsoft/phi-1_5` (tokenizador) y `showlab/magvitv2` (tokenizador visual) desde Hugging Face Hub en la primera carga, lo que requiere conectividad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes descargados por separado.
- Repositorio de terceros: el checkpoint lo publica el usuario SUSSYEATING, no showlab; la reproducibilidad de la cuantización depende de la documentación del autor.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval ni similares que permitan comparar el rendimiento del lenguaje con otros modelos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Show-o-512x512-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o-512x512
- Tokenizador visual: https://huggingface.co/showlab/magvitv2
- Tokenizador de texto: https://huggingface.co/microsoft/phi-1_5
