# Qntology/louis-vision-rx6600-vace-1.3b

## Resumen

`Qntology/louis-vision-rx6600-vace-1.3b` es un paquete de inferencia empaquetado para generación de vídeo con el modelo Wan2.1-VACE de 1.3B, optimizado específicamente para ejecutarse en una GPU AMD Radeon RX 6600 de 8 GB de VRAM sin CUDA, usando Vulkan y el runtime DGL del proyecto `louis-vision`. No es un modelo entrenado desde cero, sino una distribución verificada de pesos upstream (Apache-2.0 y MIT) con checksums SHA-256, un grafo DGL de 96 canales y un plan de cuantización K-quant.

El paquete integra el modelo base Wan2.1-VACE-1.3B en GGUF Q5_K_M, el encoder de texto umt5-xxl en Q3_K_M, el VAE de Wan 2.1, dos autoencoders ligeros (taew2_1 y lightvaew2_1), un LoRA Rank-32 de aceleración a 4 pasos, y dos modelos ONNX auxiliares (BiRefNet-lite para matting y YuNet para detección facial). Todo el conjunto suma 5.201 GB.

Es relevante ahora porque demuestra un flujo de vídeo generativo en hardware de consumo AMD sin dependencia de CUDA ni de artefactos PyTorch Pickle, con purificación de licencias comerciales (excluye CausVid, antelopev2, LTX-Video y AnimateDiff-Lightning). La fecha de creación del repositorio (2026-12-08) y el hecho de que no tenga descargas ni likes indican que se trata de un paquete recién publicado y aún no validado por la comunidad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wan2.1-VACE (difusión vídeo, backbone transformer) + encoder umt5-xxl |
| Parametros totales | 5.680.910.336 (safetensors reportados); backbone VACE 1.3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, sin ventana de contexto textual) |
| Tipos de cuantizacion | GGUF Q5_K_M (backbone), Q3_K_M (encoder umt5-xxl), LoRA fp16 Rank-32, ONNX fp16 |
| Idiomas soportados | no disponible |
| Licencia | qntology-dual-upstream-apache2-mit (upstream Apache-2.0 y MIT) |
| Formato de pesos | GGUF, safetensors, ONNX, DGL |

## Arquitectura y entrenamiento

El modelo subyacente es Wan2.1-VACE-1.3B, un modelo de difusión para generación y edición de vídeo condicionada por texto e imagen, con un backbone transformer de aproximadamente 1.3B de parámetros y un encoder de texto umt5-xxl. El paquete incluye además un VAE temporal (`wan_2.1_vae.safetensors`) y dos autoencoders ligeros de LightX2V (`taew2_1` y `lightvaew2_1`) para decodificación rápida en previsualización.

La aceleración se consigue con un LoRA Rank-32 de Self-Forcing en fp16 que permite generar en 4 pasos con CFG 1.0, y con el modo de caché `easycache` en la generación principal. El repositorio menciona scripts de destilación sintética a partir de un profesor MoE `Wan2.2-VACE-Fun-A14B` de 27B (PTD, VHA, O-LoRA, Q-VDiT TMD) para ejecuciones en un nodo MI300X con 192 GB y ROCm 7.2, pero esos scripts no están preintegrados en este bundle de fase 1. No se detallan datos de entrenamiento propios ni composición del dataset.

## Capacidades

- Generación de vídeo texto-a-vídeo con el backbone Wan2.1-VACE-1.3B.
- Edición y control de vídeo mediante VACE (condicionamiento por imagen y estructura).
- Previsualización rápida a 416x240x33f en 4 pasos con CFG 1.0 y LoRA de aceleración.
- Generación principal a 832x480x81f con 8 o 16 pasos y caché easycache.
- Extracción de matte (canal alfa) mediante BiRefNet-lite ONNX.
- Detección facial con YuNet ONNX (2023mar).
- Empaquetado de salida RGBAD de 5 canales con compresión LZ4B.
- Ejecución en Vulkan sobre GPU AMD sin CUDA mediante el runtime DGL de `louis-vision`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual.

## Casos de uso

