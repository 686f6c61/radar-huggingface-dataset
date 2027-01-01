# SUSSYEATING/Show-o2-1.5B-ConvRot

## Resumen

Show-o2-1.5B-ConvRot es una versión cuantizada de show-o2-1.5B, un modelo multimodal "any-to-any" de tipo Show-o2 (cabeza de difusión más backbone Qwen2.5) desarrollado originalmente por el laboratorio showlab y quantizado por SUSSYEATING. El modelo original resuelve tanto generación de texto como comprensión de imagen-texto y generación de imagen a partir de texto (text-to-image) mediante flow matching, con un tamaño de 1.500 millones de parámetros.

La aportación de esta ficha es la cuantización ConvRot en tres niveles (INT8, INT6 e INT4) manteniendo un ancho de bit único en las 276 capas lineales del transformer (196 del backbone Qwen2.5 y 80 de la cabeza de difusión), sin capas mixtas. Los checkpoints resultantes reducen el peso de 5,66 GB (BF16) a entre 3,50 GB (INT8) y 2,55 GB (INT4), y se empaquetan como archivos `.safetensors` individuales para su uso en ComfyUI mediante el nodo personalizado ComfyUI-Show-o o directamente en Python con kernels CUDA nativos de comfy-kitchen.

El modelo es relevante en la actualidad porque permite ejecutar en GPUs de consumo (validado en una RTX 5070 de 12 GB) un sistema que unifica generación de imagen 432×432, comprensión multimodal bilingüe inglés/chino y generación de lenguaje, con reducciones de VRAM de hasta 3,08 GB respecto al baseline BF16 y aceleraciones de hasta 1,42× en generación de imagen. La licencia es Apache 2.0 y la disponibilidad es pública en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal Show-o2: backbone transformer Qwen2.5 (1,5B) con cabeza de difusión flow matching para imagen y encoder visual SigLIP-SO400m |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); un ancho de bit único en 276/276 capas lineales |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivo único); librería `diffusion-single-file` |

## Arquitectura y entrenamiento

El modelo base show-o2-1.5B combina un backbone Qwen2.5-1.5B-Instruct con una cabeza de difusión flow matching y un encoder visual SigLIP-SO400m-patch14-384. La generación de imagen opera a resolución nativa 432×432 (rejilla latente 27×27) con `do_shift=False` y `time_shifting_factor=3.0`; las resoluciones 512×512 y 1024×1024 requieren el modelo separado show-o2-1.5B-HQ. El VAE utilizado es Wan2.1_VAE.pth del modelo Wan-AI/Wan2.1-T2V-1.3B.

La cuantización ConvRot aplica una rotación (para reducir la sensibilidad a la cuantización) seguida de cuantización uniforme por tensor o asimétrica por canal, según el nivel: `int8_tensorwise` (INT8), `w6a8_int8` (INT6) y `asym_w4a8_int8` (INT4). Todas las 276 capas lineales del transformer (196 del backbone Qwen2.5 y 80 de la cabeza de difusión) se cuantizan al mismo ancho de bit; los embeddings (con `lm_head` atado), capas de normalización, encoders visuales semánticos, capas de proyección, cabeza de salida final y el VAE Wan2.1 permanecen sin cuantizar. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino (bilingüe).
- Generación de imagen a partir de texto (text-to-image) a 432×432 nativo con flow matching y 50 pasos Euler, CFG 7.5.
- Comprensión de imagen y texto (VQA, image captioning) en inglés y chino con caché KV.
- Prompting multimodal imagen-texto-a-texto.
- Modo "any-to-any": un mismo checkpoint sirve para texto, imagen y comprensión imagen-texto.
- Uso en ComfyUI mediante nodos `Showo2T2I` y `Showo2Understanding`.
- Uso directo en Python con `load_showo2_1_5b_pipeline` y kernels CUDA de comfy-kitchen.
- No incluye tool calling ni function calling documentados.
- No incluye modo de razonamiento con etiquetas think.
- No incluye visión para vídeo ni audio; solo imagen fija.

## Casos de uso

