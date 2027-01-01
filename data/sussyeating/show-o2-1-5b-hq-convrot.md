# SUSSYEATING/Show-o2-1.5B-HQ-ConvRot

## Resumen

Show-o2-1.5B-HQ-ConvRot es una cuantización ConvRot del modelo multimodal Show-o2 1.5B-HQ, publicado por el usuario SUSSYEATING y derivado del checkpoint base showlab/show-o2-1.5B-HQ. Se distribuye como checkpoints de un solo archivo en formato safetensors con tres niveles de precisión (INT8, INT6 e INT4) diseñados para su uso en ComfyUI mediante el nodo personalizado ComfyUI-Show-o o directamente en Python con kernels CUDA de comfy-kitchen.

El modelo es un sistema "any-to-any" con una arquitectura híbrida que combina un backbone de lenguaje Qwen2.5 de 1,5B parámetros con una cabeza de difusión Flow-Matching basada en Wan2.1. Permite generación de texto, comprensión multimodal bilingüe (inglés y chino) y generación de imágenes de alta resolución a 512×512 y 1024×1024 a partir de texto, todo con los mismos pesos.

Es relevante ahora porque demuestra que un modelo multimodal completo puede cuantizarse de forma homogénea (276 capas lineales con un único ancho de bit, sin capas de fallback mixtas) reduciendo el tamaño de 5,66 GB en BF16 a 2,55 GB en INT4, con una pérdida de calidad medida y cuantificada en métricas de similitud de imagen y acuerdo top-1 de comprensión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de lenguaje Qwen2.5 (transformer) + cabeza de difusión Flow-Matching Wan2.1 |
| Parametros totales | 1,5B (checkpoint base show-o2-1.5B-HQ); 276 capas lineales cuantizables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), todas ConvRot |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors de archivo único (diffusion-single-file), sin sidecar JSON |

Tamaños de checkpoint frente a BF16 (5,66 GB):

| Tier | Archivo | Tamaño | Reducción | Formato |
|---|---|---|---|---|
| INT8 ConvRot | `show-o2-1.5B-HQ-int8-convrot.safetensors` | 3,50 GB | -38,3 % | `int8_tensorwise` (276/276) |
| INT6 ConvRot | `show-o2-1.5B-HQ-int6-convrot.safetensors` | 3,09 GB | -45,4 % | `w6a8_int8` (276/276) |
| INT4 ConvRot | `show-o2-1.5B-HQ-int4-convrot.safetensors` | 2,55 GB | -55,0 % | `asym_w4a8_int8` (276/276) |

## Arquitectura y entrenamiento

Show-o2 combina un backbone autorregresivo de lenguaje Qwen2.5 con una cabeza de difusión Flow-Matching derivada de Wan2.1, un patrón híbrido que permite alternar entre generación de texto (autoregresiva) y generación de imagen (difusión) con los mismos parámetros. La cuantización ConvRot se aplica de forma estricta a las 276 capas lineales del transformer (196 del backbone Qwen2.5 y 80 de la cabeza de difusión), con un único ancho de bits por tier y sin capas mixtas. Se mantienen sin cuantizar las embeddings (con `lm_head` atada), las capas de normalización, los codificadores visuales semánticos, las capas de proyección, la cabeza de salida final y el `Wan2.1_VAE.pth`.

La generación de imagen de alta resolución funciona de forma nativa a 512×512 y 1024×1024 con `do_shift=True`, `time_shifting_factor=3.0`, 50 pasos de muestreo y `guidance_scale=7.5`. Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset y etapas de RLHF o DPO del modelo base no están disponibles en la información proporcionada. La cuantización se acompaña de métricas de evaluación comparativas frente al baseline BF16 en GPU NVIDIA RTX 5070 de 12 GB.

## Capacidades

