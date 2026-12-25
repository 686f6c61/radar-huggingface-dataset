# TrevSpacer/minimax-h3_p150x3

## Resumen

TrevSpacer/minimax-h3_p150x3 es un bundle de runtime para hardware Tenstorrent Blackhole P150 que ejecuta de forma multi-tarjeta la familia MiniMax H3, un modelo de difusion audio-video e imagen de 20.11B de parametros. El autor (TrevSpacer) lo publica como adaptacion de los pesos oficiales de MiniMaxAI/MiniMax-H3 y Comfy-Org/MiniMax-H3, sin redistribuir los pesos originales. El repositorio proporciona configuracion, scripts y un servidor compatible con ComfyUI para generar video (text-to-video, image-to-video) e imagenes (text-to-image) sobre aceleradores Tenstorrent.

El paquete es relevante porque demuestra la ejecucion de un modelo de difusion grande fuera del ecosistema CUDA, con soporte para 2, 3 y 4 tarjetas Blackhole P150 en configuraciones tensor-parallel (TP=2 y TP=4). Incluye optimizaciones como atencion dispersa (sparse-attention) y decodificacion especulativa (con el stack EAGLE-2 MTP de 9B), ademas de modos de residencia en memoria para minimizar el intercambio host-dispositivo.

La licencia declarada es Apache 2.0 y el pipeline principal es text-to-image segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion audio-video e imagen (familia MiniMax H3, 20.11B) |
| Parametros totales | 20.11B (en el modelo base MiniMax H3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (perfil `bfp8_sparse`); BF16 de referencia en los checks |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints referenciados, no redistribuidos) |

## Arquitectura y entrenamiento

El modelo base MiniMax H3 es un modelo de difusion dedicado a generacion conjunta de audio y video, junto con su variante MiniMax-H3-Image orientada a generacion de imagen con hasta 16 referencias y resoluciones de 4 a 16 MP. El bundle de TrevSpacer no entrena ni reentrena el modelo: actua como runtime que lo ejecuta sobre Tenstorrent Blackhole P150 usando ttnn 0.81.1 y tt-metal 0.81.1, con topologias mesh de TP=2 y TP=4. Las innovaciones tecnicas descritas incluyen atencion dispersa, bloques de denoising con `fl2va` (frame + image-to-video/audio) y `ref2va` (multi-referencia), decodificacion especulativa con el stack EAGLE-2 MTP de 9B, y un VAE de video separado (`minimax_h3_video_vae_fp16.safetensors`) frente al checkpoint DiT (`minimax_h3_fl2va_pruned_bf16.safetensors`). El autor reporta estudios de memoria con modo A (todo residente) y modo B (`--dit-ram-swap`) para liberar memoria por tarjeta a costa de recarga DMA.

## Capacidades

- Generacion de video texto-a-video (text-to-video) y audio-video.
- Generacion de video a partir de imagen (image-to-video).
- Generacion de video guiada por referencias multiples (`ref2va`) con hasta 16 referencias, incluidos playblasts de Blender 3D.
- Generacion de imagen texto-a-imagen (`MiniMax-H3-Image`) en resoluciones de 4 a 16 MP.
- Co-residencia con el stack FLUX 3 y un modelo 9B EAGLE-2 MTP PUP para decodificacion especulativa.
- Soporte de atencion dispersa y configuracion tensor-parallel (TP=2, TP=4).
- Integracion con ComfyUI mediante el nodo `TTMiniMaxH3ImageGenerate` y plantillas de flujo `01..08`.
- Generacion con VAE de video separado y re-mux audio-video (`stream-remux-av`).

## Casos de uso

- Prototipado de video corto con text-to-video sobre hardware Tenstorrent: usar el modo `fl2va 141f` (42.93 s en caliente en 4 tarjetas P150) para generar clips de ~141 fotogramas en entornos donde no hay GPU CUDA disponibles.
- Generacion de video con imagen de referencia: emplear `image-to-video` para animar fotos o keyframes con movimiento de camara controlado y audio sincronizado.
- Produccion de assets a partir de referencias multiples: usar `ref2va` con 4 referencias y 39 fotogramas de Blender (133.2 s frio / 119.9 s cacheado en 2-3 P150) para escenas con personajes o productos consistentes.
- Generacion de imagen a alta resolucion: usar `MiniMax-H3-Image` con 1 referencia a 4K (~9.4 s) o 16 referencias a 4K (~28.2 s) para material grafico de alta fidelidad desde prompts descriptivos.
- Flujos de ComfyUI en estudio de generacion: aprovechar las plantillas `05..08` para conectar el runtime con la interfaz de nodos y automatizar pipelines de video/imagen.
- Creacion de playblasts de animacion 3D: pasar escenas de Blender por `ref2va` para obtener renders estilizados de cobertura con coherencia temporal.
- Experimentacion con FLUX 3 y decodificacion especulativa: desplegar el stack opcional con `scripts/h3-stack.sh` para comparar latencias (FLUX 3 2K `ultra` en ~2.1 s; 9B PUP a ~4 ms/token) en la misma infraestructura.

## Benchmarks y rendimiento

