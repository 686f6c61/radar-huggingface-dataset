# Xylolabs/MiniMax-H3-Image-NVFP4

## Resumen

MiniMax-H3-Image-NVFP4 es una cuantización de un solo archivo del modelo de difusión texto-a-imagen MiniMaxAI/MiniMax-H3-Image, publicada por Xylolabs para su uso directo en ComfyUI. No es un modelo nuevo, sino un checkpoint derivado del original de MiniMax, cuantizado a NVFP4 (FP4 E2M1 con escalas FP8 E4M3 por grupo de 16) en las 200 matrices principales del transformer, manteniendo en BF16 o FP32 las capas sensibles (token refiner, proyecciones de condición, RMSNorms, embeddings de parches y frecuencias RoPE). El objetivo es reducir el peso del modelo a 12,5 GB y permitir inferencia en GPUs con soporte de cuantización de 4 bits.

El modelo base es un transformer de difusión de 50 bloques (blocks.0..49) con text encoder Qwen3-VL-32B y un VAE ViT de 24 capas, orientado a generación de imágenes de alta resolución (1024x1024) en pocos pasos (6 pasos PDD, sampler Euler con scheduler simple). La cuantización emplea una técnica propietaria de Xylolabs ("Sequential Schur-Replay Four-Over-Six") con calibración bloque a bloque sobre 24 prompts disjuntos y 6 pasos PDD, refit de escalas Full-Hessian E4M3 y descenso de coordenadas E2M1 exacto.

Es relevante ahora porque permite ejecutar un modelo de difusión de gran tamaño en hardware consumer o de gama alta con ComfyUI estándar, a costa de una pérdida medible de calidad (PSNR de 17,19 dB frente al BF16 podado en modo W4A16). La licencia es la MiniMax-H3-Image Community License Agreement, con restricciones de uso comercial y política de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (50 bloques, blocks.0..49) con text encoder Qwen3-VL-32B y VAE ViT de 24 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas FP8 E4M3 por grupo de 16), W4A4 dinamico y W4A16; capas sensibles en BF16 y FP32 |
| Idiomas soportados | no disponible (el text encoder Qwen3-VL-32B es multilingue, pero la model card no lo detalla) |
| Licencia | minimax-h3-image-community-license-agreement |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image es un transformer de difusion con 50 bloques, cada uno con atencion (qkv_proj, out_proj) y MLP (fc1, fc2), mas un token refiner de 2 bloques, proyeccion de condicion, proyecciones AdaLN y una capa final. La cuantizacion de Xylolabs aplica NVFP4 a las 200 matrices principales (4 por bloque x 50 bloques), calibradas mediante "sequential block-by-block replay" sobre 24 prompts disjuntos con 6 pasos PDD, seleccion de escalas Four-Over-Six Schur-Replay, refit Full-Hessian E4M3 y descenso de coordenadas E2M1. Las proyecciones AdaLN se aproximan con una SVD de rango 8 (error relativo L2 maximo de 3,81e-4) y se codifican en F16; adaln_t_table, video_patch_proj, video_out y rope.inv_freq se mantienen en FP32.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO, ya que se trata de una cuantizacion de un modelo ya entrenado. La innovacion tecnica destacable es el esquema de calibracion secuencial con replay por bloques y la combinacion de cuantizacion de pesos y activaciones (W4A4 dinamico) con emulacion en SM90, ademas de la preservacion exacta de capas criticas en BF16/FP32.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 en 6 pasos con sampler Euler y scheduler simple.
- Renderizado de escenas, tipografia, objetos detallados (libelula, islas, manos, cafe) segun los prompts de evaluacion de la model card.
- Integracion nativa con ComfyUI mediante checkpoint single-file en `ComfyUI/models/diffusion_models/`.
- Compatibilidad con el text encoder MiniMax-H3 (Qwen3-VL-32B) y el VAE MiniMax-H3-Image originales.
- Soporte de cuantizacion NVFP4 con modulos `QuantizedTensor` cargados en ComfyUI (verificado en H200 con 200/200 modulos).
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio; es un modelo exclusivamente texto-a-imagen.

## Casos de uso

- Generacion de imagenes en produccion con ComfyUI: el checkpoint single-file se carga directamente en el flujo estandar de 6 pasos, lo que simplifica el despliegue en pipelines existentes sin convertir pesos.
- Prototipado rapido en GPUs de gama alta: con 12,5 GB de pesos, cabe en tarjetas con 16-24 GB de VRAM, permitiendo iterar sobre prompts y estilos sin infraestructura de datacenter.
- Creacion de assets para videojuegos o ilustracion: la resolucion de 1024x1024 y el modo de 6 pasos permiten generar variaciones de escenas y objetos con latencia baja en H200 o GPUs equivalentes.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye tablas de PSNR/SSIM frente a BF16 podado y sin podar, util para investigadores que comparan esquemas NVFP4, GGUF Q4_K_M y otros.
- Demos y entornos educativos: al ser un unico archivo safetensors, es facil de distribuir y cargar en talleres o notebooks con ComfyUI.
- Generacion de tipografia y carteles: los prompts de evaluacion incluyen "typography" y "ticket", lo que sugiere un uso orientado a texto renderizado en imagen, aunque con la perdida de calidad propia de la cuantizacion.
- Despliegue en entornos con memoria limitada: el modo W4A16 descomprime los pesos a BF16 antes de la GEMM, lo que permite ejecutar en GPUs sin soporte nativo de FP4 a costa de mayor uso de memoria temporal.

