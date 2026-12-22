# Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix

## Resumen

MiniMax-H3-Image-Tenstorrent-Tensix es una redistribución cuantizada del modelo de generación de imágenes MiniMax-H3-Image de MiniMaxAI, empaquetada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (en concreto, una única chip Blackhole p300c). El repositorio no contiene el modelo original en formato estándar, sino los pesos del DiT (Diffusion Transformer) en disposición de mosaico ("tile-packed") con cuantización de bloque bfloat8_b y bfloat4_b, junto con la utilidad `packed.py` para cargarlos mediante `tensix-runner`. El codificador de texto Qwen3-VL-32B y el VAE se toman del repositorio upstream de MiniMax.

El interés de esta ficha radica en que demuestra una vía de despliegue de un modelo text-to-image de gran tamaño (41 GB de repositorio, 21,4 GB en bfp8 y 19,5 GB en bfp4-mixed) fuera del ecosistema GPU convencional, con métricas de fidelidad (PSNR/SSIM frente a BF16 podado) y de eficiencia energética medidas sobre hardware Tenstorrent. Es relevante ahora porque permite evaluar si la cuantización de bloque bfloat8_b/bfloat4_b conserva calidad suficiente para producción y qué coste energético implica frente a GPU.

La información disponible no detalla el número de parámetros del modelo base ni los idiomas soportados; estos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con codificador de texto Qwen3-VL-32B y VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se menciona `text_len=128` en los benchmarks de inferencia) |
| Tipos de cuantizacion | bfloat8_b (208 matrices) en `bfp8/`; bfloat4_b en 50 matrices `mlp.fc2` + bfloat8_b en 158 matrices en `bfp4-mixed/`; normas, AdaLN, patch y PDD en BF16/F16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (código `packed.py` bajo Apache-2.0) |
| Formato de pesos | safetensors, tile-packed para Tenstorrent Tensix |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image es un modelo de difusión text-to-image basado en un Diffusion Transformer (DiT), con un codificador de texto Qwen3-VL-32B y un VAE para decodificar latentes a píxeles. Esta redistribución no modifica la arquitectura: solo reorganiza los pesos del DiT en mosaicos compatibles con Tensix y aplica cuantización de bloque. En `bfp8/` se cuantizan 208 matrices en `bfloat8_b`, dejando normas, AdaLN, patch y el módulo PDD en BF16/F16/F32. En `bfp4-mixed/` se cuantizan además 50 matrices `mlp.fc2` en `bfloat4_b`, manteniendo 158 en `bfloat8_b`.

El muestreo emplea un esquema PDD (probablemente decodificación progresiva o de pasos reducidos) con 6 pasos en los benchmarks publicados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO o ajuste por preferencias; estos datos no están disponibles en la documentación proporcionada.

## Capacidades

- Generación de imágenes a partir de texto (pipeline `text-to-image`).
- Resoluciones evaluadas de 512x512 y 1024x1024.
- Muestreo con 6 pasos PDD, lo que reduce el coste de inferencia frente a esquemas de decenas de pasos.
- Ejecución sobre una única chip Tenstorrent Blackhole p300c mediante `tensix-runner` v0.2.0 o superior.
- Codificador de texto Qwen3-VL-32B (capacidades multimodales del codificador, aunque el pipeline declarado es text-to-image).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Generación de imágenes en entornos con aceleradores Tenstorrent: el modelo está empaquetado para ejecutarse en una Blackhole p300c con `tensix-runner`, lo que permite desplegar text-to-image sin GPU NVIDIA en infraestructura Tenstorrent.
- Evaluación de cuantización de bloque bfloat8_b/bfloat4_b: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten comparar PSNR/SSIM frente a BF16 podado y sin podar, útil para decidir entre `bfp8/` (21,4 GB) y `bfp4-mixed/` (19,5 GB).
- Prototipado de pipelines text-to-image con 6 pasos PDD: a 512x512 el modelo tarda 2,86 s por imagen en caliente, adecuado para iteración interactiva en investigación.
- Generación de imágenes a 1024x1024 en producción por lotes: 9,45 s por imagen en `bfp8/` y 9,76 s en `bfp4-mixed/`, con consumo de 80,9 W y 70,1 W respectivamente, lo que permite planificar coste energético por imagen (764,7 J y 684,2 J).
- Integración en flujos de trabajo con codificador Qwen3-VL-32B: al reutilizar el codificador upstream, se puede aprovechar su comprensión de prompts complejos para generar imágenes descriptivas.
- Investigación en eficiencia energética de hardware de IA: las métricas de potencia y energía por imagen permiten comparar Tenstorrent Blackhole frente a GPU (mediciones de referencia en H200 para calidad).
- Despliegue en infraestructura con restricciones de memoria: `bfp4-mixed/` reduce el uso de DRAM del DiT a 18,78 GiB frente a 20,58 GiB en `bfp8/`, útil en entornos con memoria limitada.

## Benchmarks y rendimiento

Calidad a 1024x1024 (6 pasos PDD, 8 prompts retenidos, NVIDIA H200):