- Previsualización rápida de vídeo generativo en estaciones de trabajo con RX 6600: el Tier-Sub a 416x240x33f y 4 pasos permite iterar sobre prompts e imágenes de condicionamiento con bajo coste computacional antes de lanzar la generación principal.
- Generación de clips de resolución media para prototipos creativos: el Tier-Main a 832x480x81f con 8 o 16 pasos y VAE con tiling temporal encaja en flujos de preproducción y storyboards.
- Edición de vídeo asistida por VACE: el condicionamiento por estructura e imagen permite modificar clips existentes manteniendo coherencia temporal, útil en postproducción ligera.
- Extracción de mattes para composición: BiRefNet-lite integrado genera alfa por fotograma y el empaquetado RGBAD con LZ4B facilita su uso en pipelines de composición sin pasos manuales.
- Detección y seguimiento facial en clips generados: YuNet permite localizar rostros para recortes, anonimización o control de identidad en el material producido.
- Despliegue en entornos sin CUDA: equipos con GPU AMD de gama media pueden ejecutar el paquete vía Vulkan y `sd-cli.exe`, evitando dependencias de NVIDIA.
- Investigación sobre destilación y aceleración: los scripts de destilación del profesor MoE de 27B permiten reproducir experimentos en hardware MI300X para estudiar la transferencia a modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM objetivo: 8 GB (RX 6600), con paquete total de 5.201 GB en disco.
- GPU verificada: AMD Radeon RX 6600 (8 GB VRAM) mediante Vulkan, sin CUDA.
- Backbone en Q5_K_M (1.63 GB) más encoder umt5-xxl en Q3_K_M (3.06 GB) y VAE (0.25 GB); el resto de artefactos son pequeños.
- Cabe en GPUs de consumo con 8 GB o más de VRAM; no se documentan requisitos para otras GPU.
- Despliegue mediante `sd-cli.exe` (stable-diffusion.cpp) con el grafo `louis_vace_1_3b.dgl` y el runtime Vulkan DGL de `louis-vision`.
- Los scripts de destilación requieren un nodo MI300X con 192 GB y ROCm 7.2.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qntology/louis-vision-rx6600-vace-1.3b | 5.680.910.336 totales (backbone 1.3B) | no disponible | no disponible | Apache-2.0/MIT dual upstream | Hugging Face, 0 descargas |
| Wan2.1-VACE-1.3B (upstream) | 1.3B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Wan2.2-VACE-Fun-A14B (profesor MoE) | 27B MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes: no hay validación comunitaria ni evidencia de calidad más allá de los checksums declarados.
- La licencia es dual upstream (Apache-2.0 y MIT) pero el campo `license` de Hugging Face aparece como `other`; conviene revisar el archivo LICENSE antes de uso comercial.
- El paquete excluye explícitamente CausVid (CC-BY-NC-4.0), antelopev2, LTX-Video/LTX-2 y AnimateDiff-Lightning; si se necesitan esas capacidades, no están incluidas.
- Los scripts de destilación de fase 3 no están preintegrados y requieren hardware MI300X, por lo que no son reproducibles en la RX 6600.
- No se documentan idiomas soportados ni evaluación multilingüe.
- Al ser un modelo de difusión de vídeo, no ofrece tool calling, agentes ni razonamiento textual; no debe evaluarse con benchmarks de LLM.
- Riesgo de artefactos visuales y de alucinación de contenido inherente a los modelos de difusión; no se han publicado evaluaciones de sesgo.
- El rendimiento depende del runtime Vulkan DGL y de `sd-cli.exe`, lo que limita la portabilidad a otros backends.

## Enlaces

- Hugging Face: https://huggingface.co/Qntology/louis-vision-rx6600-vace-1.3b
- Repositorio louis-vision: https://github.com/Qntology/louis-vision
- Grafo DGL: https://github.com/Qntology/louis-vision/blob/main/apps/vision/sidecar/louis_vace_1_3b.dgl
- Wan2.1-VACE-1.3B GGUF (samuelchristlie): https://huggingface.co/samuelchristlie/Wan2.1-VACE-1.3B-GGUF
- umt5-xxl-encoder GGUF (city96): https://huggingface.co/city96/umt5-xxl-encoder-gguf
- Wan 2.1 ComfyUI repackaged: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- Autoencoders LightX2V: https://huggingface.co/lightx2v/Autoencoders
- WanVideo_comfy (Kijai): https://huggingface.co/Kijai/WanVideo_comfy
- BiRefNet-lite ONNX: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- YuNet face detection: https://github.com/opencv/face_detection_yunet
