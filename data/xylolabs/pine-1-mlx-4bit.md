# Xylolabs/Pine-1-MLX-4bit

## Resumen

Pine-1-MLX-4bit es la version cuantizada a 4 bits en formato MLX de Pine-1, un modelo de lenguaje de tipo Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos (35B-A3B) desarrollado por Xylolabs. El modelo se entrena a partir de Qwen4-35B-A3B y esta optimizado para razonamiento, generacion de codigo y coreano, con capacidad nativa de lectura de imagenes, una ventana de contexto de 1 millon de tokens y una cabeza MTP (multi-token prediction) integrada.

Esta variante concreta es un build para Apple Silicon que ocupa 36,15 GB en disco y esta pensada para ejecutarse en memoria unificada mediante `mlx-lm`. El repositorio incorpora ademas los pesos de vision en BF16 (`model-vision.safetensors`) y la cabeza MTP en 8 bits (`model-mtp.safetensors`), aunque `mlx-lm` solo ejecuta texto y no utiliza ninguno de los dos.

Su relevancia radica en que permite desplegar localmente en hardware Apple un modelo MoE de 35B con contexto de 1M y calidad cercana a la version BF16 (93,71 % de coincidencia top-1 y KL medio de 0,01902 frente a la referencia), ademas de ofrecer una familia completa de cuantizaciones de 3, 4, 6 y 8 bits para ajustar el compromiso entre huella de memoria y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con cabeza MTP nativa y torre de vision |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4-bit MLX (esta variante); familia disponible en 3, 4, 6 y 8 bits MLX |
| Idiomas soportados | Coreano (foco de entrenamiento) e ingles; el resto no disponible de forma explicita |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit, 36,15 GB), vision en BF16 y MTP en 8 bits |

## Arquitectura y entrenamiento

Pine-1 sigue una arquitectura de transformer con capas de tipo Mixture of Experts: 35.000 millones de parametros totales de los que 3.000 millones se activan por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso de tamano equivalente. El modelo parte de Qwen4-35B-A3B y se somete a un proceso de entrenamiento adicional por parte de Xylolabs orientado a tres ejes: razonamiento, codigo y conocimiento del coreano. Incluye una cabeza MTP (multi-token prediction) nativa, orientada a acelerar la decodificacion especulativa, y una torre de vision que le permite procesar imagenes.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Si documenta, en cambio, el comportamiento multilingue: en una evaluacion de 200 respuestas cotidianas en coreano, Pine-1, Solar y Kanana produjeron 0 respuestas con caracteres chinos, Mi:dm 3 y Qwen4 151, lo que indica una reduccion sustancial de la mezcla de idiomas respecto al modelo base. En esta variante MLX-4bit los pesos de texto se cuantizan a 4 bits, mientras que la vision se mantiene en BF16 y la cabeza MTP en 8 bits.

## Capacidades

- Generacion de texto conversacional en formato chat multi-turno.
- Razonamiento avanzado con modo thinking configurable: `reasoning_effort` admite los valores `low`, `high` y `xhigh`, y existe ademas la opcion `enable_thinking: false` para desactivarlo.
- Generacion de codigo, con resultados destacados en HumanEval+ (91,8) y LiveCodeBench v6 (58,9).
- Matematicas, con 84,3 en MATH-500, 85,6 en AIME 26 y 84,6 en GPQA.
- Capacidad de vision: el modelo lee imagenes, aunque los pesos de vision se distribuyen en un archivo separado y no los carga `mlx-lm`.
- Dominio del coreano, con resultados en KMMLU-Pro, CLIcK, KoBALT, HAE-RAE y las pruebas de texto del CSAT 2027.
- Tool calling y uso de agentes, medido via AutomationBench 1.0/1.5 y BFCL.
- Cabeza MTP nativa para decodificacion especulativa, desactivada por defecto en los benchmarks publicados.
- Contexto de hasta 1 millon de tokens para tareas de contexto largo.

## Casos de uso

