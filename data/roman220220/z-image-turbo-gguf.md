# roman220220/Z-Image-Turbo-GGUF

## Resumen

Z-Image-Turbo-GGUF es una conversión cuantizada del modelo de difusión texto-a-imagen Z-Image-Turbo, desarrollado originalmente por Tongyi-MAI (Alibaba). El repositorio, publicado por el usuario roman220220 (IPSupport LLC), ofrece los pesos del transformer de difusión de 6.000 millones de parámetros y del codificador de texto Qwen3-4B en formato GGUF, con el objetivo de ejecutar el modelo en GPUs de consumo de 8 a 16 GB mediante stable-diffusion.cpp.

El modelo base es un transformer de difusión diseñado para generar imágenes fotorrealistas en tan solo 8 pasos de muestreo con CFG 1, lo que reduce drásticamente el coste computacional frente a los pipelines de difusión tradicionales de 20 a 50 pasos. La conversión a GGUF con cuantizaciones Q8_0, Q6_K y Q4_K permite reducir el peso del transformer de 12,3 GB (bf16) a entre 3,47 y 6,54 GB, manteniendo una fidelidad visual alta en Q8_0 (LPIPS 0,109, SSIM 0,880 respecto al original bf16).

La relevancia de esta ficha radica en que documenta una alternativa práctica para desplegar generación de imágenes de calidad en hardware modesto, con métricas de degradación por cuantización medidas de forma reproducible y con licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con codificador de texto Qwen3-4B y VAE de FLUX.1 |
| Parametros totales | 4.022.468.096 (pesos safetensors del transformer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; sin contexto de texto declarado) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K (transformer); Q8_0 (codificador de texto Qwen3-4B) |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos; el codificador Qwen3-4B es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para stable-diffusion.cpp); VAE en safetensors (no incluido) |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo emplea un diffusion transformer de aproximadamente 6.000 millones de parámetros (el repo reporta 4.022 millones en los safetensors del transformer) acoplado a un codificador de texto Qwen3-4B y al autoencoder VAE de FLUX.1. El pipeline está optimizado para inferencia en 8 pasos con CFG 1, lo que elimina la necesidad de classifier-free guidance duplicada y reduce el número de evaluaciones del transformer por imagen.

Esta conversión no entrena el modelo: parte del repackaging bf16 de ComfyUI (`z_image_turbo_bf16.safetensors` y `qwen_3_4b.safetensors`) y aplica el conversor propio de stable-diffusion.cpp con `--type q8_0|q6_K|q4_K` y reglas de tensor-type que mantienen todos los pesos de normalización (tensores 1-D) en f32. La decisión de preservar las norm weights en f32 es una innovación técnica relevante del autor: la primera subida las cuantizaba junto con las matrices y empeoraba notablemente las métricas (LPIPS 0,156 en Q8_0 y 0,388 en Q6_K frente a 0,109 y 0,164 tras la corrección). No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de imágenes texto-a-imagen fotorrealistas con 8 pasos de muestreo y CFG 1.
- Composición de escenas complejas (los ejemplos de evaluación usan escenas de época, 1954-1976, y paisajes con detalle arquitectónico).
- Resolución de salida de 1920×1088 en las pruebas documentadas, con soporte de VAE tiling para memorias limitadas.
- Codificación de prompts mediante Qwen3-4B, lo que aporta comprensión semántica multilingüe heredada del codificador.
- Ejecución en stable-diffusion.cpp con backends Vulkan, CUDA y Metal.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM conversacional.
- No dispone de modo thinking ni capacidades de visión, audio o vídeo.

## Casos de uso

- Generación de imágenes en GPUs de consumo: con Q8_0 (6,54 GB) y un pico de 11,6 GiB, el modelo cabe en tarjetas de 12-16 GB como la RTX 4070 Ti o la RTX 4080, permitiendo generar imágenes de 1920×1088 sin servicios en la nube.
- Prototipado rápido de conceptos visuales: los 8 pasos y CFG 1 reducen el tiempo por imagen frente a pipelines de 20-50 pasos, lo que agiliza la iteración sobre prompts en estudios de diseño.
- Despliegue en Apple Silicon vía Metal: stable-diffusion.cpp soporta Metal, y el autor ofrece además una variante MLX para LLMTray, lo que facilita flujos locales en macOS.
- Generación de material gráfico para documentación técnica o marketing: la licencia Apache 2.0 permite uso comercial de las imágenes generadas, sujeta a la licencia del modelo base.
- Investigación sobre cuantización de modelos de difusión: el repo publica métricas LPIPS, SSIM y PSNR por nivel de cuantización, lo que sirve como referencia reproducible para estudiar la degradación por cuantización en DiT.
- Integración en pipelines por lotes con `sd-cli`: la invocación por línea de comandos con `--offload-to-cpu --vae-tiling` permite automatizar la generación en servidores con VRAM limitada.
- Pruebas de concepto en entornos con restricciones de privacidad: al ejecutarse localmente, los prompts y las imágenes no salen del equipo, lo que encaja en flujos con datos sensibles.

