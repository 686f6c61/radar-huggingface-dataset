# tablinum/Moon-Beam-2-8B-A1B

## Resumen

Moon-Beam 2 · 8B-A1B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por tablinum, con 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token. Está construido sobre Moon-Beam-8B-A1B mediante ajuste fino y añade un mecanismo de bucle (looped) junto con extensión de contexto mediante YaRN, alcanzando una ventana de 3.145.728 tokens (3M).

El modelo se orienta a tareas de razonamiento de largo alcance y memoria en conversaciones extensas. Su rasgo diferencial es el uso de un "session ledger" (registro de sesión) proporcionado por el arnés terrabeam: sin él, el modelo resuelve 8 de 100 tareas del benchmark Staircase en conversaciones de hasta 3M tokens; con el ledger, resuelve 77. Los pesos se publican en BF16 con código de bucle de referencia, y existe una versión GGUF para ejecución directa.

Su relevancia actual radica en que combina un tamaño relativamente pequeño (1B activos) con una ventana de contexto inusualmente grande y un enfoque explícito de "la memoria pertenece al arnés": el modelo lee bien en todas las longitudes, pero la recuperación de pasajes se delega en la infraestructura externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped), tipo bailing_hybrid; transformer híbrido con atención extendida por YaRN |
| Parametros totales | 8B |
| Parametros activos | ~1B |
| Longitud de contexto | 3.145.728 tokens (3M) |
| Tipos de cuantizacion | BF16 en pesos completos; build GGUF disponible en repo separado |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), GGUF (repo aparte) |

## Arquitectura y entrenamiento

Moon-Beam 2 es un transformer con arquitectura de mezcla de expertos (`bailing_hybrid` en el campo de arquitectura) que activa aproximadamente 1B de sus 8B parámetros por token. Sobre el modelo base Moon-Beam-8B-A1B, el autor aplica un ajuste fino que introduce un mecanismo de bucle: el pase por el modelo puede repetirse (`passes=2` en el código de referencia, `passes=1` desactiva el bucle), lo que permite un cómputo iterativo por token sin aumentar el número de parámetros. La extensión de contexto hasta 3.145.728 tokens se consigue mediante YaRN.

El modelo se entrenó en dos fases: un primer checkpoint (Checkpoint 1) antes del entrenamiento de contexto largo, y una segunda fase específica de long-context. La model card no detalla el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Sí documenta que el sistema completo depende de un arnés externo (terrabeam) que gestiona un session ledger: el modelo, dado el pasaje correcto, acierta 99 de 100 tareas de Staircase a cualquier longitud, pero localizar el pasaje corresponde al ledger.

## Capacidades

