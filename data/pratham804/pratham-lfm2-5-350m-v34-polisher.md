# Pratham804/Pratham-LFM2.5-350M-V34-Polisher

## Resumen

Pratham-LFM2.5-350M-V34-Polisher es un ajuste fino (LoRA) del modelo LiquidAI/LFM2.5-350M de Liquid AI, orientado a una única tarea: convertir dictado en bruto (transcripción ASR con muletillas, repeticiones, autocorrecciones y puntuación hablada) en inglés escrito limpio. Lo desarrolla el usuario independiente Pratham804 y se distribuye principalmente como un GGUF cuantizado Q4_K_M de 267 MB que se ejecuta en CPU a aproximadamente medio segundo por dictado.

El modelo no es un asistente generalista: es un "polisher" de dictado, con un prompt fijo de 31 palabras que instruye al modelo a corregir gramática y puntuación, eliminar rellenos y repeticiones sin añadir hechos ni vocabulario ornamentado. El checkpoint publicado tiene 421.592.832 parámetros reales en safetensors (por encima de los 350M nominales del modelo base), y el autor reporta métricas propias sobre bancos de prueba de dictado real, no benchmarks académicos.

Su relevancia es práctica: demuestra que un modelo de menos de 500M de parámetros, cuantizado a 4 bits y ejecutado en CPU, puede resolver con calidad aceptable una tarea de post-procesado de voz en local, sin GPU ni servicios externos. La información disponible es la model card del autor; no hay paper, pipeline declarado ni resultados en benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-350M; no se detalla en la informacion proporcionada) |
| Parametros totales | 421.592.832 (safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado, 267 MB); base en FP16 |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF (V34-Q4_K_M.gguf); safetensors del checkpoint fusionado FP16 en Pratham804/V34-merged-fp16 |

## Arquitectura y entrenamiento

El modelo parte del checkpoint V32 ya fusionado y se entrena con un LoRA en FP16 (no en 4 bits) sobre 17.698 filas, 1 época y 738 pasos, con una pérdida que baja de 0.101 a 0.006. De esas filas, 5.160 corresponden a clases nuevas que el banco de pruebas reveló como ausentes: correcciones de "no" a secas, identificadores hablados y tokens de fichero, números deletreados con aritmética verificada, saltos de párrafo implícitos, conversión a viñetas que conserva la cláusula final, puntuación hablada y texto ya formateado que no debe tocarse.

El autor documenta dos decisiones de diseño medibles. Primero, recorta el prompt de 106 a 31 palabras, verificado sobre los 159 ítems del banco: 86 aciertos con prompt corto frente a 85 con el largo, sin pérdida y con un tercio de los tokens de prompt. Segundo, sustituye el enmascarado previo de números y tokens por comprobaciones posteriores: en V34 el modelo aprende por sí mismo números y tokens, y enmascararlos a la entrada cuesta 18 puntos (114 a 103), mientras que en V33.1 la capa enmascarada aportaba +15. Las comprobaciones posteriores que quedan son un guardián de puntuación terminal para preguntas, reparación de moneda duplicada y un límite de salida dependiente de la longitud. No se detalla la arquitectura interna del transformer base ni la composición del corpus original.

## Capacidades

- Limpieza de dictado: corrige gramática y puntuación, elimina muletillas, repeticiones y autocorrecciones.
- Conversión de listas: con tres o más elementos genera dos puntos seguidos de líneas con "- ".
- Segmentación en párrafos por cambio de tema (limitada, ver limitaciones).
- Normalización de números y unidades, incluidos números deletreados con aritmética verificada.
- Manejo de identificadores hablados y tokens técnicos (nombres de fichero, cadenas alfanuméricas).
- Puntuación hablada: convierte indicaciones verbales de puntuación en signos reales.
- Corrección de homófonos cuando la dirección es gramaticalmente imposible.
- Preservación de texto ya formateado: no altera entradas que ya están limpias.
- No soporta tool calling, function calling, agentes, visión ni audio de forma nativa según la información disponible; es un modelo de una sola tarea con prompt fijo.
- Multilingüe: no, solo inglés.

## Casos de uso

- Post-procesado local de dictado por voz: integrar el GGUF en una aplicación de dictado (por ejemplo, tras un ASR como Whisper) para convertir la transcripción cruda en texto escrito limpio, ejecutándose en CPU a ~0,5 s por dictado sin GPU.
- Herramientas de accesibilidad: personas que dictan por limitaciones motoras pueden obtener texto publicable sin revisión manual intensiva, gracias a la corrección de repeticiones y autocorrecciones.
- Notas de reunión: limpiar transcripciones de reuniones cortas, aplicando viñetas cuando se enumeran tres o más elementos y corrigiendo puntuación hablada.
- Edición en entornos sin GPU: desplegar en portátiles o servidores modestos con llama.cpp u Ollama, ya que el fichero Q4_K_M ocupa 267 MB y cabe en RAM convencional.
- Preprocesado en pipelines de documentación: normalizar identificadores hablados y tokens de fichero antes de publicar notas técnicas o changelogs dictados.
- Prototipado de asistentes de escritura por voz: usar el modelo como etapa de limpieza determinista (decodificación greedy) dentro de un flujo mayor, con comprobaciones posteriores para preguntas y moneda.