## Benchmarks y rendimiento

Métricas de fidelidad frente al original bf16, medidas con 6 prompts fotográficos, seed 1, 8 pasos, CFG 1, 1920×1088, en una NVIDIA GB10 con `sd-cli`:

| Fichero | Tamano | Pico de VRAM | LPIPS a bf16 (menor es mejor) | SSIM (mayor es mejor) | PSNR |
|---|---|---|---|---|---|
| bf16 original (referencia) | 12,3 GB | 20,4 GiB | — | — | — |
| z-image-turbo-q8_0.gguf | 6,54 GB | 11,6 GiB | 0,109 | 0,880 | 23,2 |
| z-image-turbo-q6_K.gguf | 5,05 GB | 10,2 GiB | 0,164 | 0,830 | 21,2 |
| z-image-turbo-q4_K.gguf | 3,47 GB | 8,8 GiB | 0,336 | 0,701 | 16,7 |
| text-encoder-qwen3-4b-q8_0.gguf | 4,27 GB | (incluido en las filas anteriores) | — | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de generación de imagen y no de un LLM.

## Requisitos de hardware

- VRAM estimada: 11,6 GiB con Q8_0, 10,2 GiB con Q6_K y 8,8 GiB con Q4_K, medidos como pico del proceso `sd-cli` completo a 1920×1088 con `--offload-to-cpu --vae-tiling`.
- GPU recomendadas: NVIDIA GB10 (usada en las mediciones), tarjetas de 12-16 GB como RTX 4070 Ti, RTX 4080 o RTX 4090; con `--max-vram 15` el Q8_0 se ejecutó sin cambios en una tarjeta de 16 GB.
- Cabe en GPU de consumo: sí, en modelos de 12 GB o más con Q8_0; Q4_K baja el requisito a unos 8,8 GiB.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`) con backends Vulkan, CUDA y Metal; para Apple Silicon con MLX existe la variante `roman220220/z-image-turbo-gptq-mlx-8bit` pensada para LLMTray. No se documenta soporte para vLLM, TGI, llama.cpp u Ollama (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponibles en la información proporcionada; solo se documenta el número de pasos (8) y la resolución de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-GGUF (esta ficha) | ~4.022 M (transformer) + Qwen3-4B | 8 pasos, CFG 1 | GGUF | Apache 2.0 | Hugging Face |
| Z-Image-Turbo (original, Tongyi-MAI) | ~6.000 M (transformer) + Qwen3-4B | 8 pasos, CFG 1 | safetensors bf16 | Apache 2.0 | Hugging Face |
| Repackaging ComfyUI (Comfy-Org/z_image_turbo) | mismo que el original | 8 pasos, CFG 1 | safetensors bf16 | Apache 2.0 (según base) | Hugging Face |
| Variante MLX (roman220220/z-image-turbo-gptq-mlx-8bit) | mismo que el original | 8 pasos, CFG 1 | MLX (8-bit) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de difusión (FLUX.1, SDXL, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización degrada la fidelidad: Q4_K cambia más la composición que Q8_0 (LPIPS 0,336 frente a 0,109) y puede alterar detalles finos de la escena; se recomienda Q8_0 o Q6_K para producción.
- El VAE no está incluido en el repositorio: debe descargarse por separado el autoencoder de FLUX.1 (`split_files/vae/ae.safetensors` de Comfy-Org/z_image_turbo).
- El codificador de texto solo se ofrece en Q8_0; no hay variantes más pequeñas del mismo en este repo.
- El modelo base declara Apache 2.0 en sus metadatos pero no incluye fichero de licencia; el autor añade el texto estándar. Conviene verificar los términos del modelo original antes de un uso comercial a gran escala.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base: no se documentan evaluaciones de sesgo demográfico ni de fidelidad semántica más allá de las 6 prompts de prueba.
- Solo se han documentado prompts en inglés; el rendimiento con prompts en castellano no está medido, aunque el codificador Qwen3-4B es multilingüe.
- El repositorio no incluye garantía alguna; el autor declina responsabilidad sobre salidas o daños derivados del uso.
- No es un modelo conversacional: no admite tool calling, agentes ni razonamiento multi-paso, por lo que no debe evaluarse con benchmarks de LLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Z-Image-Turbo-GGUF
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repackaging ComfyUI: https://huggingface.co/Comfy-Org/z_image_turbo
- Variante MLX del mismo autor: https://huggingface.co/roman220220/z-image-turbo-gptq-mlx-8bit
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Scripts y resultados de la conversión: https://github.com/rromenskyi/quant-ternary
- LLMTray (IPSupport): https://www.ipsupport.us/llmtray/
- Repositorio LLMTray en GitHub: https://github.com/ipsupport-llc/llmtray
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
