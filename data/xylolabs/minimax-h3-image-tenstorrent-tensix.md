# Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix

## Resumen

MiniMax-H3-Image-Tenstorrent-Tensix es una conversion cuantizada del modelo de generacion de imagenes MiniMax-H3-Image (texto a imagen) para su ejecucion en hardware Tenstorrent, concretamente en chips Blackhole con nucleos Tensix. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y empaqueta los pesos del modelo DiT en formato tile-packed compatible con el runtime tensix-runner. El modelo base lo desarrolla MiniMaxAI y se distribuye bajo su licencia comunitaria.

El repositorio ocupa 41.0 GB e incluye dos variantes de cuantizacion de los pesos del DiT: una en `bfloat8_b` (21,449 GB) y otra mixta `bfloat4_b`/`bfloat8_b` (19,522 GB). El codificador de texto Qwen3-VL-32B y el VAE no se incluyen cuantizados y provienen del modelo original. Esta orientado a quienes quieren generar imagenes de 1024x1024 sobre un unico chip Blackhole p300c sin depender de GPU NVIDIA.

Su relevancia es doble: por un lado, demuestra inferencia de un DiT grande (>20 GiB de pesos) en un acelerador alternativo a CUDA; por otro, publica metricas de fidelidad frente al BF16 sin podar, con PSNR de 21,687 dB y SSIM de 0,86543 para la variante bfp8 a 1024x1024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con codificador de texto Qwen3-VL-32B y VAE externos; pesos empaquetados en tiles para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark usa `text_len=128`) |
| Tipos de cuantizacion | `bfloat8_b` (bfp8) y mixta `bfloat4_b`/`bfloat8_b` (bfp4-mixed); normas, AdaLN, patch y PDD en BF16/F16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (uso y redistribucion sujetos a la seccion V y al Exhibit A, politica de uso aceptable); la utilidad `packed.py` es Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles (carpetas `bfp8/` y `bfp4-mixed/`) |

## Arquitectura y entrenamiento

El modelo es un generador texto-a-imagen basado en un diffusion transformer (DiT) con muestreo PDD (probablemente denoising tipo flow/diffusion); la model card no documenta el numero de pasos de entrenamiento, el dataset ni si hubo RLHF o DPO, por lo que esos datos figuran como no disponibles. Si se detalla la topologia interna en terminos de matrices: la variante `bfp8/` contiene 208 matrices en `bfloat8_b`, mientras que `bfp4-mixed/` cuantiza a `bfloat4_b` 50 matrices `mlp.fc2` y deja las otras 158 en `bfloat8_b`. Las capas de normalizacion, AdaLN, patch embedding y PDD se mantienen en precision BF16/F16/F32.

El trabajo de Xylolabs consiste en el particionado en tiles (tile-packed) y la cuantizacion con su herramienta tensix-bfp-gptq, aplicada al snapshot `8ced60068623` de MiniMaxAI/MiniMax-H3-Image. La ejecucion requiere el runtime tensix-runner v0.2.0 o superior y ttnn 0.83.0, sobre un chip Tenstorrent Blackhole p300c. La model card incluye ademas una variante NVFP4 equivalente publicada en otro repositorio de Xylolabs.

Las metricas de fidelidad frente al modelo BF16 sin podar a 1024x1024 son PSNR de 21,707 dB para bfp8 y 19,267 dB para bfp4-mixed; la correlacion de coeficientes de Pearson (PCC) a un paso frente a referencia FP32 a 256x256 es 0,999999 en ambas variantes.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image) a resoluciones como 512x512 y 1024x1024.
- Codificacion de prompts mediante el codificador de texto Qwen3-VL-32B del modelo base, con longitud de prompt limitada a 128 tokens en los benchmarks.
- Muestreo PDD de 6 pasos, lo que reduce el coste frente a schedulers de decenas de pasos.
- Inferencia determinista respecto a la referencia FP32 segun la metrica PCC reportada.
- Ejecucion en un unico chip Tenstorrent Blackhole p300c, sin GPUs.
- Procesado de latentes con VAE en precisiones FP16/FP32.
- No se documentan capacidades de edicion de imagen, inpainting, vision, audio, tool calling ni agentes.
- Soporte de aceleracion para NVFP4 en un repositorio hermano (Xylolabs/MiniMax-H3-Image-NVFP4).

