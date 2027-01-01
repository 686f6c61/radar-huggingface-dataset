# sfumato-ai/MiniMax-H3-NVFP4

## Resumen

MiniMax-H3-NVFP4 es una cuantización nativa en formato NVFP4 (FP4 de bloques de 16 elementos con escalas UE4M3) de los pesos DiT del modelo MiniMax-H3 y de MiniMax-H3-Image, publicada por el usuario sfumato-ai. El modelo base, desarrollado por MiniMaxAI, es un generador multimodal de vídeo, imagen y audio-vídeo guiado por texto y referencias (pipeline image-to-video), y esta versión cuantizada se distribuye como tres checkpoints safetensors listos para ejecutarse con el runtime `tela`.

La relevancia de esta ficha es práctica: reduce los pesos DiT a unos 12,83 GB por checkpoint, permitiendo ejecutar generación de imagen de alta resolución (hasta 16,82 MP) y tareas de referencia a vídeo en GPUs Blackwell de consumo, con una medición declarada de 7,3-8,2 s de DiT y 14,3 GiB de VRAM para un still de 16,82 MP. El repositorio completo ocupa 189,8 GB, con 897.053 descargas y 12 likes.

Las etiquetas y la model card asocian el modelo a generación de vídeo, audio-vídeo, text-to-image, image-to-video y a técnicas de cuantización como SVDQuant, GPTQ, Four Over Six, SmoothQuant y AWQ. No se declaran parámetros totales ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) del modelo base MiniMax-H3; cuantización NVFP4 con rama residual BF16 de bajo rango |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas UE4M3 por bloque de 16 y escala FP32 por tensor), MXFP8 para activaciones (modo nvfp4a8), INT8 para VAE de vídeo y texto cuantizado en los flujos de calibración |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-and-h3-image-community-licenses (licencia: other, con enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (tres checkpoints: ref2va, fl2va e image) |

Datos adicionales del repositorio: tamaño del repo 189,8 GB; pipeline declarado image-to-video; librería `minimax-h3`; modelos base declarados MiniMaxAI/MiniMax-H3 y MiniMaxAI/MiniMax-H3-Image; fecha de creación 2026-12-02 y última actualización 2026-12-31.

## Arquitectura y entrenamiento

El modelo base es un DiT (diffusion transformer) de MiniMaxAI orientado a generación de vídeo, audio-vídeo e imagen condicionada por referencias (Ref2VA, FL2VA y H3-Image). Esta release no entrena el modelo: publica pesos cuantizados con un proceso de calibración nativo en C++ y CUDA dentro del runtime `tela`, sin dependencias de Python.

El proceso de cuantización descrito en la model card consta de: (1) disposición nativa Blackwell de dos niveles FP4, con valores E2M1 escalados cada 16 elementos por una escala UE4M3 más una `weight_scale_2` FP32 por tensor; (2) búsqueda conjunta de SmoothQuant y AWQ sobre RMS de activaciones y pesos normalizados por su media geométrica, con fusión de la escala de suavizado en los kernels de norma; (3) rama residual BF16 de rango 32 (SVDQuant/HSVDQuant) que absorbe las 32 direcciones singulares dominantes ponderadas por Hessiana antes del redondeo a 4 bits; y (4) GPTQ con retroalimentación de error por Cholesky y esquema Four Over Six por bloque de 16. Para réf2va v2 se emplean 64 clips estratificados (5,13 M tokens de vídeo y 122,6 k tokens de audio por capa) con `--av-lambda 0.35`; para FL2VA v2, 4.694.193 tokens de vídeo y 122.604 de audio por capa en 200 capas lineales; para H3-Image v2, 483.804 tokens por capa sobre 32 stills.

## Capacidades

- Generación de vídeo a partir de imagen y de referencias múltiples (Ref2VA, FL2VA), incluyendo sustitución de personas o elementos entre take de referencia y vídeo.
- Generación y edición de imagen guiada por texto y por imagen de referencia, hasta 16,82 MP según la documentación.
- Generación conjunta de audio y vídeo (audio-vídeo), con control mediante `--audio forced` en los ejemplos de la model card.
- Condicionamiento por múltiples referencias (`--ref` para imagen y vídeo) y por tamaño de salida configurable.
- Cuantización de activaciones MXFP8 opcional (`dit=nvfp4a8`) sobre el mismo checkpoint para mayor fidelidad numérica.
- Compatibilidad con LoRA (por ejemplo, `pika_h3_flex_ref2va_v1_bf16.safetensors`) y con variantes de fine-tuning de la comunidad (Singularity v1.3 con builds NVFP4 y W4A8).
- No se mencionan tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Sustitución de personas en vídeo existente: el modelo acepta una guía de vídeo y una imagen de referencia (`--ref guide.mp4 --ref face.png`) para reemplazar la figura original, con audio forzado; es adecuado por su soporte nativo de referencias múltiples y por la ventana de clips de 141-175 fotogramas documentada.
- Retrato de alta resolución para prensa y publicidad: generar stills de hasta 16,82 MP con un still de referencia de 640x768 en 7,3-8,2 s de DiT, aproximadamente, aprovechando la cuantización NVFP4 para caber en una GPU de 14-16 GiB.
- Prototipado de anuncios en formato vídeo con audio: emplear los checkpoints Ref2VA y FL2VA con audio generado para obtener piezas cortas completas sin pipeline separado de audio.
- Flujos de creación de contenido en ComfyUI: la release enlaza con MiniMax-H3-Image de Comfy-Org y con HiDream/MiniMax para integración en nodos de difusión, permitiendo cargar los safetensors NVFP4 desde un gestor de modelos local.
- Evaluación de cuantizaciones de difusión en investigación: la model card documenta la reproducción completa de la calibración (suite `tela-calibration-suite` con 64 clips y traversal de tokens), útil para comparar GPTQ/SVDQuant/Four Over Six frente a INT4 o BF16.
- Generación de imagen y vídeo de referencia en entornos con GPU de consumo Blackwell: en una RTX 5090 o DGX Spark GB10, los pesos de 12,83 GB por checkpoint permiten ejecutar el diálogo de inferencia local sin alojamiento externo, a cambio de restringirse a arquitecturas sm_120/sm_121.
- Producción de storyboards y pruebas de plano con una sola imagen de referencia: el pipeline image-to-video permite iterar semillas (`--seed`) y tamaños (544x960, 960x544, 736x736) para seleccionar encuadres antes de renderizar el clip final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta únicamente una medición de tiempo y memoria: 7,3-8,2 s de DiT y 14,3 GiB de VRAM para un still de 16,82 MP (3552x4736) en Blackwell, sin valores de métricas de calidad como FID, PSNR o SSIM.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,3 GiB indicados para un still de 16,82 MP en modo NVFP4; no se publica estimación para vídeo ni para el modo `nvfp4a8`.
- GPUs soportadas: exclusivamente Blackwell, `sm_120` (RTX 5090, RTX PRO 6000) y `sm_121` (DGX Spark GB10). En RTX 30/40 el autor redirige a `sfumato-ai/MiniMax-H3-INT4`.
- Consumo de disco: 12,83 GB de pesos DiT por checkpoint; el repositorio completo ocupa 189,8 GB.
- Opciones de despliegue: el runtime `tela` de sfumato-ai con el comando `tela render` y flags `--quant dit=nvfp4|nvfp4a8`, `--quant vae-video-dec=int8`, `--quant text=int8`, `--spark on|off` y `--preview on|off`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI porque el pipeline es difusión, no texto generativo.
- Latencia declarada: 7,3-8,2 s por still de 16,82 MP en Blackwell; no hay datos de throughput para vídeo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfumato-ai/MiniMax-H3-NVFP4 | no disponible | no disponible | 7,3-8,2 s DiT y 14,3 GiB VRAM en still de 16,82 MP | minimax-h3-and-h3-image-community-licenses | Hugging Face, 897.053 descargas |
| sfumato-ai/MiniMax-H3-INT4 | no disponible | no disponible | no disponible | no disponible | Hugging Face, dirigido a RTX 30/40 |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| sfumato-ai/MiniMax-H3-Singularity (NVFP4 y W4A8 de Singularity v1.3) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativa frente a otros modelos de generación de vídeo (por ejemplo, familia Wan o HunyuanVideo) porque la información proporcionada no contiene sus datos.

## Limitaciones y advertencias

- Restricción de hardware: los pesos NVFP4 solo son ejecutables en Blackwell (sm_120/sm_121); en RTX 30/40 el binario de cuantización no es compatible y hay que recurrir a la variante INT4.
- Licencia restrictiva: se aplica la licencia comunitaria minimax-h3-and-h3-image-community-licenses (licencia "other" con enlace a LICENSE); no se detallan en la información disponible las condiciones de uso comercial.
- Riesgo de alucinación visual: la model card no documenta metodologías de evaluación ni métricas de calidad; el proceso de cuantización a 4 bits con bloques de 16 introduce error numérico respecto al base BF16, por lo que no se puede garantizar la fidelidad de rostros, texto o detalles finos.
- Idiomas e idioma de estímulos: no se declara cobertura de idiomas; el modelo se condiciona por prompts de texto y guías de audio, pero no hay información sobre calidad lingüística.
- Contexto y duración: la documentación de calibración limita los clips a 141-175 fotogramas y resoluciones 544x960, 960x544 y 736x736; no se especifica el humor máximo de la ventana de contexto del DiT.
- Dependencia de herramientas externas: el flujo de cuantización depende de `tela` (C++/CUDA) y de la suite de calibración `sfumato-ai/tela-calibration-suite`, sin disponibilidad de scripts estándar Python como diffusers.
- Advertencia de seguridad: los prompts de referencia incluyen instrucciones de reemplazo de personas en vídeo, con riesgo de uso indebido (suplantación, deepfakes); la licencia comunitaria es el marco de cumplimiento.
- No se han publicado datos de rendimiento en vídeo (FPS, latencia por clip) ni de benchmarking automático, lo que dificulta dimensionar producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- MiniMax-H3-Image (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Fine-tune de la comunidad Singularity: https://huggingface.co/sfumato-ai/MiniMax-H3-Singularity
- Variante INT4 para RTX 30/40: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Runtime `tela`: https://github.com/sfumato-ai/tela
- Suite de calibración: https://huggingface.co/datasets/sfumato-ai/tela-calibration-suite
- Paper SmoothQuant: https://arxiv.org/abs/2211.10438
- Paper AWQ: https://arxiv.org/abs/2306.00978
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper Four Over Six: https://arxiv.org/abs/2512.02010
- Paper GPTQ: https://arxiv.org/abs/2210.17323
