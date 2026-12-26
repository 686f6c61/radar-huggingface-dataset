# Xylolabs/Pine-1

## Resumen
Pine-1 es un modelo de lenguaje multimodal de tipo MoE (mezcla de expertos) desarrollado por Xylolabs, destilado y afinado a partir de Qwen4-35B-A3B. El modelo está orientado a razonamiento, generación de código y coreano, y además incorpora capacidad de entrada de imágenes (image-text-to-text). Su arquitectura MoE reporta 35B-A3B (35 mil millones de parámetros con 3 mil millones activos), y su longitud de contexto alcanza 1M tokens. Cuenta con licencia Apache-2.0, lo que facilita su uso comercial y su despliegue en producción.

Su valor diferencial principal está en la calidad lingüística en coreano: según la model card, de 200 respuestas cotidianas en coreano ninguna contiene caracteres chinos ni japoneses, frente a 151 en Qwen4. Se publica con builds cuantizados en GGUF y MLX, y funciona con vLLM 0.36.0 o nightly mediante parsers específicos de tool-calling y razonamiento. Aunque Xylolabs indica que Pine-1 queda por detrás de Qwen4 en AIME, SuperGPQA y AutomationBench, lidera en CSAT (315.5 frente a 304.4) y obtiene ventajas en BFCL v4 (80.6 frente a 77.8) y LiveCodeBench v6 (58.9 frente a 56.6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformers, tipo qwen4_moe) |
| Parametros totales | 56.823.261.843 (metadatos del Hub; la model card indica 35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | builds cuantizados en GGUF y MLX (cuantizaciones int4/int8 no especificadas) |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache-2.0 (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.) |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento
Pine-1 emplea una arquitectura de mezcla de expertos (MoE) del linaje Qwen4-35B-A3B, con 35B parámetros totales y 3B activos, más una torre de visión que permite procesamiento de imagen y texto. El modelo está afinado (finetune) sobre Qwen/Qwen4-35B-A3B y se distribuye en transformers con safetensors, más versiones cuantizadas en GGUF y MLX.

La model card no detalla número de tokens de entrenamiento, composición del dataset ni si se usó RLHF o DPO. Sí se documenta el uso de herramientas estándar del ecosistema: parsers `qwen3_xml` para tool-calling y `qwen3` para razonamiento en vLLM, y un modo de pensamiento que puede desactivarse con `"reasoning_effort": "none"` (temperatura 0.7, top-p 0.80). El ajuste principal anunciado es la reducción drástica de mezcla lingüística en coreano (0/200 respuestas con caracteres chinos o japoneses frente a 151/200 en Qwen4).

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento configurable.
- Generación y edición de código, validada con benchmarks de código (LiveCodeBench v6, HumanEval+).
- Resolución de problemas matemáticos (AIME, MATH-500).
- Capacidad multimodal de imagen y texto (pipeline image-text-to-text, MMMU-Pro 69.7).
- Tool calling / function calling con parser `qwen3_xml` en vLLM.
- Soporte de agentes y razonamiento multi-paso (BFCL v4 80.6, AutomationBench 1.0 41.7).
- Bilingüe inglés–coreano, con mejora específica en pureza lingüística del coreano.
- Conformidad de instrucciones (IFEval 88.4, IFBench 47.7).

## Casos de uso
- Atención al cliente en coreano: la contextualización a 1M tokens permite gestionar conversaciones multi-turno largas con historial completo, y la baja mezcla lingüística evita respuestas contaminadas con caracteres chinos o japoneses.
- Asistente de programación con tool calling: integrado vía vLLM con `qwen3_xml` para invocar APIs y herramientas desde pipelines de CI/CD; su buen resultado en BFCL v4 (80.6) lo respalda en llamada de funciones.
- Análisis de documentos con imagen: el soporte image-text-to-text permite extraer información de capturas, formularios o diagramas en flujos de automatización (MMMU-Pro 69.7).
- Razonamiento matemático en entornos educativos: el modo think configurable y resultados en MATH-500 (84.3) permiten usarlo para explicar pasos de resolución a estudiantes, desactivando el modo pensamiento para respuestas rápidas.
- Agentes automatizados de tareas: AutomationBench 1.0 de 41.7 lo hace apto para flujos con ejecución de herramientas encadenadas, aunque por debajo de Qwen4 en este benchmark.
- Despliegue en local con cuantización: las builds GGUF y MLX permiten ejecutar el modelo en estaciones de trabajo o Apple Silicon sin GPU de datacenter, útil para prototipado y para entornos con requisitos de soberanía de datos.

## Benchmarks y rendimiento

| Benchmark | Pine-1 | Qwen4 | Solar 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|---:|
| AIME 2026 | 85.6 | 93.3 | 90.0 | 93.3 | **96.7** | 73.3 | 60.0 |
| GPQA Diamond | 84.6 | 85.1 | **86.9** | 80.3 | 79.8 | 78.3 | 61.1 |
| MATH-500 | 84.3 | 81.0 | 79.0 | 88.2 | **91.2** | 86.8 | 86.4 |
| HLE, text | 16.8 | 17.8 | **31.2†** | 14.0† | 13.2 | 11.4 | 11.0 |
| MMLU-Pro | 82.6 | **84.6** | 82.7 | 80.4 | 80.1 | 79.2 | 74.8 |
| SuperGPQA | 61.8 | **66.5** | 59.8 | 59.8 | 58.2 | 53.4 | 49.7 |
| LiveCodeBench v6 | 58.9 | 56.6 | **71.4** | 55.4† | 57.7 | 59.4 | 41.7 |
| HumanEval+ | 91.8 | 91.8 | 94.5 | **95.1** | 91.5 | 89.6 | 90.2 |
| IFEval | 88.4 | 89.6 | **96.3** | 86.7 | 93.8 | 74.8 | 83.7 |
| IFBench | 47.7 | 45.9 | **86.9** | 81.1 | 77.3 | 48.0 | 48.0 |
| BFCL v4 | 80.6 | 77.8 | 75.4† | 65.1† | **82.1** | 78.6 | 80.6 |
| AutomationBench 1.0 | 41.7 | **46.7** | 13.3 | 1.7 | 10.0 | no disponible | no disponible |
| AutomationBench 1.5 | 53.3 | **82.2** | no disponible | no disponible | no disponible | no disponible | no disponible |
| MMMU-Pro | 69.7 | **72.3** | no disponible | no disponible | no disponible | no disponible | no disponible |
| CLIcK | 82.2 | 82.7 | **90.8** | 84.9 | 83.1 | 81.0 | 74.2 |
| KMMLU-Pro | 71.4 | 72.2 | **75.6** | 72.5 | 72.5 | 68.0 | 61.4 |
| KoBALT-700 | 60.1 | 60.1 | **65.4** | 58.9 | 53.0 | 48.9 | 36.1 |
| HAE-RAE 1.1 | 69.0 | 66.6 | 68.2 | **71.5** | 65.2 | 62.3 | no disponible |
| 2027 CSAT (de 352.5) | 315.5 | 304.4 | **327.7** | 303.7 | 304.1 | 263.5 | 217.8 |

Notas de la model card: porcentajes, mayor es mejor; mismo prompt y decodificación greedy para todos; † puede estar infravalorado por un evaluador anterior. Solar 4.5 lidera en 9 de 19 filas y Pine-1 en ninguna. El detalle completo de los 15 modelos está en BENCHMARKS.md del repositorio.

## Requisitos de hardware
- VRAM estimada (no confirmada en la documentación): con 56,8B parámetros en metadatos del Hub y 3B activos, la inferencia en bf16 requiere del orden de 110-115 GB, lo que exige GPUs de datacenter con memoria suficiente (H100 80 GB ×2, A100 80 GB ×2 o H200). Las builds GGUF y MLX reducen drásticamente el requisito y permiten despliegue en consumer GPUs de 24 GB (RTX 4090, RTX 5090) o Apple Silicon con memoria unificada, aunque estos números no están publicados.
- GPUs recomendadas: no especificadas por el autor; por tamaño y contexto de 1M, H100/A100/H200 en despliegues multipunto.
- Cabe en consumer GPU: no confirmado en información oficial; las cuantizaciones GGUF/MLX de la serie deberían permitirlo.
- Opciones de despliegue: vLLM 0.36.0 o nightly (comando documentado con `--trust-remote-code`, `--dtype bfloat16`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3`); GGUF para llama.cpp y Ollama; MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Mejor que Pine-1 en |
|---|---|---|---|---|---|
| Pine-1 | 35B-A3B MoE (56,8B en metadatos) | 1M | Apache-2.0 | Hugging Face, GGUF, MLX | Lidera CSAT (315,5 vs 304,4), BFCL v4, LiveCodeBench v6 |
| Qwen4-35B-A3B | 35B-A3B MoE | no disponible | no disponible | Hugging Face | AIME, SuperGPQA, AutomationBench 1.5, MMMU-Pro, MMLU-Pro |
| Solar 4.5 | no disponible | no disponible | no disponible | no disponible | 9 de 19 benchmarks: AIME, GPQA, LiveCodeBench, IFEval, IFBench, CLIcK, KMMLU-Pro, KoBALT-700, CSAT |
| Mi:dm 3.0 | no disponible | no disponible | no disponible | no disponible | HumanEval+, HAE-RAE 1.1 |

## Limitaciones y advertencias
- Idiomas limitados a inglés y coreano; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación presente como en cualquier LLM; los resultados en HLE text (16,8) y SuperGPQA (61,8) son inferiores a Qwen4 y Solar 4.5.
- Queda por detrás de Qwen4 en AIME, SuperGPQA y AutomationBench, y según la model card no lidera en ninguna de las 19 filas de benchmarks frente al resto de modelos comparados.
- No hay detalle publicado sobre dataset de entrenamiento, composición ni técnica de alineación (RLHF/DPO), lo que limita la auditabilidad.
- No se especifican cuantizaciones concretas publicadas (solo que existen builds GGUF y MLX) ni métricas de latencia/throughput.
- La licencia Apache-2.0 permite uso comercial, pero la model card no incluye avisos adicionales ni condiciones de uso aceptable más allá de la propia licencia.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Pine-1
- GGUF: https://huggingface.co/Xylolabs/Pine-1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://xylolabs.com/en/
- Detalle de benchmarks: BENCHMARKS.md en el repositorio (en la model card)
- Imágenes de referencia: assets/pine-1-hero.png, assets/pine-1-benchmarks-dark.png y assets/language-mixing-dark.png en el repositorio
