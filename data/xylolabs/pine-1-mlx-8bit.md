# Xylolabs/Pine-1-MLX-8bit

## Resumen

Pine-1-MLX-8bit es la build cuantizada a 8 bits en formato MLX de Pine-1, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 35B parámetros totales y 3B activos desarrollado por Xylolabs a partir de Qwen4-35B-A3B. Está orientada a ejecución en Apple Silicon mediante la librería `mlx-lm`, con un tamaño de repositorio de 61,15 GB: los pesos de texto van en 8 bits, mientras que los pesos de visión se mantienen en BF16 (`model-vision.safetensors`) y la cabeza MTP en 8 bits (`model-mtp.safetensors`).

El modelo cubre razonamiento, generación de código y coreano, con lectura de imágenes, ventana de contexto de 1M tokens y cabeza MTP nativa. Su relevancia actual radica en que permite ejecutar un MoE de 35B con contexto de un millón de tokens en un Mac con memoria unificada de 96 GB o más, con una degradación mínima respecto al BF16 nativo (KL medio de 0,00677 y 95,99 % de acuerdo Top-1 en WikiText-2, chat y held-out).

Conviene señalar que los benchmarks publicados en la model card corresponden a Pine-1 en BF16, no a estos ficheros MLX 8-bit, y que `mlx-lm` en su versión estable (0.32.2) no soporta todavía arquitectura Qwen4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer Mixture-of-Experts) basada en Qwen4-35B-A3B, con cabeza MTP y torre de visión |
| Parámetros totales | 35B (35B-A3B) |
| Parámetros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 8-bit (MLX); el repo también publica builds 6-bit, 4-bit y 3-bit |
| Idiomas soportados | Coreano, inglés y chino (según benchmarks KMMLU-Pro, CLIcK, KoBALT-700 y HAE-RAE); lista oficial de idiomas no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX; `model-vision.safetensors` en BF16, `model-mtp.safetensors` en 8-bit) |

## Arquitectura y entrenamiento

Pine-1 es un modelo MoE derivado de Qwen4-35B-A3B: de los 35B parámetros totales, solo 3B se activan por token, lo que reduce el coste computacional por paso frente a un denso de tamaño comparable. Incorpora una cabeza MTP (multi-token prediction) nativa, que permite decodificación especulativa, y una torre de visión con la que atiende entradas de imagen. La ventana de contexto alcanza 1M tokens.

El entrenamiento parte de los pesos de Qwen4-35B-A3B y se orienta a razonamiento, código y coreano. No se ha detallado en la información disponible el volumen de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El proceso de cuantización a 8 bits en MLX se valida frente al BF16 con mediciones de divergencia KL y acuerdo Top-1 en WikiText-2, chat y conjuntos held-out.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento avanzado, con modo thinking configurable por `reasoning_effort` (valores `low`, `high` y `xhigh`) y modo thinking desactivado mediante `enable_thinking: false`.
- Generación de código (HumanEval+ 91,8; LiveCodeBench v6 58,9 en BF16).
- Matemáticas (AIME 2026 85,6; MATH-500 84,3; GPQA Diamond 84,6 en BF16).
- Capacidades de visión: lectura de imágenes (MMMU-Pro 69,7 en BF16), aunque `mlx-lm` solo ejecuta texto y no carga los pesos de visión.
- Tool calling y function calling (BFCL v4 80,6 en BF16).
- Razonamiento agéntico multi-paso y automatización (AutomationBench 1.0 41,7; AutomationBench 1.5 53,3 en BF16).
- Multilingüismo centrado en coreano, inglés y chino, con benchmarks específicos de coreano (CLIcK 82,2; KMMLU-Pro 71,4; KoBALT-700 60,1; HAE-RAE 1.1 69,0).
- Cabeza MTP nativa para decodificación especulativa (no usada por `mlx-lm`).

## Casos de uso

