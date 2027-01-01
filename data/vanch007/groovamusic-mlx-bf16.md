# vanch007/GroovaMusic-mlx-bf16

## Resumen

GroovaMusic-mlx-bf16 es una conversion de los pesos oficiales de inclusionAI/GroovaMusic (denominado "Producer") a formato MLX BF16 para Apple Silicon, publicada por el usuario vanch007. El modelo original es un sistema de generacion de musica texto-a-audio que produce canciones estereo a 48 kHz a partir de una descripcion textual y, opcionalmente, una letra, tarea de tipo lyrics-to-song. La conversion prioriza la paridad numerica y la reduccion del pico de memoria transitoria: los pesos FP32 (11,93 GB decimales) pasan a BF16 en `groova/model.safetensors`, mientras que el decodificador `msvae/model.safetensors` (BigVGAN v2, 48 kHz estereo) se conserva en FP32 para mantener una correlacion coseno de 1,000000 frente a PyTorch CPU.

Es relevante ahora porque permite ejecutar un modelo de generacion musical de decodificacion neuronal sobre Macs de 16-128 GB sin PyTorch, CUDA ni FlashAttention 2 en tiempo de ejecucion, reduciendo el pico de carga de 12,56 GB a 7,64 GB segun las mediciones del autor en un M3 Max de 128 GB. El despliegue se apoya en la libreria `mlx-audio` (rama `feat/groovamusic`, PR #1481) y en el modelo base `inclusionAI/GroovaMusic`, cuyo paper asociado es arXiv:2612.48515.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor lo describe como "Producer"; generador de audio con decodificador vocal BigVGAN v2 a 48 kHz estereo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); variantes 4-bit y 8-bit con `group_size=64` en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | GroovaMusic Academic Research License (solo investigacion academica no comercial) |
| Formato de pesos | safetensors (MLX BF16 para `groova/model.safetensors`, FP32 para `msvae/model.safetensors`) |

## Arquitectura y entrenamiento

No se dispone de detalles del entrenamiento en la informacion proporcionada: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card si documenta la estructura de pesos del repositorio: un modulo `groova` convertido de FP32 a BF16 con metadatos estandar de cuantizacion MLX en `config.json` y `groova/config.json`, y un modulo `msvae` que contiene un decodificador BigVGAN v2 a 48 kHz estereo copiado literalmente en FP32.

Componentes downstream listados por el autor: BigVGAN e HiFi-GAN (MIT), Snake (MIT), alias-free-torch (Apache-2.0), julius (MIT), VoxCPM (Apache-2.0) y Qwen2/Transformers (Apache-2.0). Entre las capacidades de inferencia destacables figura la decodificacion en streaming (`--streaming`), la guia por escala CFG (`--cfg-scale`, valor de ejemplo 1,5) y un modo opcional de planificacion tipo chain-of-thought mediante partituras ABC a dos voces (`--generate-score`).

## Capacidades

- Generacion de musica texto-a-audio a 48 kHz en estereo (2 canales).
- Generacion de canciones con letra (lyrics-to-song) a partir de un archivo de letras y una descripcion de estilo.
- Control de atributos de la pieza mediante la descripcion textual (genero, BPM, compas, tipo de voz, instrumentacion).
- Guia por CFG ajustable (`--cfg-scale`) para equilibrar adherencia al prompt y diversidad.
- Generacion en streaming.
- Planificacion opcional de partitura ABC a dos voces con `--generate-score`.
- Inferencia exclusiva en Apple Silicon mediante MLX, sin PyTorch, CUDA ni FlashAttention 2 en tiempo de ejecucion.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni multilingues explicitas.

## Casos de uso

- Prototipado musical en investigacion: generar maquetas estereo a 48 kHz desde prompts de estilo y letra usando MLX en un Mac, sin depender de GPU NVIDIA ni de PyTorch.
- Investigacion en generacion musical condicionada por letra: emplear el modo lyrics-to-song para estudiar alineacion entre texto cantado y estructura musical.
- Estudios de deteccion y procedencia de audio: la licencia permite usar los pesos y sus salidas para entrenar o mejorar modelos de deteccion de audio IA, procedencia y anti-spoofing.
- Evaluacion comparativa de cuantizaciones: las variantes 4-bit, 8-bit y BF16 permiten medir la degradacion de calidad frente al ahorro de memoria en distintos Macs.
- Experimentos de planificacion musical con el modo `--generate-score`, que produce una partitura ABC a dos voces antes de la sintesis.
- Docencia y demostraciones academicas de generacion de audio, al ejecutarse de forma local en hardware Apple Silicon sin infrastructura GPU.
- Pruebas de streaming en aplicaciones de sintesis musical (siempre en el marco de investigacion academica, dado que la licencia prohibe el despliegue en produccion y las APIs al publico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad musical en la informacion disponible. El autor si aporta mediciones de memoria e inferencia en Apple M3 Max de 128 GB (`mlx 0.31.0`, Python 3.13, carga con `load(repo_id, strict=True)`):

| Metrica | Valor |
|---|---:|
| Tamano total del repo en disco | 6,43 GB (5,99 GiB) |
| `groova/model.safetensors` | 5,96 GB |
| `msvae/model.safetensors` (FP32 sin cambios) | 0,454 GB |
| Pico de memoria MLX durante la carga | 7,64 GB (frente a 12,56 GB del checkpoint F32 oficial) |
| Memoria MLX residente activa | 6,42 GB |
| Pico de memoria MLX (prueba de 3,2 s estereo, 40 pasos) | 7,64 GB |
| `peak memory footprint` de macOS (`/usr/bin/time -l`) | 8,57 GB |
| Control de calidad de salida | 48000 Hz, 2 canales, rms=0,1590, finite=True |
| Paridad numerica del decodificador | cos = 1,000000 frente a PyTorch CPU (PR #1481) |

No se proporcionan cifras de throughput (segundos de audio por segundo de computo) ni de latencia end-to-end.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon con MLX; no hay soporte CUDA ni de GPU NVIDIA en esta distribucion.
- VRAM unificada estimada: pico de 7,64 GB en BF16 segun mediciones del autor; memoria macOS pico de 8,57 GB.
- Macs de 16 GB: el autor recomienda la variante 4-bit (`vanch007/GroovaMusic-mlx-4bit`) para el menor pico de carga.
- Macs de 16-24 GB: la variante 8-bit (`vanch007/GroovaMusic-mlx-8bit`) como equilibrio entre calidad y memoria.
- Macs de 24-128 GB: BF16 es la opcion de precision nativa completa segun el autor.
- Despliegue: `mlx-audio` desde la rama `feat/groovamusic` del PR #1481 (`pip install -e '.[music]'`); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta una prueba de humo de 3,2 s de audio estereo con 40 pasos en M3 Max.

## Comparativa con modelos similares

| Aspecto | GroovaMusic-mlx-bf16 | groovaMusic-mlx-8bit | GroovaMusic-mlx-4bit | Variantes oficiales `inclusionAI/GroovaMusic` |
|---|---|---|---|---|
| Precision | BF16 (Groova) + FP32 (MSVAE) | 8-bit, `group_size=64` | 4-bit, `group_size=64` | FP32 (11,93 GB) |
| Pico de carga de memoria | 7,64 GB (medido) | no disponible | no disponible | 12,56 GB (medido por el autor) |
| Mac objetivo | 24-128 GB | 16-24 GB | 16 GB | no disponible |
| Licencia | Academic Research License | Academic Research License | Academic Research License | Academic Research License |
| Formato | safetensors (MLX) | safetensors (MLX) | safetensors (MLX) | safetensors (PyTorch) |
| Salida | 48 kHz estereo, 2ch | 48 kHz estereo, 2ch | 48 kHz estereo, 2ch | 48 kHz estereo, 2ch |

No se dispone de datos comparativos frente a otros modelos de generacion musical de texto a audio en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia estrictamente academica y no comercial: prohibe cualquier uso comercial, producto o acceso de pago, el despliegue en produccion o en flujos operativos rutinarios (gratuitos o de pago), las APIs self-serve, endpoints de inferencia alojados, sitios web, apps o SDK que generen audio para terceros, y el uso de pesos, derivados o salidas para entrenar o destilar otros modelos de IA (salvo deteccion de audio IA, procedencia y anti-spoofing).
- Es una obra derivada: el aviso de modificacion de la Seccion 4 obliga a declarar los cambios respecto a `inclusionAI/GroovaMusic`.
- Dependencia de una rama no fusionada de `mlx-audio` (PR #1481), por lo que la API y el comportamiento pueden cambiar.
- Plataforma restringida a Apple Silicon; no es ejecutable en GPU NVIDIA con las herramientas convencionales.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion, calidad musical o evaluacion subjetiva; los datos de benchmarks del modelo base no aparecen en la informacion proporcionada.
- Los pesos de cuantizacion 4-bit y 8-bit pueden degradar la calidad respecto a BF16; no se publican mediciones comparativas.
- El verbo de licencia "other" con nombre `groovamusic-academic-research-license` requiere revision legal antes de cualquier uso que no sea investigacion academica, incluidos entornos academicos con financiacion industrial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/GroovaMusic-mlx-bf16
- Licencia: https://huggingface.co/vanch007/GroovaMusic-mlx-bf16/blob/main/LICENSE.txt
- Modelo base: https://huggingface.co/inclusionAI/GroovaMusic
- Paper: https://arxiv.org/abs/2612.48515
- Repositorio GitHub upstream: https://github.com/inclusionAI/GroovaMusic
- PR de MLX: https://github.com/Neywa-Labs/mlx-audio/pull/1481
- Fork del autor de `mlx-audio`: https://github.com/vanch007/mlx-audio
- Variante 4-bit: https://huggingface.co/vanch007/GroovaMusic-mlx-4bit
- Variante 8-bit: https://huggingface.co/vanch007/GroovaMusic-mlx-8bit
- BigVGAN: https://github.com/NVIDIA/BigVGAN
- HiFi-GAN: https://github.com/jik876/hifi-gan
- Snake: https://github.com/EdwardDixon/snake
- alias-free-torch: https://github.com/junjun3518/alias-free-torch
- julius: https://github.com/adefossez/julius
- VoxCPM: https://github.com/OpenBMB/VoxCPM
- Qwen2: https://github.com/QwenLM/Qwen2
- Transformers: https://github.com/huggingface/transformers
