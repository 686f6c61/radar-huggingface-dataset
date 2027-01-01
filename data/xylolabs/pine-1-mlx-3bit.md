# Xylolabs/Pine-1-MLX-3bit

## Resumen

Pine-1 es un modelo MoE de 35B de parámetros totales con 3B activos desarrollado por Xylolabs y entrenado a partir de Qwen4-35B-A3B. Está orientado a razonamiento, generación de código y coreano, e incorpora capacidad de lectura de imágenes, una ventana de contexto de 1M de tokens y una cabeza MTP (multi-token prediction) nativa. La ficha que aquí se documenta corresponde a la compilación cuantizada en 3 bits para MLX, pensada para Apple Silicon, con un peso de repositorio de 29,56 GB.

Esta variante MLX 3-bit reduce el tamaño del modelo BF16 original hasta 29,56 GB, lo que permite ejecutarlo en equipos Apple Silicon con 48 GB o más de memoria unificada. Según la información del autor, conserva un 90,31% de coincidencia Top-1 con respecto al modelo en BF16 y presenta una divergencia de distribución (KL medio) de 0,04729.

Su relevancia actual radica en que ofrece una alternativa de inferencia local de un MoE de gran tamaño en hardware de escritorio Apple, manteniendo contexto de 1M de tokens. No obstante, la cuantización a 3 bits introduce una degradación medible frente a las variantes de 4, 6 y 8 bits del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE basada en Qwen4-35B-A3B (transformer con mezcla de expertos); el modelo base también dispone de torre de visión y cabeza MTP nativa |
| Parámetros totales | 35B (modelo base, según el autor) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 1M de tokens (según el autor) |
| Tipos de cuantización | MLX 3-bit (esta variante); el modelo base dispone de variantes MLX de 4, 6 y 8 bits |
| Idiomas soportados | Coreano (declarado en la descripción del autor); el resto de idiomas no está detallado de forma explícita |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX); incluye `model-vision.safetensors` en BF16 y `model-mtp.safetensors` en 8 bits |

## Arquitectura y entrenamiento

Pine-1 es un modelo de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token, entrenado a partir del modelo Qwen4-35B-A3B. La arquitectura sigue el diseño de Qwen4, con una torre de visión multimodal (los pesos de visión se distribuyen aparte en `model-vision.safetensors` en BF16) y una cabeza MTP nativa para predicción multitoken (en `model-mtp.safetensors`, cuantizada a 8 bits). La ventana de contexto declarada es de 1M de tokens.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. El modelo base es un fine-tune de Qwen4-35B-A3B, pero no se especifican los datos adicionales empleados para el ajuste ni los métodos de entrenamiento aplicados.

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos, con modos de esfuerzo de razonamiento configurables (`low`, `high`, `xhigh`) y opción de desactivar el pensamiento mediante la etiqueta de configuración de pensamiento.
- Generación y edición de código, con resultados sólidos en HumanEval+ (91,8%) y LiveCodeBench v6 (58,9%) en el modelo base BF16.
- Razonamiento matemático y de dominio científico (AIME 2026, MATH-500, GPQA Diamond).
- Soporte de function calling y agentes, reflejado en BFCL v4 (80,6%) y AutomationBench.
- Comprensión de imágenes (MMMU-Pro de 69,7% en el modelo base BF16), aunque esta variante MLX no ejecuta la torre de visión con `mlx-lm`.
- Capacidad multilingüe orientada al coreano (CLIcK, KMMLU-Pro, KoBALT-700, HAE-RAE evaluados), junto con inglés y otros idiomas no detallados.
- Cabeza MTP nativa para decodificación multifuturo, no utilizada actualmente por `mlx-lm`.
- Modo de pensamiento configurable en tres niveles de esfuerzo.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar el modelo directamente en un Mac con 48 GB o más de memoria unificada mediante `mlx-lm`, permitiendo aplicaciones privadas sin enviar datos a la nube.
- Asistentes conversacionales de largo alcance: la ventana de 1M de tokens permite manejar historiales extensos, documentos completos o repositorios de código en una sola conversación.
- Generación de código asistida en editor o CLI: los resultados en HumanEval+ (91,8%) y LiveCodeBench v6 (58,9%) del modelo base permiten integrarlo en flujos de autocompletado y revisión de código.
- Automatización de agentes con function calling: el BFCL v4 de 80,6% en el modelo base facilita pipelines de llamadas a herramientas en entornos controlados.
- Procesamiento de documentación en coreano: los benchmarks KMMLU-Pro (71,4%), CLIcK (82,2%) y KoBALT-700 (60,1%) lo hacen adecuado para asistentes y clasificación en ese idioma.
- Prototipado de aplicaciones multimodales: aunque el runtime `mlx-lm` no carga la torre de visión, los pesos BF16 de visión se incluyen en el repositorio para su uso en otros entornos de MLX que la soporten.
- Investigación de cuantización de MoE: la tabla comparativa de KL entre cuantizaciones (3, 4, 6 y 8 bits) sirve como caso de estudio reproducible.

