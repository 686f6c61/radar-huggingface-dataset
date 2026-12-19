# Xylolabs/MiniMax-H3-Image-NVFP4

## Resumen

MiniMax-H3-Image-NVFP4 es una cuantizacion en formato NVFP4 de MiniMax-H3-Image, un modelo de difusion texto-a-imagen desarrollado por MiniMax y redistribuido en un unico fichero safetensors por Xylolabs. El modelo original pertenece a la familia MiniMax H3 y esta orientado tanto a generacion de imagenes desde texto como a edicion de imagenes. Esta variante concreta aplica cuantizacion NVFP4 (W4A4 dinamico, con emulacion software en SM90) sobre 200 matrices del DiT (bloques `blocks.0..49`), reduciendo el checkpoint a 12,538 GB.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de difusion de gran tamano en ComfyUI con pesos de 4 bits, manteniendo el text encoder y el VAE originales sin cuantizar. El autor reporta metricas de fidelidad frente a BF16 (PSNR de 17,187 dB en modo W4A16 y 16,488 dB en W4A4 dinamico emulado) medidas sobre NVIDIA H200 con 6 pasos PDD y resolucion 1024x1024.

El modelo se distribuye bajo la MiniMax-H3-Image Community License Agreement, con restricciones de uso comercial definidas en la seccion V y el Exhibit A (Acceptable Use Policy) de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer); 200 matrices en bloques `blocks.0..49` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 dinamico), con variante W4A16 reportada en benchmarks |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement |
| Formato de pesos | safetensors (checkpoint single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image es un modelo de difusion de tipo DiT (diffusion transformer) para generacion y edicion de imagenes. La variante NVFP4 cuantiza 200 matrices de los bloques `blocks.0..49` mediante OBS (Optimal Brain Surgeon), un metodo de cuantizacion con correccion de error. El checkpoint resultante se distribuye como fichero unico compatible con ComfyUI y debe emparejarse con el text encoder y el VAE originales sin cuantizar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO en la informacion proporcionada. El autor indica que la cuantizacion W4A4 se midio mediante emulacion software en SM90 (arquitectura Hopper), por lo que el rendimiento real en hardware con soporte nativo NVFP4 puede diferir.

## Capacidades

- Generacion de imagenes texto-a-imagen (pipeline `text-to-image`).
- Edicion de imagenes, segun la documentacion del modelo base MiniMax-H3-Image.
- Expansion de prompts (prompt expansion), documentada en la API del modelo base.
- Ejecucion en ComfyUI como checkpoint single-file con soporte NVFP4 nativo.
- Carga verificada de los 200 modulos NVFP4 en NVIDIA H200.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de imagenes en flujos de trabajo de ComfyUI: el checkpoint se carga directamente en ComfyUI (`fb1f86977b23`, `comfy-kitchen 0.2.43`) con 6 pasos Euler simple, lo que permite integrar el modelo en pipelines existentes de generacion de imagenes sin reentrenamiento.
- Prototipado en hardware Hopper: al estar cuantizado en NVFP4 y ocupar 12,538 GB, es adecuado para pruebas de generacion a 1024x1024 en GPUs con soporte de precision de 4 bits, reduciendo el coste de memoria frente a BF16.
- Edicion de imagenes asistida: el modelo base soporta edicion de imagenes, por lo que esta variante puede emplearse en tareas de modificacion de imagenes existentes dentro de ComfyUI.
- Expansion de prompts para generacion: la funcionalidad de prompt expansion del modelo base permite refinar descripciones textuales antes de la generacion, mejorando la fidelidad del resultado.
- Evaluacion comparativa de cuantizacion: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten comparar la fidelidad de NVFP4 frente a BF16 y frente a referencias GGUF `Q4_K_M`, util para decidir el formato de despliegue.
- Despliegue en entornos con VRAM limitada: la reduccion a 12,538 GB facilita ejecutar el modelo en GPUs donde la version BF16 no cabria, a costa de la perdida de fidelidad documentada (PSNR de 16,488 dB en W4A4 dinamico).

## Benchmarks y rendimiento

Mediciones reportadas por el autor en NVIDIA H200 (PyTorch `2.15.0+cu132`, 1024x1024, 6 pasos PDD, 8 prompts held-out, W4A4 emulado en SM90) frente a BF16:

| Modo | Tamano (GB) | PSNR vs BF16 pruned (dB) | SSIM vs pruned | Latent MSE vs pruned | PSNR vs BF16 unpruned (dB) | SSIM vs unpruned |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 12,538 | 17,187 | 0,75226 | 0,160061 | 17,226 | 0,74703 |
| Xylolabs NVFP4 (W4A4 dinamico, SM90 emulado) | 12,538 | 16,488 | 0,67158 | 0,240309 | 16,266 | 0,67670 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de generacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 12,538 GB en disco; la VRAM necesaria depende ademas del text encoder y el VAE sin cuantizar, cuyo consumo no se detalla en la informacion disponible.
- GPU recomendadas: NVIDIA H200, donde el autor verifico la carga de los 200 modulos NVFP4 y realizo las mediciones.
- Compatibilidad con consumer GPU: no disponible; NVFP4 requiere hardware con soporte nativo de precision de 4 bits, y las mediciones W4A4 se realizaron mediante emulacion software en SM90.
- Opciones de despliegue: ComfyUI (version `fb1f86977b23` con `comfy-kitchen 0.2.43`), mediante descarga del fichero `diffusion_models/minimax_h3_image_pruned_nvfp4.safetensors` en `ComfyUI/models`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/MiniMax-H3-Image-NVFP4 | NVFP4 (safetensors) | 12,538 GB | MiniMax-H3-Image Community License | Cuantizacion W4A4 dinamica del DiT |
| Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix | Tenstorrent-Tensix | no disponible | MiniMax-H3-Image Community License | Formato alternativo del mismo modelo base |
| MiniMaxAI/MiniMax-H3-Image (BF16) | BF16 | no disponible | MiniMax-H3-Image Community License | Modelo base sin cuantizar |
| Referencias GGUF `Q4_K_M` | GGUF | no disponible | no disponible | Citadas en `BENCHMARKS.md` como comparacion |

No se dispone de datos de otros modelos de generacion de imagenes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad frente a BF16: PSNR de 17,187 dB (W4A16) y 16,488 dB (W4A4 dinamico), con SSIM de 0,75226 y 0,67158 respectivamente; en produccion puede ser insuficiente para casos que exijan alta fidelidad.
- Las metricas W4A4 se obtuvieron mediante emulacion software en SM90, por lo que el rendimiento en hardware con NVFP4 nativo no esta verificado en la informacion disponible.
- Requiere emparejarse con el text encoder y el VAE originales sin cuantizar; no es un checkpoint autonomo.
- Licencia restrictiva: el uso y la redistribucion estan sujetos a la seccion V y al Exhibit A (Acceptable Use Policy) de la MiniMax-H3-Image Community License Agreement; es necesario revisar las restricciones de uso comercial antes de desplegar.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de idioma ni de contexto.
- El modelo esta orientado exclusivamente a generacion y edicion de imagenes; no ofrece capacidades de texto, codigo ni razonamiento.
- El numero de descargas (123) y likes (0) indica un uso muy limitado, sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Revision del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/tree/8ced60068623def5b74b4d10558117cb61d6482d
- Formato alternativo Tenstorrent-Tensix: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Familia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- API global: https://platform.minimax.io/docs/guides/image-generation
- API China: https://platform.minimax.cn/docs/guides/image-generation
- Documentacion API texto-a-imagen (EN): https://platform.minimax.io/docs/api-reference/image-generation-h3-generations
- Documentacion API edicion de imagenes (EN): https://platform.minimax.io/docs/api-reference/image-generation-h3-edits
- Documentacion API expansion de prompts (EN): https://platform.minimax.io/docs/api-reference/image-generation-h3-context-ir
- Aplicacion web: https://hailuoai.video/
- Aplicacion web China: https://hailuoai.com/
- Aplicacion de escritorio: https://agent.minimax.io/
- Aplicacion de escritorio China: https://agent.minimax.cn
- ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- Discord: https://discord.com/invite/dbMxutw7tP