- Generación de texto en inglés con modo conversacional y plantilla de chat.
- Razonamiento matemático de competición (GSM8K, MATH-500, AIME, HMMT, IMO-AnswerBench).
- Razonamiento científico de nivel graduado (GPQA Diamond, Humanity's Last Exam).
- Procesamiento de contexto extremadamente largo (hasta 3M tokens) con recuperación asistida por ledger.
- Tareas de oficina complejas en conversaciones de 8K a 256K tokens (WorkBench).
- Modo de bucle iterativo (`passes`) para incrementar profundidad de razonamiento por token.
- Compatible con `AutoModelForCausalLM` y `trust_remote_code=True` (sin bucle).
- Muestreo recomendado: temperatura 1.0, top-p 0.95, top-k 20.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de conversaciones y expedientes largos: el modelo mantiene coherencia hasta 3M tokens, lo que permite procesar documentos completos o historiales extensos en una sola ventana con el ledger activo en terrabeam.
- Asistencia en tareas de oficina sobre corpus grandes: en WorkBench (432 tareas, 8K-256K tokens) pasa de 27,3% sin ledger a 89,6% con ledger, un escenario realista para automatización documental de empresa.
- Resolución de problemas matemáticos de competición: obtiene 98,01% en GSM8K-Platinum y 94,84% en GSM8K, útil para tutoría académica y generación de soluciones paso a paso.
- Evaluación de razonamiento científico: 60,86% en GPQA Diamond y 6,81% en Humanity's Last Exam con Checkpoint 1, adecuado para prototipos de investigación y benchmark interno.
- Investigación sobre arquitecturas MoE con bucle: los pesos BF16 y `loop_infer.py` permiten estudiar el efecto del número de pases sin reentrenar.
- Ajuste fino propio: al publicarse pesos completos en BF16 con licencia MIT, se puede hacer fine-tuning para dominios específicos (jurídico, técnico) partiendo de un backbone de ~1B activos.
- Despliegue en hardware modesto: con 1B parámetros activos y build GGUF, permite inferencia en máquinas con GPU de consumo o Apple Silicon mediante el instalador de terrabeam.

## Benchmarks y rendimiento

| Test | Moon-Beam 1 | Checkpoint 1 | Moon-Beam 2 |
|---|---:|---:|---:|
| GSM8K-Platinum | 98,10% | 97,77% | 98,01% |
| GSM8K | 95,53% | 95,38% | 94,84% |
| AA-LCR | 56% | 32% | 35% |
| MATH-500 | 86,00% | 87,40% | — |
| AIME 2024 | 72,08% | 75,42% | — |
| AIME 2026 | 60,83% | 64,17% | — |
| AIME 2025 | 55,00% | 60,00% | — |
| GPQA Diamond | 54,17% | 60,86% | — |
| HMMT Feb 2025 | 52,92% | 43,75% | — |
| HMMT Feb 2026 | 31,82% | 34,09% | — |
| IMO-AnswerBench | 18,75% | 32,00% | — |
| Humanity's Last Exam | 5,89% | 6,81% | — |

En Staircase (10 tareas por longitud, 8K a 3M tokens): Moon-Beam 2 solo resuelve 8 de 100 (2, 2, 1, 0, 1, 0, 0, 0, 1, 1 por banda de longitud); con el session ledger resuelve 77 de 100 (9, 10, 8, 10, 6, 9, 9, 6, 5, 5). Dado el pasaje correcto directamente, resuelve 99 de 100. En WorkBench, el ledger lleva al modelo de 27,3% a 89,6%.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos BF16 del repo suman 15,8 GB, por lo que la carga en BF16 requiere al menos ~16 GB de VRAM más overhead de contexto. Con build GGUF cuantizado la huella baja sensiblemente, aunque los tamaños concretos no aparecen en la información disponible.
- GPU recomendadas: GPU de 24 GB o más (RTX 4090, A5000, L40S) para BF16 con contexto moderado; A100/H100 para aprovechar la ventana de 3M tokens.
- Cabe en GPU de consumo: sí, mediante la build GGUF y el arnés terrabeam, que selecciona archivo y longitud de contexto según la máquina. En Apple Silicon también funciona vía terrabeam.
- Opciones de despliegue: terrabeam (recomendada, con ledger automático), transformers con `trust_remote_code=True` (sin bucle), `loop_infer.py` como implementación de referencia, y la build GGUF para llama.cpp. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. El autor advierte que `loop_infer.py` es lento y de generación greedy, solo apto como referencia.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la información disponible. Los únicos puntos de referencia internos son Moon-Beam 1 y Checkpoint 1 (versiones anteriores de la misma familia), cuyos resultados figuran en la tabla de benchmarks. No se dispone de datos de modelos comparables de otros desarrolladores con la misma combinación de tamaño (1B activos) y contexto (3M tokens).

## Limitaciones y advertencias

- El modelo depende en gran medida del arnés externo (session ledger de terrabeam): sin él, su rendimiento en tareas de contexto largo cae de 77/100 a 8/100 en Staircase.
- La decodificación greedy puede provocar bucles de repetición en razonamiento largo; se recomienda muestrear con temperatura 1.0, top-p 0.95 y top-k 20.
- Solo está entrenado en inglés; no se garantiza rendimiento en otros idiomas.
- La decodificación de contexto largo (hasta 3M tokens) implica costes de memoria y latencia muy elevados, no cuantificados en la información disponible.
- Riesgo de alucinación no evaluado explícitamente; los resultados en Humanity's Last Exam (6,81%) indican capacidad limitada en conocimiento factual avanzado fuera de entrenamiento.
- El modelo es un finetune de Moon-Beam-8B-A1B; hereda los sesgos y errores del modelo base, no documentados en la ficha.
- Licencia MIT permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de terrabeam (software del arnés) si se integra el ledger en producción.
- El repo no incluye soporte documentado para tool calling, visión ni audio; cualquier uso de ese tipo requeriría verificación adicional.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Versión GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
