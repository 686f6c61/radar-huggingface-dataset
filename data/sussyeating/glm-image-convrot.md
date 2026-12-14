# SUSSYEATING/GLM-Image-ConvRot

## Resumen

GLM-Image ConvRot es una familia de checkpoints cuantizados del modelo generativo de imagen zai-org/GLM-Image, publicada por el usuario SUSSYEATING. GLM-Image combina una arquitectura hibrida poco habitual: un modelo de lenguaje y vision autoregresivo (VLM) de 9B parametros que genera tokens visuales discretos, seguido de un decodificador de difusion basado en transformer (DiT) de 7B parametros que convierte esos tokens en pixeles. Esta publicacion ofrece tres niveles de cuantizacion (INT8, INT6 e INT4) aplicados con la tecnica ConvRot a las capas lineales de ambos componentes, pensados para ejecucion en ComfyUI mediante el runtime comfy-kitchen.

El objetivo es claro: reducir el peso del modelo desde los 34,08 GB en BF16 hasta 12,91 GB en su variante INT4, manteniendo una fidelidad visual razonable y acelerando la inferencia. Segun las metricas del autor, la variante INT8 alcanza 47,21 dB de PSNR en reconstruccion aislada del DiT con un 89,71 % de coincidencia top-1 en el VLM, mientras que INT4 cae a 30,44 dB y un 79,62 %, lo que marca una degradacion notable pero potencialmente util en entornos con VRAM limitada.

