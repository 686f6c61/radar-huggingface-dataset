# Xylolabs/Qwen3.8-27B-MLX-6bit

## Resumen

Qwen3.8-27B-MLX-6bit es una cuantización en 6 bits, en formato MLX, del modelo Qwen3.8-27B de Qwen, un modelo de lenguaje causal denso de 27.000 millones de parámetros con codificador de visión nativo. La conversión y cuantización la ha realizado Xylolabs mediante OBS (Optimal Brain Surgeon) y reconstrucción por bloques, y está pensada para su uso con `mlx-lm` y `oMLX` en hardware Apple Silicon.

El modelo base es un transformer híbrido con 64 capas que alterna bloques de Gated DeltaNet (atención lineal) y Gated Attention (atención con RoPE), con una dimensión oculta de 5120 y un vocabulario de 248.320 tokens. Esta cuantización reduce el peso de los archivos a 22,357 GB frente a los 29,080 GB de la versión de 8 bits, manteniendo un 97,3 % de coincidencia top-1 con el modelo BF16 en WikiText-2.

Su relevancia radica en que permite ejecutar un modelo de 27B con visión y modo de razonamiento en equipos con memoria unificada limitada, con un drafter MTP de 8 bits incluido para decodificación especulativa en `oMLX`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión: 64 capas, layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el servicio alojado de Qwen Cloud anuncia 1M por defecto) |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica también variantes de 8, 4 y 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (incluye `model-mtp.safetensors` de 500 MB con el drafter MTP de 8 bits) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con codificador de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La capa de lenguaje alterna bloques de Gated DeltaNet —atención lineal con 48 cabezas para V y 16 para QK, dimensión de cabeza 128— con bloques de Gated Attention —24 cabezas para Q y 4 para KV, dimensión de cabeza 256 y RoPE—. La dimensión oculta es de 5120, el embedding de tokens tiene 248.320 entradas (con padding) y el modelo tiene 64 capas. El número de tokens de entrenamiento, la composición del dataset y si se aplicó RLHF o DPO no están disponibles en la información proporcionada.

La cuantización a 6 bits se ha realizado con OBS y reconstrucción por bloques, según indica el NOTICE del repositorio. El repositorio incluye además un drafter MTP (multi-token prediction) de 8 bits con 29 tensores `language_model.mtp.*`, extraídos del checkpoint `37561816e6`, que permite decodificación especulativa en `oMLX >= 0.8.6rc1`. El modelo base admite control flexible del razonamiento: el modo de pensamiento está activado por defecto, se puede desactivar por petición, la profundidad se ajusta con `reasoning_effort` y el contexto de razonamiento histórico se conserva con `preserve_thinking`.

## Capacidades

- Generación de texto, razonamiento y tareas de conocimiento general y profesional.
- Programación y tareas de código, con mejoras declaradas por el autor en coding, trabajo profesional, investigación y tareas agénticas de largo horizonte.
- Comprensión nativa de imágenes y vídeos, incluidos diagramas STEM, documentos y vídeos de hasta una hora.
- Modo de razonamiento (thinking) activado por defecto, desactivable por petición, con profundidad ajustable mediante `reasoning_effort`.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares, según el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- **Asistente de razonamiento en local para Apple Silicon**: ejecución con `mlx_lm.chat` en un Mac con memoria unificada suficiente para 22,4 GB de pesos, usando el modo thinking para problemas complejos y desactivándolo para respuestas rápidas.
- **Análisis de documentos e imágenes**: el codificador de visión nativo permite extraer información de diagramas STEM, documentos escaneados y capturas, integrándolo en flujos de revisión técnica o extracción de datos.
- **Comprensión de vídeo de larga duración**: el modelo soporta vídeos de hasta una hora, lo que lo hace adecuado para resúmenes de reuniones grabadas o análisis de material audiovisual.
- **Automatización de tareas agénticas de varios pasos**: su planificación autónoma y manejo de feedback del entorno permiten encadenar acciones en pipelines de automatización con verificación intermedia.
- **Generación y revisión de código en estaciones de trabajo**: el modelo puede integrarse en flujos de desarrollo locales con `mlx-lm` para autocompletado, revisión y refactorización sin depender de la nube.
- **Investigación y trabajo profesional asistido**: redacción técnica, síntesis de literatura y análisis de datos con razonamiento explícito ajustable según la profundidad requerida.
- **Despliegue con decodificación especulativa en `oMLX`**: activando `mtp_enabled = true` con el drafter MTP incluido se reduce la latencia en generación interactiva.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización medidos en NVIDIA H200 con `mlx-lm` frente a BF16 (WikiText-2, chat y texto retenido):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % | 7/7 |
| **Xylolabs MLX 6-bit** | 22,357 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % | 7/7 |
| Xylolabs MLX 4-bit | 15,633 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % | 7/7 |
| Xylolabs MLX 3-bit | 13,901 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria estimada**: 22,357 GB de pesos en 6 bits; con KV cache y overhead de ejecución conviene disponer de al menos 28-32 GB de memoria unificada.
- **GPU recomendadas**: hardware Apple Silicon con memoria unificada (la librería `mlx` está orientada a chips Apple); los benchmarks de fidelidad se midieron en NVIDIA H200 con `mlx-lm`.
- **Consumer GPU**: en Apple Silicon, equipos con 32 GB o más de memoria unificada (por ejemplo, Mac Studio o MacBook Pro de gama alta); no aplica a GPU NVIDIA consumer porque el formato es MLX.
- **Opciones de despliegue**: `mlx-lm==0.32.2` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `omlx serve`; el modelo base en formato Transformers es compatible con vLLM, SGLang y TokenSpeed.
- **Latencia y throughput**: no disponibles; se puede reducir la latencia con decodificación especulativa MTP en `oMLX`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 6-bit (este) | 27B | No disponible | MLX safetensors, 6 bits (22,357 GB) | Apache 2.0 | Hugging Face, 1006 descargas |
| Xylolabs MLX 8-bit | 27B | No disponible | MLX safetensors, 8 bits (29,080 GB) | Apache 2.0 | Hugging Face |
| Xylolabs MLX 4-bit | 27B | No disponible | MLX safetensors, 4 bits (15,633 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Transformers safetensors, BF16 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes del mismo rango no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación en la información disponible; como todo modelo generativo, requiere verificación en producción.
- **Limitaciones de contexto e idioma**: la longitud de contexto y los idiomas soportados no están disponibles; el servicio alojado de Qwen Cloud anuncia 1M de contexto por defecto, pero no se confirma para esta cuantización local.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial con atribución y aviso de licencia; el repositorio incluye el archivo LICENSE y un NOTICE con detalles de la conversión.
- **Caveat de cuantización**: la versión de 6 bits pierde aproximadamente un 2,7 % de coincidencia top-1 frente a BF16 en WikiText-2; para tareas sensibles a precisión, considerar la variante de 8 bits.
- **Compatibilidad**: el formato MLX solo funciona con `mlx-lm` y `oMLX` en Apple Silicon; para vLLM, SGLang o TokenSpeed hay que usar el modelo base en formato Transformers.
- **Pipeline declarado**: la model card indica `image-text-to-text`, pero el texto del README describe estos pesos como "text-only MLX weights"; verificar el soporte de visión antes de usarlos en tareas multimodales.
- **Recuento de parámetros**: el alcance del recuento de parámetros de Hugging Face no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Cloud (servicio alojado): https://www.qwencloud.com/models/qwen3.8-27b
