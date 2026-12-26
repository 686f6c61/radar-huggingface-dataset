# Xylolabs/MiniMax-H3-Image-NVFP4

## Resumen

MiniMax-H3-Image-NVFP4 es una cuantizacion en formato NVFP4 (W4A4 dinamico) del modelo de generacion de imagenes MiniMax-H3-Image, publicada por Xylolabs el 12 de diciembre de 2026. El modelo original lo desarrolla MiniMax y se distribuye como pesos abiertos bajo su licencia comunitaria; esta version cuantizada reduce el peso a 12,5 GB en un unico archivo safetensors listo para cargar en ComfyUI sin necesidad de nodos adicionales.

La cuantizacion afecta a 200 matrices del DiT (bloques `blocks.0..49`) mediante Observacion Basada en Saliencia (OBS) y se combina con el codificador de texto y el VAE originales de MiniMax, que no se cuantizan. Es relevante porque permite ejecutar un modelo de difusion de alta resolucion en GPUs con menos memoria de la que exige el checkpoint BF16 pruned, con una perdida de calidad medible (PSNR de 17,19 dB frente a BF16 pruned en modo W4A16, y 16,49 dB en W4A4 emulado).

La ficha analiza esta cuantizacion concreta, no el modelo base: los datos de arquitectura interna, numero de parametros totales y contexto no se detallan en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de MiniMax-H3-Image, 50 bloques (`blocks.0..49`) con 200 matrices cuantizadas; codificador de texto y VAE sin cuantizar |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 dinamico y W4A16); comparativa con Q4_K_M GGUF en BENCHMARKS.md |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (licencia `other`); uso sujeto a la Seccion V y al Exhibit A (Acceptable Use Policy) |
| Formato de pesos | safetensors single-file (`diffusion_models/minimax_h3_image_pruned_nvfp4.safetensors`), libreria `diffusion-single-file` |

Datos adicionales del repositorio: 12,5 GB de tamano total, 215 descargas, 0 likes, pipeline `text-to-image`, tags `comfyui`, `nvfp4`, `quantized`, `minimax-h3`, `diffusion-single-file`. Modelo base: `MiniMaxAI/MiniMax-H3-Image` (revision `8ced60068623def5b74b4d10558117cb61d6482d`).

## Arquitectura y entrenamiento

El modelo subyacente es MiniMax-H3-Image, un modelo de difusion con arquitectura DiT (diffusion transformer) para generacion de imagenes a partir de texto. Esta version de Xylolabs no reentrena el modelo: aplica cuantizacion NVFP4 sobre 200 matrices de los 50 bloques del DiT mediante OBS (Observacion Basada en Saliencia), manteniendo el codificador de texto y el VAE en su formato original. El checkpoint es un unico archivo safetensors pensado para ComfyUI, con soporte nativo de NVFP4 y sin dependencias de nodos externos, lo que simplifica el despliegue.

El resto de detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de alineacion) no se especifica en la informacion proporcionada. Tampoco se documentan innovaciones como decodificacion especulativa o mecanismos de atencion lineal para este modelo de imagen.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image) con resolucion de hasta 1024x1024 en las pruebas publicadas.
- Integracion nativa en ComfyUI mediante checkpoint single-file, con carga directa de los 200 modulos NVFP4 (verificado en NVIDIA H200).
- Funciona con el codificador de texto y el VAE originales de MiniMax-H3-Image, que deben descargarse aparte.
- Inferencia con 6 pasos de muestreo Euler simple (PDD, 6 steps), lo que reduce el coste computacional frente a muestreos mas largos.
- Compatibilidad con el ecosistema `diffusion-single-file` y con los flujos de trabajo estandar de ComfyUI (nodos nativos, sin custom nodes).
- El modelo original MiniMax-H3-Image ofrece ademas edicion de imagenes y expansion de prompts mediante API; esta cuantizacion se limita al pipeline text-to-image de ComfyUI.

## Casos de uso

- Prototipado rapido de generacion de imagenes en local: un desarrollador con una GPU de gama alta puede cargar el checkpoint de 12,5 GB en ComfyUI y generar imagenes 1024x1024 en 6 pasos, sin depender de APIs de pago.
- Flujos de trabajo de diseno grafico en ComfyUI: el formato single-file y la compatibilidad nativa con nodos estandar permiten integrar el modelo en pipelines existentes de composicion, upscaling o inpainting sin adaptar el grafo.
- Evaluacion de cuantizacion para investigadores: el repositorio publica metricas PSNR/SSIM y MSE latente frente a BF16 pruned y unpruned, lo que permite reproducir y comparar el impacto de NVFP4 en calidad de imagen.
- Despliegue en entornos con VRAM limitada: al reducir el peso a 12,5 GB en W4A4/W4A16, el modelo cabe en GPUs de 16-24 GB donde el checkpoint BF16 completo no cabria con comodidad.
- Generacion de imagenes en produccion con requisitos de control de licencia: al derivar del modelo MiniMax con licencia comunitaria, el equipo puede auditar el uso bajo los terminos del acuerdo y el Acceptable Use Policy.
- Desarrollo de herramientas para agentes de codigo: la model card incluye un prompt de inicio rapido para agentes que ejecutan el modelo en ComfyUI, util para automatizar instalaciones y pruebas de render.

