# TrevSpacer/Minimaxh3-Flux3-4p150

## Resumen

TrevSpacer/Minimaxh3-Flux3-4p150 es un proyecto de motor de inferencia y despliegue que co-aloja de forma simultanea los modelos MiniMax-H3, FLUX 3 y Qwen3.5 de 9B sobre una malla de cuatro tarjetas Tenstorrent Blackhole P150. Lo desarrolla TrevSpacer y se distribuye como repositorio de codigo y configuracion (`tt-model.yaml`) que referencia los checkpoints originales sin redistribuir sus pesos.

El objetivo es ejecutar generacion de video (texto-a-video, imagen-a-video y referencia-a-video), generacion de imagen con FLUX 3 y decodificacion de lenguaje con Qwen3-VL-32B en el mismo `MeshDevice(1, 4)` sin recargas de pesos entre tareas, con arbitraje de prioridad entre MiniMax-H3 y FLUX 3. Es relevante porque demuestra inferencia multimodal de gran escala sobre aceleradores no-GPU con `ttnn==0.81.1` y `tt-metal v0.81.1`.

El repositorio no incluye pesos (tamano del repo: 0.0 GB) y no documenta parametros, contexto ni benchmarks de los modelos base; los datos de rendimiento que proporciona son mediciones del propio pipeline en silicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el proyecto describe un pipeline de video DiT, VAE de video/audio, FLUX 3 y Qwen3-VL; no documenta la arquitectura de MiniMax-H3) |
| Parametros totales | no disponible (se citan explicitamente Qwen3-VL-32B y Qwen3.5 de 9B; los pesos de MiniMax-H3 y FLUX 3 no se especifican) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | perfil `bfp8_sparse` (BF16/BFP8 en la ruta de video); VAE de video en `fp16`; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | codigo: TrevSpacer Source-Available License 1.0 (`LicenseRef-TrevSpacer-NoAnthropic-1.0`); pesos: no redistribuidos, sujetos a las licencias de MiniMax, Black Forest Labs y Qwen |
| Formato de pesos | safetensors (referenciados externamente vía `tt-model.yaml`) |
| Hardware objetivo | 4x Tenstorrent Blackhole P150 en malla K4 (`FABRIC_1D_RING`, `num_links=2`, paquetes de 4352 B) |
| Consumo de memoria en dispositivo | 11.234 MiB por tarjeta / ~44 GiB totales libres de DRAM |
| Libreria | `minimax-h3`, `ttnn==0.81.1`, `tt-metal v0.81.1` |
| Pipeline declarado | text-to-image |

## Arquitectura y entrenamiento

El material disponible no describe la arquitectura interna de MiniMax-H3 ni su proceso de entrenamiento: no se aportan datos de tokens, composicion del dataset, ni uso de RLHF o DPO. La model card si menciona que la generacion de video emplea un DiT con atencion dispersa ("sparse-attention" en las etiquetas) y 15 evaluaciones del DiT por muestra, seguido de una decodificacion conjunta de VAE de video y audio (`141f`, `DP=4` sobre `/dev/shm`) y un mux H.264 con `+faststart`.

La innovacion destacable esta en el sistema de ejecucion: un unico `MeshDevice(1, 4)` con tensor paralelo `TP=4` que mantiene cargados a la vez MiniMax-H3, FLUX 3, Qwen3.5 9B (`PUP`) y Qwen3-VL-32B, con handoff arbitrado por prioridad, `FinalLayer` particionado y alineado a tile, y decodificacion trazada para el modelo de 9B con un kernel C++ propio `pup_gdn_step_tp4` alineado a 64 B.

## Capacidades

