# sfumato-ai/MiniMax-H3-Singularity

## Resumen

MiniMax-H3-Singularity es un conjunto de pesos cuantizados en INT4 (W4A8) y en NVFP4 para Blackwell, publicados por Sfumato para su motor de inferencia `tela`. No es un modelo entrenado desde cero: parte del fine-tune comunitario `WarmBloodAban/Minimax-h3_Singularity` v1.3, una variante Ref2VA (referencia a vídeo con audio) del modelo base `MiniMaxAI/MiniMax-H3`, y del que hereda el pipeline `image-to-video`.

Su relevancia estriba en la cuantización: los pesos se generan nativamente en C++ dentro de `tela` a partir de un checkpoint INT8 ya podado, usando matrices Hessian de 64 clips de audio y vídeo capturadas sobre el dataset `sfumato-ai/tela-calibration-suite` (5,13 millones de tokens de vídeo y 122,6 mil de audio por capa en las 200 capas lineales del DiT). El resultado son checkpoints de 11,77 GB (W4A8) y 12,83 GB (NVFP4) que caben en una RTX 4090 con 17,02 GiB de VRAM pico.

Para desarrolladores que despliegan generación de vídeo con audio en hardware de consumo, el interés está en la calidad de la cuantización: frente a la versión INT4 anterior, la deriva de sonoridad medida con Whisper baja de +4,98 dB a +0,64 dB y la correlación de envolvente de audio conversacional sube de 0,363 a 0,940.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con 200 capas lineales y rama de audio, según el proceso de cuantización descrito; arquitectura completa del modelo base no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de generación: clips de 3 s y 5 s; 141, 158 o 175 frames en la captura de calibración) |
| Tipos de cuantización | W4A8 INT4 (11,77 GB), NVFP4 con `nvfp4a8` (12,83 GB), checkpoint fuente INT8; VAE de vídeo a INT8 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (`other`) |
| Formato de pesos | safetensors (LFS), consumidos por `tela` |

## Arquitectura y entrenamiento

El checkpoint deriva de `Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8.safetensors`, una versión podada y cuantizada a INT8 del fine-tune comunitario Ref2VA v1.3. La cuantización se realiza en dos pasadas con captura de Hessians de 64 clips que combinan audio y vídeo, con condicionamiento de rango completo, sobre las 200 capas lineales del DiT. El export W4A8 usa `--av-lambda 0.25` con `K=0` y el export NVFP4 usa `hessian_nvfp4_schur_r32_v2` con `--av-lambda 0.35`, pesos que igualan la contribución de audio y vídeo durante la calibración.

La librería `tela` permite reproducir la cuantización de forma verbatim: captura de Hessians con `tela render --capture-hessians` y exportación con `tela quantize --format int4|nvfp4`, más una variante `int8` para texto. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo RLHF o DPO; sí se indica que el checkpoint de partida está podado (pruned) y que la rama de audio se cuantiza de forma acoplada al vídeo.

## Capacidades

- Generación de vídeo a partir de imagen y referencias (pipeline `image-to-video`, variante Ref2VA): sustitución de personas u objetos de un vídeo guía por los de una imagen de referencia, con prompts del tipo "Replace the person in <Video 1> with the woman from <Picture 1>".
- Generación de audio junto al vídeo: modo de audio generado y modo `forced` (audio forzado desde una referencia), con métricas de fidelidad de envolvente y sonoridad.
- Control por múltiples referencias: imagen de referencia con presupuesto de megapíxeles (por ejemplo `sheet.png:0.92mp`) y vídeo guía (`guide.mp4`).
- Control de duración: clips de 3 s y 5 s; en calibración, 141, 158 o 175 frames y resoluciones 544×960, 960×544, 736×736 y 736×1312.
- Soporte de LoRA: por ejemplo `pika_h3_flex_ref2va_v1_bf16.safetensors` con peso 1.0 en la rama de referencia, y generación con 6 pasos.
- Control de semilla y de itinerario de pasos (`--knots 1.0,0.8,0.333333,0.0`).
- Inferencia en RTX 30/40 y Blackwell (`sm_120`/`sm_121`) con kernels NVFP4.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Sustitución de personajes en vídeo publicitario: con el modo Ref2VA, se toma un vídeo guía y una hoja de personaje como referencia (`sheet.png:0.92mp`) para generar un clip con el nuevo intérprete manteniendo la interpretación y el audio forzado del original; el checkpoint INT4 de 11,77 GB cabe en una RTX 4090.
- Doblaje y locución sintética sobre vídeo existente: el modo `--audio forced` conserva la pista original mientras se regenera la imagen, útil para versiones de marca sin re-grabar.
- Prototipado rápido de image-to-video en estación de trabajo: con 6 pasos y LoRA de 1.0, un equipo con una RTX 4090 puede iterar clips de 3-5 s a 736×1312 con 17,02 GiB de VRAM pico, sin depender de clústeres.
- Evaluación de cuantizaciones en pipelines de investigación: la receta verbatim (captura de Hessians de 64 clips y `tela quantize`) permite reproducir exactamente los checkpoints y comparar W4A8 frente a NVFP4 sobre el mismo conjunto de probes.
- Despliegue en Blackwell para mayor fidelidad de audio: en `sm_120`/`sm_121` se usa el checkpoint NVFP4 (12,83 GB) con `--quant dit=nvfp4` o `nvfp4a8`, pensado para servidores con GPU Blackwell.
- Generación de clips cortos con audio para redes sociales: clips de 3 s y 5 s con audio generado, controlables por semilla (`--seed 1489`) para reproducibilidad en producción.
- Sustitución de fondo o de producto en material de catálogo: usando el vídeo guía como plantilla y la referencia de producto como imagen, con el presupuesto de megapíxeles ajustado a la resolución de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí publica métricas de calidad de cuantización frente al oráculo INT8 de Singularity v1.3, medidas en RTX 4090 a 736×1312 con LoRA Pika de 6 pasos:

