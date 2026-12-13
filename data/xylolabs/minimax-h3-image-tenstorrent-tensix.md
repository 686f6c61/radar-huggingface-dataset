# Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix

## Resumen

MiniMax-H3-Image-Tenstorrent-Tensix es una exportación cuantizada y empaquetada del modelo de generación de imágenes MiniMax-H3-Image de MiniMax, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix. La desarrolla Xylolabs, que ha convertido los pesos originales del transformer de difusión (DiT) a su formato propietario `tensix-bfp-tiles` v1, basado en teselas de 32x32 transpuestas, con cuantización de bloques en `bfloat8_b` y `bfloat4_b`. El modelo base es un DiT que combina un codificador de texto Qwen3-VL-32B con un VAE ViT de 24 capas para generar imágenes a partir de descripciones textuales.

El repositorio no incluye los componentes de texto y VAE, que deben tomarse del modelo upstream. Además, el runner de Tenstorrent (`tensix-runner`) todavía no es capaz de ejecutar MiniMax-H3-Image, por lo que este paquete proporciona los pesos preempaquetados junto con utilidades de verificación y comprobaciones de precisión realizadas en host (no en silicio Blackhole). Es relevante ahora porque abre la puerta a desplegar un modelo de difusión de gran tamaño en hardware Tenstorrent, un ecosistema alternativo a las GPU NVIDIA, y porque documenta con métricas concretas el coste de precisión de la cuantización en este tipo de aceleradores.

