# OpenMOSS-Team/VideoGym-LTX-2.3

## Resumen
VideoGym-LTX-2.3 es un checkpoint de ajuste fino supervisado (SFT) de parámetro completo del modelo de vídeo LTX-2.3 de Lightricks, publicado por el equipo OpenMOSS-Team. Se trata de un Diffusion Transformer (DiT) conjunto de audio y vídeo de aproximadamente 22.000 millones de parámetros en su backbone, del que se han actualizado los 48 bloques DiT manteniendo congelados el codificador de texto Gemma 3, los conectores multimodales, el VAE de vídeo, el VAE de audio y el vocoder. El modelo parte de `Lightricks/LTX-2.3` y se entrena sobre las 245.884 trayectorias de razonamiento visual procedentes de 246 tareas del dataset VideoGym-Train.

El objetivo no es tanto producir un generador de vídeo de propósito general como servir de artefacto de investigación para estudiar si los modelos de generación de vídeo pueden aprender a razonar visualmente. El checkpoint publicado corresponde a la época 10 (76.840 pasos de optimizador) del entrenamiento descrito en el trabajo "Can Video Generation Models Really Learn to Reason?", y se distribuye en formato de pipeline `diffusers` (`LTX2Pipeline` / `LTX2ImageToVideoPipeline`), compatible con el backend nativo `ltx-core` del proyecto.

Es relevante ahora porque documenta de forma explícita una conclusión negativa: el ajuste fino sobre patrones de tarea familiares dispara las métricas dentro de dominio (56,34 % en dominio, 70,45 % en el grupo de un solo paso) pero colapsa por debajo del 1 % en composición, transferencia entre tareas y transferencia entre benchmarks. El modelo se comporta, según los autores, como un renderizador visual y no como un razonador visual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) conjunto de audio y vídeo, 48 bloques, sobre LTX-2.3 |
| Parámetros totales | 18.988.838.144 (~19.000 millones; backbone DiT ~22B según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento por prompt de texto y primer fotograma) |
| Tipos de cuantización | No disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `ltx-video-2-open-source-license` (licencia "other") |
| Formato de pesos | `safetensors` (layout de pipeline `diffusers`) |

## Arquitectura y entrenamiento
El modelo es un DiT de difusión que procesa vídeo y audio de forma conjunta. El ajuste fino actualiza los 48 bloques `LTX2VideoTransformer3DModel` en `bfloat16` (4.186 tensores, ~38,0 GB), mientras que el codificador de texto Gemma 3, los conectores de texto multimodal, el VAE de vídeo, el VAE de audio y el vocoder permanecen congelados. Como las tareas de VideoGym son trayectorias de razonamiento visual silenciosas, el condicionamiento por primer fotograma se aplica con probabilidad 1,0 y la pérdida de reconstrucción de audio se desactiva.

El entrenamiento se ejecutó sobre 32 GPU NVIDIA H200 (4 nodos de 8 GPU) con PyTorch FSDP (`FULL_SHARD`, `bf16`), batch global de 32, optimizador AdamW, recorte de gradiente de norma 1,0, semilla 42 y tasa de aprendizaje de 1,0e-5 a 1,0e-6 con planificador lineal. Se usaron 245.884 vídeos de 246 tareas y 11 familias, con rejilla espacial nativa de 768×512 (puzle de 512×512 centrado con bordes negros) a 24 FPS, entregados a 512×512 y 16 FPS, y 28 buckets temporales de 8k+1 fotogramas (25, 33, 41, ..., 233, 241). La inferencia recomendada usa 30 pasos Euler, CFG 3,0, STG 1,0 (bloque 28), reescalado de guía 0,7 y prompt negativo vacío.

## Capacidades
- Generación de vídeo a partir de imagen (image-to-video) y de texto más imagen (image-text-to-video), con condicionamiento por primer fotograma.
- Generación de vídeo a partir de texto (text-to-video) según las etiquetas del modelo.
- Razonamiento visual sobre tareas procedimentales: puzles, tareas de un solo paso y de múltiples pasos dentro de las 11 familias de VideoGym.
- Generación conjunta de audio y vídeo a nivel arquitectónico (aunque la pérdida de audio se desactiva en este ajuste).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: limitado; el modelo ejecuta plantillas de tarea aprendidas, sin generalización composicional demostrada.
- Capacidades multilingües: solo inglés.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso
- Investigación sobre razonamiento visual en modelos generativos: sirve como checkpoint de referencia para reproducir los experimentos del artículo y comparar curvas de generalización en los siete niveles del marco VideoGym.
- Evaluación de transferencia entre tareas: permite medir la caída de rendimiento en composición (0,59 %), transferencia entre tareas (0,61 %) y entre benchmarks (4,60 %) frente al rendimiento en dominio (56,34 %).
- Generación de vídeos sintéticos de tareas procedimentales: útil para aumentar datasets de razonamiento visual con trayectorias silenciosas generadas a partir de un primer fotograma.
- Estudio de colapso de ajuste fino: caso práctico para analizar cómo el SFT de parámetro completo sobre plantillas de tarea produce sobreajuste a la plantilla y no habilidad general.
- Prototipado de pipelines image-to-video con `diffusers`: integración directa mediante `LTX2ImageToVideoPipeline` para experimentos de generación condicionada por primer fotograma a 512×512 y 16 FPS.
- Base para experimentos de post-entrenamiento con LoRA: el backend `ltx-core` permite fusionar adaptadores en memoria (`--lora`) para probar estrategias alternativas de ajuste sin reentrenar el DiT completo.

