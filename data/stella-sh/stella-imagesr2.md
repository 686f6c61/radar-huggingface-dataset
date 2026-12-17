# stella-sh/stella-imagesr2

## Resumen

Stella ImageSR 2.0 es un paquete de pesos "all-stock" (sin reentrenamiento) publicado por stella-sh para su motor de inferencia nativo en C++20/CUDA orientado a superresolucion de imagen con el modelo Kandinsky ImageSR 2.0. El repositorio no contiene un modelo nuevo entrenado, sino los pesos originales de Kandinsky ImageSR 2.0 y del VAE de FLUX.1-schnell empaquetados junto con planes de kernel precompilados, pensados para ejecutar upscaling de 2K y 4K sin PyTorch ni Python en la ruta critica.

El interes practico esta en el rendimiento: segun la model card, el preset `fast` (cuantizacion NVFP4 en RTX 5090, FP8 en H100/RTX 4090, INT8 en RTX 3090) alcanza 0.51 s para 2K y 1.79 s para 4K en una RTX 5090 a 575 W, frente a 4.30 s y 12.04 s del eager oficial en BF16, con un pico de VRAM de 8.99 GiB. El repositorio ocupa 13.1 GB en total, aunque la descarga minima para RTX 5090 `fast` es de 2.64 GB. La licencia es Apache-2.0 y la fecha de creacion del repo es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para superresolucion de imagen (Kandinsky ImageSR 2.0, DiT) con VAE de FLUX.1-schnell |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resoluciones de salida 2K `2048²` y 4K `4096²`) |
| Tipos de cuantizacion | NVFP4 (RTX 5090 `fast`), FP8 (H100 y RTX 4090 `fast`), INT8 (RTX 3090 `fast`), BF16/FP16 sin cuantizar (`original`) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`keep-o50/keep-o50.safetensors`, `bf16/dit_bf16.safetensors`, `vae/diffusion_pytorch_model.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un paquete de pesos derivados de `kandinskylab/Kandinsky-ImageSR-2.0` (DiT para superresolucion) y del VAE de `black-forest-labs/FLUX.1-schnell`. No hay entrenamiento propio: la model card indica explicitamente "zero-trained weight packs" y "100% stock". La unica transformacion aplicada es la cuantizacion zero-shot NVFP4 del DiT original en `keep-o50/keep-o50.safetensors`, calibrada con imagenes generadas por FROMYOU, LLC, con registro de construccion en `keep-o50/build-record.json`.

El componente diferencial es el motor de inferencia C++20/CUDA de stella-sh (Apache-2.0), con soporte para `sm_86`, `sm_89`, `sm_90` y `sm_120`, dos presets (`fast` con cuantizacion nativa, SageAttention dispersa y VAE de FLUX.1-schnell; `original` sin cuantizacion y tiling oficial de 1024 px con solape 0.25) y salida determinista byte a byte en modo CUDA-graph y eager. Incluye planes de kernel precompilados para RTX 5090 (`caches/plans_sm120_*.txt`) que aceleran entre un 3.4% y un 4.9% segun preset.

## Capacidades

- Superresolucion de imagen (upscaling) de 2K (`2048²`) y 4K (`4096²`) a partir de imagenes de entrada.
- Preset `original` con fidelidad casi identica al eager oficial en BF16: 44.4-45.6 dB de PSNR y 0.0037-0.0043 de LPIPS.
- Preset `fast` con cuantizacion nativa y SageAttention dispersa para maxima velocidad.
- Inferencia determinista: misma entrada, mismos bytes en cada llamada, tanto en CUDA-graph como en modo eager.
- Integracion con ComfyUI mediante el nodo `Stella ImageSR2 Upscale` (Linux x86_64 y Windows x64).
- Ejecucion multi-GPU con el motor nativo C++20/CUDA.
- No es un modelo de texto: no tiene generacion de lenguaje, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Restauracion y ampliacion de fotografias en produccion: el preset `fast` procesa imagenes 4K en 1.79 s en RTX 5090 o 5.89 s en RTX 4090, lo que permite integrar el upscaling en pipelines de procesado por lotes sin cuello de botella.
- Generacion de assets para impresion o e-commerce: la salida de 4K con PSNR de 44-45 dB (preset `original`) es adecuada para catalogos de producto donde la fidelidad al original es critica.
- Flujos de trabajo en ComfyUI: el nodo oficial permite encadenar el upscaling despues de un modelo de generacion (por ejemplo FLUX.1-schnell, cuyo VAE se reutiliza) sin salir de la interfaz grafica.
- Servicios de upscaling como API: el motor C++20 sin Python en la ruta critica reduce el cold start a 3.24 s en RTX 5090 y evita la sobrecarga de un entorno PyTorch, lo que simplifica el despliegue en contenedores.
- Restauracion de material de archivo o patrimonio digital: el modo determinista y la fidelidad del preset `original` facilitan la reproducibilidad de resultados en proyectos con requisitos de auditoria.
- Procesado en estaciones de trabajo con GPU de gama consumer: con 10.19-11.42 GiB de VRAM pico segun preset, el modelo cabe en RTX 3090, RTX 4090 y RTX 5090, y tambien en H100 NVL para entornos de datacenter.

## Benchmarks y rendimiento

Rendimiento medido en la model card (mediana en caliente, pixeles RGB en RAM del host, `creativity = 4` en la comparativa frente a motores publicos y `creativity = 0` en la tabla por GPU):

| Motor | 2K (`2048²`) | 4K (`4096²`) | Cold start | VRAM pico |
|---|---:|---:|---:|---:|
| Stella `fast` (RTX 5090, 575 W) | 0.51 s | 1.79 s | 5.15 s | 8.99 GiB |
| OrbitQuant W4A8 (RTX 5090, 575 W) | 1.54 s | 4.43 s | 33.3 s | 6.58 GiB |
| TensorRT 11.5 FP16 (RTX 5090, 575 W) | 1.86 s | 5.25 s | 9.6 s | 13.32 GiB |
| PyTorch BF16 Eager oficial (RTX 5090, 575 W) | 4.30 s | 12.04 s | 25.0 s | 13.53 GiB |

| GPU | Preset | 2K | 4K | Cold start | VRAM pico |
|---|---|---:|---:|---:|---:|
| RTX 5090 (500 W, `sm_120`) | `fast` (NVFP4) | 0.414 s | 1.72 s | 3.24 s | 8.75 GiB |
| RTX 5090 (500 W, `sm_120`) | `original` (FP16-acc) | 2.16 s | 6.11 s | 1.86 s | 11.42 GiB |
| H100 NVL (400 W, `sm_90`) | `fast` (FP8) | 0.600 s | 2.17 s | 9.93 s | 10.44 GiB |
| H100 NVL (400 W, `sm_90`) | `original` (BF16) | 1.41 s | 3.93 s | 1.49 s | 11.22 GiB |
| RTX 4090 (350 W, `sm_89`) | `fast` (FP8) | 1.32 s | 5.89 s | 9.41 s | 10.33 GiB |
| RTX 4090 (350 W, `sm_89`) | `original` (FP16-acc) | 2.97 s | 8.28 s | 5.13 s | 11.10 GiB |
| RTX 3090 (260 W, `sm_86`) | `fast` (INT8) | 4.41 s | 12.84 s | 10.64 s | 10.19 GiB |
| RTX 3090 (260 W, `sm_86`) | `original` (FP16-acc) | 6.57 s | 18.27 s | 4.67 s | 10.97 GiB |

La propia model card advierte de que las cifras de RTX 5090 y RTX 4090 se volvieron a medir el 2026-12-05 por una reproduccion independiente en tarjetas alquiladas, y que la fila `fast` de RTX 4090 y la cifra `fast` 2K de RTX 5090 de versiones anteriores no se reprodujeron. El metodo y los inputs estan en `scripts/bench.py` del repositorio de GitHub.

## Requisitos de hardware

- VRAM pico de 8.75-8.99 GiB en RTX 5090 `fast` (NVFP4) y de 10.19-11.42 GiB en el resto de combinaciones GPU/preset.
- GPUs soportadas: RTX 5090 (`sm_120`), H100 NVL (`sm_90`), RTX 4090 (`sm_89`) y RTX 3090 (`sm_86`).
- Cabe en GPU consumer de gama alta (RTX 3090, 4090 y 5090); no se documenta soporte para GPUs de menor VRAM.
- Despliegue mediante el motor nativo C++20/CUDA de stella-sh, el nodo de ComfyUI `ComfyUI-Stella-ImageSR2` o la libreria `diffusers` (el repo esta etiquetado como `diffusers`).
- Descarga minima de 2.64 GB para RTX 5090 `fast` (`keep-o50/*`, `vae/*`, `caches/*`); 10.6 GB para todos los presets y GPUs.
- Latencia y throughput: 0.414 s (2K) y 1.72 s (4K) en RTX 5090 `fast`; 2.16 s y 6.11 s en `original`; 4.41 s y 12.84 s en RTX 3090 `fast`.

## Comparativa con modelos similares

| Alternativa | Enfoque | Rendimiento 4K (RTX 5090, 575 W) | VRAM pico | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Stella `fast` (NVFP4) | Motor C++/CUDA con cuantizacion nativa | 1.79 s | 8.99 GiB | Apache-2.0 | Hugging Face + GitHub + ComfyUI |
| OrbitQuant W4A8 | Motor publico mas rapido segun la model card | 4.43 s | 6.58 GiB | no disponible | no disponible |
| TensorRT 11.5 FP16 | Motor TensorRT | 5.25 s | 13.32 GiB | no disponible | no disponible |
| PyTorch BF16 Eager oficial | Referencia oficial de Kandinsky ImageSR 2.0 | 12.04 s | 13.53 GiB | no disponible | no disponible |

No se dispone de datos de otros modelos de superresolucion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por stella-sh: los pesos son los originales de Kandinsky ImageSR 2.0 y del VAE de FLUX.1-schnell, por lo que las limitaciones de calidad y sesgo heredan de esos modelos base.
- La cuantizacion NVFP4 del preset `fast` es zero-shot y calibrada con un conjunto de imagenes concreto (generadas por FROMYOU, LLC); puede degradar la fidelidad respecto al preset `original` en dominios alejados de esa calibracion.
- El preset `original` es el unico con metricas de fidelidad publicadas (44.4-45.6 dB PSNR, 0.0037-0.0043 LPIPS); no se publican metricas equivalentes para `fast`.
- Las cifras de rendimiento de RTX 5090 y RTX 4090 fueron corregidas tras una reproduccion independiente; conviene verificar en el propio hardware antes de fijar expectativas de produccion.
- El motor nativo solo soporta GPUs NVIDIA con `sm_86`, `sm_89`, `sm_90` y `sm_120`; no hay soporte documentado para AMD, Apple Silicon ni GPUs NVIDIA anteriores.
- El nodo de ComfyUI solo se documenta para Linux x86_64 y Windows x64.
- La licencia Apache-2.0 permite uso comercial, pero los modelos base (Kandinsky ImageSR 2.0 y FLUX.1-schnell) tienen sus propias licencias que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/stella-sh/stella-imagesr2
- Motor C++/CUDA: https://github.com/stella-sh/stella-imagesr2
- Nodo ComfyUI: https://github.com/stella-sh/ComfyUI-Stella-ImageSR2
- Tabla de benchmarks verificados: https://github.com/stella-sh/stella-imagesr2#verified-same-gpu-benchmarks-all-stock-weights
- Modelo base Kandinsky ImageSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Modelo base FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Sitio del autor: https://stella.sh
