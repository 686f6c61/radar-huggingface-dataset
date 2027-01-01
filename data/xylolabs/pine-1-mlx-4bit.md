# Xylolabs/Pine-1-MLX-4bit

## Resumen

Pine-1-MLX-4bit es la cuantización a 4 bits en formato MLX del modelo Pine-1, un transformer de tipo Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, desarrollado por Xylolabs a partir de Qwen4-35B-A3B. El modelo está orientado a razonamiento, generación de código y coreano, admite entrada de imágenes, dispone de una ventana de contexto nativa de 1M tokens y un cabezal MTP (multi-token prediction) propio.

La relevancia de esta publicación concreta radica en que es la variante cuantizada para Apple Silicon: el repositorio ocupa 36,15 GB en pesos de 4 bits, frente a los 61,15 GB de la versión de 8 bits y el peso en BF16 del modelo original. La model card reporta una fidelidad de 93,71% en Top-1 y una divergencia media KL de 0,01880 respecto a Pine-1 en BF16, lo que la sitúa como opción razonable para equipos con memoria unificada de 48 GB o más.

El repositorio se publicó el 22 de diciembre de 2026, acumula 187 descargas y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabezal MTP y codificador de visión (tags: `qwen4_moe`, `qwen4`) |
| Parametros totales | 35B (35.000 millones, nomenclatura 35B-A3B; alcance del recuento sin verificar) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4-bit en MLX (texto); pesos de visión en BF16; cabezal MTP en 8-bit |
| Idiomas soportados | No disponible en metadatos; la model card menciona coreano e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (MLX), con `model-vision.safetensors` y `model-mtp.safetensors` adicionales |

## Arquitectura y entrenamiento

Pine-1 es un modelo MoE derivado de Qwen4-35B-A3B, con 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia comparable a modelos densos de ~3B pese a la capacidad de un modelo de 35B. Incorpora un cabezal nativo de multi-token prediction (MTP), pensado para decodificación especulativa y generación más rápida, además de un módulo de visión separado que permite procesar imágenes. La arquitectura base y el esquema MoE heredan de la familia Qwen4.

Según la model card, el modelo fue entrenado por Xylolabs a partir de Qwen4-35B-A3B para razonamiento, código y coreano. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card incluye una gráfica sobre mezcla lingüística (caracteres chinos en respuestas en coreano), lo que sugiere que se aplicó un ajuste específico para reducir la contaminación interlingüística en coreano.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo "thinking" configurable en tres niveles (`reasoning_effort`: `low`, `high`, `xhigh`) y modo sin razonamiento (`enable_thinking: false`).
- Generación de código (LiveCodeBench v6, HumanEval+ reportados en la model card).
- Matemáticas y problemas competitivos (AIME 2026, MATH-500).
- Capacidad multimodal de lectura de imágenes (el repo incluye pesos de visión en BF16; el pipeline de `mlx-lm` solo ejecuta texto y no utiliza estos pesos).
- Tool calling / function calling (evaluado con BFCL v4).
- Ejecución de tareas de agente y automatización (AutomationBench 1.0 y 1.5).
- Soporte multilingüe con foco específico en coreano (KMMLU-Pro, KoBALT-700, HAE-RAE 1.1) e inglés.
- Cabezal MTP nativo para decodificación especulativa (no aprovechable desde `mlx-lm` en esta build).

## Casos de uso

- Asistentes de razonamiento en local sobre Mac: el modelo puede ejecutarse íntegramente en Apple Silicon con 48 GB de memoria unificada; su modo thinking configurable permite moderar el coste de cómputo según la tarea (por ejemplo, `low` para consultas simples y `high` para problemas de matemáticas).
- Generación de código asistida en entornos sin GPU dedicada: con `mlx-lm` y los pesos de 4 bits, se pueden construir asistentes de código en Mac Studio o MacBook Pro con memoria unificada alta, aprovechando los ~91,8 en HumanEval+ reportados para BF16.
- Atención al cliente multilingüe centrada en coreano: el ajuste específico para reducir mezcla lingüística en coreano (gráfica *language mixing*) lo hace adecuado para conversaciones mixtas coreano/inglés, y la ventana de 1M tokens permite mantener historiales largos.
- Agentes autónomos con tool calling: BFCL v4 de 80,6 en BF16 lo sitúa como base razonable para pipelines de agentes que invocan APIs; en MLX 4-bit se usaría con cuidado al integrar herramientas sensibles a errores de formato.
- Análisis de documentos largos: la ventana de 1M tokens permite resumir o consultar contratos, manuales o transcripciones extensas sin troceado agresivo; queda limitado a texto en esta build MLX al no poder cargar los pesos de visión.
- Procesamiento de imágenes en el modelo base BF16 (no en esta build): la variante Pine-1 original admite entrada de imágenes y reporta 69,7 en MMMU-Pro; los casos de OCR, descripción de capturas o análisis de diagramas deben ejecutarse sobre Pine-1 en BF16, no sobre esta cuantización.
- Automatización de flujos con múltiples pasos en backoffice: AutomationBench 1.0 de 41,7 y 1.5 de 53,3 en BF16 indican que es utilizable para automatizaciones moderadas, aunque queda por detrás de Qwen4 (46,7 y 82,2) y en 1.5 la brecha es grande.

