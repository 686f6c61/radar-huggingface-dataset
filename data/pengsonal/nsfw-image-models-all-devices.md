# pengsonal/NSFW-Image-Models-All-Devices

## Resumen

NSFW-Image-Models-All-Devices es un repositorio índice mantenido por el usuario pengsonal en Hugging Face que agrupa checkpoints de generación de imagen texto-a-imagen sin filtrado de seguridad (uncensored/NSFW), clasificados por requisitos de VRAM para que el usuario elija el modelo que cabe en su GPU. No es un modelo entrenado por el autor: es una colección curada que aloja 7 archivos redistribuibles (40,53 GB en total) y enlaza a los repositorios originales de otros 10 checkpoints.

La colección cubre tres familias técnicas: Stable Diffusion 1.5 (sobre 2,13 GB por checkpoint, orientada a GPUs de 4-6 GB), SDXL/Pony/Illustrious (sobre 6,94-7,11 GB, para 8-12 GB de VRAM) y modelos más grandes como Chroma (8.899.983.424 parámetros totales, derivado de FLUX.1-schnell), Z-Image Turbo NSFW v2 y Flux. La licencia es mixta: cada archivo conserva la licencia de su modelo de origen (Apache-2.0 para Chroma y Z-Image, otras para el resto), tal como se detalla en la sección de licencias del propio repositorio.

Es relevante para desarrolladores que ejecutan generación de imagen local en ComfyUI o Forge/A1111 y necesitan una referencia rápida de compatibilidad entre tamaño de archivo, VRAM disponible y ficheros auxiliares (text encoder, VAE) requeridos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de modelos de difusión: Stable Diffusion 1.5, SDXL (incluye derivados Pony e Illustrious), Chroma (8,9B, base FLUX.1-schnell), Z-Image Turbo y Flux |
| Parametros totales | 8.899.983.424 (metadatos del Hub para el conjunto de pesos); variable por checkpoint: SD 1.5 sobre 860M, SDXL sobre 2,6B, Chroma 8,9B |
| Parametros activos | No disponible (no es una arquitectura MoE) |
| Longitud de contexto | No disponible (modelos de difusión texto-a-imagen) |
| Tipos de cuantizacion | FP16/BF16 (safetensors) y GGUF Q4_0 y Q8_0 (Chroma, Z-Image) |
| Idiomas soportados | No disponibles (prompts en inglés recomendados por los modelos base; no documentado) |
| Licencia | Mixta (license: other, license_name: mixed-licenses); Chroma y Z-Image bajo Apache-2.0; el resto hereda la licencia de su repositorio original |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: redistribuye checkpoints de terceros. La componente técnica se divide en tres escalones. El primero es Stable Diffusion 1.5, un modelo de difusión latente con UNet de aproximadamente 860M parámetros y autoencoder KL, del que se alojan dos finetunes fotorrealistas en fp16 sin EMA (2,13 GB cada uno). El segundo es SDXL, de mayor resolución nativa, con sus variantes Pony Diffusion v6 XL e Illustrious XL, orientadas a estilización ilustrada y anime; los checkpoints ocupan unos 6,94-7,11 GB en fp16. El tercero incluye Chroma1-HD, un modelo de 8,9B parámetros derivado de FLUX.1-schnell y distribuido con cuantizaciones GGUF Q4_0 (5,43 GB) y Q8_0 (9,74 GB) además de bf16 (17,80 GB), y Z-Image Turbo NSFW v2, un finetune NSFW distribuido en Q8_0 (7,22 GB) y bf16 (12,57 GB).

Los GGUF del repositorio contienen únicamente el modelo de difusión, por lo que ComfyUI o Forge requieren el text encoder y el VAE correspondientes; en el caso de Chroma se indica que necesita T5 XXL (9,79 GB en fp16 o 4,89 GB en fp8). No hay información sobre datasets, número de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones de entrenamiento, ya que el autor no entrena modelos y los repositorios enlazados no se documentan aquí.

## Capacidades

- Generación de imágenes texto-a-imagen en modelos de difusión latente, con resolución nativa de 512x512 en SD 1.5 y sobre 1024x1024 en SDXL, Chroma y Flux.
- Fotorrealismo orientado a retrato y cuerpo humano en las variantes "Photoreal" (Realistic Vision, CyberRealistic, RealVisXL, Juggernaut XL).
- Estilización ilustrada y anime en Pony Diffusion v6 XL, Illustrious XL y NoobAI XL 1.1.
- Generación sin filtro de contenido (uncensored/NSFW) en los finetunes etiquetados como tales.
- Ejecución local con cuantización GGUF para reducir requisitos de VRAM en Chroma y Z-Image.
- Integración con ComfyUI mediante el nodo Unet Loader (GGUF) para ficheros .gguf y con el cargador de checkpoints para safetensors.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, visión ni audio; no es un modelo multimodal de entrada de texto general.