- Despliegue local en Mac con Apple Silicon: la cuantizacion 4-bit de 36,15 GB permite ejecutar el modelo en equipos con 48 GB o mas de memoria unificada mediante `mlx-lm`, evitando el coste de una GPU dedicada y manteniendo el 93,71 % de coincidencia top-1 con la version BF16.
- Asistentes conversacionales en coreano: el modelo prioriza el idioma coreano y reduce la mezcla de caracteres chinos respecto a Qwen4, lo que lo hace adecuado para atencion al cliente o asistentes en ese idioma dentro de entornos con requisitos de privacidad.
- Analisis de documentos largos: con 1M de tokens de contexto puede procesar contratos, codigos fuente extensos o informes completos en una sola pasada sin fragmentacion.
- Generacion y revision de codigo: sus resultados en HumanEval+ y LiveCodeBench v6 lo hacen util en pipelines de desarrollo, con soporte de tool calling para integrarse en agentes o flujos de CI.
- Agentes con llamada a herramientas: AutomationBench 1.0 (41,7) y BFCL (80,6) indican que puede gestionar flujos de agentes multi-paso, aunque el modelo base lo supera en AutomationBench 1.5 (82,2 frente a 53,3).
- Razonamiento matematico asistido: el modo thinking con `reasoning_effort` configurable permite ajustar el esfuerzo de razonamiento para problemas de MATH-500 o competiciones matematicas.
- Procesamiento de imagenes: los pesos de vision en BF16 permiten extraer informacion de graficos, capturas o diagramas, aunque requiere un runtime distinto de `mlx-lm` para cargarlos.

## Benchmarks y rendimiento

Los siguientes resultados corresponden a Pine-1 en BF16, no a esta cuantizacion MLX-4bit, con decodificacion greedy y MTP desactivado.

| Benchmark (%) | Pine-1 | Qwen4-35B | Solar 4.5 | Mi:dm 3.0 | EXAONE-4.5 | Kanana-2 Think |
|-|-:|-:|-:|-:|-:|-:|
| AIME 26 / GPQA | 85,6 / 84,6 | 93,3 / 85,1 | 90,0 / 86,9 | 93,3 / 80,3 | 73,3 / 78,3 | 60,0 / 61,1 |
| MATH-500 / HLE | 84,3 / 16,8 | 81,0 / 17,8 | 79,0 / 31,2 | 88,2 / 14,0 | 86,8 / 11,4 | 86,4 / 11,0 |
| MMLU-Pro / SuperGPQA | 82,6 / 61,8 | 84,6 / 66,5 | 82,7 / 59,8 | 80,4 / 59,8 | 79,2 / 53,4 | 74,8 / 49,7 |
| LCB v6 / HumanEval+ | 58,9 / 91,8 | 56,6 / 91,8 | 71,4 / 94,5 | 55,4 / 95,1 | 59,4 / 89,6 | 41,7 / 90,2 |
| IFEval EN / IFBench | 88,4 / 47,7 | 89,6 / 45,9 | 96,3 / 86,9 | 86,7 / 81,1 | 74,8 / 48,0 | 83,7 / 48,0 |
| CLIcK / KMMLU-Pro | 82,2 / 71,4 | 82,7 / 72,2 | 90,8 / 75,6 | 84,9 / 72,5 | 81,0 / 68,0 | 74,2 / 61,4 |
| KoBALT / HAE-RAE | 60,1 / 69,0 | 60,1 / 66,6 | 65,4 / 68,2 | 58,9 / 71,5 | 48,9 / 62,3 | 36,1 / - |
| AutomationBench 1.0 / BFCL | 41,7 / 80,6 | 46,7 / 77,8 | 13,3 / 75,4 | 1,7 / 65,1 | - / 78,6 | - / 80,6 |
| AutomationBench 1.5 / MMMU-Pro | 53,3 / 69,7 | 82,2 / 72,3 | - | - | - | - |

En el CSAT 2027 (preguntas de texto, sobre 352,5 puntos): Solar 327,7, Pine-1 315,5, Qwen4 304,4, Mi:dm 303,7, EXAONE 263,5 y Kanana 217,8. Raon-1 aparece pendiente en varios benchmarks.

