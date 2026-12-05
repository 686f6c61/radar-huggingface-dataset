# OrientLuna/MiniMini-H3-Ref2VA

## Resumen

MiniMini-H3-Ref2VA es un checkpoint derivado y compactado del modelo multimodal de referencia MiniMax-H3 (33B) de MiniMaxAI, orientado a la generación conjunta de vídeo y audio a partir de referencias multimodales (múltiples imágenes, imagen+audio o vídeo+audio). Lo desarrolla el usuario OrientLuna y se publica bajo la MiniMax H3 Community License Agreement. Su propuesta central es reducir el peso del modelo base de 33B a un artefacto de 8,8 GiB mediante una combinación de cuantización mixta W3A8/W4A8 y SVDQuant, manteniendo las anchuras de FFN `[8960, 14336]` en los 50 bloques DiT del modelo original.

La relevancia del proyecto estriba en que permite ejecutar el pipeline completo de 50 bloques de forma residente en una RTX 4090 con un pico medido de 11,50-11,52 GiB de VRAM según `nvidia-smi`, a una resolución de 1024×576 y 124 fotogramas en 20 pasos. Frente a la variante oficial INT8 (20G), que ocupa 13,43 GiB con `FixedSlot(k=24)`, el derivado reduce el consumo de memoria en torno a 1,9 GiB sin penalización apreciable de tiempo de denoising (153,56 s frente a 151,52 s en el caso multi-imagen ambiental).

Se distribuye como un único archivo `safetensors` de 8,8 GiB y requiere el runtime OrbitX2V v0.4.0 y el plugin ComfyUI-OrbitX2V para desempaquetar las capas residuales de SVDQuant. No incorpora LoRAs de destilación de pocos pasos, por lo que el calendario de muestreo base es de 20 pasos. Está pensado para flujos de referencia a vídeo con audio estéreo a 32 kHz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 50 bloques, derivada de MiniMax-H3; cuantización mixta W3A8/W4A8 + SVDQuant |
| Parámetros totales | 33B (modelo base MiniMax-H3); el checkpoint derivado pesa 8,8 GiB |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W3A8 y W4A8 mixtos, con capas residuales SVDQuant; checkpoint único pre-cuantizado |
| Idiomas soportados | no disponible (el modelo base es multimodal; la model card no detalla idiomas) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales) |
| Formato de pesos | safetensors (`minimini-h3-ref2va-svdq-v1.0.safetensors`, 8,8 GiB) |

## Arquitectura y entrenamiento

El modelo es un derivado de cuantización del MiniMax-H3 Ref2VA, un modelo multimodal de referencia a vídeo con audio. La arquitectura subyacente es un Diffusion Transformer de 50 bloques con anchuras FFN de `[8960, 14336]`, que procesa condicionamiento multimodal (múltiples imágenes, imagen+audio o vídeo+audio) y genera vídeo junto con audio estéreo a 32 kHz. El checkpoint no se ha reentrenado desde cero: es un derivado del modelo base MiniMaxAI/MiniMax-H3, por lo que conserva sus capacidades generativas y su comportamiento de condicionamiento.

La innovación técnica principal es la compresión: se aplica cuantización mixta W3A8/W4A8 combinada con SVDQuant, que descompone los pesos en una parte de bajo rango y un residuo, permitiendo mantener los 50 bloques residentes en memoria. La model card indica que 100 capas cuantizadas (`qkv_proj` y `mlp.fc1`) envuelven `.base.weight`, lo que afecta a la carga de LoRAs en ComfyUI estándar (solo se enganchan 210 de 310 claves). No se detallan datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF/DPO, ya que el derivado no aporta información de preentrenamiento propia.

## Capacidades

- Generación de vídeo condicionada por referencias multimodales: múltiples imágenes, imagen+audio y vídeo+audio.
- Generación de audio sincronizado con el vídeo, incluyendo audio estéreo a 32 kHz y diálogo con sincronización labial (lip motion) según las comprobaciones de la model card.
- Condicionamiento de referencia a vídeo (reference-to-video) con preservación de la identidad y el ambiente de las referencias.
- Generación de clips ambientales sin habla y clips con diálogo hablado, según los tres prompts de evaluación reportados.
- Compatibilidad con el pipeline `MiniMaxH3ReferenceToVideo` de ComfyUI para condicionamiento multi-imagen y de audio.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; no disponible.

## Casos de uso

