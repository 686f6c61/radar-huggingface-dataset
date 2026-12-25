# TrevSpacer/Minimaxh3-Video-Image-4p150

## Resumen

TrevSpacer/Minimaxh3-Video-Image-4p150 es un motor de inferencia y despliegue para la familia MiniMax H3, publicado por el desarrollador TrevSpacer. No es un modelo entrenado desde cero, sino un proyecto de ingeniería que adapta los checkpoints upstream MiniMax-H3-Video y MiniMax-H3-Image (originados en MiniMaxAI y Comfy-Org) para ejecutarse sobre una malla de cuatro aceleradores Tenstorrent Blackhole P150 (K4 Mesh) con el stack TTNN y tt-metal.

El repositorio co-aloja en un único MeshDevice(1, 4) dos modelos generativos distintos: MiniMax-H3-Video (con modos fl2va, t2va y ref2va, admitiendo hasta 9 imágenes, 3 vídeos y 3 audios de referencia) y MiniMax-H3-Image (16 referencias, texto-a-imagen y edición de imagen entre 2,3 y 16 MP). Ambos comparten un único codificador Qwen3-VL-32B en tensor-parallel de grado 4, sin duplicar pesos, lo que reduce de forma significativa el consumo de memoria por tarjeta.

Es relevante ahora porque demuestra inferencia multimodal y generativa de vídeo e imagen a escala industrial sobre hardware no-GPU (ASIC Tenstorrent), con latencias competitivas: 1,19 s para una imagen de 2,3 MP, 7,66 s para 16 MP en 4K y 42,93 s para un clip de vídeo de 141 fotogramas a 1280x704 con audio estéreo de 32 kHz. El proyecto no redistribuye pesos; los usuarios deben obtenerlos de los repositorios upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia tensor-paralelo (TP=4) sobre Tenstorrent Blackhole P150 K4 Mesh (FABRIC_1D_RING); modelos base de difusión generativa multimodal con atención dispersa (sparse-attention) y codificador Qwen3-VL-32B |
| Parametros totales | No disponible (no se indica el recuento de parámetros de MiniMax-H3; el codificador compartido Qwen3-VL es de 32B según los checkpoints) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 con sparse attention (perfil `bfp8_sparse`); checkpoints base en BF16/FP16 con variantes "pruned" |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código, kernels, servidores, crate Rust, docs y nodos ComfyUI); los pesos no se redistribuyen y quedan bajo las licencias upstream de MiniMax y Qwen |
| Formato de pesos | Safetensors (checkpoints `.safetensors`, no incluidos en el repositorio; referenciados vía `tt-model.yaml`) |

## Arquitectura y entrenamiento

El proyecto no describe un entrenamiento propio: es un motor de servicio que coopera dos pipelines de difusión generativa (MiniMax-H3-Video y MiniMax-H3-Image) sobre una única malla de 4 chips Tenstorrent Blackhole P150 en modo `MeshDevice(1, 4)` con topología de anillo (`FABRIC_1D_RING`), paquetes de 4352 bytes y `num_links=2`. La innovación principal es la co-hospedación de ambos pipelines con un único codificador Qwen3-VL-32B en `TP=4`, eliminando la duplicación de pesos ("0 GiB duplicate weights") y manteniendo el uso de memoria en 10 119,5 MiB/tarjeta en reposo y entre 5610 y 6238 MiB/tarjeta bajo carga cruzada máxima, con un TDP de 150 W.

El motor usa un perfil `bfp8_sparse` que combina cuantización de bloques flotantes de 8 bits con atención dispersa, y ofrece un modo opcional `--dit-ram-swap` que libera 4880,9 MiB/tarjeta a cambio de una recarga por DMA PCIe de 0,499 s. La decodificación de vídeo/audio se realiza en 4,31 s con un remuxado Rust solapado de 0,37 s. El servidor expone una API compatible con OpenAI (puerto 8199 para imagen, 8198 para el codificador) y nodos de ComfyUI (`TTMiniMaxH3ImageGenerate`).

## Capacidades

