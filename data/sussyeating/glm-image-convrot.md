# SUSSYEATING/GLM-Image-ConvRot

## Resumen

GLM-Image ConvRot es una colección de checkpoints cuantizados del modelo zai-org/GLM-Image, publicada por el usuario SUSSYEATING. GLM-Image es un sistema híbrido de generación de imágenes compuesto por un VLM autorregresivo de 9B parámetros que genera tokens visuales discretos y un decodificador de difusión (DiT) de 7B parámetros que los convierte en píxeles. Esta versión aplica cuantización ConvRot a las capas lineales de ambos componentes en tres anchos de bit: INT8, INT6 y INT4, con el objetivo de reducir el uso de VRAM y acelerar la inferencia manteniendo la fidelidad visual.

El paquete está diseñado específicamente para ComfyUI: incluye un nodo personalizado (ComfyUI-GLM-Image), un script de integración (glm_image_convrot.py) y soporte de offloading dinámico de VRAM (DynamicVRAM) que permite ejecutar el modelo en GPUs consumer desde 8 GB. Los kernels CUDA utilizados provienen de comfy-kitchen. Los componentes de tipografía (ByT5) y VAE se cargan sin cuantizar desde el modelo base para preservar la calidad del texto renderizado y la fidelidad de píxel.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de generación de imagen de dos etapas (AR + difusión) en hardware asequible, con métricas de degradación medidas frente al BF16 original. La licencia es MIT y los idiomas soportados son chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: VLM autorregresivo (9B) + decodificador de difusión DiT (7B) |
| Parámetros totales | 16B (9B AR VLM + 7B DiT) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), todas con ConvRot; embeddings, `lm_head`, `vqmodel`, ByT5 y VAE en BF16 |
| Idiomas soportados | chino, inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

GLM-Image combina dos etapas. Primero, un VLM autorregresivo de 9B parámetros (con codificador ViT) muestrea 4.096 tokens visuales discretos de forma autorregresiva a partir del prompt. Después, un decodificador de difusión DiT de 7B parámetros transforma esos tokens en una imagen de 1024x1024. La cuantización ConvRot se aplica a las capas lineales de los bloques transformer del DiT y a las capas lineales del VLM y del ViT, mientras que las proyecciones de embeddings, `lm_head` y `vqmodel` permanecen en BF16. El codificador de texto ByT5 y el VAE se cargan sin cuantizar desde el modelo base (1,68 GB combinados) para preservar la nitidez tipográfica y la fidelidad de píxel.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica de esta publicación es la cuantización ConvRot con kernels CUDA de comfy-kitchen y el soporte de DynamicVRAM en ComfyUI, que permite el streaming de pesos cuantizados (`QuantizedTensor`) para ajustar el modelo a GPUs de 8 GB a 96 GB. Los checkpoints ocupan 18,10 GB (INT8), 15,88 GB (INT6) y 12,91 GB (INT4), frente a los 34,08 GB del BF16.

## Capacidades

- Generación de imágenes texto-a-imagen (T2I) a 1024x1024 con 50 pasos de DiT y `guidance_scale=1.5`.
- Edición de imagen imagen-a-imagen (I2I).
- Transferencia de estilo y multi-sujeto mediante nodos dedicados.
- Generación de prior autorregresivo (AR Prior Only) con el VLM.
- Referencia apilada (Reference Stack) para composición condicionada.
- Renderizado tipográfico nítido gracias al codificador ByT5 sin cuantizar.
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en esta model card (el VLM se usa como generador de tokens visuales, no como agente).

## Casos de uso

- Generación de imágenes en producción con presupuesto de VRAM ajustado: el checkpoint INT4 (12,91 GB) permite ejecutar el pipeline completo en GPUs de 16 GB, y con DynamicVRAM incluso en GPUs de 8 GB, manteniendo la estructura del modelo AR + difusión.
- Creación de carteles y material tipográfico: el codificador ByT5 se carga sin cuantizar, lo que preserva la nitidez del texto renderizado, adecuado para pósters y rótulos en chino e inglés.
- Edición de imágenes por instrucción (I2I): el nodo de edición permite modificar imágenes existentes sin reentrenar, útil en flujos de retoque y variación de producto.
- Transferencia de estilo y multi-sujeto: los nodos dedicados permiten combinar referencias de estilo y sujetos, aplicable a generación de assets para campañas publicitarias.
- Prototipado rápido en ComfyUI: la integración con nodos nativos y el offloading dinámico reducen la fricción para investigadores que evalúan modelos de difusión híbridos en hardware consumer.
- Investigación sobre cuantización de modelos generativos: los tres niveles (INT8, INT6, INT4) con métricas PSNR/SSIM y teacher-forced Top-1 permiten estudiar el compromiso entre compresión y fidelidad en pipelines AR + difusión.
- Generación de imágenes en entornos con GPU Ampere/Ada/Hopper/Blackwell: los kernels comfy-kitchen requieren estas arquitecturas, lo que encaja en despliegues de servidores con A100, H100 o RTX 4090.

