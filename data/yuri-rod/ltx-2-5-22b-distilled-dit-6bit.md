# yuri-rod/LTX-2.5-22B-Distilled-DiT-6bit

## Resumen

LTX-2.5 22B Distilled DiT 6-bit (MLX Affine) es una cuantización de 6 bits en formato MLX del modelo de difusión DiT destilado de 22.000 millones de parámetros de Lightricks, publicado por el usuario yuri-rod. El objetivo es permitir la generación de vídeo con audio (texto a vídeo, imagen a vídeo y texto a audio-vídeo) en Apple Silicon con memoria unificada, reduciendo el checkpoint a 15,96 GB frente a los 20,59 GB de la versión Q8 y los 49,09 GB del BF16 original, con una fidelidad muy cercana a Q8.

La cuantización aplica `bits=6, group_size=64, mode="affine"` a los 1.632 lineales 2D `.weight` dentro de `transformer_blocks`, manteniendo en BF16 las proyecciones de salida, modulaciones AdaLN/timestep, embeddings de frontera y normas. El repo contiene 7.355 tensores en safetensors y está pensado como fichero DiT "drop-in" para `ltx-2-mlx` a partir de la versión 0.19.0, emparejado con VAE, vocoder, upscalers, connector y el codificador de texto Gemma de un pack LTX-2.5 MLX.

