# sandpies/ComfyUI-H3-Video-Upsampler

## Resumen
H3 Video Upsampler es un nodo personalizado para ComfyUI, publicado por el usuario sandpies, que permite ampliar y redefinir vídeos generados con MiniMax H3 (o cualquier otro vídeo) directamente dentro de un flujo de trabajo de ComfyUI. No se trata de un modelo de lenguaje ni de un modelo fundacional autónomo, sino de un conjunto de herramientas (nodos, un LoRA de redefinición denominado Regen2K, un upscaler latente y varios VAEs) que orquestan el modelo base MiniMax H3 para reescalar vídeo manteniendo rostros, movimiento, sincronización labial y pista de audio originales.

El repositorio tiene 4,4 GB e incluye el LoRA `open_h3_regenerate_2k_r256pp_bf16.safetensors` (3,8 GB) en la carpeta `lora/`. El resto de pesos necesarios (modelo de difusión, VAEs de vídeo y audio, upscaler latente) se descargan de repositorios de terceros: Comfy-Org/MiniMax-H3, LBH-123-AI, Kijai, videorebirth y Alissonerdx. La licencia es "other" con el identificador `see-third-party-notices`, lo que implica que los términos de uso vienen determinados por las licencias de cada componente de terceros.

Es relevante ahora porque ofrece un pipeline práctico de upscaling de vídeo con redefinición generativa (no un simple interpolador), con dos modos de funcionamiento (`regen2k` rápido e `ic` de mayor fidelidad), gestión de memoria por chunks y tiles, y soporte para vídeos largos sin agotar la VRAM. Requiere ComfyUI v0.38.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión vídeo basado en MiniMax H3 (modelo base Comfy-Org/MiniMax-H3); nodos ComfyUI + LoRA + upscaler latente + VAEs |
| Parametros totales | no disponible (el repo pesa 4,4 GB; el LoRA Regen2K pesa 3,8 GB; el modelo de difusión pruned int8 pesa 21 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; es un modelo de vídeo, no de texto) |
| Tipos de cuantizacion | int8 (modelo de difusión `pruned_int8_convrot`, VAE de vídeo `int8_convrot`), fp32 (VAE de audio), bf16 (LoRA Regen2K, upscaler latente), fp16 (VAE SOL opcional) |
| Idiomas soportados | no disponible (condicionamiento de texto opcional en el flujo; idiomas no especificados) |
| Licencia | other / `see-third-party-notices` (sujeta a licencias de terceros) |
| Formato de pesos | safetensors (modelo de difusión, VAEs, LoRA, upscaler latente) |

## Arquitectura y entrenamiento
El componente entrenado propio del autor es el LoRA Regen2K (`open_h3_regenerate_2k_r256pp_bf16.safetensors`, 3,8 GB, bf16), un adaptador de bajo rango que se aplica sobre el modelo de difusión MiniMax H3 para la tarea de redefinición y reescalado de vídeo. El pipeline completo combina: un modelo de difusión MiniMax H3 podado y cuantizado a int8 (`minimax_h3_fl2va_pruned_int8_convrot`, 21 GB), un VAE de vídeo int8 (`minimax_h3_video_vae_int8_convrot`, 2,8 GB), un VAE de audio fp32 (`minimax_h3_audio_vae_fp32`, 0,6 GB), un upscaler latente 3D convolucional bf16 (o alternativamente un upscaler latente 2D de 0,36 GB con control de nitidez) y, opcionalmente, un VAE SOL fp16 que acelera la ejecución en torno a un 20%.

El modo `ic` (image conditioning) utiliza un modelo distinto, `minimax_h3_ref2va_int8_convrot` (34 GB), junto con el LoRA `minimax_h3_open_regenerate_2k_ic_lora_avg_rank_21_bf16` (0,2 GB), el LoRA de aceleración `minimax_h3_hyperflow_8step_v1.0` (2,8 GB) y, opcionalmente, `minimax_h3_lms_v1.0_r64` (1,2 GB) para un extra de nitidez. El modo `ic` mantiene los fotogramas originales como referencia durante la redefinición, lo que preserva mejor rostros, rótulos y bocas, a costa de ser aproximadamente 1,7 veces más lento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Upscaling de vídeo con redefinición generativa: amplía y aumenta la nitidez de vídeos, con salida objetivo de aproximadamente 1080p cuando `megapixels` se fija en 2.
- Preservación de identidad facial, movimiento, sincronización labial y pista de audio original del clip.
- Dos modos de redefinición: `regen2k` (rápido, por defecto) e `ic` (mayor fidelidad a los fotogramas originales, aproximadamente 1,7x más lento).
- Pase automático de primeros planos de rostros pequeños en la distancia (requiere OpenCV; configurable con `face_pass`: `auto`, `on`, `off`).
- Condicionamiento de texto opcional (`conditioning`) para describir el estilo visual, por ejemplo "2D anime, flat cel shading", útil en animación.
- Procesamiento de vídeo por chunks y tiles para mantener bajo el uso de memoria independientemente de la duración del vídeo.
- Nodos específicos: H3 Video Upsampler (file to file), H3 Video Upsampler (frames to frames), H3 Load Video (path), H3 Video Frames, H3 Save Video.
- Duplicación de la tasa de fotogramas en tarjetas RTX mediante `frame_gen` (por ejemplo, convertir 48 fps a 24 fps nativos con x2).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step ni multilingüismo en el sentido de modelos de lenguaje.

