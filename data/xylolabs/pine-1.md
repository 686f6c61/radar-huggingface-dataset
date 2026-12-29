# Xylolabs/Pine-1

## Resumen

Pine-1 es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado por Xylolabs, obtenido mediante ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B. Con una nomenclatura de "35B-A3B", el modelo combina aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones de parámetros activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. El modelo incorpora capacidad de vision (procesamiento de imagen y texto) y un contexto declarado de 1M de tokens.

El enfoque principal de Pine-1 es el razonamiento, la generación de código y el soporte reforzado del idioma coreano, incluyendo una mejora explícita en la mitigación de mezcla de caracteres chinos y japoneses en respuestas en coreano. Según la model card, de 200 respuestas coreanas cotidianas evaluadas, ninguna contenía caracteres chinos o japoneses, frente a 151 en el modelo base Qwen4.

Su relevancia radica en ser una alternativa open source con licencia Apache-2.0 orientada a mercados lingüísticos específicos (coreano e inglés), con soporte declarado de agentes, tool calling y un campo de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen4 (etiqueta `qwen4_moe`), multimodal imagen-texto |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la model card indica "35B-A3B" |
| Parametros activos | Aproximadamente 3B (según nomenclatura "A3B") |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF y MLX disponibles (repositorios y referencias en la model card); cuantizaciones concretas no detalladas |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache-2.0, Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc. |
| Formato de pesos | safetensors (librería transformers); también GGUF y MLX |
| Tamaño del repositorio | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Pine-1 emplea una arquitectura de mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con capacidad multimodal de entrada imagen-texto. La nomenclatura "35B-A3B" indica alrededor de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El modelo incorpora un modo de razonamiento (thinking) controlable: se puede desactivar mediante el parámetro `reasoning_effort: "none"`, y la model card menciona el uso de parser `qwen3` para el razonamiento y `qwen3_xml` para tool calling en vLLM.

