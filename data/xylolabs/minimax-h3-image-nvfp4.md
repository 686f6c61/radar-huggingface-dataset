# Xylolabs/MiniMax-H3-Image-NVFP4

## Resumen

MiniMax-H3-Image-NVFP4 es una versión cuantizada a NVFP4 (W4A4 dinámico) del modelo de generación de imágenes texto-a-imagen MiniMax-H3-Image, desarrollado originalmente por MiniMax y empaquetado por Xylolabs como checkpoint single-file nativo para ComfyUI. Se distribuye en formato `safetensors` y se calibra mediante OBS sobre las 200 matrices del transformer DiT (`blocks.0..49`), manteniendo el resto de componentes en BF16, FP16 o FP32 según su sensibilidad numérica.

El modelo base es un DiT (Diffusion Transformer) de 50 bloques que genera imágenes a partir de texto y se integra con el flujo estándar de ComfyUI (encoder de texto MiniMax-H3 y VAE originales, 6 pasos de muestreo con solver Euler y scheduler simple). La cuantización reduce el checkpoint a 12,538 GB, lo que facilita su despliegue en GPUs con menos memoria que el modelo original en BF16.

Su relevancia actual radica en que permite ejecutar un modelo de generación de imágenes de última generación en hardware de consumo o en GPUs de centro de datos con menor huella de memoria, a cambio de una pérdida medible de fidelidad frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de 50 bloques (`blocks.0..49`) con `attn.qkv_proj`, `attn.out_proj`, `mlp.fc1`, `mlp.fc2`; token refiner de 2 bloques; adaLN con proyección de curva SVD rank-8 |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas bloqueadas FP8 E4M3 de grupo 16, W4A4 dinámico); W4A16 también medido; componentes no cuantizados en BF16, FP16 y FP32 |
| Idiomas soportados | No disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (con Acceptable Use Policy, Sección V y Exhibit A) |
| Formato de pesos | `safetensors` single-file (12,538 GB), librería `diffusion-single-file` |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image emplea una arquitectura de Diffusion Transformer (DiT) con 50 bloques transformer que procesan parches latentes de imagen condicionados por el embedding de texto. La versión NVFP4 de Xylolabs cuantiza las 200 matrices lineales principales de esos bloques (`attn.qkv_proj`, `attn.out_proj`, `mlp.fc1`, `mlp.fc2`) a FP4 E2M1 con escalas FP8 E4M3 bloqueadas de grupo 16, calibradas con OBS (Optimal Brain Surgeon) sobre datos de calibración. Los componentes del `token_refiner.blocks.0..1`, `condition_proj` y las `RMSNorms` se conservan en BF16 sin pérdida; las proyecciones `adaln_proj` usan una proyección SVD de rango 8 en F16; y `adaln_t_table`, `video_patch_proj`, `final_layer.video_out` y `rope.inv_freq` se mantienen en FP32.

No se dispone de información detallada sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base utilizó RLHF o DPO. La cuantización se realizó sobre el commit `8ced60068623` del repositorio upstream, y el autor reporta verificación de carga y renderizado en ComfyUI stock (`fb1f86977b23`) con `comfy-kitchen` 0.2.43 sobre NVIDIA H200, con las 200/200 módulos NVFP4 cargados como `QuantizedTensor`.

## Capacidades

- Generación de imágenes texto-a-imagen de alta resolución (hasta 1024x1024 en las pruebas reportadas).
- Integración directa con ComfyUI mediante workflow estándar de MiniMax-H3-Image (6 pasos, Euler, scheduler simple).
- Muestreo con PDD (probablemente decodificación progresiva o similar, según la nomenclatura del benchmark) en 6 pasos.
- Cuantización NVFP4 dinámica W4A4 que reduce el tamaño del checkpoint a 12,538 GB.
- Compatibilidad con el encoder de texto y VAE originales de MiniMax-H3-Image (no incluidos en el checkpoint).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de imágenes en ComfyUI en local: el checkpoint single-file se coloca en `ComfyUI/models/diffusion_models/` y se carga con el workflow estándar de MiniMax-H3-Image, lo que permite generar imágenes en 6 pasos sin necesidad de montar el modelo completo en BF16.
- Prototipado rápido de pipelines de difusión: al reducir el tamaño a 12,5 GB, es viable iterar sobre prompts y parámetros de muestreo en una GPU de 24 GB (por ejemplo, RTX 4090) con el modelo cuantizado, algo inviable con el BF16 completo en ese hardware.
- Investigación en cuantización de modelos de difusión: el checkpoint sirve como referencia reproducible para comparar NVFP4 W4A4 frente a W4A16, BF16 podado y BF16 sin podar, con métricas PSNR, SSIM y MSE latente ya publicadas.
- Despliegue en centros de datos con GPUs de memoria limitada: en GPUs como H200 o A100 de 40/80 GB se puede servir el modelo con menor huella de memoria y mayor throughput que la versión BF16, manteniendo el flujo de ComfyUI.
- Evaluación de fidelidad perceptual en producción: los datos de PSNR (17,187 dB W4A16 y 16,488 dB W4A4 frente a BF16 podado) permiten decidir si la pérdida de calidad es aceptable para un caso de uso concreto antes de desplegar.
- Benchmarking de kernels NVFP4 en ComfyUI: el modelo se validó con 200/200 módulos NVFP4 en H200, por lo que es útil para probar el soporte NVFP4 de ComfyUI y de `comfy-kitchen` en nuevas versiones.
- Generación de imágenes en entornos con requisitos de licencia comunitaria: al heredar la MiniMax-H3-Image Community License, encaja en proyectos que ya cumplen la Acceptable Use Policy del modelo base.