| Escenario | Configuracion | Tiempo | Notas |
|---|---|---|---|
| MiniMax-H3-Video `fl2va 141f` | 4x P150, TP=4 | 42.93 s (caliente) / 43.41 s E2E | 10.27x vs BF16 gold (440.9 s) |
| MiniMax-H3-Video `fl2va 243f` | 4x P150, TP=4 | 161.37 s | - |
| `ref2va` B1 | 4x P150, TP=4 | 60.26 s caliente / 106.60 s frio | -20.64 s vs v3.5.0 |
| `ref2va` B2 (9p+3v+3a) | 4x P150, TP=4 | 95.65 s caliente / 136.92 s frio | -20.72 s caliente vs v3.5.0 |
| MiniMax-H3-Image 2.3 MP | 4x P150, TP=4 | 1.191 s | - |
| MiniMax-H3-Image 4 MP | 4x P150, TP=4 | 1.815 s | - |
| MiniMax-H3-Image 16 MP (4096x4096) | 4x P150, TP=4 | 7.656 s | - |
| MiniMax-H3-Image 1-Ref 4K | 4x P150, TP=4 | 9.363 s | - |
| MiniMax-H3-Image 16-Ref 2K caliente | 4x P150, TP=4 | 19.944 s | - |
| MiniMax-H3-Image 16-Ref 4K caliente | 4x P150, TP=4 | 28.185 s | - |
| FLUX 3 2K `ultra` | 4x P150, TP=4 | 2.123 s caliente | VAE FastGN 0.146 s |
| 9B EAGLE-2 MTP PUP | 4x P150, TP=4 | 4.06 ms/tok / 0.807 s T2I | - |
| Video `1280x704 x 141f` | 2-3x P150, TP=2 | 89.0-91.7 s | 4.95x vs BF16 gold |
| Video `243f` sparse puro | 2-3x P150, TP=2 | 166.1 s | - |
| `ref2va` 4 refs + 39f Blender | 2-3x P150, TP=2 | 133.2 s frio / 119.9 s cacheado | - |
| Decodificacion AV + remux | 4x P150 | 4.31 s + 0.37 s solapado | - |

No hay datos de benchmarks academicos (MMLU, HumanEval, GSM8K, VBench) en la informacion disponible; las cifras anteriores son mediciones de latencia del autor sobre hardware Tenstorrent.

## Requisitos de hardware

- 2-4 tarjetas Tenstorrent Blackhole P150. El bundle esta pensado explicitamente para `MeshShape(1, 2)` con TP=2 y `MeshShape(1, 4)` con TP=4 (K4 ring).
- Consumo de referencia: 150 W TDP por tarjeta en configuracion 4x P150 (segun el autor).
- Memoria en modo A (todo residente): 10,119.5 MiB/tarjeta en reposo libre; 5,610-6,238 MiB/tarjeta bajo carga simultanea de `16-Ref 4K + 243f + ref2va B2`.
- Modo B (`--dit-ram-swap`): libera 4,880.9 MiB/tarjeta adicionales, con recarga DMA de 0.499 s.
- Software: ttnn==0.81.1 y tt-metal v0.81.1 sin recompilar ruedas.
- Despliegue: servidor `tt-minimax-h3-server` incluido en el repositorio, integrado con ComfyUI mediante el nodo `TTMiniMaxH3ImageGenerate`.
- No hay requisitos publicados para GPU CUDA/NVIDIA ni para vLLM, llama.cpp, Ollama o TGI; el soporte es exclusivamente Tenstorrent.
- Temperatura maxima reportada: <= 72.3 grados Celsius en carga sostenida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrevSpacer/minimax-h3_p150x3 | 20.11B (base MiniMax H3) | no disponible | 42.93 s en 141f, 10.27x vs BF16 gold | Apache 2.0 | Hugging Face |
| MiniMaxAI/MiniMax-H3 | 20.11B | no disponible | referencia BF16 (440.9 s en 141f segun el autor) | Apache 2.0 | Hugging Face |
| Comfy-Org/MiniMax-H3 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con modelos de video-difusion de terceros (por ejemplo de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- La adaptacion esta ligada exclusivamente al hardware Tenstorrent Blackhole P150 y a ttnn/tt-metal v0.81.1; no es trasladable a GPU CUDA sin trabajo adicional.
- Los pesos originales no se redistribuyen: los checkpoints hay que descargarlos de MiniMaxAI/MiniMax-H3 y Comfy-Org/MiniMax-H3 y referenciarlos via `tt-model.yaml`.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face y fue actualizado el 25 de diciembre de 2026; se trata de un proyecto muy reciente con validacion externa limitada.
- No se proporcionan datos de evaluacion cualitativa independiente (FVD, FID, VBench, MOS) en la informacion disponible; la calidad del contenido generado no esta cuantificada mas alla de las comprobaciones del autor (por ejemplo, 0% de artefactos "clay" reportado en `ref2va`).
- El modo todo residente consume mas de 10 GB por tarjeta en reposo; el modo `--dit-ram-swap` introduce latencias de recarga de ~0.5 s por intercambio.
- No se especifican idiomas soportados ni evaluaciones multilingues.
- Ausencia de benchmarks academicos publicados y de validaciones de seguridad o sesgos.
- Licencia Apache 2.0 declarada, pero las condiciones de los modelos base referenciados deben revisarse en sus respectivas fichas.

## Enlaces

- Hugging Face: https://huggingface.co/TrevSpacer/minimax-h3_p150x3
- Repositorio: https://github.com/TrevSpacer/tt-minimax-h3-3p150
- Release v3.6.0: https://github.com/TrevSpacer/tt-minimax-h3-3p150/releases/tag/v3.6.0
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Perfil del autor: https://github.com/TrevSpacer
