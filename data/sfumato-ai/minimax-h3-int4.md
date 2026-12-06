# sfumato-ai/MiniMax-H3-INT4

## Resumen

MiniMax-H3-INT4 es una versión cuantizada a 4 bits de los pesos del modelo de difusión (DiT) MiniMax-H3, desarrollado originalmente por MiniMaxAI y cuantizado por sfumato-ai para su motor de inferencia `tela`. El repositorio empaqueta tres checkpoints del DiT —`Ref2VA` (referencia a vídeo con audio), `FL2VA` (primer/último fotograma a vídeo con audio) y `MiniMax-H3-Image`— en formato `dit=w4a8`, reduciendo el peso del DiT a aproximadamente 11,8 GB. El objetivo es hacer viable la inferencia de un modelo de generación de vídeo y audio de gran tamano en GPUs de consumo, desde la serie RTX 30 (`sm_86`) hasta Blackwell (`sm_120`/`sm_121`).

La cuantización no es un redondeo ingenuo: se calibra con estadísticas reales de activación, con Hessians separados para vídeo y audio, migración de canales SmoothQuant, una rama BF16 de bajo rango (rango 32) inspirada en SVDQuant/HSVDQuant y GPTQ con rotación Hadamard sobre el residuo. El resultado es un modelo que mantiene una fidelidad perceptiva cercana al oráculo INT8 de 21 GB, con un PSNR de 21,13 dB y SSIM de 0,7214 en tareas de intercambio de personajes sobre RTX 4090.

Es relevante ahora porque demuestra que la generación de vídeo con audio de alta resolución (hasta 16,82 MP en imagen fija) cabe en VRAM de consumo con una pérdida de calidad acotada y medible, algo que hasta hace poco exigía hardware de centro de datos. La licencia es la propia del modelo base (`minimax-h3-license`), no una licencia de código abierto estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con cuantizacion W4A8; pesos INT4 con activaciones INT8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 `dit=w4a8` (repositorio); NVFP4 `W4A4-FP` y `W4A8-FP` en el repo hermano `MiniMax-H3-NVFP4`; INT8 como oraculo de referencia |
| Idiomas soportados | no disponible |
| Licencia | `minimax-h3-license` (licencia propia, no open source estandar) |
| Formato de pesos | safetensors (`dit/minimax-h3-ref2va-int4.safetensors`, `dit/minimax-h3-fl2va-int4.safetensors`, `dit/minimax-h3-image-int4.safetensors`) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un transformer de difusión (DiT) que genera vídeo y audio de forma conjunta. La cuantización actúa sobre las 200 capas lineales del DiT: primero se capturan Hessians separados para vídeo (`H_v`) y audio (`H_a`) durante ejecuciones reales de denoising, y se combinan con `H_bal = H_v / tr(H_v) + 0.15 * H_a / tr(H_a)`. Esta separación es relevante porque los tokens de audio representan aproximadamente el 1 % de la secuencia conjunta, y una calibración solo de vídeo pierde picos de SwiGLU de entre 25 y 52 veces en `blocks.41..49.mlp.fc2`, degradando el habla. El balanceo reduce el error de Hessian de audio en FL2VA un 68,7 %.

Sobre esa base se aplica SmoothQuant (migración de picos de activación por canal hacia los pesos), una rama BF16 de bajo rango de rango 32 que captura las 32 direcciones singulares dominantes ponderadas por Hessian (SVDQuant/HSVDQuant), y GPTQ con rotación Walsh-Hadamard de 256 y búsqueda de clip de 10 puntos sobre el residuo, con `group_size=256` y escalas FP16. Todo el proceso de calibración corre en C++ dentro de `tela`, sin dependencias de Python. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de una imagen de referencia (`Ref2VA`), incluyendo intercambio de personajes conservando audio.
- Generación de vídeo a partir de primer y último fotograma (`FL2VA`) con pista de audio.
- Generación de imagen fija de alta resolución (hasta 16,82 MP) mediante `MiniMax-H3-Image`.
- Generación conjunta de vídeo y audio, con soporte de audio forzado (`--audio forced`).
- Control por prompt textual con referencias multimodales (`<Picture 1>`, `<Video 1>`).
- Compatibilidad con LoRAs (por ejemplo `pika_h3_flex_ref2va_v1_bf16.safetensors`) aplicadas por rama.
- Cuantización adicional de la decodificación de vídeo VAE a INT8 (`vae-video-dec=int8`).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Intercambio de personajes en vídeo existente: usar `Ref2VA` con una imagen de referencia y un vídeo guía para sustituir al sujeto manteniendo la pista de audio, gracias a la calibración específica de audio que preserva la calidad del habla.
- Producción de vídeo con audio sincronizado: `FL2VA` permite definir primer y último fotograma y generar la transición con audio, útil para clips publicitarios o contenido para redes.
- Retrato fotorrealista de alta resolución: `H3-Image` genera imágenes de hasta 16,82 MP (por ejemplo 3552x4736) con 13,3 GiB de VRAM pico en RTX 4090, adecuado para impresión o material gráfico.
- Previsualización rápida en estación de trabajo: al caber en GPUs RTX 30/40, permite iterar prompts y semillas localmente antes de escalar a un render final en hardware mayor.
- Prototipado de efectos para postproducción: la combinación de referencias de imagen y vídeo con LoRAs permite experimentar con estilos y swaps sin infraestructura de centro de datos.
- Investigación en cuantización de modelos generativos: el repositorio documenta la metodología completa (Hessians separados, SVDQuant, GPTQ con Hadamard) y ofrece scripts para reproducir la calibración o cuantizar checkpoints y LoRAs propios.
- Automatización de pipelines de contenido: la CLI `tela` permite integrar la generación en scripts batch con semillas y parámetros fijos para producir variantes de forma reproducible.