| Probe | Variante | Audio ΔdBFS | Centroid Δ | MR-STFT L1 ↓ | Env r ↑ | Video PSNR ↑ | Video SSIM ↑ |
|---|---|---:|---:|---:|---:|---:|---:|
| Cara 3 s, audio generado | INT4 v1 antiguo | +4,98 dB | +2,66 % | 0,668 | 0,641 | 19,74 dB | 0,781 |
| Cara 3 s, audio generado | v2 64 clips, K=0, λ=0.25 | +0,64 dB | -0,98 % | 0,342 | 0,929 | 22,56 dB | 0,809 |
| Cara 5 s, audio generado | INT4 v1 antiguo | +1,33 dB | +15,04 % | 1,160 | 0,363 | 16,86 dB | 0,749 |
| Cara 5 s, audio generado | v2 64 clips, K=0, λ=0.25 | +0,72 dB | +4,51 % | 0,473 | 0,940 | 21,43 dB | 0,816 |
| 2 · crush 3 s, audio forzado | INT4 v1 antiguo | 0,00 dB | 0,00 % | 0,000 | 1,000 | 21,72 dB | 0,849 |
| 2 · crush 3 s, audio forzado | v2 64 clips, K=0, λ=0.25 | 0,00 dB | 0,00 % | 0,000 | 1,000 | 19,92 dB | 0,821 |
| 2 · crush 3 s, audio generado | INT4 v1 antiguo | +0,99 dB | -4,35 % | 1,157 | 0,175 | 17,67 dB | 0,776 |
| 2 · crush 3 s, audio generado | v2 64 clips, K=0, λ=0.25 | +0,09 dB | +5,55 % | 0,653 | 0,932 | 18,08 dB | 0,785 |

Nota: en el caso de audio forzado de 3 s el PSNR baja de 21,72 dB a 19,92 dB con la versión v2, mientras que en audio generado mejora entre +0,41 dB y +4,57 dB.

## Requisitos de hardware

- VRAM pico medida: 17,02 GiB en RTX 4090 para W4A8 a 736×1312 con LoRA de 6 pasos. El checkpoint W4A8 ocupa 11,77 GB en disco; el NVFP4, 12,83 GB; el repo completo, 24,6 GB.
- GPU soportadas: RTX 30, RTX 40 y Blackwell (`sm_120`/`sm_121`) según la model card; NVFP4 requiere Blackwell.
- Cabe en GPU de consumo: sí, en RTX 4090 con 24 GB (17,02 GiB pico). No se indica comportamiento en tarjetas de 16 GB.
- Opciones de despliegue: motor `tela` (inferencia, cuantización y captura de Hessians nativas en C++), disponible en el repositorio `github.com/sfumato-ai/tela`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica el número de pasos de la LoRA Pika (6 pasos).
- Almacenamiento: los checkpoints se descargan con `huggingface-cli` y se colocan en `~/.tela/models/diffusion_models/`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfumato-ai/MiniMax-H3-Singularity | Cuantización INT4/NVFP4 de un fine-tune Ref2VA de MiniMax-H3 | no disponible | clips de 3 s y 5 s; 141-175 frames | minimax-h3-community-license | Hugging Face, 19.227 descargas, 0 likes |
| WarmBloodAban/Minimax-h3_Singularity (v1.3) | Fine-tune comunitario Ref2VA del modelo base | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| MiniMaxAI/MiniMax-H3 | Modelo base oficial | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| sfumato-ai/MiniMax-H3-INT4 y MiniMax-H3-NVFP4 | Cuantizaciones INT4/NVFP4 del modelo base oficial | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparados en la información proporcionada, por lo que la comparación se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia `minimax-h3-community-license` (campo `other`): no es una licencia permisiva estándar; revisar el archivo `LICENSE` antes de cualquier uso comercial o redistribución.
- Al ser una cuantización, introduce pérdidas medibles frente al oráculo INT8: la métrica de centroide empeora +4,51 % en el caso de 5 s con audio generado y +5,55 % en `2 · crush` 3 s con audio generado, y el PSNR cae 1,8 dB en audio forzado.
- Requiere el motor `tela` y sus kernels específicos: no se documenta compatibilidad con otras runtimes (llama.cpp, vLLM, ComfyUI y similares).
- NVFP4 solo es utilizable en Blackwell; en tarjetas anteriores hay que usar W4A8.
- Duración limitada a clips de 3 y 5 s; no se documentan contextos mayores.
- No hay datos sobre sesgos, idiomas soportados ni tasas de alucinación; al ser un modelo de generación de vídeo, la evaluación de fidelidad al prompt depende de métricas de píxel y audio, no de razonamiento verificable.
- El repo tiene 0 likes y una fecha de creación muy reciente (16 de diciembre de 2026), por lo que hay poca validación independiente de la comunidad.
- El modelo base es un fine-tune comunitario, no el checkpoint oficial: los resultados no son extrapolables a `MiniMaxAI/MiniMax-H3`.

## Enlaces

- Repositorio del modelo: https://huggingface.co/sfumato-ai/MiniMax-H3-Singularity
- Modelo base oficial: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Fine-tune de partida (Singularity v1.3): https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- Cuantización INT4 del base oficial: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Cuantización NVFP4 del base oficial: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Dataset de calibración: https://huggingface.co/datasets/sfumato-ai/tela-calibration-suite
- Motor tela: https://github.com/sfumato-ai/tela