## Benchmarks y rendimiento

La model card advierte explícitamente que las puntuaciones de la siguiente tabla corresponden a **Pine-1 en BF16**, no a esta cuantización MLX 4-bit. Prompts idénticos y decodificación greedy para todos los modelos.

| Benchmark | Pine-1 | Qwen4 | Solar Mini 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|-|-:|-:|-:|-:|-:|-:|-:|
| AIME 2026 | 85,6 | 93,3 | 90,0 | 93,3 | **96,7** | 73,3 | 60,0 |
| GPQA Diamond | 84,6 | 85,1 | **86,9** | 80,3 | 79,8 | 78,3 | 61,1 |
| MATH-500 | 84,3 | 81,0 | 79,0 | 88,2 | **91,2** | 86,8 | 86,4 |
| HLE, texto | 16,8 | 17,8 | **31,2†** | 14,0† | 13,2 | 11,4 | 11,0 |
| MMLU-Pro | 82,6 | **84,6** | 82,7 | 80,4 | 80,1 | 79,2 | 74,8 |
| SuperGPQA | 61,8 | **66,5** | 59,8 | 59,8 | 58,2 | 53,4 | 49,7 |
| LiveCodeBench v6 | 58,9 | 56,6 | **71,4** | 55,4† | 57,7 | 59,4 | 41,7 |
| HumanEval+ | 91,8 | 91,8 | 94,5 | **95,1** | 91,5 | 89,6 | 90,2 |
| IFEval | 88,4 | 89,6 | **96,3** | 86,7 | 93,8 | 74,8 | 83,7 |
| IFBench | 47,7 | 45,9 | **86,9** | 81,1 | 77,3 | 48,0 | 48,0 |
| BFCL v4 | 80,6 | 77,8 | 75,4† | 65,1† | **82,1** | 78,6 | 80,6 |
| AutomationBench 1.0 | 41,7 | **46,7** | 13,3 | 1,7 | 10,0 | - | - |
| AutomationBench 1.5 | 53,3 | **82,2** | - | - | - | - | - |
| MMMU-Pro | 69,7 | **72,3** | - | - | - | - | - |
| CLIcK | 82,2 | 82,7 | **90,8** | 84,9 | 83,1 | 81,0 | 74,2 |
| KMMLU-Pro | 71,4 | 72,2 | **75,6** | 72,5 | 72,5 | 68,0 | 61,4 |
| KoBALT-700 | 60,1 | 60,1 | **65,4** | 58,9 | 53,0 | 48,9 | 36,1 |
| HAE-RAE 1.1 | 69,0 | 66,6 | 68,2 | **71,5** | 65,2 | 62,3 | - |
| 2027 CSAT (sobre 352,5) | 315,5 | 304,4 | **327,7** | 303,7 | 304,1 | 263,5 | 217,8 |

† Posiblemente infravalorado (evaluador anterior). Según la model card, Pine-1 queda por detrás de Qwen4 en AIME, SuperGPQA y AutomationBench, y lidera por 11,1 puntos en CSAT; el resto queda dentro de 4 puntos.

Fidelidad de la cuantización MLX respecto a Pine-1 en BF16 (datos de la propia model card):

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL |
|-|-:|-:|-:|-:|-:|-:|
| Xylolabs MLX 8-bit | 61,15 GB | 0,00795 | 95,99% | 0,00381 | 0,00854 | 0,00677 |
| Xylolabs MLX 6-bit | 47,98 GB | 0,00962 | 95,75% | 0,00479 | 0,01117 | 0,00853 |
| **Xylolabs MLX 4-bit** | **36,15 GB** | **0,02062** | **93,71%** | **0,00949** | **0,02629** | **0,01880** |
| Xylolabs MLX 3-bit | 29,56 GB | 0,05132 | 90,31% | 0,02356 | 0,06698 | 0,04729 |

## Requisitos de hardware