- Generación de imágenes en flujo de trabajo ComfyUI: el nodo `Showo2T2I` produce imágenes 432×432 a partir de prompts en inglés o chino usando 50 pasos Euler y CFG 7.5; el checkpoint INT8 reduce la VRAM pico de 7,66 GB a 5,58 GB frente a BF16.
- Atención visual en aplicaciones bilingües inglés/chino: el nodo `Showo2Understanding` con caché KV permite etiquetar imágenes y responder preguntas sobre ellas en los dos idiomas sin cambiar de modelo.
- Asistentes de accesibilidad: descripción automática de imágenes para usuarios con discapacidad visual, con salida en inglés o chino y latencia inferior a 1 s por imagen en GPU de consumo según las métricas del autor.
- Prototipado rápido de sistemas multimodal: un único archivo `.safetensors` de 2,55-3,50 GB cubre generación de imagen, comprensión y texto, lo que simplifica despliegues en entornos de desarrollo con una sola GPU.
- Investigación en cuantización: el repo permite comparar INT8, INT6 e INT4 frente al BF16 con métricas de proximidad (T2I Cos, SSIM, PSNR, LPIPS, MMU KL y LM KL) y reproducir el informe JSON de evaluación.
- Despliegue en equipos con GPU de consumo (RTX 5070 12 GB): la versión INT4 cabe con holgura (4,58 GB de VRAM pico) y mantiene 94,46 % de acuerdo Top-1 en MMU y 95,62 % en LM frente a BF16.
- Generación de ilustraciones o assets 432×432 en pipelines de contenido: integrable vía API Python (`generate_image`) en scripts de generación por lotes.
- Herramientas de edición creativa en ComfyUI: combinación del nodo de T2I con nodos estándar de postproceso, aprovechando el soporte nativo de la plataforma ComfyUI.

## Benchmarks y rendimiento

Métricas del autor sobre NVIDIA RTX 5070 12 GB, 432×432 T2I con 50 pasos Euler, comparadas con el baseline BF16:

| Tier | VRAM pico | Tiempo | T2I Cos | T2I SSIM | T2I PSNR | T2I LPIPS |
|---|---|---|---|---|---|---|
| BF16 Baseline | 7,66 GB | 10,73 s/img | ref | ref | ref | ref |
| INT8 ConvRot | 5,58 GB | 7,53 s/img (1,42×) | 0,9921 | 0,9224 | 28,81 dB | 0,0338 |
| INT6 ConvRot | 5,13 GB | 7,83 s/img (1,37×) | 0,9919 | 0,9177 | 27,22 dB | 0,0354 |
| INT4 ConvRot | 4,58 GB | 7,79 s/img (1,38×) | 0,9795 | 0,8418 | 21,68 dB | 0,0908 |

Comprensión multimodal (MMU) y lenguaje (LM) en inglés y chino, frente a BF16:

| Tier | MMU KL | MMU Top-1 Agreement | LM KL | LM Top-1 Agreement |
|---|---|---|---|---|
| BF16 Baseline | ref | ref | ref | ref |
| INT8 ConvRot | 0,00132 | 97,86 % | 0,00148 | 97,83 % |
| INT6 ConvRot | 0,00229 | 97,97 % | 0,00331 | 97,29 % |
| INT4 ConvRot | 0,01338 | 94,46 % | 0,02493 | 95,62 % |

No hay resultados publicados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son métricas de fidelidad frente al BF16, no de rendimiento absoluto.

## Requisitos de hardware