## Casos de uso

- Generación de imagen local en GPUs de gama media: con 8 GB de VRAM se puede cargar Chroma1-HD Q4_0 (5,43 GB) más los encoders, o bien SDXL fp16 (6,94 GB) con margen muy ajustado, según la regla del autor de sumar 2-4 GB de VRAM adicional para text encoder, VAE y latentes.
- Flujos de trabajo en ComfyUI: el nodo Unet Loader (GGUF) permite cargar los ficheros .gguf de Chroma y Z-Image directamente, lo que simplifica pipelines de generación por lotes con memoria limitada.
- Pipelines de Forge/A1111: los checkpoints safetensors de SD 1.5 y SDXL se colocan en `models/Stable-diffusion` y se seleccionan desde la interfaz, siendo la vía más directa para usuarios que ya usan estas interfaces.
- Prototipado de modelos Photoreal en hardware consumer: Realistic Vision V5.1 y CyberRealistic V9 (2,13 GB) son el escalón mínimo para GPUs de 4-6 GB, útiles para pruebas de concepto antes de escalar a SDXL o Flux.
- Selección guiada por hardware en equipos de investigación: la tabla del repositorio permite asignar un checkpoint a cada máquina del clúster según su VRAM, evitando descargas innecesarias de 17-18 GB en nodos con poca memoria.
- Generación ilustrada/anime: Pony Diffusion v6 XL, Illustrious XL v0.1 y NoobAI XL 1.1 cubren estilos de ilustración con checkpoints SDXL de ~7 GB y funcionan en GPUs de 8-12 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un índice de descargas y no incluye métricas de calidad (FID, CLIP score, evaluaciones humanas) ni comparativas de rendimiento entre los modelos listados.

## Requisitos de hardware

- VRAM estimada: el autor recomienda planificar "tamaño del archivo + 2-4 GB de VRAM" para text encoders, VAE y latentes, salvo que la model card del modelo original indique otra cosa.
- SD 1.5 (Realistic Vision V5.1 fp16, CyberRealistic V9 fp16): archivo de 2,13 GB; apto para 4-6 GB de VRAM.
- Chroma1-HD Q4_0: archivo de 5,43 GB; apto para 8 GB de VRAM, más T5 XXL (9,79 GB en fp16 o 4,89 GB en fp8).
- SDXL/Pony/Illustrious (PornWorks, CyberRealistic Pony, RealVisXL V5.0, CyberRealistic XL Play V10.0, Pony Diffusion V6 XL, Illustrious XL v0.1, Juggernaut XL v9, NoobAI XL 1.1): archivos de 6,94-7,11 GB; aptos para 8-12 GB de VRAM.
- Z-Image Turbo NSFW v2 Q8_0: 7,22 GB; Chroma1-HD Q8_0: 9,74 GB; ambos para 12-16 GB de VRAM.
- PornWorks Flux checkpoint: 11,90 GB; para 12-16 GB de VRAM más encoders.
- Z-Image Turbo NSFW v2 bf16: 12,57 GB; para 16-24 GB de VRAM.
- Chroma1-HD bf16: 17,80 GB; para 24 GB o más de VRAM.
- Qwen-Image-2.1 Uncensored Omni Quantized: tamaño no disponible, remite a la model card del repositorio enlazado.
- GPU recomendadas: no hay recomendaciones específicas por modelo en el repositorio; la asignación se hace por tramos de VRAM (4-6 GB, 8 GB, 8-12 GB, 12-16 GB, 16-24 GB, 24 GB+).
- Cabe en GPU consumer: sí, desde tarjetas de 4-6 GB para SD 1.5 hasta 24 GB para Chroma en bf16; no se citan modelos concretos como RTX 4090, A100 o H100.
- Opciones de despliegue: ComfyUI (checkpoints safetensors o nodo Unet Loader GGUF), Forge/A1111 (solo safetensors de SD 1.5 y SDXL), Diffusers (checkpoint completo con el pipeline correspondiente) y descarga mediante el CLI de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El repositorio agrupa varias alternativas de la misma categoría (generación local de imagen con checkpoints fotorrealistas e ilustrados), por lo que la comparativa se hace entre los propios tramos de VRAM:

