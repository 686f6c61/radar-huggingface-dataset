# OrientLuna/MiniMini-H3-Ref2VA

## Resumen

MiniMini-H3-Ref2VA es una versión cuantizada y compactada del modelo MiniMax-H3 Ref2VA de MiniMaxAI, orientada a generación multimodal de vídeo y audio a partir de referencias (reference-to-video-and-audio). El checkpoint, publicado por el usuario OrientLuna, reduce el modelo original a 9,29 GiB mediante cuantización SVDQuant con formato mixto W3A8/W4A8 y ancho FFN completo de 14336 en los 50 bloques, lo que permite ejecutar la generación de vídeo con audio sincronizado en GPUs de consumo de 16 GB, y en configuraciones ajustadas dentro de 12 GB de VRAM usando un codificador de texto ligero.

La relevancia actual del modelo radica en que acerca la generación de vídeo con audio a hardware de consumo: la versión v1.1 elimina los desajustes de forma FFN respecto a la v1.0 podada, mantiene compatibilidad total con LoRA de la comunidad y con los adaptadores pi-H3 de 4 pasos (`zero_skipped_lora: true`), y ofrece flujos de trabajo listos para ComfyUI. El modelo se distribuye bajo la licencia comunitaria de MiniMax-H3 y requiere un runtime específico (OrbitX2V / ComfyUI-OrbitX2V) para cargar el formato cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de MiniMax-H3; DiT/UNET de difusion con VAE de vídeo y audio) |
| Parametros totales | no disponible (checkpoint cuantizado de 9,29 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SVDQuant con formato mixto W3A8/W4A8 (int8 en activaciones) |
| Idiomas soportados | no disponible (la model card menciona inglés y mandarín en los prompts de ejemplo) |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (checkpoint `minimini-h3-ref2va-fullwidth-svdq-v1.1.safetensors`) |

## Arquitectura y entrenamiento

El checkpoint es un derivado cuantizado del modelo base MiniMaxAI/MiniMax-H3, especializado en la tarea Ref2VA (reference-to-video-and-audio). La arquitectura subyacente corresponde a un modelo de difusión para vídeo y audio (DiT/UNET) con VAE de vídeo y VAE de audio, según se deduce de los modelos complementarios requeridos (`minimax_h3_video_vae_fp16.safetensors`, `minimax_h3_audio_vae_fp32.safetensors` y el codificador de texto `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`). El checkpoint usa ancho FFN completo de 14336 en los 50 bloques, lo que elimina los desajustes de forma de la versión v1.0 podada y permite aplicar LoRA de la comunidad sin capas saltadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card indica que la versión v1.1 restaura la fidelidad audio-visual con una reducción del 27,0 % de deriva L2 relativa en audio respecto a la base v1.1 predestilación, y que es compatible con los adaptadores pi-H3 de 4 pasos de Lakonik. El formato de cuantización SVDQuant con W3A8/W4A8 es la innovación técnica principal del derivado.

## Capacidades

- Generación de vídeo a partir de referencias de imagen (`<Picture i>`), vídeo (`<Video k>`) y audio (`<Audio j>`).
- Generación de audio sincronizado con el vídeo a 32 kHz estéreo, incluyendo diálogo hablado con sincronización labial.
- Salida de vídeo a 1024×576 y 124 fotogramas.
- Reference-to-video-and-audio (Ref2VA) multimodal con múltiples referencias combinadas.
- Vídeo-a-vídeo con audio de referencia (`--ref-video` y `--ref-audio`).
- Compatibilidad con LoRA de la comunidad y adaptadores pi-H3 de 4 pasos.
- Alineación de rejilla de fotogramas (17k+5) y sincronización exacta de duración de audio en el CLI.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es de generación de medios.

## Casos de uso

- Generación de vídeo publicitario con personaje de referencia: usar una imagen de personaje (`<Picture 1>`) y una escena (`<Picture 2>`) para producir un plano de 124 fotogramas con diálogo sincronizado, adecuado para prototipado rápido de anuncios en GPU de 16 GB.
- Doblaje y sincronización labial: introducir una línea de diálogo entrecomillada en el prompt para generar habla en inglés o mandarín con sincronización labial, útil para localización de contenido.
- Creación de vídeo con audio ambiental: describir explícitamente el paisaje sonoro (por ejemplo, café lluvioso) sin diálogo para evitar que se active el condicionamiento de habla.
- Vídeo-a-vídeo con referencia de acción: usar `--ref-video` para transferir movimiento o acción de un vídeo de referencia a un nuevo plano con audio sincronizado.
- Prototipado de escenas en ComfyUI: arrastrar `workflow_comfyui_16g.json` o `workflow_comfyui_12g_platos_key.json` para generar escenas multimodales sin escribir código.
- Generación de efectos de sonido (SFX) junto con vídeo: la model card recomienda el codificador ligero Plato's Key para visuales, SFX e inglés en GPUs de 12 GB.
- Investigación en cuantización de modelos de difusión: el checkpoint sirve como caso de estudio de SVDQuant W3A8/W4A8 con ancho FFN completo y compatibilidad LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB para el flujo estándar con codificador de texto de 32B; hasta 12 GB de VRAM en el pipeline completo usando el codificador ligero Plato's Key (`Alissonerdx/TE-PK-Minimax-H3` con Qwen3.5-9B INT8 o 2B), con al menos 24 GB de RAM de sistema.
- GPU recomendadas: no se especifican modelos concretos; se requiere GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB y, con el flujo Plato's Key, en GPUs de 12 GB.
- Opciones de despliegue: ComfyUI con el nodo `OrientLuna/ComfyUI-OrbitX2V` (>= 0.5.2, recomendado >= 0.5.4) y `comfy-kitchen >= 0.2.42`; CLI `orbit-x2v` (>= 0.5.2, recomendado >= 0.5.4); no es compatible con el nodo estándar `Load Diffusion Model` de ComfyUI.
- Latencia y throughput: no disponibles; la model card menciona generación en 4 pasos con los adaptadores pi-H3, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Ref2VA v1.1 | no disponible (9,29 GiB cuantizado) | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face |
| MiniMini-H3-Ref2VA v1.0 (podado) | no disponible (8,8 GiB cuantizado) | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Requiere un runtime específico (OrbitX2V o ComfyUI-OrbitX2V >= 0.5.2, recomendado >= 0.5.4) y `comfy-kitchen >= 0.2.42`; no funciona con el cargador estándar de ComfyUI.
- La licencia es la licencia comunitaria de MiniMax-H3, con posibles restricciones para uso comercial que deben revisarse en el archivo LICENSE.
- El modelo está cuantizado a W3A8/W4A8, lo que puede introducir degradación de calidad frente al modelo base en algunos casos.
- La model card advierte de que el flujo con Plato's Key (12 GB) es mejor para visuales, SFX e inglés, y que para habla en mandarín nítida se prefiere el codificador de 32B (16 GB+).
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Idiomas soportados: no disponibles de forma explícita; los ejemplos mencionan inglés y mandarín.
- El prompt debe incluir la línea de diálogo entrecomillada para activar el habla; omitirla y describir el paisaje sonoro evita activar el condicionamiento de habla de forma no deseada.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Ref2VA
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Codificador ligero Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelos complementarios: https://huggingface.co/Comfy-Org/MiniMax-H3
- Notas de versión: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA/blob/main/RELEASE_NOTES.md
- README en chino: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA/blob/main/README_zh.md