## Benchmarks y rendimiento

Datos medidos en NVIDIA H200 (PyTorch 2.15.0+cu132, 1024x1024, 6 pasos PDD, 8 prompts held-out; W4A4 emulado por software en SM90) frente a BF16:

| Modo | Tamano (GB) | PSNR vs BF16 podado (dB) | SSIM vs podado | Latent MSE vs podado | PSNR vs BF16 sin podar (dB) | SSIM vs sin podar |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 12,538 | 17,187 | 0,75226 | 0,160061 | 17,226 | 0,74703 |
| Xylolabs NVFP4 (W4A4 dinámico, SM90 emulado) | 12,538 | 16,488 | 0,67158 | 0,240309 | 16,266 | 0,67670 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible. El autor enlaza `BENCHMARKS.md` y `accuracy-by-size.csv` con comparaciones completas y referencias a GGUF `Q4_K_M`, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 12,538 GB en disco; en inferencia hay que sumar el encoder de texto MiniMax-H3 y el VAE originales (no incluidos), por lo que se recomienda al menos 24 GB de VRAM para el conjunto completo en resolución 1024x1024.
- GPU recomendadas: NVIDIA H200 (usada por el autor para la validación), A100 40/80 GB, H100. El soporte NVFP4 nativo requiere GPUs con capacidad FP4 (Blackwell o superior); en SM90 (H200) la W4A4 se emula por software.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) siempre que el encoder de texto y el VAE quepan junto al DiT cuantizado; no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: ComfyUI stock (`fb1f86977b23`) con `comfy-kitchen` 0.2.43; descarga mediante `hf download Xylolabs/MiniMax-H3-Image-NVFP4 diffusion_models/minimax_h3_image_pruned_nvfp4.safetensors --local-dir ComfyUI/models`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MiniMax-H3-Image-NVFP4 | No disponible | No disponible | safetensors single-file NVFP4, 12,538 GB | MiniMax-H3-Image Community License | Hugging Face (72 descargas) |
| MiniMaxAI/MiniMax-H3-Image (BF16) | No disponible | No disponible | safetensors (tamano no disponible) | MiniMax-H3-Image Community License | Hugging Face, API MiniMax, ModelScope |
| Xylolabs MiniMax-H3-Image-Tenstorrent-Tensix | No disponible | No disponible | Formato Tenstorrent-Tensix | MiniMax-H3-Image Community License | Hugging Face |
| Referencias GGUF `Q4_K_M` | No disponible | No disponible | GGUF | MiniMax-H3-Image Community License | Citadas en `BENCHMARKS.md`, no enlazadas en la información disponible |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables más allá de lo indicado; la comparación se limita a formato, tamaño del checkpoint y licencia.

## Limitaciones y advertencias

- Pérdida de fidelidad medible frente a BF16: PSNR de 16,488 dB y SSIM de 0,67158 en W4A4 dinámico, y 17,187 dB / 0,75226 en W4A16, frente al BF16 podado. Para aplicaciones que exijan máxima calidad visual, la versión BF16 sigue siendo la referencia.
- La cuantización W4A4 se midió emulada por software en SM90 (H200); el rendimiento y la precisión en GPUs con soporte FP4 nativo (Blackwell) pueden diferir.
- Requiere emparejarse con el encoder de texto y el VAE originales de MiniMax-H3-Image, que no están incluidos en este repositorio; sin ellos el checkpoint no es funcional.
- Licencia comunitaria con Acceptable Use Policy (Sección V y Exhibit A): el uso comercial y la redistribución están sujetos a restricciones; hay que revisar `LICENSE` y `NOTICE` antes de desplegar en producción.
- El modelo está podado (`pruned` en el nombre del fichero) además de cuantizado, por lo que la comparación con el BF16 sin podar (PSNR 16,266 dB) refleja tanto la poda como la cuantización.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas en la información disponible; al ser un modelo texto-a-imagen, los sesgos del dataset de entrenamiento del modelo base no están caracterizados aquí.
- El repositorio tiene 72 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.
- No se proporcionan datos de latencia, throughput ni requisitos de VRAM oficiales; las estimaciones de hardware son orientativas.

## Enlaces

- Hugging Face (checkpoint NVFP4): https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Commit base usado para la cuantización: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/tree/8ced60068623def5b74b4d10558117cb61d6482d
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- API global: https://platform.minimax.io/docs/guides/image-generation
- API China: https://platform.minimax.cn/docs/guides/image-generation
- Documentación API texto-a-imagen: https://platform.minimax.io/docs/api-reference/image-generation-h3-generations
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Hailuo AI: https://hailuoai.video
- Web de MiniMax: https://www.minimax.io
- Discord: https://discord.com/invite/dbMxutw7tP