- GPU necesaria: CUDA (paquete `comfy-kitchen`), no se documenta soporte en CPU.
- VRAM pico de inferencia T2I 432×432: 5,58 GB (INT8), 5,13 GB (INT6), 4,58 GB (INT4); baseline BF16 7,66 GB.
- GPU validada por el autor: NVIDIA RTX 5070 de 12 GB. No se han publicado métricas para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en una RTX 5070 12 GB; el INT4 (4,58 GB pico) deja margen para modelos más pequeños de 8 GB, aunque no se documenta.
- Tamaño de archivo en disco: 3,50 GB (INT8), 3,09 GB (INT6), 2,55 GB (INT4); modelo BF16 de referencia 5,66 GB.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-Show-o (registro oficial de ComfyUI); Python con `comfy-kitchen`, `transformers`, `safetensors`, `timm`, `einops`, `huggingface_hub`.
- Latencia y throughput: T2I 432×432, 50 pasos Euler, 10,73 s/img BF16, 7,53 s/img INT8, 7,83 s/img INT6, 7,79 s/img INT4 en RTX 5070. No hay mediciones de latencia para VQA o generación de texto.
- Dependencias auxiliares descargadas automáticamente en el primer arranque: `Wan2.1_VAE.pth`, tokenizador y config de `Qwen/Qwen2.5-1.5B-Instruct` y config de `google/siglip-so400m-patch14-384`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Show-o2-1.5B-ConvRot (INT4) | 1,5B | No disponible | Texto, imagen (T2I, VQA) | Apache 2.0 | Safetensors cuantizado | Hugging Face, ComfyUI |
| showlab/show-o2-1.5B (BF16) | 1,5B | No disponible | Texto, imagen (T2I, VQA) | Apache 2.0 | Safetensors | Hugging Face |
| show-o2-1.5B-HQ (BF16) | 1,5B | No disponible | Texto, imagen (512×512, 1024×1024) | Apache 2.0 | Safetensors | Hugging Face |
| Wan2.1-T2V-1.3B (VAE proveedor) | 1,3B | No disponible | Vídeo T2V | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de comparativas face-to-face con otros modelos any-to-any como Chameleon, Show-o1 o Emu3 en la información disponible. La única comparativa cuantificada es la del propio repo frente al BF16 del mismo modelo base.

## Limitaciones y advertencias

- La cuantización INT4 degrada notablemente la generación de imagen: PSNR 21,68 dB y LPIPS 0,0908 frente a 28,81 dB y 0,0338 del INT8; en MMU Top-1 el acuerdo baja al 94,46 %. Para producción de imagen se recomienda INT8 o INT6.
- Resolución nativa 432×432; las resoluciones 512×512 y 1024×1024 requieren el modelo show-o2-1.5B-HQ separado.
- Solo inglés y chino; no hay soporte documentado de español ni de otros idiomas.
- No hay información sobre longitud de contexto, por lo que no debe asumirse una ventana mayor que la del backbone Qwen2.5-1.5B-Instruct.
- Solo imagen fija: no hay soporte de vídeo ni audio.
- Requiere kernel CUDA (`comfy-kitchen`) y GPU NVIDIA; no se documenta ejecución en CPU, Apple Silicon ni ROCm.
- Requiere descargar dependencias auxiliares (VAE Wan2.1, tokenizador Qwen2.5-1.5B-Instruct, config SigLIP-SO400m) en el primer arranque, lo que implica una descarga adicional a los 9,1 GB del repo.
- El repositorio pesa 9,1 GB e incluye los tres checkpoints cuantizados más comparativas y métricas; para uso en producción conviene descargar solo el archivo `.safetensors` elegido.
- No se han publicado advertencias sobre sesgos, pero el modelo hereda los sesgos del backbone Qwen2.5 y del entrenamiento de show-o2-1.5B, no disponibles en esta ficha.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación siempre que se conserve la atribución y el aviso de licencia.
- Los autores de la cuantización y de show-o2-1.5B no garantizan el rendimiento en otras GPUs; las cifras son específicas de una RTX 5070 12 GB.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o2-1.5B
- Repo de nodos ComfyUI: https://github.com/SUSSYEATING/ComfyUI-Show-o
- Registro ComfyUI: https://registry.comfy.org/nodes/comfyui-show-o
- Checkpoint INT8: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-ConvRot/blob/main/show-o2-1.5B-int8-convrot.safetensors
- Checkpoint INT6: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-ConvRot/blob/main/show-o2-1.5B-int6-convrot.safetensors
- Checkpoint INT4: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-ConvRot/blob/main/show-o2-1.5B-int4-convrot.safetensors
- Informe de evaluación: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-ConvRot/blob/main/metrics/showo2_1_5b_eval_report.json
- VAE Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Tokenizador Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Encoder SigLIP: https://huggingface.co/google/siglip-so400m-patch14-384