La relevancia actual radica en que permite ejecutar un modelo de generacion de imagen de 16B parametros en GPU de consumo y en flujos de trabajo ComfyUI, algo impensable en BF16, a costa de una perdida de fidelidad que el autor documenta de forma transparente con comparativas visuales y metricas por nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: VLM autoregresivo (9B) + decodificador de difusion DiT (7B) |
| Parametros totales | 16B (9B VLM + 7B DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (single-file para `diffusion-single-file` / ComfyUI) |

## Arquitectura y entrenamiento

GLM-Image emplea un diseno en dos etapas. Primero, un VLM de 9B parametros (que incluye un codificador ViT) genera de forma autoregresiva 4.096 tokens visuales discretos a partir del prompt. Despues, un DiT de 7B parametros decodifica esos tokens en la imagen final. El checkpoint cuantizado conserva sin cuantizar los embeddings, las cabezas de salida, el codificador tipografico ByT5 y el VAE, que se descargan aparte desde el repositorio base (unos 1,68 GB de archivos de soporte).

La cuantizacion ConvRot se aplica a las capas lineales de ambos bloques (DiT y VLM/ViT) y esta disenada para el runtime comfy-kitchen, que permite streaming dinamico de pesos en ComfyUI. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO, ya que la model card del derivado no los detalla.

## Capacidades

- Generacion de imagen texto-a-imagen a 1024x1024 con 50 pasos de DiT y `guidance_scale=1.5`.
- Edicion de imagen imagen-a-imagen (I2I).
- Transferencia de estilo y composicion multi-sujeto mediante nodos dedicados.
- Generacion tipografica controlada gracias al codificador ByT5 (util para posters y texto en imagen).
- Modo "AR Prior Only": permite extraer solo los tokens visuales del VLM para inspeccion o reutilizacion.
- Soporte de prompt en chino e ingles.
- Integracion nativa con ComfyUI mediante el nodo `ComfyUI-GLM-Image` y streaming de pesos DynamicVRAM.
- Uso standalone con `diffusers` a traves de `glm_image_convrot.py`.
- No se documenta soporte de tool calling, agentes ni audio.

## Casos de uso

- Generacion de imagenes en GPU de consumo: la variante INT4 (12,91 GB) permite ejecutar el pipeline completo en tarjetas de 16-24 GB, algo inviable en BF16 (34,08 GB).
- Flujos de trabajo ComfyUI para artistas digitales: los nodos nativos permiten encadenar texto-a-imagen, edicion y transferencia de estilo sin salir del grafo.
- Creacion de posters y material tipografico: el codificador ByT5 mantiene texto legible en imagenes, adecuado para carteles y mockups.
- Prototipado rapido de conceptos visuales: la variante INT8 ofrece una fidelidad cercana a BF16 (47,21 dB PSNR) con un 46,9 % menos de peso, ideal para iteracion creativa.
- Edicion de imagenes existentes en pipelines de marketing: el nodo I2I permite transformar fotos de producto manteniendo la composicion.
- Investigacion en cuantizacion de modelos generativos: las metricas PSNR/SSIM y la coincidencia top-1 del VLM por nivel sirven como referencia para estudiar el impacto de INT8/INT6/INT4 en arquitecturas hibridas AR+DiT.
- Despliegue en servidores con VRAM ajustada: INT6 (15,88 GB) reduce el pico de VRAM a 22,31 GB frente a 40,55 GB en BF16, con un 89,19 % de coincidencia top-1.

## Benchmarks y rendimiento

Metricas medidas en RTX PRO 6000 Blackwell 96 GB, 1024x1024, 50 pasos de DiT, frente a BF16:

| Nivel | VRAM pico | Tiempo DiT en caliente | PSNR DiT aislado (cabin / poster / watch) | SSIM | Top-1 / KL VLM |
|---|---|---|---|---|---|
| BF16 baseline | 40,55 GB | 21,60 s | referencia | 1,0000 | 100,0 % / 0,000 |
| INT8 ConvRot | 24,59 GB | 17,21 s (1,26x) | 47,21 / 42,83 / 38,65 dB | 0,9982 / 0,9965 / 0,9957 | 89,71 % / 0,081 |
| INT6 ConvRot | 22,31 GB | 17,95 s (1,20x) | 41,74 / 39,73 / 36,68 dB | 0,9966 / 0,9941 / 0,9933 | 89,19 % / 0,082 |
| INT4 ConvRot | 19,40 GB | 17,80 s (1,21x) | 30,44 / 30,55 / 26,37 dB | 0,9723 / 0,9650 / 0,9608 | 79,62 % / 0,316 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas de reconstruccion y fidelidad de tokens.

## Requisitos de hardware

- VRAM estimada: INT8 24,59 GB de pico, INT6 22,31 GB, INT4 19,40 GB (medidos en RTX PRO 6000).
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB para las mediciones oficiales; A100/H100 para despliegue en servidor.
- GPU de consumo: INT4 (12,91 GB de pesos) es viable en RTX 4090 (24 GB) y potencialmente en tarjetas de 16 GB; INT8 e INT6 requieren 24 GB o mas.
- Despliegue: ComfyUI >= v0.45.0 con `comfy-kitchen` y GPU CUDA; tambien standalone con `diffusers` + `comfy-kitchen>=0.2.41`.
- Streaming DynamicVRAM: ComfyUI distribuye pesos automaticamente entre GPUs de 8 a 96 GB.
- Latencia: tiempo de DiT en caliente de 17-18 s por imagen a 1024x1024 con 50 pasos, independientemente del nivel de cuantizacion.
- No se documenta soporte para llama.cpp, vLLM ni TGI (no son aplicables a este pipeline de difusion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-Image ConvRot (este) | 16B (9B + 7B) | no disponible | MIT | safetensors cuantizado | Variante cuantizada para ComfyUI |
| zai-org/GLM-Image (base) | 16B (9B + 7B) | no disponible | MIT | safetensors BF16 | Referencia sin cuantizar, 34,08 GB |
| Alternativas de difusion de imagen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion INT4 degrada notablemente la fidelidad: PSNR de 30,44 dB y solo 79,62 % de coincidencia top-1 en el VLM frente a BF16.
- El VLM autoregresivo muestrea 4096 tokens discretos, por lo que pequenos cambios en los logits producen composiciones diferentes pero validas; la comparacion directa pixel a pixel no siempre es significativa.
- Idiomas limitados a chino e ingles; no se documenta soporte de espanol.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual o limitaciones de contexto del modelo base.
- Requiere archivos de soporte adicionales (~1,68 GB) descargados desde el repositorio base en el primer uso.
- Dependencia de `comfy-kitchen` y ComfyUI >= v0.45.0; no hay soporte documentado para otros runtimes.
- Licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base zai-org/GLM-Image.
- El repositorio es de un autor individual (SUSSYEATING), no del equipo oficial de zai-org; la trazabilidad y mantenimiento no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot
- Modelo base: https://huggingface.co/zai-org/GLM-Image
- Nodo ComfyUI incluido: `ComfyUI-GLM-Image/` dentro del repositorio
- Script standalone: `glm_image_convrot.py` dentro del repositorio
- Metricas completas: `metrics/glm_vlm_teacher_forced.json` dentro del repositorio