## Casos de uso

- Generacion de ilustraciones para prototipos de producto: un equipo puede emitir prompts en castellano o ingles y obtener imagenes de 1024x1024 en menos de 10 segundos en un Blackhole p300c, utilizando la variante bfp8 si prioriza fidelidad.
- Evaluacion de aceleradores alternativos: el caso natural es comparar throughput, consumo y calidad frente a una H200 o una RTX, ya que la model card ofrece tiempos por paso (0,48 s a 512x512 y 1,58-1,63 s a 1024x1024) y consumo (77,9-80,9 W en bfp8, 70,1 W en bfp4-mixed).
- Despliegue en entornos con restricciones de consumo energetico: el consumo medido de 200-765 J por imagen permite dimensionar estaciones de generacion de baja potencia, como un TT-QuietBox 2, para laboratorios o kioscos.
- Pipeline de generacion de variantes para marketing: integrar tensix-runner en un script batch que recorra prompts con el mismo modelo, aprovechando el bajo tiempo por paso y la fidelidad consistente (PCC de 1,00000 entre latentes fria y caliente).
- Investigacion en cuantizacion: el repositorio incluye `accuracy-by-size.csv` y `BENCHMARKS.md`, utiles para estudiar el impacto de `bfloat4_b` frente a `bfloat8_b` en PSNR, SSIM y coste de memoria.
- Puesta en marcha rapida en un entorno agentico: la model card ofrece un prompt copy-paste para que un agente instale y ejecute el modelo en tensix-runner sin intervencion manual.
- Generacion de bancos de imagenes sinteticas para pruebas de modelos de vision: la ventana de 128 tokens para el prompt y las resoluciones estandar permiten construir datasets de forma reproducible.

## Benchmarks y rendimiento

Calidad a 1024x1024, 6 pasos PDD, 8 prompts reservados, medido en NVIDIA H200:

| Carpeta | Layout | Tamano (GB) | PSNR vs BF16 podado (dB) | SSIM | PSNR vs BF16 sin podar (dB) |
|---|---|---:|---:|---:|---:|
| `bfp8/` | 208 matrices `bfloat8_b`; normas/AdaLN/patch/PDD en BF16/F16/F32 | 21,449 | 21,687 | 0,86543 | 21,707 |
| `bfp4-mixed/` | 50 `mlp.fc2` en `bfloat4_b` + 158 en `bfloat8_b` | 19,522 | 18,881 | 0,80939 | 19,267 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 6 pasos PDD, `text_len=128`, tensix-runner del 2026-12-19, ttnn 0.83.0):