- Repositorio de 36,2 GB; pesos cuantizados a 4 bits de 36,15 GB en `safetensors` (MLX).
- Memoria unificada recomendada por el autor: 48 GB o más en Apple Silicon (M-series). Este dato es el que publica la model card; el alcance del recuento de parámetros no está verificado, por lo que no se deben inferir tamaños de VRAM adicionales a partir de él.
- Exclusivo para Apple Silicon: el formato MLX no se ejecuta en GPUs NVIDIA/AMD ni en CPUs x86 con CUDA/ROCm. Para esas plataformas habría que recurrir a la versión BF16 de Pine-1 o a pipelines de conversión a GGUF (no publicados en la información disponible).
- Opciones de despliegue: `mlx-lm` (requiere instalar el PR 2140 de `ml-explore/mlx-lm`, ya que la última release publicada, 0.32.2, no reconoce aún Qwen4). No se dispone de builds para vLLM, TGI, llama.cpp u Ollama.
- Parámetros de generación recomendados: thinking con `--temperature 0.6 --top-p 0.95` y `reasoning_effort` en `low`/`high`/`xhigh`; sin thinking, `--temperature 0.7 --top-p 0.80` con `enable_thinking: false`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- La build `mlx-lm` solo ejecuta texto y no carga `model-vision.safetensors` ni `model-mtp.safetensors`; el usuario no obtiene, por tanto, ni visión ni decodificación especulativa con MTP en esta cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|-|-|-|-|-|-|
| Pine-1-MLX-4bit (Xylolabs) | 35B MoE / 3B activos | 1M | Apache-2.0 | Hugging Face | Cuantización MLX 4-bit para Apple Silicon |
| Pine-1 (Xylolabs, BF16) | 35B MoE / 3B activos | 1M | Apache-2.0 | Hugging Face | Modelo original, con visión y MTP operativos |
| Qwen4-35B-A3B (Qwen) | 35B MoE / 3B activos | No disponible en la información | No disponible en la información | Hugging Face | Modelo base del que deriva Pine-1; gana a Pine-1 en AIME, SuperGPQA y AutomationBench |
| Solar Mini 4.5 | No disponible | No disponible | No disponible | No disponible | Supera a Pine-1 en 9 de las 19 filas de la tabla de benchmarks |
| Raon-1 | No disponible | No disponible | No disponible | No disponible | Lidera AIME 2026 y MATH-500 entre los modelos comparados |

## Limitaciones y advertencias

- La model card indica que Pine-1 no lidera ninguno de los 19 benchmarks publicados; Solar Mini 4.5 lidera en 9 y, en AIME, SuperGPQA y AutomationBench, Pine-1 queda por detrás de Qwen4 (notablemente en AutomationBench 1.5: 53,3 frente a 82,2).
- La cuantización 4-bit introduce degradación medible: 93,71% de concordancia Top-1 con BF16 y mean KL de 0,01880, aproximadamente tres veces peor que la 6-bit y casi tres veces peor que la 8-bit. Para tareas sensibles a precisión, considere 6-bit (47,98 GB) u 8-bit (61,15 GB), que exigen más memoria unificada.
- Esta build no carga pesos de visión ni de MTP: no se pueden procesar imágenes y no se aprovecha el cabezal de decodificación especulativa. Si esas capacidades son requisito, hay que usar Pine-1 en BF16.
- Requiere una build no publicada de `mlx-lm` (PR 2140), lo que añade fragilidad de dependencias en entornos de producción.
- Sesgos conocidos: no disponibles en la información proporcionada. La model card trata explícitamente la mezcla lingüística en coreano (caracteres chinos apareciendo en respuestas), lo que es en sí mismo una advertencia de calidad para producción en ese idioma.
- Riesgo de alucinación: no documentado de manera específica; el bajo HLE (16,8 en texto) y el resultado de AutomationBench 1.5 sugieren cuidado en tareas abiertas o de larga planificación.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con obligaciones de atribución y NOTICE; conviene revisar `LICENSE` y `NOTICE` del repositorio (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- Contexto de 1M tokens: no hay evidencia en la información disponible de evaluación en ventanas muy largas; el rendimiento en 1M reales debe validarse empíricamente.
- Despliegue fuera de Apple Silicon: no hay artefactos publicados en esta información para CUDA, ROCm o CPU; la portabilidad está limitada.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de memoria adicionales a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Modelo base Pine-1: https://huggingface.co/Xylolabs/Pine-1
- Modelo del que deriva Pine-1 (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Cuantización MLX 3-bit: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Pull request 2140 de mlx-lm (soporte de Qwen4): https://github.com/ml-explore/mlx-lm/pull/2140
- Sitio de Xylolabs: https://xylolabs.com/en/
- Benchmarks completos (BENCHMARKS.md): https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Tabla de precisión por tamaño (accuracy-by-size.csv): https://huggingface.co/Xylolabs/Pine-1-MLX-4bit/blob/main/accuracy-by-size.csv
- Licencia (LICENSE): https://huggingface.co/Xylolabs/Pine-1-MLX-4bit/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/Xylolabs/Pine-1-MLX-4bit/blob/main/NOTICE
