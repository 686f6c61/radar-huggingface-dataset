# ZhengmingYu/DMAD

## Resumen
DMAD (Distribution Matching as Adversarial Distillation) es un conjunto de adaptadores LoRA de destilación que convierten el modelo de generación conjunta de audio y vídeo MiniMax-H3 (33B parámetros, 50 pasos de muestreo) en generadores rápidos de 4 y 8 pasos. Lo desarrolla Zhengming Yu (Texas A&M University) en colaboración con ByteDance, y el trabajo ha sido aceptado en ICLR 2027. El problema que resuelve es el coste computacional de la inferencia del modelo profesor: la destilación reduce el número de pasos de 50 a 4 u 8, manteniendo la generación nativa de audio estéreo junto al vídeo a 1344x768.

El repositorio incluye los LoRA de rango 128 sobre los 50 bloques del transformer de H3 y los 2 bloques de refinado de tokens (312 módulos en total), con variantes en formato Diffusers y en el layout de claves de ComfyUI. También publica estudiantes destilados para Wan2.1-T2V (1.3B y 14B), SDXL (4 y 1 paso) y EDM ImageNet-64 (1 paso), además de los datasets de entrenamiento y el código de entrenamiento e inferencia.

Su relevancia actual reside en que permite ejecutar generación de vídeo con audio en GPUs de consumo (desde 8 GB de VRAM con el modo de bajo consumo, y 12 GB para clips de 15 s) mediante flujos de trabajo listos para ComfyUI, algo inviable con el profesor de 50 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (MiniMax-H3, 50 bloques + 2 bloques de refinado de tokens) con LoRA de rango 128 |
| Parametros totales | 33B (modelo base MiniMax-H3); LoRA de 1,4 GB (Diffusers) o 2,0 GB (ComfyUI) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generación condicionada por texto, no por contexto de tokens) |
| Tipos de cuantizacion | no disponible explícitamente; el código soporta modo `--low-vram` para GPUs de 8-16 GB |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (LoRA en layout Diffusers y layout ComfyUI) |

## Arquitectura y entrenamiento
DMAD aplica una destilación adversarial basada en emparejamiento de distribuciones (distribution matching) sobre el transformer de MiniMax-H3. El estudiante es un LoRA de rango 128 insertado en las proyecciones `attn.to_q/to_k/to_v/to_out.0`, `ff.net.0.proj` y `ff.net.2` de los 50 bloques del transformer y de los 2 bloques de refinado de tokens, con alpha igual al rango. Se publican tres recetas: `lora_critic` (el checkpoint del paper, EMA del estudiante en la iteración 800, con el crítico congelado bajo un LoRA), `full_critic` (crítico entrenado por completo, iteración 1600, con mayor puntuación en AVGen-Bench) y `8step_full_critic` (entrenado desde cero con muestreo de 8 pasos).

El entrenamiento utiliza datos generados por el profesor: el repositorio publica `DMAD-H3-data` con muestras del profesor MiniMax-H3 y `DMAD-Wan-data` con 42.158 muestras del profesor Wan2.1-14B junto a sus latentes de vídeo real. El código de entrenamiento e inferencia está en el repositorio de GitHub (`train/h3`, `train/wan`, `train/image`). La innovación principal es reducir de 50 a 4 u 8 pasos el muestreo de un modelo de difusión de audio-vídeo de 33B sin pérdida apreciable de calidad, según los resultados reportados por los autores.

## Capacidades
- Generación de vídeo a 1344x768 condicionada por texto.
- Generación nativa de audio estéreo sincronizado con el vídeo (text-to-audio-video).
- Muestreo acelerado en 4 u 8 pasos (frente a los 50 del profesor).
- Compatibilidad con ComfyUI mediante LoRA en el layout de claves de MiniMax-H3 y flujos de trabajo listos para usar.
- Ejecución en GPUs de consumo: clips de 5 s en menos de 7 GiB y de 15 s en 12 GiB con `--low-vram`.
- Destilación reutilizable para otros modelos: estudiantes para Wan2.1-T2V (1.3B y 14B), SDXL (4 y 1 paso) y EDM ImageNet-64 (1 paso).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo conversacional, al tratarse de un modelo generativo multimedia.