Su relevancia es que habilita por primera vez la generación de vídeo-audio de un modelo de 22B de forma práctica en equipos Mac (M5 Pro de 64 GiB probado), con tiempos de aproximadamente 74,69 s de pared por clip de 12 clips de benchmark y sin swap de memoria. Se publica bajo la LTX-2.x Community License, derivada de la licencia de `Lightricks/LTX-2.5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, combinado con audio, dentro del pipeline LTX-2.5 |
| Parametros totales | 22B (modelo base Lightricks/LTX-2.5) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (modelo generativo de vídeo/audio, no de contexto textual) |
| Tipos de cuantizacion | 6-bit affine (`bits=6, group_size=64`) en los 1.632 lineales 2D `.weight` de `transformer_blocks`; BF16 en embeddings, normas, AdaLN/timestep y proyecciones de salida |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt |
| Licencia | LTX-2.x Community License (license: other) |
| Formato de pesos | safetensors (MLX), 15,96 GB, 7.355 tensores |
| Pipeline | text-to-video |
| Libreria | mlx |
| Hardware objetivo | Apple Silicon (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DiT (Diffusion Transformer) perfeccionada en LTX-2.5 de Lightricks: un transformer de difusión que genera simultáneamente vídeo y audio, con posiciones RoPE para el vídeo y atención de doble flujo entre modalidades. Esta versión específica proviene de `Lightricks/LTX-2.5` (commit `49b093a39c19`, fichero `ltx-2.5-22b-distilled-transformer-bf16.safetensors`), que es la variante destilada, lo que permite pasos de denoising reducidos para acelerar la generación. El autor aplica la cuantización 6-bit affine a los 1.632 lineales 2D de `transformer_blocks` sin excepciones de "packability", preservando en BF16 los módulos sensibles a precisión.

El entrenamiento específico del base no está detallado en la model card más allá de los tags (distilled, LTX-2.5) y la referencia al paper con identificador `arxiv:2601.03233`. No se documentan el número de tokens, la composición del dataset ni el uso de RLHF/DPO en el material disponible. La innovación principal de esta ficha es la cuantización, que reduce a 15,96 GB el DiT manteniendo una similitud de vídeo (coseno 0,987388) muy cercana a Q8 (0,998559) y contrastada con una cuantización mixta calibrada (0,895729) y Q4 uniforme (0,894526), todo medido en pases forward con latentes aleatorios y embeddings de texto fijos (`sigma=0,72`, semilla 2026).

El modelo con el pipeline completo es multimodal en generación: texto→vídeo, imagen→vídeo, texto→audio-vídeo e imagen→audio-vídeo, con audio integrado en la salida. Además, al emparejarse con el codificador Gemma de un pack LTX-2.5 MLX, hereda las capacidades idiomáticas del mismo.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), con resolución configurable (por ejemplo 768×512, 1280×704, 1152×768) y 97 o 121 frames a 24 fps.
- Generación de audio sincronizado con el vídeo (text-to-audio-video), incluida conversación y room tone.
- Generación de vídeo a partir de imagen (image-to-video) y de imagen a audio-vídeo.
- Destilado: soporta pasos de denoising reducidos con `--distilled` en `ltx-2-mlx`.
- Control de contenido negativo mediante `--nag --negative-prompt` (por ejemplo, para suprimir música de fondo).
- Decodificación de vídeo con modo `diffusion` opcional para mayor nitidez en piel y tejidos.
- Multilingüe en prompts en 9 idiomas (en, de, es, fr, ja, ko, zh, it, pt) mediante el codificador Gemma.
- Inferencia en Apple Silicon vía MLX, con requisito `ltx-2-mlx >= 0.19.0`.
- Ajuste de tileado (`--tiles`) para resolver resoluciones altas sin swap de memoria.

## Casos de uso

- Generación de vídeo publicitario o de redes sociales en Mac: el modelo permite producir clips cortos (97 frames a 24 fps) a 768×512 en aproximadamente 63 s de denoise (medida en benchmark de 12 clips, 5,557 s por paso) con audio integrado, apto para prototipado rápido en equipos Apple Silicon sin GPU dedicada.
- Pipelines de creación de contenido con audio: al generar vídeo y audio simultáneamente, es adecuado para escenas con room tone o diálogo; la model card muestra la supresión de música no deseada con `--nag --negative-prompt`.
- Prototipado de imagen a vídeo: a partir de una imagen fija, el modelo anima escenas conservando la composición, útil para animar storyboards o fotografías de producto antes de un render final.
- Investigación en modelos de difusión: la cuantización permite a investigadores con Mac y 64 GiB de memoria ejecutar un DiT de 22B para estudios de destilación, ablation de pasos, muestreo y cuantización, sin necesidad de clúster GPU.
- Evaluación comparativa de cuantizaciones: los datos de paridad (Q8/MXFP8/Q6/Q4/XFP4/Mixed) son un caso real de benchmarking de esquemas de cuantización en moda de difusión, reutilizable como referencia reproducibly en MLX.
- Edición y generación de fondos con audio ambiente para cortes de vídeo: usar text-to-audio-video con prompts descriptivos y `--distilled --low-ram` para iterar rápido en escenas cortas con sincronía de audio.
- Renderizado a resoluciones altas en Mac: con `--video-decoder diffusion` y tileado, se documentan resultados de 1280×704×97 en 416,1 s (2 tiles) y 1152×768×121 en 551,6 s (3 tiles), útil para salida final de mayor resolución sin swap.

## Benchmarks y rendimiento

Paridad de un solo pase forward del DiT frente a BF16 (latentes aleatorios fijos, `sigma=0,72`, seed 2026, M5 Pro 64 GiB):

| Variante | Tamano DiT | Video Cos | Video RMSE | Audio Cos | Audio RMSE |
|---|---:|---:|---:|---:|---:|
| Q8 (affine g64) | 20,59 GB | 0,998559 | 0,05783 | 0,999828 | 0,01231 |
| MXFP8 (g32) | 20,02 GB | 0,988055 | 0,16601 | 0,997458 | 0,04764 |
| Mixed Calibrated | 13,20 GB | 0,895729 | 0,48357 | 0,990567 | 0,09083 |
| **Q6 (este repo)** | **15,96 GB** | **0,987388** | **0,17152** | **0,998246** | **0,03940** |
| MXFP4 (g32) | 10,74 GB | 0,876412 | 0,52283 | 0,964224 | 0,17626 |
| Q4 (affine g64) | 11,32 GB | 0,894526 | 0,49041 | 0,971729 | 0,15998 |

Coseno de vídeo promediado sobre semillas 2026, 7 y 99: Q6 = 0,970; Mixed Calibrated = 0,838; Q4 = 0,830.

Benchmark end-to-end de 48 clips (6 escenarios × 2 semillas, 12 clips por variante, M5 Pro 64 GiB):

| Variante | Avg Wall | Avg Denoise | Sec/Step | Peak MLX | Max Swap Delta | Silent Clips |
|---|---:|---:|---:|---:|---:|---:|
| Mixed Calibrated | 70,28 s | 57,38 s | 5,216 s | 29,45 GB | 0,0 MB | 0 |
| Q8 | 74,19 s | 60,88 s | 5,535 s | 29,45 GB | 0,0 MB | 0 |
| **Q6 (este repo)** | **74,69 s** | **61,12 s** | **5,557 s** | **29,45 GB** | **0,0 MB** | **0** |
| Q4 | 75,17 s | 61,32 s | 5,575 s | 29,45 GB | 0,0 MB | 0 |

Tiempos de decodificación documentados con `--video-decoder diffusion` a 0,0 MB de swap: 768×512×97 en 162,5 s (sin tiles), 1280×704×97 en 416,1 s (2 tiles), 1152×768×121 en 551,6 s (3 tiles).

## Requisitos de hardware

- Memoria unificada (Apple Silicon): el repo se probó en Apple M5 Pro con 64 GiB; el peak de MLX reportado es de 29,45 GB en el benchmark de 12 clips y el swap delta máximo es 0,0 MB.
- VRAM/fichero DiT: 15,96 GB solo para el DiT; el pack completo (VAE, vocoder, upscalers, connector y codificador Gemma) suma más memoria, por lo que 64 GiB es el entorno validado.
- GPUs recomendadas: Apple Silicon con MLX (M5 Pro validado); no hay datos publicados para GPUs NVIDIA/AMD ya que el formato es MLX y no GGUF/safetensors estándar.
- Cabe en GPU de consumo: sí, en Mac de gama alta con 64 GiB o superior; no hay datos para Mac con 32 GiB.
- Opciones de despliegue: `ltx-2-mlx` (>= 0.19.0) con el comando `ltx-2-mlx generate`, emparejado con un pack MLX como `dgrauet/ltx-2.5-mlx-q8`. No se documenta soporte en llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: aproximadamente 74,69 s de pared por clip en el benchmark de 12 clips (5,557 s/paso), 162,5 s para 768×512×97 con decodificador diffusion sin tilear, y hasta 551,6 s para 1152×768×121 con 3 tiles.

## Comparativa con modelos similares

| Variante | Tamano DiT | Video Cos (seed 2026) | Video Cos (media 3 seeds) | Audio Cos | Avg Wall (benchmark) |
|---|---:|---:|---:|---:|---:|
| Q8 (affine g64) | 20,59 GB | 0,998559 | no disponible | 0,999828 | 74,19 s |
| **Q6 (este repo)** | **15,96 GB** | **0,987388** | **0,970** | **0,998246** | **74,69 s** |
| MXFP8 (g32) | 20,02 GB | 0,988055 | no disponible | 0,997458 | no disponible |
| Mixed Calibrated | 13,20 GB | 0,895729 | 0,838 | 0,990567 | 70,28 s |
| MXFP4 (g32) | 10,74 GB | 0,876412 | no disponible | 0,964224 | no disponible |
| Q4 (affine g64) | 11,32 GB | 0,894526 | 0,830 | 0,971729 | 75,17 s |

Frente a Q8, Q6 reduce 4,63 GB (22,5%) manteniendo una paridad visual cercana fotograma a fotograma en caras, manos, iluminación y geometría de fondo. Frente a la cuantización mixta calibrada es 2,76 GB más grande y 4,41 s más lenta por clip, pero con una coseno de vídeo de 3 semillas claramente superior (0,970 frente a 0,838); el autor recomienda Mixed Calibrated solo cuando no se necesite paridad estricta semilla a semilla con Q8.

Otras alternativas de vídeo generativo de 22B comparables (por ejemplo, versiones BF16 originales o cuantizaciones GGUF de terceros) no aparecen en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce deriva visual: aunque Q6 conserva 0,970 de coseno promedio en vídeo, no es bit-exacta respecto a BF16/Q8; en semillas concretas pueden aparecer diferencias en detalle fino.
- El modelo está limitado a inferencia en Apple Silicon con MLX; no hay soporte documentado para CUDA, vLLM ni llama.cpp, lo que excluye clústeres NVIDIA sin reconversión.
- Requiere `ltx-2-mlx >= 0.19.0` y un pack MLX compatible (VAE, vocoder, upscalers, connector, Gemma); un fichero DiT suelto no funciona de forma autónoma.
- Licencia LTX-2.x Community License: el uso comercial puede tener restricciones no especificadas en la model card; además, al emparejar con Gemma, aplican los Términos de Uso y la Política de Uso Prohibido de Gemma. Debe revisarse el fichero LICENSE antes de producción.
- Riesgo de sesgos y alucinación visual heredado del modelo base (22B destilado): la model card no documenta análisis de sesgos ni tasas de artefacts; las caras y manos son susceptibles de degradación bajo cuantización más agresiva (Q4/MXFP4), no así Q6 según la comparativa.
- El modelo es de generación de vídeo/audio, no de texto conversacional; no tiene ventana de contexto textual y su uso como LLM no es posible.
- No se han publicado datos de entrenamiento, evaluación ética ni benchmarks estándar (MMLU, HumanEval, GSM8K): las métricas disponibles son de paridad de cuantización, no de calidad absoluta.
- La destilación reduce pasos de denoising; el ajuste de `--nag --negative-prompt` es necesario para evitar música o elementos no deseados, según las notas de pruebas.

## Enlaces

- Repo Hugging Face: https://huggingface.co/yuri-rod/LTX-2.5-22B-Distilled-DiT-6bit
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Cuantización mixta calibrada complementaria: https://huggingface.co/yuribarreira/LTX-2.5-22B-Distilled-DiT-MXFP4-6bit-8bit-Calibrated
- Pack MLX Q8 de referencia (componentes non-DiT): https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Paper referenciado: arxiv:2601.03233 (identificador incluido en los tags; no se proporciona URL)