- Ejecución local en Apple Silicon: un equipo con 96 GB o más de memoria unificada puede cargar los 61,15 GB de pesos en 8 bits y servir el modelo con `mlx-lm` sin GPU dedicada, útil para prototipado offline en desarrollo.
- Atención al cliente en coreano: las pruebas de CSAT muestran una ventaja de 11,1 puntos sobre Qwen4, y el contexto de 1M tokens permite mantener conversaciones con historial extenso sin truncar.
- Asistente de código en flujos CI/CD: HumanEval+ de 91,8 y BFCL v4 de 80,6 lo hacen apto para generación de parches, llamada a herramientas y validación automática en pipelines de integración.
- Análisis de documentos y código con contexto masivo: la ventana de 1M tokens permite indexar repositorios completos o contratos extensos en una sola pasada sin fragmentación en RAG.
- Automatización de tareas agénticas: los resultados de AutomationBench (41,7 y 53,3) lo sitúan como candidato para flujos multi-paso con tools, aunque por debajo de Qwen4.
- Evaluación académica y tutoría en coreano: el resultado de 315,5 sobre 352,5 en el examen CSAT 2027 y los benchmarks KMMLU-Pro lo hacen utilizable en preparación de exámenes coreanos.
- Razonamiento matemático y científico: AIME 2026 de 85,6 y GPQA Diamond de 84,6 permiten usarlo como asistente de resolución de problemas complejos con chain-of-thought, ajustando `reasoning_effort` a `high` o `xhigh`.

## Benchmarks y rendimiento

Resultados de Pine-1 en BF16 (no de los ficheros MLX 8-bit), en porcentaje, mayor es mejor:

| Benchmark | Pine-1 | Qwen4 | Solar Mini 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|---:|
| AIME 2026 | 85,6 | 93,3 | 90,0 | 93,3 | 96,7 | 73,3 | 60,0 |
| GPQA Diamond | 84,6 | 85,1 | 86,9 | 80,3 | 79,8 | 78,3 | 61,1 |
| MATH-500 | 84,3 | 81,0 | 79,0 | 88,2 | 91,2 | 86,8 | 86,4 |
| HLE (texto) | 16,8 | 17,8 | 31,2 | 14,0 | 13,2 | 11,4 | 11,0 |
| MMLU-Pro | 82,6 | 84,6 | 82,7 | 80,4 | 80,1 | 79,2 | 74,8 |
| SuperGPQA | 61,8 | 66,5 | 59,8 | 59,8 | 58,2 | 53,4 | 49,7 |
| LiveCodeBench v6 | 58,9 | 56,6 | 71,4 | 55,4 | 57,7 | 59,4 | 41,7 |
| HumanEval+ | 91,8 | 91,8 | 94,5 | 95,1 | 91,5 | 89,6 | 90,2 |
| IFEval | 88,4 | 89,6 | 96,3 | 86,7 | 93,8 | 74,8 | 83,7 |
| BFCL v4 | 80,6 | 77,8 | 75,4 | 65,1 | 82,1 | 78,6 | 80,6 |
| AutomationBench 1.0 | 41,7 | 46,7 | 13,3 | 1,7 | 10,0 | - | - |
| AutomationBench 1.5 | 53,3 | 82,2 | - | - | - | - | - |
| MMMU-Pro | 69,7 | 72,3 | - | - | - | - | - |
| CLIcK | 82,2 | 82,7 | 90,8 | 84,9 | 83,1 | 81,0 | 74,2 |
| KMMLU-Pro | 71,4 | 72,2 | 75,6 | 72,5 | 72,5 | 68,0 | 61,4 |
| KoBALT-700 | 60,1 | 60,1 | 65,4 | 58,9 | 53,0 | 48,9 | 36,1 |
| HAE-RAE 1.1 | 69,0 | 66,6 | 68,2 | 71,5 | 65,2 | 62,3 | - |
| 2027 CSAT (sobre 352,5) | 315,5 | 304,4 | 327,7 | 303,7 | 304,1 | 263,5 | 217,8 |

Precisión de la cuantización en MLX respecto al BF16 nativo (la build 8-bit es ésta):

