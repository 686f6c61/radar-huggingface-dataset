# Xylolabs/Pine-1-MLX-3bit

## Resumen

Pine-1-MLX-3bit es la cuantización de 3 bits en formato MLX del modelo Pine-1 de Xylolabs, un MoE de 35B de parámetros totales y 3B activos entrenado a partir de Qwen4-35B-A3B para razonamiento, código y coreano. El paquete ocupa 29,56 GB y está pensado para ejecutarse en Apple Silicon con memoria unificada, gestionado a través de la librería `mlx-lm`.

El modelo base combina capacidad de lectura de imágenes, una ventana de contexto de 1M tokens y una cabeza MTP (multi-token prediction) nativa. Esta build de 3 bits conserva los pesos de visión en BF16 (`model-vision.safetensors`) y la cabeza MTP en 8 bits (`model-mtp.safetensors`), aunque `mlx-lm` solo ejecuta el camino de texto y no utiliza ninguno de los dos.

Es relevante ahora porque reduce el requisito de memoria del modelo base (61 GB en BF16) a unos 30 GB en disco, lo que permite ejecutar un MoE de 35B en equipos Apple Silicon con 48 GB o más de memoria unificada. El coste es una degradación medible de precisión frente a las cuantizaciones de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo Qwen4 (tipo `qwen4_moe`), con cabeza MTP y torre de visión |
| Parametros totales | 35B (35B-A3B segun el autor) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3 bits (MLX); pesos de visión en BF16 y cabeza MTP en 8 bits |
| Idiomas soportados | No disponible (el autor menciona coreano y mezcla de idiomas en benchmarks) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Pine-1 es un modelo MoE con 35B de parámetros totales y 3B activos, derivado de Qwen4-35B-A3B mediante entrenamiento adicional orientado a razonamiento, código y coreano. Incluye tres componentes diferenciados en el repositorio: los pesos de lenguaje cuantizados a 3 bits, los pesos de visión en BF16 (`model-vision.safetensors`) y la cabeza de predicción multi-token en 8 bits (`model-mtp.safetensors`). La cabeza MTP es un mecanismo de decodificación especulativa que predice varios tokens por paso para acelerar la generación.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco hay información sobre innovaciones de atención más allá del etiquetado `qwen4_moe` y la cabeza MTP. Esta cuantización concreta se ha generado con el ecosistema MLX de Apple y requiere una versión de `mlx-lm` que aún no está en release (instalable desde el pull request 2140) para reconocer la arquitectura Qwen4.

## Capacidades

- Generación de texto en modo conversacional y multi-turno.
- Razonamiento con modo "thinking" configurable mediante el chat template: `reasoning_effort` acepta `low`, `high` o `xhigh`, y puede desactivarse con `enable_thinking: false`.
- Generación de código y matemáticas con buenos resultados en benchmarks de código (HumanEval+ 91,8 en BF16 del modelo base).
- Lectura de imágenes: el modelo base es multimodal, aunque `mlx-lm` no ejecuta los pesos de visión en esta build.
- Tool calling / function calling y uso en agentes, evaluado en BFCL v4 y AutomationBench.
- Capacidades multilingües con foco especial en coreano (KMMLU-Pro, KoBALT-700, HAE-RAE, CSAT).
- Cabeza MTP nativa para decodificación especulativa (no utilizada por `mlx-lm` actualmente).
- Decodificación por defecto recomendada: `--temp 0.6 --top-p 0.95` en modo thinking, `--temp 0.7 --top-p 0.80` en modo sin razonamiento.

## Casos de uso