Los detalles del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card indica que es un finetune del modelo base Qwen4-35B-A3B y que se han realizado esfuerzos específicos para reducir la mezcla de caracteres chinos y japoneses en respuestas en coreano.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano.
- Razonamiento matemático, con resultados en AIME 2026, MATH-500 y SuperGPQA.
- Generación de código, con soporte evaluado en HumanEval+, LiveCodeBench v6 y BFCL v4.
- Capacidad de visión: entrada de imagen y texto (pipeline image-text-to-text), evaluada en MMMU-Pro.
- Soporte de tool calling / function calling, compatible con el parser `qwen3_xml` en vLLM y con `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso, evaluado en AutomationBench 1.0 y 1.5.
- Modo de razonamiento controlable: se puede activar o desactivar con `reasoning_effort: "none"` (temperature 0.7, top-p 0.80 al desactivarlo).
- Capacidades multilingües en inglés y coreano; mitigación de mezcla de caracteres no coreanos en respuestas coreanas.
- Soporte de contexto largo de hasta 1M de tokens.

## Casos de uso

- Atención al cliente automatizada en coreano e inglés: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 1M de tokens, lo que permite mantener historiales extensos y documentos de referencia dentro de la ventana de contexto.
- Evaluación y resolución de problemas matemáticos: sus resultados en MATH-500 (84,3) y AIME 2026 (85,6) lo hacen adecuado para asistentes de tutoría o verificación de ejercicios matemáticos.
- Generación de código en producción: el soporte de tool calling y el rendimiento en HumanEval+ (91,8) permiten integrarlo en pipelines de CI/CD, revisión de código y generación de parches asistidos.
- Agentes de automatización de tareas: con soporte de razonamiento multi-paso y resultados en AutomationBench (41,7 en v1.0, 53,3 en v1.5), puede emplearse en flujos de automatización que requieren decisiones encadenadas.
- Procesamiento de documentos con imágenes: al aceptar entrada imagen-texto, puede extraer información de capturas, escaneos y gráficos en tareas de vision (evaluado en MMMU-Pro con 69,7).
- Asistencia educativa y preparación de exámenes en coreano: con 315,5 puntos sobre 352,5 en el CSAT de 2027 y 82,2 en CLIcK, es útil para tutoría y generación de material educativo en coreano.
- Sistemas de atención bilingüe en comercio electrónico y soporte: la combinación de inglés y coreano con mitigación de mezcla de caracteres permite respuestas limpias en entornos de atención al cliente surcoreanos.

## Benchmarks y rendimiento

Porcentaje, cuanto más alto mejor, mejor resultado en negrita. Mismos prompts y decodificación greedy para todos. Según la model card, Pine-1 supera a Qwen4 en CSAT por 11,1 puntos, va por detrás en AIME, SuperGPQA y AutomationBench, y el resto queda dentro de 4 puntos. Solar lidera 9 de 19 filas y Pine-1 ninguna. † puede ser demasiado bajo (grador anterior).

| Benchmark | Pine-1 | Qwen4 | Solar Mini 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|---:|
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

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el tamaño del repositorio es de 113,7 GB; los pesos en bfloat16 con unos 56.800 millones de parámetros en el Hub requieren aproximadamente 110-120 GB de VRAM (ajustable con cuantización). No se han publicado cifras exactas de VRAM por cuantización en la información disponible.
- GPU recomendadas para bfloat16 completo: configuraciones multi-GPU tipo A100/H100 con al menos 140 GB agregados (por ejemplo, dos A100 de 80 GB) o una H100 de 80 GB con cuantización.
- Uso en GPU consumer: no es viable en bfloat16 en GPU de un solo consumidor. Con cuantizaciones GGUF/MLX de baja precisión puede reducirse sustancialmente la huella, pero no se han publicado cifras concretas de VRAM para RTX 4090 u similar en la información disponible.
- Opciones de despliegue: vLLM (0.36.0 o nightly) con `--trust-remote-code --dtype bfloat16 --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3`. También hay versiones GGUF y MLX referenciadas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1 | ~35B-A3B (etiqueta); 56,8B en metadatos | 1M | Mejor que Qwen4 en CSAT; por detrás en AIME, SuperGPQA y AutomationBench | Apache-2.0 | Hugging Face (Xylolabs/Pine-1) |
| Qwen4-35B-A3B | 35B-A3B | no disponible en la información | Base del finetune; supera a Pine-1 en AIME, SuperGPQA, AutomationBench y MMMU-Pro | no disponible en la información | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Solar Mini 4.5 | no disponible | no disponible | Lidera 9 de 19 benchmarks de la tabla, incluido CSAT | no disponible | no disponible |
| Mi:dm 3.0 | no disponible | no disponible | Mejor que Pine-1 en MATH-500, KMMLU-Pro y HAE-RAE 1.1 | no disponible | no disponible |
| Raon-1 | no disponible | no disponible | Líder en AIME 2026, MATH-500 y BFCL v4 | no disponible | no disponible |
| EXAONE-4.5 | no disponible | no disponible | Inferior a Pine-1 en casi todas las filas | no disponible | no disponible |
| Kanana-2 Think | no disponible | no disponible | Inferior a Pine-1 en la mayoría de filas | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas soportados limitados a inglés y coreano; no se declara soporte para español ni otros idiomas.
- La model card indica que Pine-1 va por detrás de Qwen4 en AIME, SuperGPQA, AutomationBench y MMMU-Pro; y en general no lidera ninguno de los 19 benchmarks presentados.
- Los datos de HLE y otros con † pueden ser demasiado bajos por uso de un grador anterior, según advierte la propia model card.
- Los parámetros totales declarados en el Hub (56,8B) no coinciden con la nomenclatura "35B-A3B" de la model card; conviene verificar antes de planificar despliegues.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribución de copyright (Jiyong Youn (hletrd), Xylolabs Inc.) y el aviso de licencia.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código remoto del repositorio; debe revisarse en entornos de producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas de calibración o evaluaciones de seguridad específicas en la información disponible.
- No se han publicado detalles sobre datos de entrenamiento, sesgos o filtración de datos, lo que dificulta evaluar riesgos de producción.
- El modelo es reciente (creado el 19 de diciembre de 2026, con 687 descargas y 0 likes), por lo que la validación comunitaria es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pine-1
- Versión GGUF: https://huggingface.co/Xylolabs/Pine-1-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/pine-1/
- Web de Xylolabs: https://xylolabs.com/en/
- File BENCHMARKS.md (referenciado en la model card, dentro del repositorio): https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