## Benchmarks y rendimiento

Los siguientes resultados corresponden a Pine-1 en BF16 (modelo base), según la tabla publicada por el autor. No son las métricas de la variante MLX 3-bit, que solo dispone de datos de fidelidad frente al BF16.

| Benchmark | Pine-1 (BF16) | Qwen4 | Solar Mini 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|---:|
| AIME 2026 | 85,6 | 93,3 | 90,0 | 93,3 | **96,7** | 73,3 | 60,0 |
| GPQA Diamond | 84,6 | 85,1 | **86,9** | 80,3 | 79,8 | 78,3 | 61,1 |
| MATH-500 | 84,3 | 81,0 | 79,0 | 88,2 | **91,2** | 86,8 | 86,4 |
| HLE texto | 16,8 | 17,8 | **31,2†** | 14,0† | 13,2 | 11,4 | 11,0 |
| MMLU-Pro | 82,6 | **84,6** | 82,7 | 80,4 | 80,1 | 79,2 | 74,8 |
| SuperGPQA | 61,8 | **66,5** | 59,8 | 59,8 | 58,2 | 53,4 | 49,7 |
| LiveCodeBench v6 | 58,9 | 56,6 | **71,4** | 55,4† | 57,7 | 59,4 | 41,7 |
| HumanEval+ | 91,8 | 91,8 | 94,5 | **95,1** | 91,5 | 89,6 | 90,2 |
| IFEval | 88,4 | 89,6 | **96,3** | 86,7 | 93,8 | 74,8 | 83,7 |
| IFBench | 47,7 | 45,9 | **86,9** | 81,1 | 77,3 | 48,0 | 48,0 |
| BFCL v4 | 80,6 | 77,8 | 75,4† | 65,1† | **82,1** | 78,6 | 80,6 |
| AutomationBench 1.0 | 41,7 | **46,7** | 13,3 | 1,7 | 10,0 | - | - |
| AutomationBench 1,5 | 53,3 | **82,2** | - | - | - | - | - |
| MMMU-Pro | 69,7 | **72,3** | - | - | - | - | - |
| CLIcK | 82,2 | 82,7 | **90,8** | 84,9 | 83,1 | 81,0 | 74,2 |
| KMMLU-Pro | 71,4 | 72,2 | **75,6** | 72,5 | 72,5 | 68,0 | 61,4 |
| KoBALT-700 | 60,1 | 60,1 | **65,4** | 58,9 | 53,0 | 48,9 | 36,1 |
| HAE-RAE 1,1 | 69,0 | 66,6 | 68,2 | **71,5** | 65,2 | 62,3 | - |
| 2027 CSAT (sobre 352,5) | 315,5 | 304,4 | **327,7** | 303,7 | 304,1 | 263,5 | 217,8 |