| Quant | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | KL medio |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 61,15 GB | 0,00795 | 95,99 % | 0,00381 | 0,00854 | 0,00677 |
| MLX 6-bit | 47,98 GB | 0,00962 | 95,75 % | 0,00479 | 0,01117 | 0,00853 |
| MLX 4-bit | 36,15 GB | 0,02062 | 93,71 % | 0,00949 | 0,02629 | 0,01880 |
| MLX 3-bit | 29,56 GB | 0,05132 | 90,31 % | 0,02356 | 0,06698 | 0,04729 |

## Requisitos de hardware

- Memoria unificada recomendada: 96 GB o más en Apple Silicon (tamaño de pesos de 61,15 GB; no se especifican cifras de VRAM porque no aplica en MLX).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no se indica compatibilidad con NVIDIA/CUDA para este formato.
- No cabe en GPU de consumo convencional con VRAM limitada (RTX 4090 de 24 GB, por ejemplo); se requiere una build mucho más agresiva de cuantización o hardware de memoria unificada amplia.
- Despliegue: `mlx-lm` desde el PR 2140 (commit 7b35ab57159442082a64f0a8282ea61b4940cd17), porque ningún release estable (0.32.2) reconoce Qwen4 todavía.
- `mlx-lm` solo ejecuta texto: no carga `model-vision.safetensors` ni `model-mtp.safetensors`, por lo que las capacidades de visión y MTP quedan fuera del flujo estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pine-1-MLX-8bit | 35B-A3B MoE | 1M | Apache-2.0 | Build MLX 8-bit de Pine-1; solo texto en `mlx-lm` |
| Qwen4-35B-A3B | 35B-A3B MoE | no disponible | no disponible | Base sobre la que se entrena Pine-1; Pine-1 queda por detrás en AIME, SuperGPQA y AutomationBench |
| Solar Mini 4.5 | no disponible | no disponible | no disponible | Lidera en 9 de 19 benchmarks del cuadro comparativo |
| Mi:dm 3.0 | no disponible | no disponible | no disponible | Mejor en HumanEval+ (95,1) y HAE-RAE (71,5) |
| Raon-1 | no disponible | no disponible | no disponible | Mejor en AIME 2026 (96,7), MATH-500 (91,2) y BFCL v4 (82,1) |
| EXAONE-4.5 | no disponible | no disponible | no disponible | Mejor en LiveCodeBench v6 entre los comparados (59,4) |
| Kanana-2 Think | no disponible | no disponible | no disponible | El más rezagado en la mayoría de filas |

## Limitaciones y advertencias

- Los benchmarks de la model card son de Pine-1 en BF16, no de esta build MLX 8-bit; debe asumirse una degradación pequeña pero real (KL medio 0,00677, Top-1 95,99 %).
- `mlx-lm` solo ejecuta texto: visión y cabeza MTP no están disponibles en el flujo estándar, pese a que el repo contiene los pesos.
- Es necesario instalar `mlx-lm` desde el PR 2140; las versiones publicadas en PyPI no conocen la arquitectura Qwen4.
- Requiere memoria unificada de 96 GB o más en Apple Silicon, lo que excluye la mayoría de portátiles y todas las GPU consumer con VRAM de 24 GB o inferior.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no cuantificado; el rendimiento en HLE (16,8) y SuperGPQA (61,8) indica margen de mejora en razonamiento profundo.
- Limitaciones de idioma: fuerte foco en coreano, inglés y chino; no se declara soporte explícito de español ni de otras lenguas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio.
- En tareas agénticas (AutomationBench 1.5, 53,3 frente a 82,2 de Qwen4) el modelo queda claramente por detrás; no recomendado como agente autónomo sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Builds MLX 6-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Builds MLX 4-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Builds MLX 3-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark completo: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- PR 2140 de `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2140
- Guía de ejecución: https://modelzoo.xylolabs.com/m/pine-1-mlx-8bit/
- Web de Xylolabs: https://xylolabs.com/en/