## Benchmarks y rendimiento

| Benchmark / nivel | Resultado (pass@1) |
|---|---|
| Base LTX-2.3 (referencia) | 0,00 % |
| VideoGym-Test, en dominio | 56,34 % |
| Grupo de un solo paso | 70,45 % |
| Composición | 0,59 % |
| Transferencia entre tareas | 0,61 % |
| Transferencia entre benchmarks | 4,60 % |
| Máximo de cuatro modelos base open-weights (incluido MiniMax-H3 33B) en VideoGym-Test | ≤ 1,22 % |
| Máximo de esos modelos en VBVR-Pro Bench | ≤ 5,00 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de generación de vídeo.

## Requisitos de hardware
- VRAM estimada para inferencia: el DiT en `bfloat16` ocupa ~38,0 GB solo en pesos del transformer; sumando codificador de texto Gemma 3, VAE de vídeo, VAE de audio y vocoder, se requiere un entorno de al menos 48-80 GB de VRAM para inferencia sin cuantización.
- GPU recomendadas: NVIDIA H200 o H100 (80 GB) para inferencia cómoda; A100 80 GB como alternativa.
- ¿Cabe en GPU de consumo? No de forma nativa en `bfloat16`; haría falta cuantización, no documentada en la información disponible.
- Opciones de despliegue: `diffusers` (`LTX2Pipeline`, `LTX2ImageToVideoPipeline`) y el backend nativo `ltx-core` de VideoGym (`python -m inference.backends.ltx`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. La configuración de inferencia recomendada es de 30 pasos Euler con CFG 3,0 y STG 1,0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento en VideoGym-Test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoGym-LTX-2.3 | ~19.000 M (DiT ~22B) | 512×512, 16 FPS, hasta 241 fotogramas | 56,34 % en dominio; <5 % fuera de dominio | LTX Video 2 open source | Hugging Face, `diffusers` |
| Lightricks/LTX-2.3 (base) | ~22B backbone | Igual que el ajustado | 0,00 % pass@1 | LTX Video 2 open source | Hugging Face |
| MiniMax-H3 | 33B | No disponible | ≤ 1,22 % en VideoGym-Test | No disponible | Open weights |
| diffusers/LTX-2.3-Diffusers | ~22B backbone | Igual que el base | No disponible | LTX Video 2 open source | Hugging Face |

## Limitaciones y advertencias
- El propio artículo concluye que el modelo no generaliza más allá de patrones de tarea familiares: 0,59 % en composición, 0,61 % en transferencia entre tareas y 4,60 % entre benchmarks.
- Riesgo alto de sobreajuste a plantillas: el rendimiento en dominio (56,34 %) no es indicativo de capacidad de razonamiento general.
- Solo soporta inglés; no se declaran otros idiomas.
- El audio se genera a nivel arquitectónico pero la pérdida de audio está desactivada, por lo que la calidad de audio no está validada en este checkpoint.
- Licencia `ltx-video-2-open-source-license`: es necesario revisar sus términos antes de cualquier uso comercial, ya que no es una licencia permisiva estándar.
- Resolución y tasa de fotogramas limitadas a 512×512 y 16 FPS en la entrega.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo generativo de vídeo, puede producir contenido visual plausible pero incorrecto respecto a la tarea solicitada.
- Requiere hardware de gama alta (H200/H100) para inferencia en `bfloat16`; no hay cuantizaciones publicadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OpenMOSS-Team/VideoGym-LTX-2.3
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
- Modelo base en diffusers: https://huggingface.co/diffusers/LTX-2.3-Diffusers
- Licencia: https://huggingface.co/Lightricks/LTX-2.3/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenMOSS-Team/VideoGym-Train
- Benchmark de evaluación: https://huggingface.co/datasets/OpenMOSS-Team/VideoGym-Test
- Web del proyecto: https://videogym.github.io/VideoGym/
- Repositorio de código: https://github.com/VideoGym/VideoGym