- Generación de imágenes texto-a-imagen (Flow-Matching) a 512×512 y 1024×1024 nativas, con 50 pasos y CFG 7.5.
- Comprensión multimodal (VQA, image-text-to-text) en inglés y chino.
- Generación de texto y lenguaje natural en inglés y chino con el mismo checkpoint.
- Modelo "any-to-any": un solo archivo safetensors habilita todas las capacidades sin cambiar de pesos.
- Integración nativa con ComfyUI mediante el nodo ComfyUI-Show-o y la interfaz de pipeline `any-to-any`.
- Ejecución directa en Python mediante `showo2_convrot.py` con kernels CUDA de comfy-kitchen.
- Tres tiers de cuantización con compromiso controlado calidad/tamaño medido frente a BF16.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Generación de imágenes en ComfyUI para artistas y estudios: el checkpoint de archivo único se coloca en `ComfyUI/models/showo/` y se selecciona el nodo Show-o2 T2I con resolución 512×512 o 1024×1024, 50 pasos y `do_shift=True`; es adecuado porque no requiere configuración adicional ni sidecar JSON.
- Prototipado de producto de búsqueda visual bilingüe: el modelo responde preguntas sobre imágenes en inglés y chino con el mismo checkpoint y mantiene un acuerdo top-1 del 96-98 % frente a BF16 en los tiers INT8 e INT6.
- Evaluación de cuantización en investigación: los tres tiers permiten medir el impacto de precisión con métricas objetivos (T2I SSIM, LPIPS, KL de MMU y LM) para estudiar la degradación de modelos multimodales cuantizados.
- Despliegue en hardware consumer con VRAM limitada: el tier INT4 reduce el peso de 5,66 GB a 2,55 GB y en 512×512 el pico de VRAM baja de 8,23 GB (BF16) a 5,14 GB, lo que permite ejecutar el modelo en GPUs de 6-8 GB.
- Generación de ilustraciones a 512×512 en flujos creativos: con INT8 se obtiene 10,11 s por imagen frente a 14,22 s en BF16 (1,41× más rápido) con SSIM 0,8625 y LPIPS 0,0745 frente al baseline.
- Pipeline de comprensión visual multilingüe en aplicaciones de catálogo: el modelo responde consultas image-text-to-text en inglés y chino y puede integrarse en flujos de etiquetado o moderación con el modo de texto y VQA del mismo checkpoint.
- Aplicación de escritorio para PCs de gama media con ComfyUI: el nodo ComfyUI-Show-o permite instalar vía ComfyUI Manager (`comfy node install comfyui-show-o`) y ejecutar el tier INT6 (3,09 GB) con un pico de VRAM de 5,68 GB en 512×512.

## Benchmarks y rendimiento

### Texto-a-imagen 512×512 (8 prompts no vistos, 50 pasos Euler, RTX 5070 12 GB)

| Tier | Pico VRAM | Tiempo | T2I Cos | T2I SSIM | T2I PSNR | T2I LPIPS |
|---|---|---|---|---|---|---|
| BF16 Baseline | 8,23 GB | 14,22 s/img | ref | ref | ref | ref |
| INT8 ConvRot | 6,12 GB | 10,11 s/img (1,41×) | 0,9869 | 0,8625 | 22,44 dB | 0,0745 |
| INT6 ConvRot | 5,68 GB | 10,40 s/img (1,37×) | 0,9805 | 0,8246 | 20,35 dB | 0,1005 |
| INT4 ConvRot | 5,14 GB | 10,33 s/img (1,38×) | 0,9581 | 0,7127 | 16,75 dB | 0,1828 |

### Texto-a-imagen 1024×1024 (4 prompts no vistos, 50 pasos Euler, RTX 5070 12 GB)

| Tier | Pico VRAM | Tiempo | T2I Cos | T2I SSIM | T2I PSNR | T2I LPIPS |
|---|---|---|---|---|---|---|
| BF16 Baseline | 8,52 GB | 74,33 s/img | ref | ref | ref | ref |
| INT8 ConvRot | 8,52 GB | 59,55 s/img (1,25×) | 0,9927 | 0,8871 | 25,34 dB | 0,0708 |
| INT6 ConvRot | 8,53 GB | 60,29 s/img (1,23×) | 0,9810 | 0,8198 | 20,24 dB | 0,1539 |
| INT4 ConvRot | 8,53 GB | 60,13 s/img (1,24×) | 0,9566 | 0,7222 | 16,01 dB | 0,2625 |

### Comprensión multimodal y lenguaje (EN + ZH)

| Tier | MMU KL | MMU Top-1 Agreement | LM KL | LM Top-1 Agreement |
|---|---|---|---|---|
| BF16 Baseline | ref | ref | ref | ref |
| INT8 ConvRot | 0,00158 | 97,40 % | 0,00173 | 98,95 % |
| INT6 ConvRot | 0,00212 | 98,31 % | 0,00435 | 98,68 % |
| INT4 ConvRot | 0,01113 | 96,42 % | 0,02427 | 93,46 % |