- Generación de texto a vídeo (t2va), vídeo a vídeo con referencia (fl2va) y vídeo con referencias múltiples (ref2va), incluyendo audio estéreo a 32 kHz.
- Condicionamiento de vídeo con hasta 9 imágenes, 3 vídeos y 3 audios de referencia simultáneamente (escenario MAX-LOAD).
- Generación de imagen texto-a-imagen entre 2,3 MP y 16 MP (hasta 4096x4096).
- Edición de imagen con condición de referencia única (1-Ref 4K) y multi-referencia (16-Ref).
- Codificación multimodal mediante un Qwen3-VL-32B compartido en tensor-parallel de grado 4 (encoders de prompt positivo y negativo).
- Servicio HTTP compatible con OpenAI y nodos de ComfyUI para integración en flujos de trabajo gráficos.
- Perfil de cuantización `bfp8_sparse` y modo opcional de intercambio en RAM para ajustar consumo de memoria.
- No se indican capacidades de razonamiento, tool calling ni agentes; el uso es exclusivamente generativo y de codificación de prompts.

## Casos de uso

- Generación de vídeo publicitario con audio integrado: el pipeline `fl2va` produce 141 fotogramas a 1280x704 y 24 fps con audio estéreo en 42,93 s en caliente, lo que permite iterar creatividades en minutos en hardware Tenstorrent de 150 W por tarjeta.
- Prototipado de vídeo con referencias complejas: `ref2va` con hasta 9 imágenes, 3 vídeos y 3 audios permite generar vídeos fieles a personajes, marcas y bandas sonoras sin reentrenamiento, en 95,65 s calientes para el caso MAX-LOAD.
- Producción de imágenes 4K para e-commerce y editorial: MiniMax-H3-Image genera 16 MP en 7,66 s (8,47 s por HTTP), suficiente para catálogos que exigen resolución alta sin ampliación posterior.
- Edición de imagen multi-referencia para diseño de producto: hasta 16 imágenes de referencia en 28,19 s a 4K caliente, útil para sustituir fondos, mantener identidad de producto y crear variantes coherentes.
- Integración en pipelines ComfyUI: los nodos `TTMiniMaxH3ImageGenerate` y las plantillas 05 a 08 permiten a equipos de diseño automatizar cargas por lote desde una interfaz visual.
- Servicio de inferencia expuesto como API compatible con OpenAI: los puertos 8198 y 8199 permiten conectar clientes existentes de la API de OpenAI sin cambiar la capa de aplicación, útil para integrar generación de imagen y vídeo en backends internos.
- Evaluación de hardware no-GPU: para equipos que evalúan la viabilidad de ASIC Tenstorrent frente a GPU CUDA en cargas generativas multimodales, el proyecto proporciona benchmarks reproducibles y métricas de memoria por tarjeta.

## Benchmarks y rendimiento

Los datos publicados son métricas de la propia plataforma (latencia de inferencia), no benchmarks académicos comparativos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Tarea | Configuración | Latencia motor | Latencia HTTP |
|---|---|---|---|
| T2I 2.3 MP | 2048x1120, 6-step PDD | 1,191 s | 1,225 s |
| T2I 4 MP | 2048x2048 | 1,815 s | 1,877 s |
| T2I 16 MP | 4096x4096, VAE 0,478 s | 7,656 s | 8,468 s |
| Edición 1-Ref 4K | — | 9,363 s | 9,558 s |
| Edición 16-Ref | 2K / 4K en caliente | — | 19,944 s / 28,185 s |
| Vídeo fl2va 141f | 1280x704, 24 fps, audio 32 kHz | 42,93 s (caliente) | 43,41 s E2E |
| Vídeo fl2va 243f | — | 161,37 s (caliente) | no disponible |
| Vídeo ref2va 141f B1 | 4p+1v+1a | 60,26 s caliente / 106,60 s frío | no disponible |
| Vídeo ref2va MAX-LOAD | 9p+3v+3a, S=73 293 | 95,65 s caliente / 136,92 s frío | no disponible |
| Qwen3-VL-32B | Codificación de prompt positivo / negativo | 0,111 s / 34,2 ms | — |
| Qwen3-VL-32B | LM con 9p3v | 3,295 s | — |

Otras métricas publicadas: 10,27x de aceleración frente al "BF16 gold" en fl2va 141f, temperatura máxima de 72,3 °C, 0 errores UE y 0 avisos del allocator. La precisión del Qwen3-VL se reporta como PCC float64 = 0,9998523 sin flips en la capa 43.

## Requisitos de hardware