## Casos de uso
- Generación rápida de clips publicitarios con audio: el estudiante de 8 pasos produce vídeo de 1344x768 con audio estéreo nativo en una fracción del coste del profesor de 50 pasos, adecuado para iterar sobre guiones en producción.
- Creación de contenido para redes sociales en equipos con GPU de consumo: con `--low-vram` y los flujos de ComfyUI, un clip de 5 s cabe en menos de 7 GiB de VRAM, lo que permite trabajar en RTX 3060/4060 sin infraestructura de centro de datos.
- Prototipado de vídeo con sonido en pipelines de ComfyUI: los LoRA en layout ComfyUI (2,0 GB) se integran directamente en los flujos de trabajo de 4 y 8 pasos publicados, sin conversión manual de claves.
- Investigación en destilación de modelos de difusión: el repositorio incluye código de entrenamiento (`train/h3`, `train/wan`, `train/image`) y datasets del profesor, lo que permite reproducir o adaptar la receta DMAD a otros modelos.
- Generación de vídeo de 15 s en GPUs de 16 GB: el modo `--low-vram` permite clips de 15 s en 12 GiB con resultados idénticos bit a bit a los de GPUs mayores, útil para demos y evaluación cualitativa.
- Evaluación comparativa de calidad audio-vídeo: los checkpoints `full_critic` y `8step_full_critic` puntúan más alto en AVGen-Bench que el `lora_critic` del paper, por lo que sirven como referencia para medir el compromiso entre pasos y calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente que `full_critic` obtiene una puntuación superior a `lora_critic` en AVGen-Bench, sin cifras concretas.

## Requisitos de hardware
- VRAM estimada: menos de 7 GiB para clips de 5 s y 12 GiB para clips de 15 s con `--low-vram`; los flujos de ComfyUI caben en 14 GiB con resultados idénticos bit a bit a los de GPUs mayores.
- GPUs de consumo: funciona en GPUs de 8 GB (flujo de 5 s en ComfyUI) y de 16 GB (flujos de 4 y 8 pasos con 15 s de vídeo).
- GPUs de centro de datos: no se especifican modelos concretos (A100, H100), pero el modelo base MiniMax-H3 es de 33B parámetros y el repositorio ocupa 60,4 GB, por lo que la inferencia sin destilación requiere VRAM sustancialmente mayor.
- Opciones de despliegue: ComfyUI (flujos de trabajo en `minimax_h3/workflows`), código de inferencia del repositorio de GitHub con la librería `minimax-h3`, y formato Diffusers para los LoRA.
- Latencia y throughput: no disponibles; la reducción de 50 a 4 u 8 pasos implica una aceleración proporcional en el número de evaluaciones del transformer, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DMAD (MiniMax-H3 student) | 33B base + LoRA r128 | 4 u 8 | Texto a audio-vídeo | minimax-h3-community-license-agreement | Hugging Face, ComfyUI |
| MiniMax-H3 (profesor) | 33B | 50 | Texto a audio-vídeo | minimax-h3-community-license-agreement | Hugging Face |
| DMAD (Wan2.1-T2V student) | 1.3B / 14B base | 4 | Texto a vídeo | no disponible | Hugging Face |
| DMAD (SDXL student) | SDXL base | 4 y 1 | Texto a imagen | no disponible | Hugging Face |

## Limitaciones y advertencias
- Licencia `minimax-h3-community-license-agreement`: es una licencia comunitaria con condiciones específicas; deben revisarse las restricciones de uso comercial antes de desplegar en producción.
- La calidad del estudiante de 4 pasos es inferior a la del profesor de 50 pasos; los propios autores recomiendan el estudiante de 8 pasos (`8step_full_critic`) para mayor calidad audio-vídeo.
- El modelo está especializado en generación de vídeo con audio; no es un modelo de lenguaje y no ofrece razonamiento, código ni capacidades conversacionales.
- Riesgo de alucinación visual y de desincronización audio-vídeo inherente a los modelos generativos de difusión; no se documentan tasas de fallo.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- El tamaño del repositorio (60,4 GB) incluye múltiples checkpoints y datasets; el despliegue en producción debe seleccionar únicamente los LoRA necesarios (1,4-2,0 GB).
- El modo `--low-vram` reduce el consumo de memoria pero no se documentan penalizaciones de latencia asociadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ZhengmingYu/DMAD
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Paper (arXiv): https://arxiv.org/abs/2610.02188
- Página del proyecto: https://yzmblog.github.io/projects/DMAD/
- Código en GitHub: https://github.com/Yzmblog/DMAD
- ModelScope: https://modelscope.ai/models/ZhengmingYu-Community/DMAD
- ModelScope CN: https://modelscope.cn/models/ZhengmingYu-Community/DMAD
- Dataset MiniMax-H3: https://huggingface.co/datasets/ZhengmingYu/DMAD-H3-data
- Dataset Wan2.1: https://huggingface.co/datasets/ZhengmingYu/DMAD-Wan-data
- Vídeo de demostración: https://www.youtube.com/watch?v=cOCUCYZzAtE