## Benchmarks y rendimiento

Los datos de la model card se midieron en NVIDIA H200 (SM90) con PyTorch 2.15.0+cu132, CUDA 13.2, TF32 desactivado, 8 prompts disjuntos, 1024x1024, 6 pasos PDD, seed 42, embeddings BF16 de Qwen3-VL-32B y VAE ViT de 24 capas en FP32.

| Modo | Tamano (GB) | PSNR vs BF16 podado (dB) | SSIM vs podado | MSE latente vs podado | PSNR vs BF16 sin podar (dB) | SSIM vs sin podar |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 12,538 | 17,187 | 0,75226 | 0,160061 | 17,226 | 0,74703 |
| Xylolabs NVFP4 (W4A4 dinamico, SM90 emulado) | 12,538 | 16,488 | 0,67158 | 0,240309 | 16,266 | 0,67670 |

Referencia: BF16 podado frente a BF16 sin podar del upstream = 22,643 dB PSNR, 0,88564 SSIM, 0,055268 MSE latente. El modo W4A4 no se midio en silicio Blackwell. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo texto-a-imagen.

## Requisitos de hardware

- VRAM estimada: 12,5 GB solo para pesos en NVFP4; el modo W4A16 descomprime a BF16 antes de la GEMM, por lo que el pico de memoria es mayor (no cuantificado en la model card).
- GPU recomendadas: NVIDIA H200 (verificado), GPUs con soporte NVFP4 (Blackwell) para W4A4 nativo; en SM90 el W4A4 se emula por software.
- Cabe en GPU consumer: si, en tarjetas con 16-24 GB de VRAM (RTX 4090, RTX 5090 o equivalentes), siempre que el runtime soporte NVFP4; no se confirma compatibilidad con GPUs sin soporte FP4.
- Opciones de despliegue: ComfyUI estandar (fb1f86977b23) con comfy-kitchen 0.2.43; descarga via `hf download`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles; solo se indica el flujo de 6 pasos PDD con sampler Euler y scheduler simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MiniMax-H3-Image-NVFP4 | no disponible | no disponible | safetensors NVFP4 (12,5 GB) | MiniMax-H3-Image Community License | Hugging Face (Xylolabs) |
| MiniMaxAI/MiniMax-H3-Image (BF16) | no disponible | no disponible | safetensors BF16 | MiniMax-H3-Image Community License | Hugging Face (MiniMaxAI) |
| Referencias Q4_K_M GGUF (Hearthscale, unsloth, Abiray) | no disponible | no disponible | GGUF Q4_K_M | segun autor | Hugging Face (terceros) |
| LSDJesus NVFP4 rival | no disponible | no disponible | NVFP4 | segun autor | Hugging Face (tercero) |

La model card menciona estos rivales y referencias GGUF en BENCHMARKS.md y accuracy-by-size.csv, pero no incluye sus cifras en la informacion proporcionada. No se dispone de comparativas con otros modelos texto-a-imagen de la misma categoria.

## Limitaciones y advertencias

- Perdida de calidad medible: 17,19 dB PSNR y 0,752 SSIM frente al BF16 podado en W4A16; en W4A4 emulado baja a 16,49 dB y 0,672 SSIM, con artefactos probables en tipografia, manos y detalles finos.
- El modo W4A4 no se ha medido en silicio Blackwell; su rendimiento real en GPUs consumer con FP4 nativo es incierto.
- La licencia MiniMax-H3-Image Community License Agreement restringe el uso comercial y la redistribucion segun la Seccion V y el Exhibit A (Acceptable Use Policy); es obligatorio revisar LICENSE, NOTICE y MODIFICATIONS.md antes de produccion.
- Riesgo de alucinacion visual y de errores en texto renderizado, agravado por la cuantizacion de 4 bits.
- No se documentan sesgos conocidos ni cobertura idiomatica; el text encoder Qwen3-VL-32B es multilingue, pero la model card no detalla el soporte.
- Dependencia de ComfyUI y comfy-kitchen 0.2.43; no hay soporte documentado para otros runtimes.
- El checkpoint esta podado (SVD rango 8 en AdaLN) ademas de cuantizado, por lo que no es equivalente bit a bit al modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/tree/8ced60068623def5b74b4d10558117cb61d6482d
- Formato alternativo Tenstorrent-Tensix: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- Hailuo AI: https://hailuoai.video
- API MiniMax: https://platform.minimax.io
- Web de MiniMax: https://www.minimax.io
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4/blob/main/accuracy-by-size.csv
- Grafico PSNR: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4/resolve/main/accuracy-psnr-dark.png
- Grafico SSIM: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4/resolve/main/accuracy-ssim-dark.png