- Generación de vídeo publicitario con audio: a partir de varias imágenes de referencia de producto y una pista de audio, el modelo genera un clip con audio sincronizado, adecuado para prototipos creativos en 1024×576 y 124 fotogramas.
- Doblaje y sincronización labial: usando condicionamiento imagen+audio, se puede reproducir una línea de diálogo con movimiento labial coherente, útil para localización de contenido audiovisual.
- Creación de clips ambientales: con referencias multi-imagen se generan escenas ambientales sin habla (nivel medio de -38,0 dB en la evaluación), apropiadas para fondos y material de stock.
- Prototipado rápido en estaciones de trabajo con GPU de consumo: al caber residente en 11,5 GiB en una RTX 4090, permite iterar sobre guiones gráficos sin infraestructura de servidor.
- Pipelines de ComfyUI para artistas técnicos: el flujo `OrbitX2VLoadH3UNET` → `MiniMaxH3ReferenceToVideo` → `SamplerCustomAdvanced` facilita integrar la generación en nodos existentes.
- Investigación en cuantización de modelos generativos: sirve como caso de estudio de SVDQuant aplicado a un DiT de 33B con audio, comparando calidad frente al INT8 oficial.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, etc.), pero sí mediciones de VRAM y tiempo de denoising en RTX 4090 a 1024×576 × 124f y 20 pasos:

| Escena | Modelo | Estrategia | VRAM pico (`nvidia-smi`) | Tiempo de denoising | Audio medio |
|---|---|---|---|---|---|
| Multi-imagen (ambiental) | INT8 oficial (20G) | `FixedSlot(k=24)` | 13,43 GiB | 151,52 s | -37,9 dB |
| | MiniMini-H3-Ref2VA v1.0 | Resident (`keep=50`) | 11,52 GiB | 153,56 s | -38,0 dB |
| Multi-imagen (habla) | INT8 oficial (20G) | `FixedSlot(k=24)` | 13,43 GiB | 151,89 s | -17,8 dB |
| | MiniMini-H3-Ref2VA v1.0 | Resident (`keep=50`) | 11,52 GiB | 153,92 s | -17,2 dB |
| Imagen + audio de rueda (arcilla cruda) | INT8 oficial (20G) | `FixedSlot(k=24)` | 13,35 GiB | 142,03 s | -46,6 dB |
| | MiniMini-H3-Ref2VA v1.0 | Resident (`keep=50`) | 11,50 GiB | 144,25 s | -48,6 dB |

## Requisitos de hardware

- VRAM estimada: 11,50-11,52 GiB de pico medido en RTX 4090 a 1024×576 × 124f con 20 pasos y los 50 bloques residentes.
- GPU recomendadas: RTX 4090 (validada por medición); la model card indica que la validación física en tarjetas de consumo de 12G/16G está pendiente.
- Cabe en GPU de consumo: sí, en RTX 4090; en tarjetas de 12 GB y 16 GB queda por confirmar según el autor.
- Despliegue: requiere OrbitX2V v0.4.0 (`pip install orbit-x2v[dense]`) y el plugin ComfyUI-OrbitX2V (`OrbitX2VLoadH3UNET`); el CLI `orbit-x2v dense` cubre de momento solo imagen a vídeo de primer/último fotograma.
- Modelos acompañantes necesarios: `text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `vae/minimax_h3_video_vae_fp16.safetensors` (o `fast_h3_vae_noncausal_24l_bf16.safetensors`) y `vae/minimax_h3_audio_vae_fp32.safetensors`, de Comfy-Org/MiniMax-H3.
- Latencia: tiempos de denoising de 142-154 s por clip en RTX 4090 según la escena; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM pico (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Ref2VA v1.0 | 33B base (8,8 GiB cuantizado) | no disponible | 11,50-11,52 GiB | MiniMax H3 Community License | Hugging Face y ModelScope |
| MiniMax-H3 Ref2VA INT8 oficial (20G) | 33B | no disponible | 13,35-13,43 GiB | MiniMax H3 Community License | Comfy-Org/MiniMax-H3 |
| MiniMax-H3 base (sin cuantizar) | 33B | no disponible | no disponible | MiniMax H3 Community License | MiniMaxAI/MiniMax-H3 |

## Limitaciones y advertencias

- No se han publicado análisis de sesgos del derivado; el comportamiento heredado del modelo base no está documentado en esta ficha.
- Riesgo de alucinación visual y de audio inherente a los modelos generativos; no hay métricas de fidelidad publicadas.
- La validación física en GPU de consumo de 12 GB y 16 GB está pendiente según el autor, por lo que el ajuste real de memoria en esas tarjetas no está confirmado.
- La licencia MiniMax H3 Community License Agreement impone restricciones territoriales; es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Los LoRAs de destilación de pocos pasos no están integrados en v1.0; el calendario base es de 20 pasos, lo que limita la reducción de latencia.
- La carga de LoRAs con `load_lora_for_models` estándar de ComfyUI solo engancha 210 de 310 claves debido a las capas cuantizadas que envuelven `.base.weight`.
- El CLI `orbit-x2v dense` solo soporta de momento imagen a vídeo de primer/último fotograma; el condicionamiento multi-imagen y de audio requiere el flujo de ComfyUI.
- No se detallan idiomas soportados ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Ref2VA
- Repositorio del plugin ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelos acompañantes: https://huggingface.co/Comfy-Org/MiniMax-H3