## Casos de uso
- Restauración y ampliación de vídeos generados con MiniMax H3: se carga el clip original, se fija `megapixels` a 2 (aproximadamente 1080p) y se ejecuta el flujo `H3_Video_Upsampler_File.json` para obtener un MP4 ampliado en `ComfyUI/output/video/` conservando el audio.
- Postproducción de clips con rostros: el modo `ic` mantiene los fotogramas originales como referencia, lo que resulta adecuado para primeros planos donde la identidad facial no debe alterarse.
- Animación 2D o cel shading: el parámetro `conditioning` permite indicar el estilo ("2D anime, flat cel shading") para guiar la redefinición y mantener la coherencia visual.
- Vídeos largos sin agotar VRAM: el nodo "file to file" mantiene bajo el consumo de memoria con independencia de la duración, y los controles `chunking` y `tiling` permiten procesar clips extensos en hardware limitado.
- Estandarización de tasa de fotogramas: para material a 48 fps, fijar `frame_rate` a 24 nativo y `frame_gen` a x2 reduce a la mitad el trabajo y conserva la sincronización labial exacta.
- Integración en flujos de ComfyUI existentes: el nodo "frames in, frames out" permite encadenar el upscaling con otros nodos de generación, edición o composición dentro de un grafo mayor.
- Mejora selectiva de detalles: el upscaler latente 2D con `sharpness` entre 1 (más fiel) y 6 (más nítido) permite ajustar el equilibrio entre fidelidad y nitidez según el tipo de contenido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma numérica; el modelo de difusión principal pesa 21 GB en int8 y el modelo del modo `ic` pesa 34 GB, por lo que se requiere hardware de gama alta para cargarlos.
- El pipeline está diseñado para reducir memoria mediante `chunking` y `tiling` (con `tile_tokens` a 0), y la instalación de ComfyUI-KJNodes reduce aún más el consumo de forma automática.
- GPU recomendadas: no se especifican modelos concretos en la información; por el tamaño de los pesos, se intuye necesidad de GPUs con VRAM amplia (A100, H100 o similares). No se confirma compatibilidad con GPUs de consumo.
- El guardado de vídeo largo sin llenar memoria y la duplicación de tasa de fotogramas (`frame_gen`) se asocian explícitamente a tarjetas RTX.
- Opciones de despliegue: ComfyUI v0.38.0 o superior, con el repositorio clonado en `ComfyUI/custom_nodes`; opcionalmente ComfyUI-KJNodes.
- Latencia y throughput: el modo `ic` es aproximadamente 1,7 veces más lento que `regen2k`; reducir `redraw_steps` de 3 a 2 es alrededor de un tercio más rápido; el VAE SOL fp16 acelera la ejecución en torno a un 20%. No se proporcionan cifras absolutas.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias
- La licencia es "other" con el identificador `see-third-party-notices`: el uso comercial está sujeto a las licencias de cada componente de terceros (Comfy-Org/MiniMax-H3, LBH-123-AI, Kijai, videorebirth, Alissonerdx), que no se detallan en la información disponible.
- El repositorio depende de archivos externos alojados en otros repositorios de Hugging Face; si estos cambian o se retiran, el flujo puede romperse.
- Requiere ComfyUI v0.38.0 o superior; el VAE SOL opcional requiere una versión de finales de octubre de 2026.
- El modo `ic` necesita descargar un modelo de difusión adicional de 34 GB, lo que incrementa notablemente los requisitos de almacenamiento y VRAM.
- El pase de rostros pequeños requiere OpenCV instalado; aunque la mayoría de instalaciones de ComfyUI lo incluyen, su ausencia limita esa función.
- El parámetro `redraw_start` por encima de 0,6 puede alterar los rostros (0,8 es más nítido pero cambia caras).
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, al no ser un modelo de lenguaje. No obstante, al ser un modelo generativo de vídeo, puede introducir artefactos o alteraciones no deseadas en el contenido redefinido.
- El repositorio tiene 0 descargas y 18 likes en el momento de la consulta, lo que indica un uso todavía muy limitado y poca validación comunitaria.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sandpies/ComfyUI-H3-Video-Upsampler
- Código en GitHub: https://github.com/sandpies/ComfyUI-H3-Video-Upsampler
- LoRA Regen2K: https://huggingface.co/sandpies/ComfyUI-H3-Video-Upsampler/blob/main/lora/open_h3_regenerate_2k_r256pp_bf16.safetensors
- Modelo base MiniMax H3 (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo de difusión principal: https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors
- Modelo de difusión para modo `ic`: https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/diffusion_models/minimax_h3_ref2va_int8_convrot.safetensors
- VAE de vídeo: https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/vae/minimax_h3_video_vae_int8_convrot.safetensors
- VAE de audio: https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/vae/minimax_h3_audio_vae_fp32.safetensors
- VAE SOL opcional: https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/vae/minimax_h3_sol_vae_fp16.safetensors
- Upscaler latente 3D (LBH-123-AI): https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/blob/main/minimax_h3_latent_upscaler_3d_conv_v1/minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors
- Upscaler latente 2D (LBH-123-AI): https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/blob/main/minimax_h3_latent_upscaler_2d_conv_v1/minimax_h3_latent_upscaler_2d_conv_v1_bf16.safetensors
- LoRA `ic` (Kijai): https://huggingface.co/Kijai/MiniMax-H3-experimental/blob/main/loras/minimax_h3_open_regenerate_2k_ic_lora_avg_rank_21_bf16.safetensors
- LoRA Hyperflow 8-step (videorebirth): https://huggingface.co/videorebirth/hyperflow/blob/main/minimax_h3_hyperflow_8step_v1.0.safetensors
- LoRA LMS opcional (Alissonerdx): https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI/blob/main/loras/minimax_h3_lms_v1.0_r64.safetensors
- ComfyUI-KJNodes: https://github.com/kijai/ComfyUI-KJNodes
