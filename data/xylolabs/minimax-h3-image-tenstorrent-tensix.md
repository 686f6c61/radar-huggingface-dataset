# Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix

## Resumen

MiniMax-H3-Image-Tenstorrent-Tensix es una redistribución cuantizada de MiniMax-H3-Image, un modelo de generación de imágenes texto-a-imagen desarrollado por MiniMax, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Blackhole (arquitectura Tensix). El repositorio no contiene un modelo nuevo: empaqueta los pesos DiT del modelo original en formato tile-packed compatible con el runtime `tensix-runner`, con dos variantes de precisión (`bfp8/` y `bfp4-mixed/`).

La relevancia de esta ficha radica en que demuestra que un modelo de difusión de gran tamaño puede ejecutarse en hardware no-NVIDIA con un consumo energético medido de 70-81 W por chip, a costa de una cuantización agresiva que degrada la fidelidad frente al BF16 de referencia. El encoder de texto (Qwen3-VL-32B) y el VAE se toman del repositorio upstream y no están incluidos en estos pesos.

El modelo base es un DiT (Diffusion Transformer) con decodificación PDD, licenciado bajo MiniMax-H3-Image Community License Agreement. El repositorio pesa 41,0 GB y la variante cuantizada ocupa 19,5-21,4 GB según la carpeta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con decodificación PDD; encoder de texto Qwen3-VL-32B y VAE externos (upstream) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (en benchmarks se usa `text_len=128`) |
| Tipos de cuantización | `bfloat8_b` (bfp8), `bfloat4_b` + `bfloat8_b` (bfp4-mixed); normas, AdaLN, patch y PDD en BF16/F16/F32 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (uso y redistribución sujetos a Sección V y Exhibit A, Acceptable Use Policy); `packed.py` en Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles para Tensix (`bfp8/`, `bfp4-mixed/`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Diffusion Transformer (DiT) para generación de imágenes a partir de texto, con un pipeline que combina un encoder de texto Qwen3-VL-32B, el DiT y un VAE. La inferencia utiliza decodificación PDD (6 pasos en las mediciones publicadas). Xylolabs no entrena el modelo: parte del checkpoint `8ced60068623` de MiniMaxAI/MiniMax-H3-Image y aplica un proceso de cuantización y empaquetado en tiles orientado a la arquitectura Tensix, con matrices almacenadas en `bfloat8_b` o `bfloat4_b`.

En la variante `bfp8/` se cuantizan 208 matrices a `bfloat8_b`, mientras que las normas, AdaLN, patch y PDD permanecen en BF16/F16/F32. La variante `bfp4-mixed/` lleva 50 matrices `mlp.fc2` a `bfloat4_b` y mantiene 158 en `bfloat8_b`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original usó RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento; la innovación del repositorio es exclusivamente de despliegue (empaquetado tile-packed y runtime `tensix-runner`).

## Capacidades

- Generación de imágenes texto-a-imagen en resolución 512x512 y 1024x1024 (medidas en benchmarks).
- Decodificación PDD de 6 pasos, con latencias de 2,86 s (512x512) y 9,45-9,76 s (1024x1024) por imagen en un chip Blackhole p300c.
- Ejecución en un único chip Tenstorrent Blackhole p300c mediante `tensix-runner` (`6b7f599` o posterior) y `ttnn 0.83.0`.
- Compatibilidad con el pipeline text-to-image de MiniMax-H3-Image; el encoder de texto Qwen3-VL-32B y el VAE se obtienen del repositorio upstream.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de difusión, no un LLM conversacional.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de imágenes en entornos con hardware Tenstorrent: despliegue de un pipeline texto-a-imagen completo sobre un Blackhole p300c, útil en laboratorios o centros de datos que ya operan infraestructura Tensix y quieren evitar GPUs NVIDIA.
- Prototipado de bajo consumo energético: con 70,1-80,9 W medidos por chip y 200,6-764,7 J por imagen, el modelo es adecuado para experimentos donde la eficiencia energética es un criterio de selección.
- Evaluación de cuantización en hardware no-NVIDIA: las métricas PSNR/SSIM frente a BF16 permiten estudiar el impacto de `bfloat8_b` y `bfloat4_b` en un DiT real, comparando 21,687 dB (bfp8) frente a 18,881 dB (bfp4-mixed) a 1024x1024.
- Generación de imágenes a 512x512 en flujos interactivos: 2,86 s por imagen con 6 pasos PDD hace viable la previsualización rápida antes de renderizar a 1024x1024.
- Investigación en decodificación PDD: el repositorio expone pesos y métricas de referencia (PCC de 0,999999 a 1 paso FP32) que permiten reproducir y auditar el pipeline de difusión.
- Integración en pipelines de CI para validación de portabilidad: el script `packed.py` y el runtime permiten comprobar que los pesos empaquetados producen salidas coherentes frente a la referencia upstream.

## Benchmarks y rendimiento

Calidad a 1024x1024 (6 pasos PDD, 8 prompts reservados, NVIDIA H200):

| Carpeta | Diseño | Tamaño (GB) | PSNR vs BF16 podado (dB) | SSIM | PSNR vs BF16 sin podar (dB) |
|---|---|---:|---:|---:|---:|
| `bfp8/` | 208 matrices `bfloat8_b`; normas/AdaLN/patch/PDD en BF16/F16/F32 | 21,449 | 21,687 | 0,86543 | 21,707 |
| `bfp4-mixed/` | 50 `mlp.fc2` `bfloat4_b` + 158 `bfloat8_b` | 19,522 | 18,881 | 0,80939 | 19,267 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 6 pasos PDD, `text_len=128`, `tensix-runner` `6b7f599`, `ttnn 0.83.0`):