- Hardwarerequerido: 4x Tenstorrent Blackhole P150 en configuración K4 Mesh (topología de anillo, 2 enlaces). No es compatible con GPU convencionales NVIDIA/AMD según la documentación.
- TDP por tarjeta: 150 W.
- Memoria: 10 119,5 MiB/tarjeta libres en reposo (Modo A, residente) y 5610-6238 MiB/tarjeta bajo estrés cruzado máximo. El modo `--dit-ram-swap` libera 4880,9 MiB/tarjeta adicionales con 0,499 s de recarga DMA PCIe.
- Espacio en disco: el repositorio de pesos no ocupa espacio (0,0 GB); los checkpoints upstream se descargan aparte y deben caber en disco local en BF16/FP16.
- Software: tt-metal v0.81.1 (commit d80d9482), `TT_VISIBLE_DEVICES=0,1,2,3`, `OMP_NUM_THREADS=8`, librería `minimax-h3`.
- Despliegue: servidor propio `minimaxh3-family-server` con opciones CLI (`--profile bfp8_sparse`, `--oncard both`, `--tp 4`, `--num-links 2`, puertos 8198/8199); integración con ComfyUI mediante nodos dedicados.
- Latencia y throughput: ver tabla de benchmarks. La decodificación de vídeo/audio consume 4,31 s y el remuxado Rust 0,37 s solapados.
- No cabe en GPU de consumo (RTX 4090, etc.) ni en estaciones x86 convencionales: la ejecución está ligada al stack TTNN/Tenstorrent.

## Comparativa con modelos similares

No se dispone de comparativas con otros motores de inferencia generativa para Tenstorrent en la información proporcionada. Como referencia estructural, el proyecto hermano `TrevSpacer/Minimaxh3-Flux3-4p150` cubre el mismo hardware con un modelo de vídeo y FLUX 3.

| Motor / proyecto | Hardware objetivo | Modelos co-hospedados | Codificador compartido | Licencia | Pesos incluidos |
|---|---|---|---|---|---|
| TrevSpacer/Minimaxh3-Video-Image-4p150 | 4x Blackhole P150 K4 Mesh | MiniMax-H3-Video + MiniMax-H3-Image | Qwen3-VL-32B TP=4 | Apache-2.0 (código) | No |
| TrevSpacer/Minimaxh3-Flux3-4p150 | 4x Blackhole P150 | MiniMax-H3-Video + FLUX 3 | no disponible | no disponible | no disponible |
| Otros motores en GPU NVIDIA | A100/H100/RTX 4090 | difusión de vídeo/imagen | variable | variable | no disponible |

## Limitaciones y advertencias

- Los pesos no se redistribuyen: el usuario debe obtener los checkpoints MiniMax-H3 y Qwen3-VL-32B de los repositorios upstream y cumplir sus licencias, que pueden ser más restrictivas que la Apache-2.0 del código. Revisar `NOTICE`.
- La licencia Apache-2.0 cubre código, kernels, servidores, crate Rust, documentación, workflows y nodos ComfyUI, pero no los pesos ni su uso comercial, que depende de MiniMax y Qwen.
- El proyecto está estrictamente acoplado a hardware Tenstorrent Blackhole P150 (versión tt-metal v0.81.1 citada): no es portable a GPU sin trabajo de adaptación adicional.
- No se publica información sobre sesgos, idiomas soportados ni evaluación de seguridad del contenido generado; el riesgo de alucinación y de generación inapropiada en modelos de vídeo/imagen no está cuantificado en la documentación.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, y fue creado el mismo día de esta ficha (2026-12-25): se trata de un proyecto muy reciente con validación comunitaria escasa.
- Los benchmarks provienen de una única configuración (TLFDK/4 chips, temperatura ambiente, particularidades de la máquina del autor) y no incluyen comparativas con otros aceleradores.
- Las métricas de calidad subjetiva (por ejemplo "0% clay", "0 spikes") no están definidas con criterios reproducibles en la model card.
- No se han publicado especificaciones sobre longitud de contexto, número de parámetros del modelo base ni composición del entrenamiento original de MiniMax-H3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TrevSpacer/Minimaxh3-Video-Image-4p150
- Repositorio en GitHub: https://github.com/TrevSpacer/Minimaxh3-Video-Image-4p150
- Release v1.0.0: https://github.com/TrevSpacer/Minimaxh3-Video-Image-4p150/releases/tag/v1.0.0
- Repositorio hermano (vídeo + FLUX 3): https://github.com/TrevSpacer/Minimaxh3-Flux3-4p150
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Perfil de autor en GitHub: https://github.com/TrevSpacer