- Generacion de video texto-a-video (`fl2va`), imagen-a-video y referencia-a-video (`ref2va`) con audio estereo a 32 kHz.
- Generacion de imagen con FLUX 3 en resolucion hasta 2048x1120 en modo `ultra`, con `TP=4` y captura de traza.
- Decodificacion de lenguaje con Qwen3.5 9B en modo `PUP` a `TP=4`, con decodificacion trazada.
- Vision-lenguaje con Qwen3-VL-32B, incluyendo un ViT de 27 capas en FP32 exacto.
- Servidores socket-based con directorios de preparacion (`--sock`, `--ready`) y puertos dedicados por modelo (`:8198` para Qwen3-VL, `:8199` para FLUX 3 y `PUP`).
- Conciliacion de tareas concurrentes: handoff MiniMax-H3 / FLUX 3 sin recarga de pesos.
- Soporte de ComfyUI mediante nodos propios del repositorio.
- No se documentan tool calling, capacidades de agentes ni soporte multilingue.

## Casos de uso

- Generacion de clips de video con audio en un servidor Tenstorrent: el pipeline produce 1280x704 x 141 fotogramas (5,9 s a 24 fps con audio estereo) en un unico pase de 15 evaluaciones de DiT, por lo que encaja en flujos de postproduccion que requieren video con pista sonora.
- Imagen-a-video para prototipado creativo: a partir de una referencia fija (`ref2va`), el sistema genera 141 fotogramas manteniendo identidad y movimiento de camara, util para previsualizar animaticos o variantes de un plano.
- Renderizado de imagenes 2048x1120 con FLUX 3 en el mismo nodo: al compartir malla con MiniMax-H3 sin recargar pesos, se puede encadenar la generacion de una keyframe en FLUX 3 y alimentar con ella un trabajo de imagen-a-video en un solo servicio.
- Vision-lenguaje en el mismo dispositivo: Qwen3-VL-32B con ViT en FP32 y `0,23 s` de LM en caliente sirve para descripcion de imagenes, control de calidad o extraccion de metadatos sin abrir una segunda infraestructura.
- Asistencia conversacional con modelo de 9B: el modo `PUP` de Qwen3.5 a `TP=4` con 46,1 tok/s permite un endpoint de texto de baja latencia para tareas auxiliares (reescritura de prompts, clasificacion, generacion de descripciones).
- Automatizacion de marketing audiovisual: clips cortos de 5-6 segundos con audio desde texto, con mux H.264 en 0,74 s, encajan en un pipeline que genera variantes masivas a partir de plantillas de copy.
- Banco de pruebas de inferencia sobre hardware no-GPU: el proyecto incluye scripts de arranque y perfiles que sirven para evaluar rendimiento de DiT y VAE en mallas Tenstorrent frente a referencias `pristine_bf16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FVD, etc.) en la informacion disponible. Los unicos datos son mediciones de latencia del propio pipeline sobre 4x Blackhole P150:

| Tarea | Medicion | Nota |
|---|---|---|
| `fl2va` `bible_face_closeup` 1280x704 x 141f | 47,34 s E2E | 15 evals de DiT, con audio |
| `fl2va` `anime_action_duel` 1280x704 x 141f | 48,93 s E2E | 0 spikes, `ewarp_max=0,08722` |
| Referencia `pristine_bf16` | 440,9 s | El pipeline es 9,31x mas rapido |
| Comparativa 3 tarjetas | 90,48 s | 1,91x mas rapido en configuracion de 4 |
| Decodificacion VAE video + audio | 4,62-4,72 s | 141 fotogramas, `DP=4` |
| Mux H.264 `+faststart` | 0,74 s | Sobre tmpfs local |
| `FinalLayer` particionado | 13,0 ms | Alineado a tile en 4 dispositivos |
| FLUX 3 2048x1120 `ultra` (`:8199`) | 3,90 s en caliente | `trace_hit=True`, `denoise 3,21 s`, `vae 0,64 s`; `4,03 s` para recapturar traza tras el handoff |
| Qwen3.5 9B `PUP` | 21,69 ms/tok (46,1 tok/s) | `out_pcc=0,999999`, `S_pcc=1,000000` |
| Qwen3-VL-32B | 0,23 s de LM en caliente | `ViT PCC=0,999983` |
| `ref2va` 141f (Blender) | 0 spikes | `ewarp_mean=0,00795`, 0% de fuga de clay |

## Requisitos de hardware

- Hardware minimo documentado: 4x Tenstorrent Blackhole P150 en malla K4 (`FABRIC_1D_RING`, `num_links=2`).
- Menos de 11,5 GiB de DRAM por tarjeta (~44 GiB en total) para co-alojar los 11 modelos.
- No cabe en GPU de consumo: no existe ruta CUDA documentada; el proyecto es especifico de `ttnn` y `tt-metal v0.81.1`.
- Despliegue: servidor `minimaxh3-flux3-server` con sockets Unix (`--sock`, `--ready`), puerto 8198 para Qwen3-VL y 8199 para FLUX 3 / `PUP`. Variables relevantes: `TT_METAL_HOME`, `TT_VISIBLE_DEVICES=0,1,2,3`, `OMP_NUM_THREADS=8`.
- Recursos de host: `/dev/shm` con suficiente espacio para el VAE (`DP=4`) y un tmpfs local para el mux MP4.
- Opcion alternativa de despliegue: repositorio hermano `tt-minimax-h3-3p150` para configuraciones de 2-3 tarjetas P150.
- Latencia y throughput: ver tabla de rendimiento en la seccion de benchmarks.

## Comparativa con modelos similares

| Criterio | Minimaxh3-Flux3-4p150 | tt-minimax-h3-3p150 | MiniMaxAI/MiniMax-H3 / Comfy-Org/MiniMax-H3 |
|---|---|---|---|
| Tipo | Motor de despliegue multimodal | Motor de despliegue multimodal | Modelos base |
| Hardware objetivo | 4x Blackhole P150 | 2-3x P150 | no disponible en la informacion |
| `fl2va` 141f | 47,34-48,93 s | 90,48 s | no disponible |
| Modelos co-alojados | 11 (MiniMax-H3, FLUX 3, Qwen3.5 9B, Qwen3-VL-32B) | no disponible | n/a |
| Licencia | TrevSpacer Source-Available 1.0 | no disponible | licencia upstream (MiniMax / Black Forest Labs / Qwen) |
| Pesos incluidos | no (gratuitos via `tt-model.yaml`) | no disponible | si |

No se dispone de datos para comparar con FLUX 3 o Qwen3.5 en GPU en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no permisiva en un sentido muy concreto: la licencia TrevSpacer prohibe explicitamente cualquier uso, permiso o concesion a Anthropic PBC, sus filiales o Claude (Seccion 10). Cualquier uso comercial debe revisar el texto completo.
- Los pesos no se redistribuyen: quien despliegue el proyecto debe aceptar por separado las licencias de MiniMax, Black Forest Labs y Qwen. El proyecto no puede ejecutarse sin descargar esos checkpoints.
- Dependencia fuerte de versiones: `ttnn==0.81.1` y `tt-metal v0.81.1` sin reconstruccion de wheels. Cualquier actualizacion de `tt-metal` puede romper el proyecto.
- Requisito de infraestructura muy especifico: no hay ruta de ejecucion en NVIDIA/AMD ni CPU, lo que invalida su evaluacion en entornos estandar.
- El repositorio no documenta sesgos, tasas de alucinacion, soporte multilingue ni resultados de calidad perceptual (FVD, CLIP-score) mas alla de metricas internas (`ewarp`, `SSIM`, `PCC`).
- Los datos de rendimiento son mediciones del propio autor sin condiciones de reproduccion exhaustivas publicadas; `ewarp` y `SSIM` no son metricas estandar de la literatura.
- La model card no indica longitud de contexto ni el numero de parametros de MiniMax-H3; planificar capacidad exige consultar las model cards upstream.
- El proyecto aparece con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- El repositorio tiene 0,0 GB, por lo que no contiene artefactos pesados; el codigo y las instrucciones deben verificarse contra el repositorio GitHub enlazado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrevSpacer/Minimaxh3-Flux3-4p150
- Repositorio GitHub: https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150
- Release: https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150/releases/tag/v1.0.0
- Repositorio hermano (2-3 tarjetas): https://github.com/TrevSpacer/tt-minimax-h3-3p150
- Licencia: https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150/blob/main/LICENSE
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Perfil del autor: https://github.com/TrevSpacer