Los resultados completos y las salidas comparativas de EN/ZH VQA y LM están en `metrics/showo2_1_5b_hq_eval_report.json` del repositorio.

## Requisitos de hardware

- VRAM estimada en 512×512: INT8 6,12 GB, INT6 5,68 GB, INT4 5,14 GB; BF16 8,23 GB.
- VRAM estimada en 1024×1024: 8,52-8,53 GB en los tres tiers cuantizados y en BF16 (el pico lo marca la resolución, no la cuantización).
- GPU medidas: NVIDIA RTX 5070 de 12 GB, con la que se generaron todas las métricas del repositorio (10,11-10,40 s por imagen a 512×512 y 59,55-60,29 s a 1024×1024, 50 pasos Euler).
- Cabe en GPU consumer de 6-8 GB en el tier INT4 a 512×512 (5,14 GB de pico); a 1024×1024 se necesita alrededor de 9 GB de VRAM.
- Despliegue: ComfyUI con el nodo ComfyUI-Show-o (instalable con `comfy node install comfyui-show-o`) o ejecución en Python con `showo2_convrot.py` y kernels CUDA de comfy-kitchen. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Dependencias externas descargadas automáticamente o leídas desde `ComfyUI/models/showo/`: `Wan2.1_VAE.pth` (de Wan-AI/Wan2.1-T2V-1.3B), tokenizador y configuración de Qwen/Qwen2.5-1.5B-Instruct y configuración de google/siglip-so400m-patch14-384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Show-o2-1.5B-HQ-ConvRot (este) | 1,5B cuantizado (INT8/INT6/INT4) | no disponible | Apache 2.0 | Hugging Face, ComfyUI |
| showlab/show-o2-1.5B-HQ (base BF16) | 1,5B | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo modelo base | 1,5B | no disponible | Apache 2.0 | no disponible en la información proporcionada |

La única comparación cuantitativa disponible es la métrica interna del propio repositorio, que contrasta los tiers INT8, INT6 e INT4 frente a su baseline BF16 mostrada en las tablas de benchmarks. No se ofrecen datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 a 1024×1024 degrada notablemente la calidad de imagen: SSIM 0,7222 frente a 0,8871 en INT8 y LPIPS 0,2625 frente a 0,0708 en INT8, con un PSNR de 16,01 dB.
- En INT4, el acuerdo top-1 de lenguaje baja al 93,46 % y la KL de LM sube a 0,02427 (frente a 0,00173 en INT8), lo que puede afectar a tareas de razonamiento de texto.
- El modelo base solo documenta inglés y chino; en español se espera un rendimiento inferior, aunque no está cuantificado.
- La generación de imágenes requiere 50 pasos de muestreo y CFG 7,5 con `do_shift=True`, lo que supone una latencia no trivial: alrededor de 60 s por imagen a 1024×1024 en RTX 5070 12 GB.
- El modelo puede alucinar en tareas de comprensión visual o de texto, como cualquier modelo generativo; no se documentan tasas de alucinación en la información disponible.
- No se documenta soporte de tool calling, function calling ni uso en agentes, por lo que no es adecuado para pipelines de ese tipo sin verificación previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es showlab/show-o2-1.5B-HQ y los componentes auxiliares (Qwen2.5, Wan2.1-VAE, SigLIP) tienen sus propias licencias que conviene revisar antes de producción.
- Los kernels CUDA de comfy-kitchen y el nodo ComfyUI-Show-o son dependencias externas del autor del repo de cuantización; su estabilidad en producción no está documentada.
- El repositorio está publicado por un usuario individual (SUSSYEATING), no por el laboratorio autor del modelo base (showlab); conviene verificar su mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-HQ-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o2-1.5B-HQ
- Nodo ComfyUI-Show-o: https://github.com/SUSSYEATING/ComfyUI-Show-o
- Registro ComfyUI: https://registry.comfy.org/nodes/comfyui-show-o
- Script Python de ejecución: `./showo2_convrot.py` (en el repositorio)
- Informe de evaluación: `metrics/showo2_1_5b_hq_eval_report.json` (en el repositorio)
- VAE de referencia: Wan-AI/Wan2.1-T2V-1.3B
- Tokenizador y configuración: Qwen/Qwen2.5-1.5B-Instruct
- Encoder visual de referencia: google/siglip-so400m-patch14-384
