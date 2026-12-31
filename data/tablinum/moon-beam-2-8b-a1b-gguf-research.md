# tablinum/Moon-Beam-2-8B-A1B-GGUF-Research

## Resumen

Moon-Beam 2 · 8B-A1B · Research GGUF es un conjunto de 11 ficheros cuantizados en formato GGUF del modelo base `tablinum/Moon-Beam-2-8B-A1B-Research`, un modelo de arquitectura MoE (Mixture of Experts) de aproximadamente 8.000 millones de parámetros totales y unos 1.000 millones activos por token. Lo desarrolla el usuario tablinum como una "research preview" de su segunda generación de modelos Moon-Beam, en la que un adaptador pequeño entrenado sobre Moon-Beam 1 permite ejecutar dos veces las capas intermedias del modelo.

El modelo resuelve el problema de obtener un modelo de razonamiento con ventana de contexto larga (131.072 tokens en estos ficheros de investigación) en un tamaño que cabe en GPUs de consumo, gracias a que solo se activa alrededor de 1B de parámetros por token. La relevancia actual radica en la técnica de cuantización propietaria Lite-Beam v2/v2.1, que aplica bits extra a las capas de entrada, salida y a las capas "looped" (que se ejecutan dos veces), permitiendo comprimir el modelo hasta 2,07 GB con degradación medible y publicada.