| Carpeta | DRAM del DiT (GiB) | Resolucion | Media en caliente (s) | s/paso | Potencia (W) | Energia (J/imagen) | PCC 1 paso vs FP32 |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp8/` | 20,58 | 512x512 | 2,86 | 0,48 | 77,9 | 222,7 | 0,999999 |
| `bfp8/` | 20,58 | 1024x1024 | 9,45 | 1,58 | 80,9 | 764,7 | 0,999999 |
| `bfp4-mixed/` | 18,78 | 512x512 | 2,86 | 0,48 | 70,1 | 200,6 | 0,999999 |
| `bfp4-mixed/` | 18,78 | 1024x1024 | 9,76 | 1,63 | 70,1 | 684,2 | 0,999999 |

La PCC de 1 paso frente a FP32 se mide a 256x256 con `max_diff <= 0.00493`; la PCC de latente fria frente a caliente es 1,00000. No se publican resultados de MMLU, HumanEval u otros benchmarks de texto porque el modelo es text-to-image.

## Requisitos de hardware

- VRAM/DRAM estimada para el DiT: 20,58 GiB en `bfp8` y 18,78 GiB en `bfp4-mixed`. Ademas hay que sumar memoria para el codificador Qwen3-VL-32B y el VAE, que no vienen cuantizados.
- Hardware objetivo: un unico chip Tenstorrent Blackhole p300c (por ejemplo, un TT-QuietBox 2). No se documenta soporte para Wormhole ni para GPUs en este repositorio.
- GPU recomendadas: no aplica a este repositorio; para el modelo base sin cuantizar se puede usar una NVIDIA H200, como en las pruebas de calidad. Existe la variante NVFP4 para GPUs NVIDIA en otro repositorio de Xylolabs.
- Cabe en GPU de consumo: no disponible para esta version; la cuantizacion a bfloat4_b reduce el peso a 18,78 GiB, cerca del limite de una RTX 4090 de 24 GB pero sin soporte de runtime Tensix en CUDA.
- Opciones de despliegue: tensix-runner v0.2.0 o superior con ttnn 0.83.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 2,86 s por imagen a 512x512 y 9,45 s a 1024x1024 en bfp8, en caliente y tras 6 pasos PDD; el coste por paso es 0,48 s y 1,58-1,63 s respectivamente.
- Consumo: 70,1-80,9 W segun variante y resolucion; la energia por imagen va de 200,6 a 764,7 J.
- Proceso de descarga: `hf download` filtrando por `packed.py` y la carpeta deseada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix (bfp8) | Cuantizacion Tensix del DiT | 21,449 GB (DRAM 20,58 GiB) | 512-1024 | 9,45 s a 1024x1024 en Blackhole p300c, PSNR 21,707 dB | MiniMax-H3-Image Community License | Hugging Face |
| Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix (bfp4-mixed) | Cuantizacion mixta Tensix | 19,522 GB (DRAM 18,78 GiB) | 512-1024 | 9,76 s a 1024x1024, PSNR 19,267 dB | MiniMax-H3-Image Community License | Hugging Face |
| Xylolabs/MiniMax-H3-Image-NVFP4 | Cuantizacion NVFP4 para NVIDIA | no disponible | no disponible | no disponible | MiniMax-H3-Image Community License | Hugging Face |
| MiniMaxAI/MiniMax-H3-Image | Modelo base en BF16 | no disponible | no disponible | referencia BF16 sin podar | MiniMax-H3-Image Community License | Hugging Face, ModelScope, API |

La informacion disponible no permite comparar con otros modelos texto-a-imagen de la misma categoria (por ejemplo, rivales de tipo DiT o difusion); las unicas alternativas documentadas son las variantes del propio modelo MiniMax-H3-Image y la version NVFP4.

## Limitaciones y advertencias

- Solo se ejecuta en Tenstorrent Blackhole p300c con tensix-runner v0.2.0+ y ttnn 0.83.0; no hay soporte documentado para CUDA, ROCm ni otros chips Tenstorrent.
- El codificador Qwen3-VL-32B y el VAE no vienen cuantizados: el requisito total de memoria y las dependencias exceden a los 18,78-20,58 GiB del DiT.
- La ventana de prompt usada en los benchmarks es de 128 tokens; no se documenta si hay truncado o comportamiento fuera de ese rango.
- La cuantizacion a `bfloat4_b` deteriora la calidad: PSNR cae de 21,707 a 19,267 dB y SSIM de 0,86543 a 0,80939 a 1024x1024.
- El modelo base se distribuye bajo la MiniMax-H3-Image Community License Agreement, no una licencia permisiva; el uso comercial y la redistribucion estan sujetos a la seccion V y al Exhibit A (politica de uso aceptable). Hay que leer `LICENSE` antes de produccion.
- Riesgo de alucinacion no evaluado: no se publican estudios sobre fidelidad al prompt, sesgos demograficos ni comportamientos indeseados.
- Idiomas soportados no disponibles: no se documenta rendimiento en castellano ni en otros idiomas.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio no incluye datos sobre requisitos de licencia del modelo base para uso comercial, revision legal necesaria por parte del usuario.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Revision del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/tree/8ced60068623def5b74b4d10558117cb61d6482d
- Variante NVFP4: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/minimax-h3-image-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- API global: https://platform.minimax.io
- Web de MiniMax: https://www.minimax.io
- FAQ de contacto (WeChat): https://platform.minimax.cn/docs/faq/contact-us
- Discord: https://discord.com/invite/dbMxutw7tP
- Hailuo AI: https://hailuoai.video
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