## Benchmarks y rendimiento

Resultados reportados por el autor, todos sobre el fichero Q4 con decodificación greedy. No son benchmarks académicos estándar.

| Bench | V33.1 | V34 |
|---|---|---|
| tough bench v2, 159 items, modelo solo | 85/159 (53,5%) | 114/159 (71,7%) |
| tough bench v2, 159 items, con post-checks | 100/159 (62,9%) | 121/159 (76,1%) |
| tough bench, 161 dictados reales | 146/161 (90,7%) | 147/161 (91,3%) |
| held-out v2, 40 items no vistos | no medido | 25/40 (62,5%) |

Desglose por categoría en bench v2 con la configuración publicada:

| Categoría | n | Aciertos |
|---|---:|---:|
| list_inline2 | 12 | 12 |
| list_bullets | 12 | 12 |
| question_intent | 8 | 8 |
| numbers_units | 12 | 11 |
| clean_noop | 12 | 11 |
| restart | 10 | 9 |
| names_entities | 12 | 9 |
| correction | 12 | 9 |
| spoken_punct | 13 | 9 |
| tech_tokens | 12 | 8 |
| mixed_realism | 10 | 6 |
| asr_homophone | 12 | 7 |
| long_facts | 12 | 7 |
| paragraph | 10 | 3 |

Latencia medida (CPU, según el autor):

| Métrica | Modelo solo | Con post-checks |
|---|---|---|
| p50 | 1,826 s | 1,521 s |
| p95 | 4,634 s | 3,955 s |
| tokens de salida | 79,7 | 78,7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el GGUF Q4_K_M ocupa 267 MB; la inferencia cabe holgadamente en RAM de sistema, sin GPU dedicada.
- GPU recomendadas: no aplica para el flujo principal; cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo, pero el autor lo valida en CPU.
- Cabe en cualquier GPU consumer y en CPU convencional; el repo completo pesa 0,3 GB.
- Despliegue: llama.cpp u Ollama para el GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo API de Hugging Face. vLLM y TGI no están documentados para este artefacto en la información disponible.
- Latencia: p50 de 1,826 s y p95 de 4,634 s por dictado en CPU (modelo solo); con post-checks, p50 1,521 s y p95 3,955 s. Throughput no reportado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pratham-LFM2.5-350M-V34-Polisher | 421.592.832 | no disponible | Limpieza de dictado | LFM Open License v1.0 | GGUF y safetensors en Hugging Face |
| LiquidAI/LFM2.5-350M (base) | ~350M nominales | no disponible | Modelo de lenguaje generalista | LFM Open License v1.0 | Hugging Face |
| Alternativas de limpieza de dictado de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de limpieza de dictado en la información proporcionada.

## Limitaciones y advertencias

- Saltos de párrafo: solo 3/10; únicamente separa cuando el cambio de tema es evidente.
- Dictados largos con muchos hechos: 7/12; los hechos al final tienden a perderse.
- Homófonos: 7/12; solo corrige la dirección gramaticalmente imposible.
- Realismo mixto: 6/10; varias reglas simultáneas sobrecargan al modelo.
- Preguntas: el corpus de entrenamiento no contenía preguntas, por lo que el modelo escribía puntos; el guardián de puntuación terminal restaura 8/8 y la corrección del corpus queda para la siguiente ronda.
- Generalización limitada: 62,5% en el conjunto held-out de 40 ítems, frente al 76,1% del banco con post-checks; el rendimiento en entradas fuera de distribución puede ser notablemente inferior.
- Solo inglés; no soporta otros idiomas.
- Licencia LFM Open License v1.0: es un modelo modificado, no avalado por Liquid AI; revisar los términos de la licencia antes de uso comercial. El fichero LICENSE.txt acompaña al GGUF.
- Riesgo de alucinación: el prompt prohíbe añadir hechos, pero no hay evaluación específica de fidelidad factual más allá de la categoría long_facts (7/12).
- No es un asistente conversacional ni soporta tool calling; usarlo fuera de la tarea de limpieza de dictado no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pratham804/Pratham-LFM2.5-350M-V34-Polisher
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Checkpoint fusionado FP16 y adaptador LoRA: https://huggingface.co/Pratham804/V34-merged-fp16