- Ejecución local de un MoE de 35B en Apple Silicon de 48-64 GB: permite usar un modelo grande en un Mac sin GPU dedicada ni servidor, con un disco de ~30 GB y `mlx-lm`.
- Asistentes conversacionales con contexto muy largo: la ventana de 1M tokens permite mantener historiales extensos o documentos completos en una sola sesión sin trocear.
- Generación de código en local: HumanEval+ de 91,8 en BF16 del modelo base y soporte de modo thinking son adecuados para autocompletado y resolución de problemas en entornos de desarrollo que no quieren enviar código a la nube.
- Automatización con agentes y tool calling: BFCL v4 de 80,6 en BF16 respalda el encadenamiento de llamadas a herramientas y tareas de varios pasos, aunque con degradación tras la cuantización a 3 bits.
- Razonamiento matemático y de dominio: AIME 2026 85,6, MATH-500 84,3 y GPQA Diamond 84,6 en BF16, útiles para asistencia técnica con pasos intermedios.
- Aplicaciones centradas en coreano: KMMLU-Pro 71,4 y CSAT 315,5/352,5 en BF16 son competitivos dentro de su categoría, adecuados para traducción, asistencia educativa o atención al cliente en ese idioma.
- Desarrollo y pruebas de prototipos con MLX: sirve como referencia de cuantización de baja precisión para validar el flujo de `mlx-lm` con arquitecturas Qwen4.
- Evaluación offline de pipelines multimodales si se combina con otro runtime que sí cargue los pesos de visión (no soportado por `mlx-lm` según la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para esta cuantización de 3 bits; los únicos datos medidos para ella son las métricas de fidelidad frente al modelo base en BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 61,15 GB | 0,00795 | 95,99% | 0,00381 | 0,00854 | 0,00677 |
| MLX 6-bit | 47,98 GB | 0,00962 | 95,75% | 0,00479 | 0,01117 | 0,00853 |
| MLX 4-bit | 36,15 GB | 0,02062 | 93,71% | 0,00949 | 0,02629 | 0,01880 |
| **MLX 3-bit** | **29,56 GB** | **0,05132** | **90,31%** | **0,02356** | **0,06698** | **0,04729** |

El modelo base Pine-1 en BF16 publica además esta comparativa (porcentual, mayor es mejor; mismos prompts y decodificación greedy para todos):

| Benchmark | Pine-1 | Qwen4 | Solar 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|---:|
| AIME 2026 | 85,6 | 93,3 | 90,0 | 93,3 | **96,7** | 73,3 | 60,0 |
| GPQA Diamond | 84,6 | 85,1 | **86,9** | 80,3 | 79,8 | 78,3 | 61,1 |
| MATH-500 | 84,3 | 81,0 | 79,0 | 88,2 | **91,2** | 86,8 | 86,4 |
| HLE, text | 16,8 | 17,8 | **31,2** | 14,0 | 13,2 | 11,4 | 11,0 |
| MMLU-Pro | 82,6 | **84,6** | 82,7 | 80,4 | 80,1 | 79,2 | 74,8 |
| SuperGPQA | 61,8 | **66,5** | 59,8 | 59,8 | 58,2 | 53,4 | 49,7 |
| LiveCodeBench v6 | 58,9 | 56,6 | **71,4** | 55,4 | 57,7 | 59,4 | 41,7 |
| HumanEval+ | 91,8 | 91,8 | 94,5 | **95,1** | 91,5 | 89,6 | 90,2 |
| IFEval | 88,4 | 89,6 | **96,3** | 86,7 | 93,8 | 74,8 | 83,7 |
| IFBench | 47,7 | 45,9 | **86,9** | 81,1 | 77,3 | 48,0 | 48,0 |
| BFCL v4 | 80,6 | 77,8 | 75,4 | 65,1 | **82,1** | 78,6 | 80,6 |
| AutomationBench 1.0 | 41,7 | **46,7** | 13,3 | 1,7 | 10,0 | - | - |
| AutomationBench 1.5 | 53,3 | **82,2** | - | - | - | - | - |
| MMMU-Pro | 69,7 | **72,3** | - | - | - | - | - |
| CLIcK | 82,2 | 82,7 | **90,8** | 84,9 | 83,1 | 81,0 | 74,2 |
| KMMLU-Pro | 71,4 | 72,2 | **75,6** | 72,5 | 72,5 | 68,0 | 61,4 |
| KoBALT-700 | 60,1 | 60,1 | **65,4** | 58,9 | 53,0 | 48,9 | 36,1 |
| HAE-RAE 1.1 | 69,0 | 66,6 | 68,2 | **71,5** | 65,2 | 62,3 | - |
| 2027 CSAT (de 352,5) | 315,5 | 304,4 | **327,7** | 303,7 | 304,1 | 263,5 | 217,8 |

Las puntuaciones anteriores corresponden a Pine-1 en BF16, no a los archivos MLX. El propio autor señala que Pine-1 queda por detrás de Qwen4 en AIME, SuperGPQA y AutomationBench, y que Solar 4.5 lidera en 9 de 19 filas, mientras que Pine-1 no lidera ninguna.

## Requisitos de hardware

- Inferencia en Apple Silicon exclusivamente: `mlx` no funciona fuera del ecosistema Apple.
- Memoria unificada recomendada por el autor: 48 GB o más; el checkpoint ocupa 29,56 GB en disco, por lo que 32 GB queda muy justo con el sistema operativo y la caché KV.
- No cabe en GPU consumer NVIDIA: el formato es MLX, no GGUF ni safetensors de PyTorch.
- Requiere una versión de `mlx-lm` instalada desde el pull request 2140, ya que ninguna release publicada (máxima: 0.32.2) reconoce Qwen4.
- Decodificación de referencia: `mlx_lm.generate --model Xylolabs/Pine-1-MLX-3bit --temp 0.6 --top-p 0.95 --prompt "..."`.
- Almacenamiento: ~30 GB para el checkpoint más espacio adicional para caché KV cuando se exploita la ventana de 1M tokens, que puede crecer sustancialmente.
- Latencia y throughput: no disponibles.
- No se utilizan los pesos de visión ni la cabeza MTP en `mlx-lm`; el rendimiento de esos componentes no está caracterizado en esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-MLX-3bit | 35B (3B activos) | 1M | MLX, 3 bits | Apache-2.0 | Hugging Face |
| Pine-1-MLX-4bit | 35B (3B activos) | 1M | MLX, 4 bits (36,15 GB) | Apache-2.0 | Hugging Face |
| Pine-1 (BF16) | 35B (3B activos) | 1M | safetensors completo (~61 GB) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B (3B activos) | no disponible | Modelo base original | no disponible en esta ficha | Hugging Face |

Las cuantizaciones de mayor precisión del mismo autor reducen el error KL medio a la mitad (4-bit: 0,01880 frente a 0,04729 de 3-bit) a cambio de +6,6 GB de disco. Qwen4 supera a Pine-1 en los benchmarks de razonamiento y automatización según los datos del propio autor.

## Limitaciones y advertencias

- Degradación significativa de precisión: Top-1 frente a BF16 cae al 90,31% y el KL medio a 0,04729, más del doble que la variante de 4 bits. En tareas sensibles (matemáticas, agentes) esto puede traducirse en errores adicionales no cuantificados en los benchmarks del modelo base.
- Solo funciona en Apple Silicon con MLX; no hay rutas de despliegue en vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Requiere instalar `mlx-lm` desde un commit de un pull request no publicado en release, lo que supone riesgo de breaking changes y soporte no garantizado.
- `mlx-lm` no usa los pesos de visión ni la cabeza MTP: las capacidades multimodal y de decodificación especulativa no están disponibles en este runtime.
- La ventana de 1M tokens es nominal: no hay datos de rendimiento ni precisión a longitudes largas.
- Sesgos y alucinaciones: no disponibles; el autor publica gráficos de mezcla de idiomas en respuestas en coreano como problema identificado.
- Idiomas soportados no listados explícitamente; los datos se centran en coreano e inglés.
- Uso comercial permitido bajo Apache-2.0 (Copyright 2026 Jiyong Youn y Xylolabs Inc.); consultar `LICENSE` y `NOTICE`.
- La modelación de parámetros del repositorio está marcada como no verificada; no inferir tamaño ni VRAM directamente del conteo de parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Modelo base Pine-1: https://huggingface.co/Xylolabs/Pine-1
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-mlx-3bit/
- `mlx-lm` (repositorio): https://github.com/ml-explore/mlx-lm
- Pull request de soporte Qwen4 en `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2140
- BENCHMARKS.md de Pine-1: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Web de Xylolabs: https://xylolabs.com/en/