## Benchmarks y rendimiento

Las métricas comparan cada ejecución cuantizada contra el oráculo INT8 de 21 GB en la misma GPU, con prompts, semillas, entradas y audio idénticos. PSNR mide cercanía de píxel (por encima de 20 dB se considera una coincidencia visual estrecha en vídeo de difusión) y SSIM mide similitud estructural y facial (1,0 es idéntico).

| Tarea y formato | Hardware | PSNR | SSIM | VRAM pico |
|---|---|---:|---:|---:|
| `Ref2VA` swaps, W4A8 (n=4, INT4) | RTX 4090 (`sm_89`) | 21,13 dB | 0,7214 | 15,3–17,1 GiB |
| `Ref2VA` swaps, NVFP4 W4A4-FP (n=4) | RTX PRO 6000 (`sm_120`) | 24,67 dB | 0,8152 | 16,2–16,4 GiB |
| `Ref2VA` swaps, NVFP4A8 W4A8-FP (n=4) | RTX PRO 6000 (`sm_120`) | 25,43 dB | 0,8387 | 16,2–16,4 GiB |
| `H3-Image` 16,82 MP, W4A8 (n=5, INT4) | RTX 4090 (`sm_89`) | 16,62 dB | no disponible en el extracto | 13,3 GiB |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo generativo de vídeo e imagen.

## Requisitos de hardware

- VRAM estimada: 13,3 GiB pico para imagen de 16,82 MP en RTX 4090; 15,3–17,1 GiB para swaps `Ref2VA` en RTX 4090; 16,2–16,4 GiB para variantes NVFP4 en RTX PRO 6000.
- GPUs compatibles: todas las CUDA desde RTX 30 (`sm_86`) y RTX 40 (`sm_89`) hasta Blackwell (`sm_120`/`sm_121`). Para FP4 nativo en Blackwell existe el repo `sfumato-ai/MiniMax-H3-NVFP4`.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 y equivalentes con 24 GB; el pico documentado no supera los 17,1 GiB en los casos medidos.
- Despliegue: mediante la CLI `tela` (motor propio en C++); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; se documenta un tiempo de exportación de cuantización de aproximadamente 30 s (export rápido) y 60 s de cómputo / 98 s de tiempo real (export con Hessians completos) en RTX 4090.

## Comparativa con modelos similares

| Modelo | Formato | VRAM pico (swap `Ref2VA`) | PSNR vs INT8 | Hardware | Licencia |
|---|---|---:|---:|---|---|
| MiniMax-H3-INT4 (este) | W4A8 INT4 | 15,3–17,1 GiB | 21,13 dB | RTX 30/40, Blackwell | `minimax-h3-license` |
| MiniMax-H3-NVFP4 | W4A4-FP | 16,2–16,4 GiB | 24,67 dB | Blackwell (`sm_120`) | `minimax-h3-license` |
| MiniMax-H3-NVFP4A8 | W4A8-FP | 16,2–16,4 GiB | 25,43 dB | Blackwell (`sm_120`) | `minimax-h3-license` |
| MiniMax-H3 INT8 (oraculo) | INT8 | no disponible | referencia (21 GB de pesos) | no disponible | `minimax-h3-license` |

Las alternativas comparables son variantes de cuantización del mismo modelo base; no se dispone de información sobre otros modelos de vídeo con audio de la misma categoría en la documentación aportada.

## Limitaciones y advertencias

- Licencia `minimax-h3-license`: es una licencia propia del modelo base, no una licencia open source estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- La cuantización introduce pérdida medible: PSNR de 21,13 dB y SSIM de 0,7214 frente al oráculo INT8 en swaps `Ref2VA`, y 16,62 dB en imagen de 16,82 MP; puede haber diferencias visibles en rostros y detalles finos.
- Las variantes NVFP4 solo funcionan en Blackwell (`sm_120`/`sm_121`); en RTX 30/40 hay que usar la variante INT4.
- La calibración de audio es sensible: la propia model card advierte que una calibración solo de vídeo degrada el habla, por lo que checkpoints recalibrados incorrectamente pueden perder calidad de audio.
- Riesgo de alucinación visual y de artefactos en escenas complejas inherente a los modelos de difusión; no se documentan sesgos específicos.
- Idiomas soportados y cobertura multilingüe: no disponibles.
- Dependencia del motor `tela` y de su CLI; no se documentan integraciones con frameworks de inferencia convencionales.
- El tamaño del repositorio es de 35,3 GB, lo que exige espacio en disco considerable además de la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante NVFP4: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Modelo de imagen: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Repositorio del motor `tela`: https://github.com/sfumato-ai/tela
- Metodología de calibración: https://github.com/sfumato-ai/tela/blob/main/docs/calibration.md
- Prompts de calibración: https://github.com/sfumato-ai/tela/tree/main/docs/calibration
- Métricas de evaluación: https://huggingface.co/datasets/sfumato-ai/tela-showcase/blob/main/metrics/quant_eval_summary.json
- Métricas NVFP4: https://huggingface.co/datasets/sfumato-ai/tela-showcase/blob/main/metrics/metrics_r18_nvfp4_v2.json
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper GPTQ: https://arxiv.org/abs/2210.17323
