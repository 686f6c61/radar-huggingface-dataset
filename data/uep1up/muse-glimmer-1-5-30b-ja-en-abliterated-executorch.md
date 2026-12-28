# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch es un paquete de inferencia listo para servir, empaquetado con ExecuTorch sobre el motor `muse-inference` de Meta, que parte de los puntos de control QAT oficiales de Muse-Glimmer 1.5 30B (variantes INT4 y NVFP4). Lo publica el usuario `uep1up` como una versión "abliterated" bilingüe japonés-inglés, es decir, con las direcciones de rechazo suprimidas mediante una modificación de pesos calibrada (`C01_pl_r2_t11x1.25`), orientada a eliminar negativas injustificadas en modelos de 30 000 millones de parámetros.

El paquete compila nativamente tanto para Apple Silicon (M4/M5, metal-int4-text-vision) como para NVIDIA Blackwell `sm_120` (RTX 5090 y RTX PRO 6000, en variantes NVFP4 e INT4), e integra visión, vídeo, decodificación especulativa DFlash-2 y kernels Helion. Todos los artefactos rondan los 17-18 GB y van acompañados de un servidor en Python (`uv`, Python 3.12). La relevancia práctica es alta porque demuestra una vía concreta de despliegue local de un modelo multimodal de 30B con aceleración 3x-4.8x respecto al modo sin DFlash, sobre hardware de consumo (Mac de 32 GB, RTX 5090) en lugar de infraestructura de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y vídeo) empaquetado en ExecuTorch; no se especifica si es MoE o denso |
| Parámetros totales | 30B (según el nombre del modelo y los checkpoints base Muse-Glimmer 1.5-30B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | QAT INT4 (`8da4w`), NVFP4 nativo, Q4 KV; GGUF y MLX (en repos hermanos) |
| Idiomas soportados | Inglés, japonés (también se reporta prueba de rechazo en chino simplificado y tradicional; el campo `language` de la ficha solo lista `en` y `ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch (`.pte`), empaquetado por directorios: `metal-int4-text-vision/`, `cuda-nvfp4-text-vision/`, `cuda-int4-text-vision-sm120/` |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5 30B de Meta, entrenado con cuantización consciente del entrenamiento (QAT) y distribuido igualmente en versiones INT4, NVFP4 y GGUF. Sobre esos pesos, el autor aplica un procedimiento de "abliteración" calibrada (eliminación de direcciones de rechazo) mediante *Fixed-Grid Under-Relaxed Rank-2 Orthogonal Error Diffusion*, diseñado para preservar el 100 % de las escalas y offsets QAT originales de Meta; el resultado se mide con una divergencia KL en BF16 puro de `0.0563` y una tasa de rechazo de 0/40 (0.0 %) en un conjunto retenido de 4 cuadrantes.

El empaquetado para inferencia está optimizado en dos frentes: Apple Silicon usa kernels Helion para M4/M5 combinados con decodificación especulativa DFlash-2, mientras que NVIDIA Blackwell `sm_120` usa NVFP4 nativo, atención Helion y DFlash-2, con soporte de cuantización Q4 KV en la variante INT4. Las dos plataformas exponen visión y vídeo de forma integrada, con lo que el modelo pasa de ser solo texto a multimodal de imagen/vídeo a texto.

## Capacidades

- Generación de texto, razonamiento y código en inglés y japonés; los benchmarks muestran codificación en Python y matemáticas con modo de pensamiento (`xhigh`).
- Capacidades de visión: OCR de gráficas y comprensión de imagen; el pipeline declarado es `image-text-to-text`.
- Comprensión de vídeo (etiqueta `video-text-to-text`).
- Modo de razonamiento/thinking: la ficha menciona el modo pensamiento (`xhigh`) y el ajuste de abliteración "Think-Onset" con etiquetas think.
- Decodificación especulativa DFlash-2 habilitada de forma nativa en los tres directorios: 3.06x en M5 Max, 4.81x en NVFP4 y 4.62x en INT4 Blackwell.
- Compatibilidad con kernels Helion en Apple Silicon (M4/M5) y NVIDIA Blackwell.
- No hay mención de tool calling ni function calling, ni de gestión multiagente en la información disponible; su existencia no se puede confirmar.

## Casos de uso

- Asistente de codificación local en RTX 5090: con 391-407 tok/s en código Python y decodificación especulativa DFlash-2, el paquete permite autocompletado y generación de código en el entorno del desarrollador sin salida a la nube, algo viable dado que los artefactos ocupan 17-18 GB de VRAM.
- Chat bilingüe japonés-inglés en Mac: los 88.8-94.6 tok/s en M5 Max y la compatibilidad con 32 GB de RAM permiten atender conversaciones interactivas sin servidor externo, con arranque rápido (`uv`, Python 3.12).
- Razonamiento matemático en japonés: los 271-296 tok/s en modo pensamiento (`xhigh`) permiten usarlo como tutor o calculador de paso a paso en entornos educativos o de investigación en japonés.
- OCR de gráficas y visualización de datos: los 325-338 tok/s de Vision OCR sobre imágenes con gráficos lo hacen útil para extraer datos de figuras de informes y artículos en un pipeline de análisis.
- Análisis de vídeo corto: la etiqueta `video-text-to-text` permite resumir y etiquetar clips en tareas de revisión de contenido o catalogación, sin servidor de inferencia externo.
- Despliegue en Apple Silicon como motor de prototipado: el paquete `metal-int4-text-vision` con kernels Helion se integra directamente en el flujo de `muse-inference` y compite en velocidad con la versión oficial de Meta.
- Evaluación de salvaguardas en investigación: al aportar un modelo abliterado con 0/40 en rechazos, sirve para estudiar comportamiento al suprimir direcciones de rechazo en un modelo de 30B, siempre con la licencia Apache 2.0.

## Benchmarks y rendimiento

| Variante | Hardware | Tarea | Tokens/s | Aceleración vs DFlash OFF |
|---|---|---|---:|---|
| `metal-int4-text-vision` | Apple M5 Max | Peak / stream / coding (DFlash-2 n=15) | 88.8 (stream 90.2, peak 94.6) | 3.06x |
| `cuda-nvfp4-text-vision` | NVIDIA Blackwell `sm_120` (RTX PRO 6000) | Python coding | 391.2 | 4.81x |
| `cuda-nvfp4-text-vision` | NVIDIA Blackwell `sm_120` | Matemáticas en japonés (thinking) | 296.5 | 3.69x |
| `cuda-nvfp4-text-vision` | NVIDIA Blackwell `sm_120` | Vision chart OCR | 324.7 | no disponible |
| `cuda-int4-text-vision-sm120` | NVIDIA Blackwell `sm_120` | Python coding | 407.2 | 4.62x |
| `cuda-int4-text-vision-sm120` | NVIDIA Blackwell `sm_120` | Matemáticas en japonés (thinking) | 271.4 | 3.12x |
| `cuda-int4-text-vision-sm120` | NVIDIA Blackwell `sm_120` | Vision chart OCR | 338.0 | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible; únicamente se reporta la tasa de rechazo (0/40, 0.0 % en cuatro cuadrantes inglés/japonés y en los 40 ítems chino simplificado/tradicional en modo normal y `xhigh`) y las métricas de velocidad anteriores. Tampoco hay resultados para el checkpoint BF16 sin cuantizar ni para la variante MLX.

## Requisitos de hardware

- VRAM/RAM: los tres directorios ocupan ~17-18 GB (`metal-int4-text-vision` 17.95 GB; `cuda-int4` ~17 GB; `cuda-nvfp4` ~18 GB), por lo que necesitan al menos 18 GB de memoria efectiva más los buffers de ejecución; en Apple se recomiendan 32 GB o más de RAM.
- GPU compatibles (versión CUDA): NVIDIA Blackwell `sm_120`, es decir, RTX 5090 y RTX PRO 6000, con drivers que soporten NVFP4 e INT4.
- GPU no Blackwell (RTX 3090, RTX 4090, A100, L4): no son compatibles con los `.pte` compilados para `sm_120`; la ficha remite al repositorio GGUF + DFlash-2 con `llama-server --spec-type draft-dflash --spec-draft-n-max 15`.
- Apple Silicon: M4/M5 con macOS 26.2 o superior, con kernels Helion; validado en M5 Max.
- Despliegue: `muse-inference` de Meta sobre ExecuTorch, instalado con `uv` y Python 3.12.
- Throughput y latencia: 88.8-94.6 tok/s en M5 Max; 271-407 tok/s según tarea y variante en Blackwell `sm_120`.
- Opciones alternativas: el propio autor publica GGUF (llama.cpp) y MLX para Mac, según el repositorio de la colección.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| `uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch` (este) | 30B | no disponible | Apache 2.0 | ExecuTorch, CUDA Blackwell y Apple Silicon, visión/vídeo, DFlash-2 |
| `uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF` | 30B | no disponible | Apache 2.0 | Mismo modelo en GGUF, para GPUs anteriores a Blackwell y Mac de 16-64 GB |
| `uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4` | 30B | no disponible | Apache 2.0 | Checkpoint NVFP4 ModelOpt standalone |
| `meta-models/Muse-Glimmer-1.5-30B-GGUF` (base) | 30B | no disponible | no disponible | Modelo base oficial sin abliterar; la ficha no da datos de rendimiento comparativo |

No se han publicado comparativas de calidad frente a otros modelos de 30B en la información disponible, y los tres primeros comparten modelo base; solo cambian el formato y el objetivo de hardware.

## Limitaciones y advertencias

- Al ser un modelo "abliterated" (sin direcciones de rechazo), la supresión de salvaguardas es intencionada: el paquete no debe usarse en producción sin filtros propios para contenido sensible o normativa aplicable.
- No se han divulgado resultados de benchmarks de calidad, por lo que el impacto de la abliteración en razonamiento general, código o matemáticas distintas a los tests de velocidad es desconocido.
- La ficha no documenta sesgos conocidos, tasa de alucinación, longitud de contexto máxima ni cobertura idiomática formal más allá de inglés y japonés (el chino está probado en rechazo, pero no aparece como idioma declarado).
- El formato está restringido a ExecuTorch en `metal-int4-text-vision` (macOS 26.2+, 32 GB+) y a NVIDIA Blackwell `sm_120` para las variantes CUDA; no funciona en GPUs anteriores (RTX 4090, A100) sin acudir al repositorio GGUF.
- El repositorio ocupa 55.2 GB con tres paquetes y los activos del gráfico; la descarga debe ser selectiva.
- La licencia Apache 2.0 es permisiva para uso comercial, pero no cubre necesariamente las condiciones de uso del modelo base de Meta; conviene revisar la ficha oficial de Muse-Glimmer 1.5-30B.
- El paquete depende de `muse-inference` (ExecuTorch) de Meta y de drivers recientes (Blackwell `sm_120`, NVFP4); verificaciones de compatibilidad no se detallan.
- No hay ninguna garantía de estabilidad de API entre versiones de `muse-inference`; la ficha no indica versión exacta del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Colección Muse Glimmer 1.5 JA-EN Abliterated: https://huggingface.co/collections/uep1up/muse-glimmer-15-ja-en-abliterated
- GGUF + DFlash-2: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- NVFP4 standalone: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4
- MLX 3-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- BF16: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
