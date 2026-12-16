# OpenMOSS-Team/VideoGym-LTX-2.3

## Resumen

VideoGym-LTX-2.3 es un modelo de generación de vídeo de tipo Diffusion Transformer (DiT) de aproximadamente 22.000 millones de parámetros, publicado por OpenMOSS-Team como checkpoint oficial de la época 10 del proyecto de investigación VideoGym. Se trata de un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Lightricks/LTX-2.3, entrenado con 245.884 vídeos procedentes de 246 tareas de razonamiento visual procedural del conjunto VideoGym-Train.

El modelo resuelve tareas de generación condicionada por imagen y texto (image-to-video, text-to-video e image-text-to-video) en el contexto de un estudio sobre si los modelos de generación de vídeo pueden aprender realmente a razonar. Su relevancia radica en que acompaña a una publicación académica (arXiv:2612.19990) que evalúa la generalización en siete niveles, y en que se distribuye en formato `diffusers` autocontenido, directamente ejecutable con `LTX2Pipeline` y `LTX2ImageToVideoPipeline`.

La arquitectura subyacente es un DiT conjunto de audio y vídeo de 48 bloques, con un codificador de texto Gemma 3 congelado, conectores multimodales de texto, VAE de vídeo, VAE de audio y vocodificador. El entrenamiento se realizó en `bfloat16` con 32 GPU NVIDIA H200 y FSDP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) conjunto de audio y vídeo, 48 bloques (`LTX2VideoTransformer3DModel`) |
| Parámetros totales | ~22B (backbone DiT); el módulo entrenable `transformer` contiene 4.186 tensores, ~38,0 GB en `bfloat16` |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión; no hay ventana de contexto textual definida) |
| Tipos de cuantización | No disponible; el checkpoint se publica en `bfloat16` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `ltx-video-2-open-source-license` (licencia "other" definida por Lightricks) |
| Formato de pesos | `safetensors`, integrado en pipeline `diffusers` |
| Tamaño del repositorio | 101,3 GB |
| Resolución nativa | Lienzo 768×512 a 24 FPS; entrega a 512×512 a 16 FPS |
| Buckets temporales | 28 buckets de 8k+1 fotogramas: 25, 33, 41, ..., 233, 241 |
| Guiado en inferencia | 30 pasos Euler, CFG 3.0, STG 1.0 (bloque 28), guidance rescale 0.7, prompt negativo vacío |

## Arquitectura y entrenamiento

El modelo parte de Lightricks/LTX-2.3 y actualiza los 48 bloques DiT conjuntos de audio y vídeo en `bfloat16`, manteniendo congelados el codificador de texto Gemma 3, los conectores multimodales de texto, el VAE de vídeo, el VAE de audio y el vocodificador. Dado que las tareas de VideoGym son trayectorias de razonamiento visual silenciosas, el condicionamiento por primer fotograma se aplica con probabilidad 1,0 y la pérdida de reconstrucción de audio se desactiva durante el entrenamiento.

El ajuste fino se realizó sobre los 245.884 vídeos de VideoGym-Train (246 tareas, 11 familias) durante 10 épocas, con 76.840 pasos de optimizador (7.684 pasos por época). Se empleó un tamaño de lote global de 32 (1 por GPU), AdamW con recorte de norma de gradiente 1,0, semilla 42 y una tasa de aprendizaje lineal de 1,0e-5 a 1,0e-6. El entrenamiento se distribució en 32 GPU NVIDIA H200 (4 nodos × 8 GPU) con PyTorch FSDP en modo `FULL_SHARD` y precisión `bf16`. El grid espacial y temporal nativo es 768×512 a 24 FPS, con un lienzo de puzle centrado de 512×512 rellenado con bordes negros.

## Capacidades

- Generación de vídeo condicionada por imagen (image-to-video), texto (text-to-video) e imagen más texto (image-text-to-video).
- Generación de vídeo conjunto de audio y vídeo, aunque la pérdida de audio se desactiva en este ajuste fino por tratarse de tareas silenciosas.
- Razonamiento visual procedural en el dominio de las 246 tareas de VideoGym (puzles, trayectorias y tareas de razonamiento visual).
- Condicionamiento por primer fotograma con probabilidad 1,0 en el entrenamiento.
- Soporte de buckets temporales de 25 a 241 fotogramas en pasos de 8k+1.
- Compatibilidad con el backend nativo `ltx-core` de VideoGym (`python -m inference.backends.ltx`), incluyendo fusión de LoRA en memoria (`--lora`).
- Compatibilidad con el pipeline `diffusers` (`LTX2Pipeline` / `LTX2ImageToVideoPipeline`).
- No se documentan capacidades de tool calling, agentes, modo de razonamiento explícito ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación sobre razonamiento visual en modelos de vídeo: el modelo sirve como checkpoint de referencia para reproducir los experimentos de generalización en siete niveles del artículo arXiv:2612.19990, evaluando pass@1 en VideoGym-Test y VBVR-Pro Bench.
- Evaluación comparativa de modelos base de vídeo: al ser un ajuste fino de LTX-2.3, permite medir cuánto mejora el rendimiento en tareas familiares frente a modelos base de otros tamaños (incluido MiniMax-H3 de 33B) en el mismo protocolo.
- Generación de vídeo condicionada por primer fotograma en pipelines de producción: el pipeline `diffusers` autocontenido permite integrar la generación image-to-video en flujos de creación de contenido con resolución 512×512 a 16 FPS.
- Estudio de transferencia y composición de tareas: los buckets temporales de 25 a 241 fotogramas permiten generar secuencias de distinta duración para analizar el comportamiento del modelo en tareas de composición, cross-task y cross-benchmark.
- Benchmarking de generalización fuera de dominio: el modelo se usa para cuantificar la caída de rendimiento más allá de patrones de tarea familiares (0,59 % en Composition, 0,61 % en Cross-Task, 4,60 % en Cross-Benchmark), lo que lo convierte en una referencia para estudiar el fenómeno del "renderizador visual" frente al "razonador visual".
- Fine-tuning adicional con LoRA: el backend `ltx-core` admite fusión de LoRA en memoria, lo que permite adaptar el modelo a tareas específicas sin reentrenar los 48 bloques completos.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al perfil de generalización en siete niveles de VideoGym-LTX-2.3 (época 10):