Fidelidad de la cuantizacion frente a BF16 en `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,00795 | 95,99 % | 0,00381 | 0,00854 | 0,00677 | 7/7 |
| MLX-6bit | 47,98 GB | 0,00962 | 95,75 % | 0,00480 | 0,01117 | 0,00853 | 7/7 |
| MLX-4bit | 36,15 GB | 0,02062 | 93,71 % | 0,01016 | 0,02629 | 0,01902 | 7/7 |
| MLX-3bit | 29,56 GB | 0,05132 | 90,31 % | 0,02462 | 0,06698 | 0,04764 | 7/7 |

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas en Apple Silicon.
- Huella en disco de esta variante: 36,15 GB (suma de pesos de texto, vision y MTP).
- GPU apropiadas: hardware Apple Silicon con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA, donde harian falta conversiones a otros formatos.
- No cabe en GPUs consumer de VRAM dedicada convencionales (24 GB o menos); el modelo requiere al menos 36 GB de espacio solo para los pesos.
- Runtime: `mlx-lm`, concretamente el pull request 2140, ya que ninguna release publicada (la mas reciente, 0.32.2) reconoce Qwen4. Instalacion indicada por el autor: `pip install "mlx-lm @ git+https://github.com/ml-explore/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17"`.
- Modos de ejecucion documentados: thinking con `--chat-template-config '{"reasoning_effort":"low"}'` a temperatura 0,6 y top-p 0,95; thinking desactivado con `--chat-template-config '{"enable_thinking":false}'` a temperatura 0,7 y top-p 0,80.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-MLX-4bit | 35B totales / 3B activos | 1M | Apache-2.0 | Version 4-bit de Pine-1; 93,71 % top-1 respecto a BF16 | Hugging Face (MLX) |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Mejor en AIME 26, SuperGPQA, MMMU-Pro y AutomationBench; Pine-1 gana en MATH-500 y BFCL | Hugging Face |
| Solar 4.5 | no disponible | no disponible | no disponible | Lidera en IFBench, LiveCodeBench, CLIcK y CSAT 2027 | no disponible |
| Mi:dm 3.0 | no disponible | no disponible | no disponible | Mejor en MATH-500 y HumanEval+; peor en AutomationBench | no disponible |

La comparativa directa se establece con Qwen4-35B-A3B, el modelo base del que parte Pine-1 y que comparte arquitectura y parametros. En limites iguales, Pine-1 supera a Qwen4 en MATH-500 por 3 puntos y en BFCL (80,6 frente a 77,8), va por detras en AIME 26, HMMT, SuperGPQA, MMMU-Pro y especialmente en AutomationBench, y el resto de pruebas, CSAT incluido, queda dentro de 4 puntos de diferencia. Solar 4.5 destaca en IFBench y LiveCodeBench.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible respecto a BF16: KL medio de 0,01902 frente a 0,00677 de la cuantizacion de 8 bits y 93,71 % de coincidencia top-1 frente a 95,99 %.
- Los benchmarks publicados corresponden a Pine-1 en BF16, no a esta cuantizacion; los numeros no deben extrapolarse sin matiz.
- `mlx-lm` solo ejecuta texto y no carga los pesos de vision ni la cabeza MTP; el uso de imagenes o de decodificacion especulativa requiere otros runtimes o configuraciones.
- Requiere una version de `mlx-lm` instalada desde un pull request, no una release estable, lo que complica el despliegue en produccion.
- Hardware: exige Apple Silicon con al menos 48 GB de memoria unificada recomendada; no es un formato portable a GPU NVIDIA sin conversion.
- Comportamiento multilingue: el foco es coreano e ingles; no hay datos publicados sobre calidad en castellano ni otros idiomas.
- Sesgos y riesgo de alucinacion: la model card no documenta auditorias de sesgo; como modelo de lenguaje puede generar contenido incorrecto, especialmente en HLE (16,8) y SuperGPQA (61,8).
- Rendimiento inferior al modelo base en tareas de agentes complejos, con AutomationBench 1.5 de 53,3 frente a 82,2 de Qwen4.
- Licencia Apache-2.0, Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.: permite uso comercial con atribucion y aviso de cambios, pero deben respetarse `LICENSE` y `NOTICE`.
- El repositorio es reciente (creado el 22 de diciembre de 2026) y tiene muy poca traccion: 85 descargas y 0 likes, por lo que el ecosistema de herramientas y la comunidad son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Benchmarks detallados: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Pull request de mlx-lm con soporte para Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Sitio del autor: https://xylolabs.com/en/