## Benchmarks y rendimiento

Datos publicados por Xylolabs, medidos en NVIDIA H200 (PyTorch `2.15.0+cu132`, 1024x1024, 6 pasos PDD, 8 prompts reservados, W4A4 emulado por software en SM90) frente a BF16:

| Cuantizacion | Tamano (GB) | PSNR vs BF16 pruned (dB) | SSIM vs pruned | MSE latente vs pruned | PSNR vs BF16 unpruned (dB) | SSIM vs unpruned |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 12,538 | 17,187 | 0,75226 | 0,160061 | 17,226 | 0,74703 |
| Xylolabs NVFP4 (W4A4 dinamico, SM90 emulado) | 12,538 | 16,488 | 0,67158 | 0,240309 | 16,266 | 0,67670 |

Los resultados completos, con comparaciones frente a Q4_K_M GGUF y verificaciones de carga y render en ComfyUI estandar, estan en `BENCHMARKS.md` y `accuracy-by-size.csv` dentro del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 12,5 GB, por lo que se recomienda al menos 16 GB de VRAM para cargar pesos y buffers de activacion en 1024x1024; en la documentacion se ha validado en NVIDIA H200 (141 GB).
- GPUs recomendadas: NVIDIA H200 para la verificacion oficial (200/200 modulos NVFP4 cargados); por arquitectura, el soporte NVFP4 nativo requiere GPUs NVIDIA con soporte FP4 (Blackwell y posteriores). En GPUs SM90 el modo W4A4 se emula por software, lo que reduce el rendimiento.
- GPU de consumo: no hay datos de validacion en GPUs consumer en la informacion disponible; 12,5 GB de pesos pueden caber en GPUs de 16 GB o mas, aunque el soporte NVFP4 nativo es limitado en arquitecturas anteriores.
- Opciones de despliegue: ComfyUI con version estandar `fb1f86977b23` y `comfy-kitchen 0.2.43`; descarga mediante `hf download`; tambien hay una variante para Tenstorrent-Tensix (`Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MiniMax-H3-Image-NVFP4 (esta ficha) | no disponible | 1024x1024 en pruebas | NVFP4 single-file safetensors | MiniMax-H3-Image Community License | Hugging Face: `Xylolabs/MiniMax-H3-Image-NVFP4` |
| MiniMaxAI/MiniMax-H3-Image (original) | no disponible | 1024x1024 en pruebas | BF16 safetensors | MiniMax-H3-Image Community License | Hugging Face: `MiniMaxAI/MiniMax-H3-Image` |
| MiniMax-H3-Image Q4_K_M GGUF (referencia citada) | no disponible | no disponible | GGUF | MiniMax-H3-Image Community License | Referenciado en BENCHMARKS.md del repositorio |
| Xylolabs MiniMax-H3-Image-Tenstorrent-Tensix | no disponible | no disponible | formato Tenstorrent Tensix | MiniMax-H3-Image Community License | Hugging Face: `Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix` |

No hay datos suficientes para comparar con modelos de difusion de terceros (Stable Diffusion, Flux, etc.); no disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: PSNR de 17,19 dB en W4A16 y 16,49 dB en W4A4 frente a BF16 pruned; el modo W4A4 emulado en SM90 degrada notablemente la SSIM (0,67 frente a 0,75 de W4A16).
- La licencia es comunitaria y restrictiva: el uso y la redistribucion estan sujetos a la Seccion V y al Exhibit A (Acceptable Use Policy) del acuerdo MiniMax-H3-Image Community License. Revisar antes de uso comercial.
- El modelo es un proyecto independiente de la comunidad: no esta afiliado ni respaldado por MiniMax ni por Tenstorrent Inc. (sus marcas se mencionan solo como referencia).
- Requiere emparejarlo con el codificador de texto y el VAE originales de MiniMax-H3-Image; no es un checkpoint autonomo.
- La validacion oficial se ha hecho en NVIDIA H200 con NVFP4 nativo y en SM90 con emulacion software; no hay datos de rendimiento ni calidad en GPUs consumer.
- No hay informacion sobre sesgos del modelo base, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion.
- El repositorio tiene muy pocas descargas (215) y 0 likes, lo que indica una adopcion temprana y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Modelo base en Hugging Face: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Modelo base en ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- Repositorio GitHub de MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/minimax-h3-image-nvfp4/
- Repositorio vLLM (referencia del autor): https://github.com/vllm-project/vllm
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- API de generacion de imagenes (global): https://platform.minimax.io/docs/guides/image-generation
- API de generacion de imagenes (China): https://platform.minimax.cn/docs/guides/image-generation
- Documentacion API text-to-image: https://platform.minimax.io/docs/api-reference/image-generation-h3-generations
- Documentacion API image editing: https://platform.minimax.io/docs/api-reference/image-generation-h3-edits
- Documentacion API prompt expansion: https://platform.minimax.io/docs/api-reference/image-generation-h3-context-ir
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Plataforma de desarrollo: https://platform.minimax.io
- Web oficial de MiniMax: https://www.minimax.io