## Benchmarks y rendimiento

Métricas medidas en GPU G4, 1024x1024, 50 pasos de DiT, frente a BF16 sin cuantizar:

| Nivel de precisión | VRAM pico | Tiempo de calentamiento DiT | PSNR DiT-only (cabin / poster / watch) | SSIM | VLM teacher-forced Top-1 / KL |
|---|---|---|---|---|---|
| BF16 baseline | 40,55 GB | 21,60 s | referencia | 1,0000 | 100,0 % / 0,000 |
| INT8 ConvRot | 24,59 GB | 17,21 s (1,26x) | 47,21 / 42,83 / 38,65 dB | 0,9982 / 0,9965 / 0,9957 | 89,71 % / 0,081 |
| INT6 ConvRot | 22,31 GB | 17,95 s (1,20x) | 41,74 / 39,73 / 36,68 dB | 0,9966 / 0,9941 / 0,9933 | 89,19 % / 0,082 |
| INT4 ConvRot | 19,40 GB | 17,80 s (1,21x) | 30,44 / 30,55 / 26,37 dB | 0,9723 / 0,9650 / 0,9608 | 79,62 % / 0,316 |

Nota del autor: en el muestreo de extremo a extremo, el VLM autorregresivo muestrea 4.096 tokens visuales discretos, por lo que pequeños desplazamientos en los logits producen composiciones válidas distintas para el mismo prompt. Por eso se reportan tanto la reconstrucción aislada del DiT (con tokens BF16 idénticos) como la concordancia teacher-forced del VLM.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,59 GB (INT8), 22,31 GB (INT6), 19,40 GB (INT4) en pico, según las métricas del autor a 1024x1024 y 50 pasos.
- GPU recomendadas: A100, H100, RTX 4090 o cualquier GPU Ampere/Ada/Hopper/Blackwell con CUDA y kernels comfy-kitchen.
- Cabe en GPU consumer: sí, con DynamicVRAM el autor indica streaming de pesos en GPUs de 8 GB a 96 GB; el checkpoint INT4 (12,91 GB) es el más adecuado para GPUs de 16 GB.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-GLM-Image (incluido); no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: tiempo de calentamiento DiT de 17,21 s (INT8), 17,95 s (INT6) y 17,80 s (INT4) frente a 21,60 s en BF16, es decir, entre 1,20x y 1,26x más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-Image ConvRot (esta ficha) | 16B (9B AR + 7B DiT) | no disponible | MIT | Hugging Face, ComfyUI | Cuantizado INT8/INT6/INT4, métricas frente a BF16 |
| zai-org/GLM-Image (base) | 16B (9B AR + 7B DiT) | no disponible | MIT | Hugging Face | BF16, 34,08 GB, referencia de calidad |
| Otros modelos texto-a-imagen de difusión | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se han publicado en la información disponible comparativas con alternativas de la misma categoría (por ejemplo, otros pipelines AR + difusión o modelos de difusión puros); los datos anteriores se limitan al modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- La cuantización INT4 degrada notablemente la fidelidad: PSNR DiT-only cae a 26,37–30,55 dB y el Top-1 teacher-forced del VLM baja al 79,62 % (frente al 89,71 % en INT8), con KL de 0,316.
- En muestreo de extremo a extremo, pequeños cambios en los logits del VLM producen composiciones distintas para el mismo prompt; la reproducibilidad exacta respecto al BF16 no está garantizada.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano ni de otras lenguas.
- Requiere GPU Ampere/Ada/Hopper/Blackwell con kernels comfy-kitchen; no funciona en arquitecturas anteriores.
- El offloading DynamicVRAM en GPUs de 8 GB implica streaming de pesos y probablemente mayor latencia que las cifras de calentamiento reportadas en G4.
- No se dispone de información sobre sesgos del modelo base ni sobre tasas de alucinación en la generación visual.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base zai-org/GLM-Image y de los componentes ByT5 y VAE cargados sin cuantizar.
- El repositorio tiene 546 descargas y 0 likes en el momento de la consulta; es una publicación de terceros, no oficial de zai-org.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot
- Modelo base: https://huggingface.co/zai-org/GLM-Image
- Kernels CUDA: https://github.com/Comfy-Org/comfy-kitchen
- Métricas BF16: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot/blob/main/metrics/g4_glm_bf16_stats.json
- Métricas INT8: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot/blob/main/metrics/g4_glm_int8_stats.json
- Métricas INT6: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot/blob/main/metrics/g4_glm_int6_stats.json
- Métricas INT4: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot/blob/main/metrics/g4_glm_int4_stats.json
- Métricas VLM teacher-forced: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot/blob/main/metrics/g4_glm_vlm_teacher_forced.json