| Modelo | Tamaño archivo | VRAM objetivo | Formato | Licencia |
|---|---|---|---|---|
| Realistic Vision V5.1 fp16 | 2,13 GB | 4-6 GB | safetensors | heredada del modelo original (no disponible en la información) |
| CyberRealistic V9 fp16 | 2,13 GB | 4-6 GB | safetensors | heredada del modelo original (no disponible en la información) |
| Chroma1-HD Q4_0 | 5,43 GB | 8 GB | GGUF | Apache-2.0 |
| CyberRealistic Pony V18.0 F16 / RealVisXL V5.0 fp16 | 6,94 GB | 8-12 GB | safetensors | heredada del modelo original |
| Illustrious XL v0.1 / NoobAI XL 1.1 | 6,94-7,11 GB | 8-12 GB | safetensors | heredada del modelo original |
| Z-Image Turbo NSFW v2 Q8_0 | 7,22 GB | 12-16 GB | GGUF | Apache-2.0 |
| Chroma1-HD Q8_0 | 9,74 GB | 12-16 GB | GGUF | Apache-2.0 |
| Chroma1-HD bf16 | 17,80 GB | 24 GB+ | safetensors | Apache-2.0 |

No hay datos de rendimiento (calidad visual, velocidad) que permitan comparar objetivamente los modelos entre sí; la única diferenciación documentada es tamaño, formato, VRAM requerida y licencia.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio agrupa modelos NSFW y el propio autor indica "18+ fictional adults only"; el uso con contenido de personas reales no identificadas o menores es una violación legal y ética en la mayoría de jurisdicciones.
- Licencias mixtas: cada archivo mantiene la licencia de su repositorio de origen; antes de uso comercial hay que verificar cada modelo por separado, ya que el repositorio enlaza la sección "sources and license" y no unifica condiciones.
- Los GGUF del repositorio contienen solo el modelo de difusión; ejecutarlos sin el text encoder y el VAE correctos produce fallos o resultados incorrectos. Chroma exige T5 XXL, que suma 4,89-9,79 GB adicionales de memoria.
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero los modelos de difusión pueden generar anatomías incorrectas, artefactos y contenido no solicitado.
- Sesgos: no hay documentación sobre sesgos en la información disponible; los finetunes NSFW de terceros pueden arrastrar sesgos de sus datasets de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni revisión independiente de los ficheros redistribuidos.
- Idiomas: no documentados; los modelos de difusión SD/SDXL/Flux suelen responder mejor a prompts en inglés.
- Este repositorio no ofrece benchmarks, ejemplos de salida ni demos verificables; la calidad de cada modelo depende del checkpoint original, que no se ha evaluado aquí.

## Enlaces

- Repositorio principal: https://huggingface.co/pengsonal/NSFW-Image-Models-All-Devices
- Realistic Vision V5.1 fp16: https://huggingface.co/pengsonal/NSFW-Image-Models-All-Devices/resolve/main/Realistic_Vision_V5.1_fp16-no-ema.safetensors
- CyberRealistic V9 FP16: https://huggingface.co/pengsonal/NSFW-Image-Models-All-Devices/resolve/main/CyberRealistic_V9_FP16.safetensors
- Chroma1-HD Q4_0: https://huggingface.co/pengsonal/NSFW-Image-Models-All-Devices/resolve/main/Chroma1-HD-Q4_0.gguf
- PornWorks Real Porn Photo v04: https://huggingface.co/pengsonal/NSFW-Image-Models-All-Devices/resolve/main/pornworksRealPornPhoto_v04.safetensors
- CyberRealistic Pony V18.0 F16: https://huggingface.co/pengsonal/NSFW-Image-Models-All-Devices/resolve/main/CyberRealisticPony_V18.0_F16.safetensors
- Z-Image Turbo NSFW v2 Q8_0: https://huggingface.co/pengsonal/NSFW-Image-Models-All-Devices/resolve/main/z_image_nsfw_v2-Q8_0.gguf
- Chroma1-HD Q8_0: https://huggingface.co/pengsonal/NSFW-Image-Models-All-Devices/resolve/main/Chroma1-HD-Q8_0.gguf
- RealVisXL V5.0: https://huggingface.co/SG161222/RealVisXL_V5.0
- CyberRealistic XL Play V10.0: https://huggingface.co/cyberdelia/CyberRealisticXL
- Pony Diffusion V6 XL: https://huggingface.co/LyliaEngine/Pony_Diffusion_V6_XL
- Illustrious XL v0.1: https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
- Juggernaut XL v9: https://huggingface.co/RunDiffusion/Juggernaut-XL-v9
- NoobAI XL 1.1: https://huggingface.co/Laxhar/noobai-XL-1.1
- PornWorks Flux checkpoint: https://huggingface.co/AI-Porn/pornworks-nude-people-photo-realistic-nsfw-flux-1d-checkpoint
- Z-Image Turbo NSFW v2 bf16: https://huggingface.co/tewea/z_image_turbo_bf16_nsfw
- Chroma1-HD bf16: https://huggingface.co/lodestones/Chroma1-HD
- Qwen-Image-2.1 Uncensored Omni Quantized: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Sección de licencias y fuentes del repositorio: https://huggingface.co/pengsonal/NSFW-Image-Models-All-Devices#sources-and-license
