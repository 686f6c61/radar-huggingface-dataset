# Xylolabs/Pine-1-MLX-6bit

## Resumen
Pine-1-MLX-6bit es la cuantizacion de 6 bits en formato MLX del modelo Pine-1, un modelo MoE de 35B de parametros totales y 3B activos desarrollado por Xylolabs (Xylolabs Inc., Corea del Sur). Pine-1 parte de Qwen4-35B-A3B y se ha entrenado especificamente para razonamiento, codigo y coreano, e incorpora entrada de imagenes, una ventana de contexto de 1 millon de tokens y una cabeza MTP (multi-token prediction) nativa.

El artefacto publicado aqui es una conversion para Apple Silicon en 6 bits que ocupa 47,98 GB en el repositorio. Mantiene las ponderaciones de vision en BF16 (`model-vision.safetensors`) y la cabeza MTP en 8 bits (`model-mtp.safetensors`), aunque la libreria `mlx-lm` solo ejecuta texto y no utiliza ninguna de las dos.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con contexto de 1M y capacidades de razonamiento y coreano en hardware Apple Silicon con memoria unificada de 64 GB o mas, con una perdida de fidelidad medida muy baja frente a BF16 (KL medio de 0,00853 en 6 bits frente a 0,00677 en 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con cabeza MTP nativa; base Qwen4-35B-A3B |
| Parametros totales | 35B (35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 6 bits (este repo); existen variantes MLX en 8bit, 4bit y 3bit |
| Idiomas soportados | Coreano e ingles destacados; idiomas exactos no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`mlx`, `safetensors`) |
| Tamano del repo | 47,98 GB |
| Modelo base | Xylolabs/Pine-1 (BF16); relacion: quantized |
| Libreria | mlx |
| Recuento de parametros | No verificado (alcance del recuento no confirmado) |

## Arquitectura y entrenamiento
Pine-1 es un modelo de arquitectura Transformer con capas de mezcla de expertos (MoE), derivado de Qwen4-35B-A3B. Activa 3B parametros por token sobre un total de 35B, lo que permite un compromiso entre calidad y coste computacional. Incorpora una cabeza MTP (multi-token prediction) para decodificacion especulativa, lo que acelera la generacion al predecir varios tokens por paso.

Fue entrenado por Xylolabs a partir de Qwen4-35B-A3B con ajuste especifico para razonamiento, codigo y coreano, anadiendo un modulo de vision que le permite leer imagenes. El detalle de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta disponible en la informacion proporcionada.

La cuantizacion a 6 bits para MLX se evalua frente a BF16 en WikiText-2, chat y particiones reservadas, con un KL medio de 0,00853 y una concordancia Top-1 del 95,75%.

## Capacidades
- Generacion de texto multilingue con enfasis en coreano e ingles.
- Razonamiento avanzado con modo thinking configurable (`reasoning_effort`: `low`, `high`, `xhigh`) y control de activacion (`enable_thinking`).
- Generacion de codigo (evaluada en LiveCodeBench v6 y HumanEval+).
- Lectura de imagenes: el repo incluye pesos de vision en BF16 (`model-vision.safetensors`), aunque `mlx-lm` no los ejecuta.
- Contexto de 1M tokens, apto para documentos y conversaciones extensas.
- Capacidades de resolucion de matematicas (MATH-500, AIME, HMMT).
- Soporte de instrucciones y agentes: AutomationBench (1.0, 1.5) y BFCL (function calling).
- Decodificacion especulativa mediante cabeza MTP nativa.
- Respuestas diarias en coreano con baja mezcla de idiomas (0 de 200 en el analisis reportado, frente a 151 de 200 en Qwen4).

## Casos de uso
- Atencion al cliente en coreano: el modelo mantiene conversaciones multi-turno con hasta 1M tokens de contexto y una mezcla de idiomas muy baja (0 de 200 respuestas contaminadas con chino en la evaluacion), lo que reduce las respuestas ambigueas en produccion.
- Agentes con function calling: su puntuacion de 80,6% en BFCL y 41,7%/53,3% en AutomationBench lo hace util en pipelines de agentes que llaman APIs, aunque conviene validar el dominio concreto.
- Asistentes de codigo en produccion: 58,9 en LiveCodeBench v6 y 91,8 en HumanEval+ permiten integrarlo en autocompletado o revision de codigo, con cuantizacion 6 bits para reducir huella.
- Procesamiento de documentos largos: con 1M de tokens de contexto puede resumir o consultar manuales, expedientes o corpus extensos sin fragmentacion agresiva.
- Analisis de imagenes (vision): el artefacto incluye pesos de vision, adecuado para tareas de comprension imagen-texto en entornos Apple Silicon si se usa un runtime que los soporte.
- Tutoria o evaluacion de razonamiento matematico: MATH-500 de 84,3 y AIME 26 de 85,6 lo hacen competitivo para generar y explicar soluciones paso a paso.
- Clasificacion y analisis de examenes en coreano: obtiene 315,5/352,5 en las preguntas de texto del CSAT 2027, por encima de Qwen4 (304,4).
- Despliegue local en Mac: al ejecutarse con `mlx-lm` en memoria unificada de 64 GB o mas, sirve como asistente privado sin salida a la nube.

## Benchmarks y rendimiento

Cuantizacion MLX frente a BF16 (mlx-lm nativo):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,00795 | 95,99% | 0,00381 | 0,00854 | 0,00677 | 7/7 |
| **MLX-6bit** | 47,98 GB | 0,00962 | 95,75% | 0,00480 | 0,01117 | 0,00853 | 7/7 |
| MLX-4bit | 36,15 GB | 0,02062 | 93,71% | 0,01016 | 0,02629 | 0,01902 | 7/7 |
| MLX-3bit | 29,56 GB | 0,05132 | 90,31% | 0,02462 | 0,06698 | 0,04764 | 7/7 |

Benchmarks de Pine-1 en BF16 (no de los ficheros MLX), modo greedy, MTP desactivado:

| Benchmark (%) | Pine-1 | Qwen4-35B | Solar 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|-|-:|-:|-:|-:|-:|-:|-:|
| AIME 26 / GPQA | 85,6/84,6 | 93,3/85,1 | 90,0/86,9 | 93,3/80,3 | … | 73,3/78,3 | 60,0/61,1 |
| MATH-500 / HLE | 84,3/16,8 | 81,0/17,8 | 79,0/31,2† | 88,2/14,0† | … | 86,8/11,4 | 86,4/11,0 |
| MMLU-Pro / SuperGPQA | 82,6/61,8 | 84,6/66,5 | 82,7/59,8 | 80,4/59,8 | 78,9/58,8 | 79,2/53,4 | 74,8/49,7 |
| LCB v6 / HumanEval+ | 58,9/91,8 | 56,6/91,8 | 71,4/94,5 | 55,4/95,1† | … | 59,4/89,6 | 41,7/90,2 |
| IFEval EN / IFBench | 88,4/47,7 | 89,6/45,9 | 96,3/86,9 | 86,7/81,1 | … | 74,8/48,0 | 83,7/48,0 |
| CLIcK / KMMLU-Pro | 82,2/71,4 | 82,7/72,2 | 90,8/75,6 | 84,9/72,5 | … | 81,0/68,0 | 74,2/61,4 |
| KoBALT / HAE-RAE | 60,1/69,0 | 60,1/66,6 | 65,4/68,2 | 58,9/71,5 | … | 48,9/62,3 | 36,1/- |
| AutomationBench 1.0 / BFCL | 41,7/80,6 | 46,7/77,8 | 13,3/75,4† | 1,7/65,1† | 10,0/… | -/78,6 | -/80,6 |
| AutomationBench 1.5 / MMMU-Pro | 53,3/69,7 | 82,2/72,3 | - | - | - | - | - |

CSAT 2027, preguntas de texto (/352,5): Solar 327,7; Pine-1 315,5; Qwen4 304,4; Mi:dm 303,7; EXAONE 263,5; Kanana 217,8. † limite inferior. … pendiente.

## Requisitos de hardware
- Memoria unificada recomendada en Apple Silicon: 64 GB o mas para la variante de 6 bits (47,98 GB de pesos).
- Variantes disponibles con menor huella: MLX-4bit (36,15 GB) y MLX-3bit (29,56 GB), a cambio de mayor KL.
- Compatible con equipos Apple Silicon (M-series) mediante `mlx` y `mlx-lm`; no esta pensado para GPU NVIDIA en este formato.
- El repositorio incluye vision en BF16 y MTP en 8 bits, que anaden consumo si el runtime los carga.
- Despliegue: `mlx-lm` (instalacion desde la PR 2140, ya que la version estable 0.32.2 no conoce Qwen4) con los comandos `mlx_lm.generate`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan indicadas para este formato MLX.
- Rendimiento y latencia estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pine-1-MLX-6bit (este) | 35B-A3B MoE | 1M | Apache-2.0 | Variante MLX 6-bit, 47,98 GB; base coreana, vision y MTP |
| Pine-1 (BF16) | 35B-A3B MoE | 1M | Apache-2.0 | Modelo original sin cuantizar; rendimiento de referencia |
| Qwen4-35B-A3B | 35B-A3B MoE | no disponible | no disponible | Base de Pine-1; mejor en AIME, HMMT, SuperGPQA, MMMU-Pro y AutomationBench; Pine-1 lidera MATH-500 por 3 puntos |
| Solar 4.5 | no disponible | no disponible | no disponible | Fuerte en IFBench (86,9) y LiveCodeBench (71,4); menor en AutomationBench |

## Limitaciones y advertencias
- Requiere instalar `mlx-lm` desde una pull request concreta (PR 2140); las versiones estables no soportan Qwen4 y el modelo no arrancara sin ese paso.
- `mlx-lm` ejecuta solo texto: la vision (BF16) y la cabeza MTP (8-bit) presentes en el repo no se usan de forma nativa, por lo que las capacidades multimodales y de decodificacion especulativa quedan inutilizadas.
- Los benchmarks publicados corresponden a Pine-1 en BF16, no a los ficheros cuantizados; la variante 6-bit introduce una degradacion medida (KL medio 0,00853 frente a 0,00677 en 8-bit).
- Restricciones de hardware: 47,98 GB de pesos exigen al menos 64 GB de memoria unificada; en equipos con menos memoria sera necesario bajar a 4-bit o 3-bit.
- Flaquezas frente a Qwen4 en varios benchmarks: AIME (85,6 vs 93,3), SuperGPQA (61,8 vs 66,5), MMMU-Pro (69,7 vs 72,3) y especialmente AutomationBench 1.5 (53,3 vs 82,2).
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos de sesgo; la mezcla de idiomas se ha medido solo en coreano y en una muestra de 200 respuestas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` por condiciones de atribucion.
- Idiomas exactamente soportados no disponibles; el enfoque declarado es coreano e ingles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Base original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Benchmarks del proyecto: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- PR de `mlx-lm` para Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Web del autor: https://xylolabs.com/en/