El paquete se distribuye en dos variantes: BFP8 (21,4 GB) y BFP4-mixed (19,5 GB), ambas derivadas de un modelo podado con proyección AdaLN de rango 8 y cabezas PDD de 6 pasos con codificación delta. La licencia es la MiniMax-H3-Image Community License Agreement, no permisiva para todos los usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) con codificador de texto Qwen3-VL-32B y VAE ViT de 24 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` mixto (50 matrices `mlp.fc2` en bfloat4_b, 158 en bfloat8_b) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement |
| Formato de pesos | `tensix-bfp-tiles` v1 (teselas 32x32 transpuestas), safetensors; utilidad `packed.py` |
| Tamano del repo | 41,0 GB |
| Variantes | BFP8: 21,449 GB; BFP4-mixed: 19,522 GB |
| Modelo base | MiniMaxAI/MiniMax-H3-Image (commit 8ced60068623) |
| Pasos de muestreo | 6 pasos PDD |
| Resolucion de referencia | 1024x1024 |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image es un transformer de difusión (DiT) para text-to-image. La exportación de Xylolabs aplica una poda con proyección AdaLN de forma curva y rango 8 (error relativo L2 máximo de 3,81e-4) y cabezas PDD de 6 pasos con codificación delta. Los pesos se reorganizan en teselas nativas de 32x32 transpuestas para el formato `tensix-bfp-tiles` v1, con cuantización por bloques: 208 matrices en `bfloat8_b` en la variante BFP8, y en BFP4-mixed 50 matrices `mlp.fc2` cuantizadas a `bfloat4_b` mediante OBS+CD junto con 158 matrices en `bfloat8_b`. Las capas de normalización, AdaLN, patch y PDD se mantienen en BF16/F16/F32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card no documenta innovaciones de decodificación especulativa ni atención lineal; la innovación principal de este repositorio es el empaquetado nativo para Tensix y la verificación de precisión asociada.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) a resolución de referencia 1024x1024.
- Muestreo en 6 pasos PDD (sampling reducido respecto a difusión estándar).
- Integración con codificador de texto Qwen3-VL-32B para la comprensión del prompt.
- Decodificación mediante VAE ViT de 24 capas.
- Soporte de tipografía y escenas complejas (los prompts de evaluación incluyen `typography`, `scene`, `hands`, `cafe`).
- Ejecución prevista sobre aceleradores Tenstorrent Tensix (pendiente de soporte en `tensix-runner`).
- No se documentan capacidades de tool calling, agentes, audio ni visión de entrada.

## Casos de uso

- Generación de imágenes en hardware Tenstorrent: el paquete permite cargar los pesos preempaquetados en un acelerador Tensix una vez que `tensix-runner` soporte el modelo, evitando la conversión manual de formatos.
- Prototipado de pipelines text-to-image en entornos sin GPU NVIDIA: al estar orientado a Tensix, sirve para evaluar alternativas de hardware en laboratorios que ya disponen de tarjetas Tenstorrent.
- Verificación de precisión de cuantización: la utilidad `packed.py verify` y las métricas PSNR/SSIM permiten comparar variantes BFP8 y BFP4-mixed antes de desplegar.
- Investigación sobre cuantización de DiT: las recetas OBS+CD y la comparación con referencias GGUF Q4_K_M ofrecen un caso de estudio reproducible para estudiar el impacto de bfloat4_b en capas `mlp.fc2`.
- Generación de imágenes con tipografía controlada: los prompts de evaluación incluyen `typography`, lo que permite probar la fidelidad del texto renderizado en la variante cuantizada.
- Evaluación comparativa de hardware: las métricas medidas en H200 en PyTorch sirven como línea base para medir la degradación al pasar a silicio Tenstorrent.

## Benchmarks y rendimiento

Métricas medidas en NVIDIA H200 con PyTorch 2.15.0+cu132, CUDA 13.2, TF32 desactivado, a 1024x1024, 6 pasos PDD, semilla 42 y 8 prompts retenidos. Referencia: BF16 podado.

| Variante | Tamano (GB) | PSNR vs BF16 podado (dB) | SSIM vs podado | MSE latente vs podado | PSNR vs BF16 sin podar (dB) | SSIM vs sin podar |
|---|---:|---:|---:|---:|---:|---:|
| BFP8 | 21,449 | 21,687 | 0,86543 | 0,050978 | 21,707 | 0,85385 |
| BFP4-mixed | 19,522 | 18,881 | 0,80939 | 0,080837 | 19,267 | 0,80330 |

Referencia de poda: BF16 podado vs BF16 sin podar upstream = 22,643 dB PSNR (0,88564 SSIM, 0,055268 MSE latente). Ambas variantes superan a las tres referencias GGUF Q4_K_M (Hearthscale, unsloth, Abiray) en todas las métricas según BENCHMARKS.md. No se han medido resultados en silicio Tenstorrent Blackhole.

## Requisitos de hardware

- VRAM estimada: no disponible como VRAM; el paquete está pensado para memoria de acelerador Tensix, no para GPU.
- Tamaño en disco: 21,449 GB (BFP8) y 19,522 GB (BFP4-mixed).
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole mencionado, sin medición en silicio).
- Medición de referencia realizada en NVIDIA H200 con PyTorch; no se documenta rendimiento en RTX 4090 ni en GPU de consumo.
- Despliegue: `tensix-runner` (aún sin soporte para MiniMax-H3-Image) y utilidad `packed.py` para verificar y desempaquetar.
- Codificador de texto Qwen3-VL-32B y VAE ViT de 24 capas no incluidos; deben obtenerse del modelo upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-Tenstorrent-Tensix (BFP8/BFP4) | no disponible | no disponible | tensix-bfp-tiles | Community License | Hugging Face |
| MiniMax-H3-Image (upstream BF16) | no disponible | no disponible | safetensors | Community License | Hugging Face |
| MiniMax-H3-Image-NVFP4 (Xylolabs) | no disponible | no disponible | NVFP4 | Community License | Hugging Face |
| Referencias GGUF Q4_K_M (Hearthscale, unsloth, Abiray) | no disponible | no disponible | GGUF | según autor | Hugging Face |

No se dispone de datos de parámetros ni contexto de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- `tensix-runner` no ejecuta todavía MiniMax-H3-Image; el repositorio solo ofrece pesos empaquetados y verificación en host.
- Las métricas de precisión se midieron en NVIDIA H200 con PyTorch, no en silicio Tenstorrent Blackhole.
- La variante BFP4-mixed degrada la calidad de forma apreciable frente a BFP8 (18,881 dB vs 21,687 dB PSNR frente al BF16 podado).
- El codificador de texto Qwen3-VL-32B y el VAE ViT de 24 capas no están incluidos; hay que descargarlos del modelo upstream.
- La poda con proyección AdaLN de rango 8 introduce una pérdida adicional respecto al modelo sin podar (22,643 dB PSNR).
- Licencia Community License Agreement con Acceptable Use Policy (Sección V y Exhibit A); el uso comercial está sujeto a restricciones.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- El tamaño del repo (41,0 GB) y de las variantes exige almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Commit del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/tree/8ced60068623def5b74b4d10558117cb61d6482d
- Variante NVFP4: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Repositorio de la utilidad tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub del modelo base: https://github.com/MiniMax-AI/MiniMax-H3-Image
- ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- Hailuo AI: https://hailuoai.video
- Plataforma API de MiniMax: https://platform.minimax.io
- Web de MiniMax: https://www.minimax.io
- Discord de MiniMax: https://discord.com/invite/dbMxutw7tP