Estos ficheros son únicamente para reproducir mediciones y explorar el límite inferior de tamaño; el autor redirige explícitamente a la versión final (`tablinum/Moon-Beam-2-8B-A1B-GGUF`), que amplía la ventana a 3,1 millones de tokens con un "session ledger".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas intermedias "looped" (ejecutadas dos veces); transformer con adaptador |
| Parámetros totales | 7.893.392.800 (~8B) |
| Parámetros activos | ~1B (A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M, IQ4_XS, MXFP4_MOE, IQ3_XXS, LB2-IQ2_M, LB2-IQ2_XXS, LB2.1-IQ2_XXS, LB2-IQ1_M, LB2.1-IQ1_S-Ultra |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (11 ficheros, 2,07 GB a 8,41 GB) |

## Arquitectura y entrenamiento

El modelo parte de Moon-Beam 1 y le aplica un adaptador pequeño entrenado para que las capas intermedias se ejecuten dos veces (comportamiento "looped"), lo que aumenta la profundidad efectiva sin incrementar el número de parámetros almacenados. La arquitectura es MoE con ~8B de parámetros totales y ~1B activos por token, lo que reduce el coste computacional por token a pesar del tamaño del checkpoint.

Los ficheros GGUF emplean la receta de cuantización Lite-Beam v2 y v2.1 del autor: asignan bits adicionales a las capas de entrada y salida y a las capas "looped" (cuyos errores cuentan el doble al ejecutarse dos veces). La variante LB2.1 añade además una "importance matrix" construida con trazas de razonamiento y pasajes de biblioteca. Según la model card, a igual tamaño Lite-Beam v2 rinde aproximadamente al nivel de ficheros estándar con importance matrix. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento ("thinking") activado por defecto.
- Razonamiento multi-paso de largo alcance: la model card recomienda permitir al menos 32.000 tokens de salida para problemas difíciles.
- Capacidad de "EngramBench" evaluada en la model card (recall con biblioteca cerrada y abierta), lo que sugiere soporte para tareas de recuperación de memoria en contexto.
- No se documenta soporte explícito de tool calling / function calling en la información disponible.
- No se documenta soporte de visión, audio ni capacidades multimodales.
- Multilingüe: únicamente inglés según los metadatos.

## Casos de uso

- Razonamiento de problemas complejos con contexto largo: con 131.072 tokens de ventana y modo de razonamiento, el modelo puede analizar documentos extensos (informes, código, transcripciones) y producir cadenas de razonamiento de hasta 32.000 tokens de salida.
- Despliegue en hardware de consumo: al activar solo ~1B de parámetros por token y existir ficheros desde 2,07 GB, es viable ejecutarlo en GPUs de gama media o incluso en CPU con llama.cpp, algo inviable para modelos densos de 8B.
- Investigación sobre cuantización extrema: los 11 ficheros con métricas de divergencia KL y coincidencia de siguiente token permiten reproducir los experimentos del autor sobre cuánto se puede comprimir un MoE antes de degradar calidad.
- Benchmarking de recetas Lite-Beam: útil para investigadores que quieran comparar cuantizaciones estándar (Q4_K_M, IQ4_XS) frente a las variantes LB2/LB2.1 en tareas de recall y razonamiento.
- Prototipado de asistentes conversacionales en inglés: la recomendación de sampling (temperatura 1.0, top-p 0.95, top-k 20) y el modo thinking lo hacen adecuado para chatbots de razonamiento en entornos de desarrollo.
- Evaluación de memoria en contexto ("EngramBench"): el modelo está diseñado para medir recuperación de información de una "biblioteca" en contexto, útil para estudiar técnicas de memoria externa y session ledger.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente a los pesos BF16 de investigación, sobre 16 fragmentos de 2.048 tokens:

| Fichero | Tamaño (GB) | KL (chat/code/math) | Coincidencia next-token (chat/code/math) | KL (WikiText) | Coincidencia (WikiText) |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,41 | 0,0008 | 99,19% | 0,0018 | 98,00% |
| Q6_K | 7,23 | 0,0012 | 98,98% | 0,0028 | 97,55% |
| Q4_K_M | 4,96 | 0,0064 | 97,47% | 0,0158 | 94,47% |
| IQ4_XS | 4,85 | 0,0060 | 97,62% | 0,0163 | 94,15% |
| MXFP4_MOE | 4,38 | 0,0207 | 95,46% | 0,0487 | 90,10% |
| IQ3_XXS | 3,70 | 0,0272 | 94,97% | 0,0741 | 88,20% |
| LB2-IQ2_M | 3,23 | 0,0497 | 93,69% | 0,1249 | 85,17% |
| LB2-IQ2_XXS | 2,84 | 0,0839 | 91,18% | 0,2073 | 80,77% |
| LB2.1-IQ2_XXS | 2,84 | 0,0857 | 91,59% | 0,2074 | 80,79% |
| LB2-IQ1_M | 2,37 | 0,1666 | 87,74% | 0,3724 | 73,98% |
| LB2.1-IQ1_S-Ultra | 2,07 | 0,2855 | 83,57% | 0,5825 | 68,03% |

Además, se reportan resultados de EngramBench (24-50 preguntas) sobre los pesos de Moon-Beam 1 con la receta Lite-Beam v2: con la biblioteca cerrada el acierto es del 2-8%, y con la biblioteca abierta sube al 80-84% para ficheros de 2,37 GB o más, cayendo al 44% en el fichero de 2,07 GB. El autor advierte explícitamente que estos datos deben leerse "como una dirección, no como una puntuación".

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,5 GB (fichero LB2.1-IQ1_S-Ultra de 2,07 GB más overhead de contexto) y ~9-10 GB (Q8_0 de 8,41 GB). El fichero Q4_K_M (4,96 GB) requiere en torno a 6 GB de VRAM.
- GPU recomendadas: para Q4_K_M o inferiores, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; para Q8_0, RTX 4090 o GPUs de datacenter (A100, H100).
- Cabe en GPU de consumo: sí, desde ficheros de 2-5 GB en GPUs con 6-8 GB de VRAM; los ficheros de 7-8 GB requieren 10-12 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `-c 131072 -ngl 99 -fa on`), y por extensión Ollama o cualquier frontend compatible con GGUF. Los tags incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada. Al activar ~1B de parámetros por token, el throughput esperado es superior al de un modelo denso de 8B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 2 8B-A1B (este) | ~8B | ~1B | 131.072 (3,1M en release final) | MIT | GGUF en HF |
| Moon-Beam 1 | no disponible | no disponible | no disponible | no disponible | HF (referenciado) |
| Moon-Beam 2 8B-A1B (release final) | ~8B | ~1B | 3,1M tokens | MIT | GGUF en HF |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con otras familias MoE de ~8B/1B activos.

## Limitaciones y advertencias

- Modelo de investigación ("research-preview"): el propio autor indica que estos ficheros sirven para reproducir mediciones y explorar el tamaño mínimo, no para uso en producción; recomienda la versión final.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de bucles de repetición: la model card advierte que el decodificado greedy o con temperatura baja puede provocar bucles en razonamientos largos. Debe usarse temperatura 1.0, top-p 0.95 y top-k 20.
- Degradación severa en cuantizaciones extremas: los ficheros de 2,07-2,37 GB muestran divergencias KL de 0,17-0,29 y coincidencia de next-token por debajo del 88%, con caída de EngramBench al 44% en el caso más agresivo.
- Ventana de contexto de 131.072 tokens en estos ficheros, muy inferior a los 3,1M de la versión final; no incluye el "session ledger" de recuperación de conversaciones largas.
- No se documentan capacidades de tool calling, visión ni audio.
- Licencia MIT: permite uso comercial sin restricciones, pero al ser un modelo de investigación con posible degradación en cuantizaciones bajas, conviene validar la calidad en el caso de uso concreto.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Modelo base de investigación: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Release final GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Descarga directa de ficheros: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research/tree/main