| Carpeta | Disposición | Tamaño (GB) | PSNR vs BF16 podado (dB) | SSIM | PSNR vs BF16 sin podar (dB) |
|---|---|---:|---:|---:|---:|
| `bfp8/` | 208 matrices `bfloat8_b` | 21,449 | 21,687 | 0,86543 | 21,707 |
| `bfp4-mixed/` | 50 `mlp.fc2` `bfloat4_b` + 158 `bfloat8_b` | 19,522 | 18,881 | 0,80939 | 19,267 |

Rendimiento en una Tenstorrent Blackhole p300c (TT-QuietBox 2, 6 pasos PDD, `text_len=128`, `tensix-runner` de 2026-12-19, `ttnn 0.83.0`):

| Carpeta | DRAM DiT (GiB) | Resolución | Media en caliente (s) | s/paso | Potencia (W) | Energía (J/img) | PCC 1 paso vs FP32 |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp8/` | 20,58 | 512x512 | 2,86 | 0,48 | 77,9 | 222,7 | 0,999999 |
| `bfp8/` | 20,58 | 1024x1024 | 9,45 | 1,58 | 80,9 | 764,7 | 0,999999 |
| `bfp4-mixed/` | 18,78 | 512x512 | 2,86 | 0,48 | 70,1 | 200,6 | 0,999999 |
| `bfp4-mixed/` | 18,78 | 1024x1024 | 9,76 | 1,63 | 70,1 | 684,2 | 0,999999 |

El PCC de referencia a 1 paso frente a FP32 se midió a 256x256 (`max_diff <= 0,00493`); el PCC entre latente en frío y en caliente es 1,00000.

## Requisitos de hardware

- VRAM/DRAM: el DiT requiere 20,58 GiB en `bfp8/` y 18,78 GiB en `bfp4-mixed/` sobre Blackhole p300c. El repositorio completo ocupa 41,0 GB.
- GPU/acelerador recomendado: una única chip Tenstorrent Blackhole p300c (probado en TT-QuietBox 2). No se documenta soporte para GPU NVIDIA, AMD ni Apple Silicon en esta redistribución; las mediciones de calidad se hicieron en H200 solo como referencia.
- No cabe en GPU de consumo: no hay ruta de despliegue documentada para RTX 4090 ni similares.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior con `ttnn 0.83.0`; descarga mediante `hf download` de `packed.py` y la carpeta `bfp8/` o `bfp4-mixed/`. El codificador Qwen3-VL-32B y el VAE provienen del repositorio upstream.
- Latencia y throughput: 2,86 s por imagen a 512x512 (0,48 s/paso) y 9,45-9,76 s a 1024x1024 (1,58-1,63 s/paso) en caliente, con 70-81 W de potencia media.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-Tenstorrent-Tensix (`bfp8/`) | DiT text-to-image cuantizado bfloat8_b | no disponible | no disponible | Community License | HF, Tenstorrent Blackhole |
| MiniMax-H3-Image-Tenstorrent-Tensix (`bfp4-mixed/`) | DiT text-to-image cuantizado mixto bfloat4_b/bfloat8_b | no disponible | no disponible | Community License | HF, Tenstorrent Blackhole |
| MiniMaxAI/MiniMax-H3-Image (upstream) | DiT text-to-image BF16 | no disponible | no disponible | Community License | HF, API MiniMax |
| Xylolabs/MiniMax-H3-Image-NVFP4 | DiT text-to-image NVFP4 | no disponible | no disponible | Community License | HF |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: `bfp8/` alcanza 21,687 dB de PSNR y 0,865 de SSIM frente a BF16 podado, mientras que `bfp4-mixed/` baja a 18,881 dB y 0,809, una diferencia apreciable que puede afectar a detalles finos.
- El modelo está empaquetado exclusivamente para Tenstorrent Tensix; no es ejecutable en GPU convencional sin reconvertir los pesos, y no se documenta dicha ruta.
- Licencia restrictiva: MiniMax-H3-Image Community License Agreement, con Sección V y Exhibit A (Acceptable Use Policy) que condicionan uso y redistribución; el uso comercial requiere revisar dichos términos.
- No se documentan sesgos conocidos ni tasas de alucinación para generación de imágenes; no disponibles.
- Idiomas soportados no disponibles; el comportamiento multilingüe del codificador Qwen3-VL-32B no está verificado en esta ficha.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks de rendimiento se midieron con una versión concreta de `tensix-runner` (2026-12-19) y `ttnn 0.83.0`; versiones distintas pueden variar.
- El repositorio ocupa 41,0 GB, lo que exige espacio de almacenamiento considerable además de la DRAM del acelerador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Versión NVFP4: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guía de ejecución: https://modelzoo.xylolabs.com/m/minimax-h3-image-tenstorrent-tensix/
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- API global: https://platform.minimax.io/docs/guides/image-generation
- API China: https://platform.minimax.cn/docs/guides/image-generation
- Documentación API text-to-image: https://platform.minimax.io/docs/api-reference/image-generation-h3-gen
- ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- Licencia upstream: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Hailuo AI: https://hailuoai.video
- Web de MiniMax: https://www.minimax.io
- Discord: https://discord.com/invite/dbMxutw7tP