| Carpeta | DRAM DiT (GiB) | Resolución | Media en caliente (s) | s/paso | Potencia (W) | Energía (J/img) | PCC 1 paso FP32 ref |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp8/` | 20,58 | 512x512 | 2,86 | 0,48 | 77,9 | 222,7 | 0,999999 |
| `bfp8/` | 20,58 | 1024x1024 | 9,45 | 1,58 | 80,9 | 764,7 | 0,999999 |
| `bfp4-mixed/` | 18,78 | 512x512 | 2,86 | 0,48 | 70,1 | 200,6 | 0,999999 |
| `bfp4-mixed/` | 18,78 | 1024x1024 | 9,76 | 1,63 | 70,1 | 684,2 | 0,999999 |

El PCC de referencia a 1 paso FP32 se midió a 256x256 (`max_diff <= 0,00493`); el PCC de latentes en frío frente a en caliente es 1,00000. No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM: 20,58 GiB de DRAM para el DiT en `bfp8/` y 18,78 GiB en `bfp4-mixed/`, medidos en el chip.
- GPU recomendadas: no aplica; el repositorio está empaquetado para Tenstorrent Blackhole p300c (un único chip). Para la evaluación de calidad se usó una NVIDIA H200.
- Compatibilidad con GPU de consumo: no disponible para este repositorio; no se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: `tensix-runner` (`6b7f599` o posterior) con `ttnn 0.83.0`; descarga mediante `hf download` incluyendo `packed.py` y la carpeta `bfp8/*` o `bfp4-mixed/*`. Existe una variante NVFP4 en `Xylolabs/MiniMax-H3-Image-NVFP4`.
- Latencia y throughput: 2,86 s/imagen a 512x512 (0,48 s/paso) y 9,45-9,76 s/imagen a 1024x1024 (1,58-1,63 s/paso), con 6 pasos PDD.
- Consumo: 70,1-80,9 W por chip; 200,6-764,7 J por imagen según resolución y cuantización.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image (upstream) | DiT texto-a-imagen | no disponible | no disponible | MiniMax-H3-Image Community License | Hugging Face, API, ModelScope |
| MiniMax-H3-Image-Tenstorrent-Tensix (`bfp8/`) | DiT cuantizado para Tensix | 21,449 GB | no disponible | MiniMax-H3-Image Community License | Hugging Face (este repo) |
| MiniMax-H3-Image-Tenstorrent-Tensix (`bfp4-mixed/`) | DiT cuantizado para Tensix | 19,522 GB | no disponible | MiniMax-H3-Image Community License | Hugging Face (este repo) |
| MiniMax-H3-Image-NVFP4 | DiT cuantizado NVFP4 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generación de imágenes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización degrada la fidelidad: `bfp8/` alcanza 21,687 dB de PSNR y 0,86543 de SSIM frente a BF16 podado; `bfp4-mixed/` baja a 18,881 dB y 0,80939, una pérdida notable en detalle fino.
- El repositorio solo contiene los pesos DiT empaquetados; el encoder Qwen3-VL-32B y el VAE deben obtenerse del upstream, lo que añade requisitos de memoria y complejidad de despliegue no reflejados en los 41 GB del repo.
- Dependencia estricta de hardware y software: requiere un chip Tenstorrent Blackhole p300c, `tensix-runner` `6b7f599` o posterior y `ttnn 0.83.0`; no es portable a CUDA sin conversión.
- Licencia restrictiva: la MiniMax-H3-Image Community License Agreement impone condiciones de uso y redistribución (Sección V y Exhibit A, Acceptable Use Policy); es obligatorio revisar `LICENSE`, `NOTICE` y `MODIFICATIONS.md` antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sesgos conocidos y riesgo de alucinación visual: no disponibles en la información proporcionada; al ser un modelo texto-a-imagen, los sesgos del dataset de entrenamiento del upstream no están documentados aquí.
- Idiomas soportados: no disponibles; no se especifica cobertura multilingüe del encoder de texto.
- Los benchmarks de calidad se midieron en NVIDIA H200, no en Blackhole, por lo que la fidelidad en Tensix puede diferir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Checkpoint upstream referenciado: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/tree/8ced60068623def5b74b4d10558117cb61d6482d
- Variante NVFP4: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- API global: https://platform.minimax.io/docs/guides/image-generation
- API China: https://platform.minimax.cn/docs/guides/image-generation
- Documentación API texto-a-imagen (EN): https://platform.minimax.io/docs/api-reference/image-generation-h3-generations
- Documentación API edición de imagen (EN): https://platform.minimax.io/docs/api-reference/image-generation-h3-edits
- Hailuo AI: https://hailuoai.video
- Web de MiniMax: https://www.minimax.io
- Discord: https://discord.com/invite/dbMxutw7tP