| Métrica | Resultado |
|---|---|
| In-Domain | 56,34 % |
| Single-Step Group | 70,45 % |
| Composition | 0,59 % |
| Cross-Task | 0,61 % |
| Cross-Benchmark | 4,60 % |
| Base LTX-2.3 (pass@1) | 0,00 % |
| Máximo de cuatro modelos base open-weights (incluido MiniMax-H3 33B) en VideoGym-Test | ≤ 1,22 % |
| Máximo de cuatro modelos base open-weights en VBVR-Pro Bench | ≤ 5,00 % |

La model card no proporciona resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que se trata de un modelo de generación de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el módulo `transformer` entrenable ocupa ~38,0 GB en `bfloat16`, y el repositorio completo pesa 101,3 GB, por lo que la inferencia en precisión nativa requiere GPUs de gran memoria.
- GPU recomendadas: el entrenamiento se realizó en 32 × NVIDIA H200; para inferencia se recomienda hardware de clase H100/H200 o A100 de 80 GB.
- Cabe en GPU de consumo: no disponible; el tamaño del backbone (~22B en `bfloat16`) y el peso del repositorio hacen inviable su ejecución en GPU de consumo sin cuantización, y no se documentan opciones de cuantización.
- Opciones de despliegue: pipeline `diffusers` (`LTX2Pipeline` / `LTX2ImageToVideoPipeline`) y backend nativo `ltx-core` de VideoGym (`python -m inference.backends.ltx`, con soporte de `--lora`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Rendimiento en VideoGym-Test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoGym-LTX-2.3 | ~22B (DiT 48 bloques) | Buckets de 25 a 241 fotogramas | In-Domain 56,34 %; Single-Step 70,45 %; Composition 0,59 %; Cross-Task 0,61 %; Cross-Benchmark 4,60 % | `ltx-video-2-open-source-license` | Hugging Face (`OpenMOSS-Team/VideoGym-LTX-2.3`) |
| Lightricks/LTX-2.3 (base) | ~22B | No disponible | pass@1 0,00 % | `ltx-video-2-open-source-license` | Hugging Face (`Lightricks/LTX-2.3`) |
| MiniMax-H3 | 33B | No disponible | ≤ 1,22 % (máximo entre cuatro modelos base open-weights) | No disponible | Open-weights |
| diffusers/LTX-2.3-Diffusers | No disponible | No disponible | No disponible | No disponible | Hugging Face (`diffusers/LTX-2.3-Diffusers`) |

## Limitaciones y advertencias

- El propio artículo concluye que el modelo actúa como "renderizador visual" y no como "razonador visual": el post-entrenamiento se ajusta a plantillas de tarea separadas y deja un rendimiento cercano a cero más allá de patrones familiares (0,59 % en Composition, 0,61 % en Cross-Task, 4,60 % en Cross-Benchmark).
- Riesgo de sobreajuste a las 246 tareas de VideoGym-Train; la generalización fuera de dominio es muy limitada.
- Solo se documenta inglés como idioma soportado.
- La licencia `ltx-video-2-open-source-license` es una licencia "other" definida por Lightricks; es necesario revisar sus términos antes de cualquier uso comercial.
- El modelo está orientado a investigación sobre razonamiento visual; no se documentan garantías de calidad para producción general.
- La pérdida de audio se desactiva en el ajuste fino, por lo que la calidad de la generación de audio no está validada en este checkpoint.
- No se documentan sesgos específicos ni tasas de alucinación.
- El tamaño del repositorio (101,3 GB) y la ausencia de opciones de cuantización documentadas limitan su despliegue en entornos con recursos restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMOSS-Team/VideoGym-LTX-2.3
- Artículo arXiv: https://arxiv.org/abs/2612.19990
- Página del artículo en Hugging Face Papers: https://huggingface.co/papers/2612.19990
- Sitio web del proyecto: https://videogym.github.io/VideoGym/
- Repositorio GitHub: https://github.com/VideoGym/VideoGym
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenMOSS-Team/VideoGym-Train
- Benchmark de evaluación: https://huggingface.co/datasets/OpenMOSS-Team/VideoGym-Test
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
- Modelo base en diffusers: https://huggingface.co/diffusers/LTX-2.3-Diffusers
- Licencia: https://huggingface.co/Lightricks/LTX-2.3/blob/main/LICENSE