Fidelidad de la cuantización MLX 3-bit frente a Pine-1 BF16:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | KL medio |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 61,15 GB | 0,00795 | 95,99% | 0,00381 | 0,00854 | 0,00677 |
| MLX 6-bit | 47,98 GB | 0,00962 | 95,75% | 0,00479 | 0,01117 | 0,00853 |
| MLX 4-bit | 36,15 GB | 0,02062 | 93,71% | 0,00949 | 0,02629 | 0,01880 |
| **MLX 3-bit** | 29,56 GB | 0,05132 | 90,31% | 0,02356 | 0,06698 | 0,04729 |

## Requisitos de hardware

- Memoria unificada recomendada por el autor: 48 GB o más en Apple Silicon.
- Tamaño del repositorio: 29,56 GB, por lo que se requiere esa cantidad de disco libre además de la RAM para cargar los pesos.
- No está recomendado para GPUs CUDA ni consumer de otras marcas: el formato es exclusivo de MLX.
- Despliegue: `mlx-lm` en macOS. La versión estable más reciente (0.32.2) no reconoce Qwen4; el autor recomienda instalar desde la pull request 2140 (`pip install "mlx-lm @ git+https://github.com/ml-explore/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17"`).
- Latencia y throughput: no disponibles en la información publicada.
- El runtime `mlx-lm` solo ejecuta la parte de texto: no carga `model-vision.safetensors` (BF16) ni `model-mtp.safetensors` (8 bits).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Pine-1-MLX-3bit | 35B totales / 3B activos | 1M | Apache-2.0 | MLX (Apple Silicon) | 90,31% Top-1 frente a BF16 |
| Pine-1-MLX-4bit | 35B / 3B | 1M | Apache-2.0 | MLX | 93,71% Top-1, 36,15 GB |
| Pine-1-MLX-8bit | 35B / 3B | 1M | Apache-2.0 | MLX | 95,99% Top-1, 61,15 GB |
| Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible en la información | no disponible | Mejor en MMLU-Pro, SuperGPQA, AIME y AutomationBench; peor en CSAT |

La comparativa más directa es con el propio modelo base (Pine-1 en BF16) y con las otras cuantizaciones MLX del mismo autor. Frente a Qwen4-35B-A3B (del que deriva), Pine-1 lidera en CSAT por 11,1 puntos y queda por detrás en AIME, SuperGPQA y AutomationBench, según la nota del autor.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la fidelidad de forma apreciable: KL medio de 0,04729 frente a 0,00677 del 8-bit y 0,01880 del 4-bit, con Top-1 del 90,31%. Para tareas sensibles a precisión conviene usar 4, 6 u 8 bits si la memoria lo permite.
- Sesgos y alucinación: no se han publicado análisis específicos. El HLE texto del modelo base es 16,8, lo que indica margen amplio en razonamiento de alto nivel.
- Limitaciones de idioma: no se especifican oficialmente los idiomas soportados; la descripción del autor indica razonamiento, código y coreano, pero la ficha no documenta la cobertura del resto de idiomas.
- Restricción de plataforma: esta variante solo funciona en MLX/Apple Silicon. No hay pesos GGUF ni safetensors compatibles con CUDA en esta ficha.
- Runtime: `mlx-lm` no reconoce Qwen4 en versiones estables; es necesario instalar desde una pull request concreta, lo que introduce riesgo de mantenimiento e incompatibilidad.
- Capacidades ausentes en el runtime: la torre de visión y la cabeza MTP están en el repositorio pero `mlx-lm` no las utiliza, por lo que los 1M de contexto y la multimodalidad deben verificarse en el entorno de ejecución elegido.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el modelo base deriva de Qwen4-35B-A3B, cuyos términos no se detallan en la información proporcionada; conviene revisar la licencia del modelo base antes de uso comercial.
- Riesgo de mezcla de idiomas: el autor publica una imagen específica sobre caracteres chinos en respuestas en coreano, lo que sugiere que la mezcla de idiomas es un problema conocido.
- No se han publicado latencias ni throughputs, por lo que no es posible garantizar requisitos de servicio en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Modelo de referencia Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Pull request 2140 de `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2140
- BENCHMARKS.md del modelo base: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Web de Xylolabs: https://xylolabs.com/en/
