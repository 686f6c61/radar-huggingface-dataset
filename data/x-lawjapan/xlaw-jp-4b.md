# X-LawJapan/xlaw-jp-4b

## Resumen

XLaw-JP-4B (identificador `X-LawJapan/xlaw-jp-4b`) es un modelo de lenguaje abierto especializado en derecho japonés, desarrollado por X-LawJapan. Se obtiene por destilación de XLaw-JP-27B sobre el modelo base Qwen/Qwen3.5-4B (licencia Apache 2.0), y con 4.659.865.088 parámetros totales —es decir, unos 4,66 mil millones— cabe en un portátil: la versión cuantizada Q4_K_M ocupa 2,8 GB. Su propósito es responder preguntas jurídicas en japonés con apoyo de recuperación de estatutos y jurisprudencia.

Según la model card, con recuperación de estatutos y casos, la media de cuatro ejecuciones supera la sección de respuesta corta (短答式) de los tres exámenes de abogacía (司法試験) retenidos de 2024 a 2026, con cerca de una séptima parte del tamaño del modelo de 27B. Es relevante para desarrolladores porque combina un tamaño de borde, una licencia permisiva y un punto de operación documentado (recuperación de 2,5-3k caracteres y `max_model_len` ≥ 16k).

El repositorio conserva la arquitectura multimodal del base: la torre de visión no se modificó ni se evaluó, y el modelo se sirve como modelo de texto (p. ej., vLLM con `--language-model-only`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del base Qwen3.5-4B (familia `qwen3_5`, layout de imagen-texto a texto; torre de vision sin cambios y no evaluada) |
| Parametros totales | 4.659.865.088 (≈4,66 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en el repo; la model card recomienda `max_model_len` ≥ 16.384 y usar `-c 20480` en llama.cpp |
| Tipos de cuantizacion | Peso bf16 sin cuantizar; GGUF Q4_K_M y Q8_0 en el repo XLaw-JP-4B-GGUF |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos bf16 fusionados, ≈9 GB); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y mantiene su estructura de tipo transformer con componentes de visión sin alterar, que no se han evaluado ni se recomienda usar. El entrenamiento consta de dos fases documentadas: primero, una destilación con LoRA en bf16 de rango 64 durante 2 épocas a partir de las respuestas verificadas de XLaw-JP-27B a preguntas de examen de 2019-2023, preguntas sobre estatutos con contexto recuperado redactado por el 27B y revisiones de contratos (≈18.000 ejemplos); después, una segunda ronda con las respuestas correctas más cortas del propio modelo de 4B a las preguntas de 2019-2023 más 1.000 ejemplos de la fase 1.

No se emplearon materiales de examen de 2024-2026, ni ítems de 行政書士, 弁理士 o 宅建 de 2024-25, ni elementos de COLIEE, JBE-QA, LawQA o cláusulas de prueba de OI-Contract. Las fuentes gubernamentales (法務省, 特許庁, e-Gov y otras) se usaron bajo 公共データ利用規約 第1.0版 (PDL1.0), con mención de la fuente y trabajo de edición y transformación. Se probaron dos métodos adicionales y no se adoptaron: el promediado de pesos de las rondas 1 y 2 y la destilación on-policy con las distribuciones del 27B, cuyas respuestas a menudo se cortaban antes de la respuesta final. La decodificación recomendada es sin modo thinking, con temperatura 0,7, top-p 0,8, top-k 20, min-p 0, penalización de presencia 1,5 y hasta 8.192 tokens nuevos (la decodificación greedy entra en bucles en respuestas largas).

## Capacidades

- Generación de texto jurídico en japonés: respuestas a preguntas de examen de abogacía, redacción y revisión de contratos.
- Razonamiento jurídico multi-paso con apoyo de contexto recuperado (estatutos, resúmenes de jurisprudencia, guías).
- Respuesta a preguntas múltiples de materias administrativas: 宅建, 行政書士, 弁理士 短答 y de los conjuntos LawQA-JP y JBE-QA.
- Revisión de contratos: puntuación por fila en borradores (OI-Contract Draft) y recall de listas de verificación (OI-Contract Review).
- Soporte conversacional implícito: la model card muestra `llm.chat` y la API compatible con OpenAI del servicio alojado.
- Capacidad de visión heredada del base, sin evaluar y no recomendada.
- Modo thinking opcional mediante la etiqueta think del chat template (valor `enable_thinking`); desactivado por defecto y no recomendado en hardware de borde.
- No se documenta tool calling ni function calling.

## Casos de uso

- Preparación de exámenes de abogacía: el modelo alcanza puntuaciones medias de 96,8, 97,0 y 109,5 sobre 175 en los exámenes de 2024, 2025 y 2026 con recuperación ampliada, de modo que sirve para practicar preguntas de respuesta corta y revisar explicaciones con material citado.
- Asistente jurídico de primera línea en japonés: alimentar el prompt con 2,5-3k caracteres de artículos y resúmenes de casos pertinentes permite obtener respuestas fundamentadas en derecho vigente, con 16k de contexto disponible.
- Revisión de borradores de contratos: puntuaciones de 0,613 en OI-Contract Draft y 0,573 el modelo base sin ajustar, lo que lo hace útil como filtro previo para señalar cláusulas y listas de verificación antes de la revisión humana.
- Despliegue en el borde o en portátiles: con Q4_K_M en 2,8 GB puede ejecutarse con Ollama o llama.cpp (`llama-server` con `--jinja -c 20480`) en equipos con GPU modesta, sin conexión a servicios en la nube.
- Servicio de API compatible con OpenAI propio o alojado: el modelo se sirve con vLLM (`language_model_only=True`) o mediante la API de x-law.jp con recuperación integrada sobre estatutos, casos, directrices y ordenanzas municipales.
- Evaluaciones y benchmarking reproducible: el modelo y su receta acompañan a XLaw-Bench (≥ 0.1.1, `--rag5 --rag-size large`), útil para medir la variación entre el servidor vLLM y llama.cpp (86,5 en 2024 con llama.cpp sin cuantizar frente a 96,8 con vLLM).
- Divulgación y ayuda administrativa (宅建 y 行政書士): con recuperación estándar obtiene 32,8 y 29,0 sobre 50 en 宅建 2024 y 2025 y 0,641 de precisión en 行政書士 2024-25, lo que permite un asistente de consultas de trámites administrativos con aviso de revisión profesional.

## Benchmarks y rendimiento

Media de cuatro ejecuciones (semillas 0-3) con 8.192 tokens nuevos, según la model card; los exámenes de 2024-2026 están retenidos de todo el entrenamiento.

| Recuperación | Modelo | 2024 (aprobado 93) | 2025 (aprobado 81) | 2026 (aprobado 99) |
|---|---|---|---|---|
| amplia (≈1,7x) | XLaw-JP-4B | 96,8 | 97,0 | 109,5 |
| amplia (≈1,7x) | XLaw-JP-4B Q4_K_M (GGUF, llama.cpp) | 85,0 | 95,8 | 99,0 |
| amplia (≈1,7x) | XLaw-JP-4B Q8_0 (GGUF, llama.cpp, 2 ejec.) | 86,0 | 92,0 | 93,5 |
| estándar | XLaw-JP-4B | 84,5 | 90,3 | 99,8 |
| estándar | Qwen3.5-4B sin ajustar | 68,3 | 73,8 | 69,0 |
| estándar | XLaw-JP-27B (1 ejec.) | 115 | – | 116 |

Voto por mayoría sobre las mismas cuatro ejecuciones: 106 / 109 / 128 con recuperación amplia y 90 / 107 / 120 con recuperación estándar.

Otros benchmarks (recuperación estándar; las filas de contrato a libro cerrado; mismos prompts para todos los modelos):

| Benchmark | XLaw-JP-4B | Qwen3.5-4B sin ajustar | XLaw-JP-27B |
|---|---|---|---|
| 宅建 2024 / 2025, puntos /50 | 32,8 / 29,0 | 30,8 / 27,3 | aprueba |
| 行政書士 2024-25, exactitud | 0,641 | 0,606 | aprueba |
| 弁理士 短答 2024-25, exactitud | 0,342 | 0,329 | 0,473 |
| LawQA-JP, exactitud | 0,720 | 0,707 | 0,818 |
| JBE-QA, exactitud | 0,765 | 0,682 | (MCC 0,537) |
| OI-Contract Draft, puntuación por fila (1 ejec.) | 0,613 | 0,573 | 0,769 |
| OI-Contract Review, recall de checklist (1 ejec.) | 0,170 | 0,126 | 0,220 |

Notas de la model card: las filas GGUF se sirvieron con `llama-server` con los mismos ajustes de muestreo; el modelo sin cuantizar bajo llama.cpp obtuvo 86,5 en 2024 (2 ejecuciones), por lo que la brecha con vLLM procede de la pila de servicio y no de la cuantización, y Q4_K_M no pierde apenas nada frente a Q8_0. Las cifras del 27B son medias de una ejecución de su propia model card. El modo thinking empeoró 2025 aunque mejoró 2026, con respuestas ≈1,7x más largas.

## Requisitos de hardware

- Pesos bf16 completos: repositorio de 9,3 GB (≈9 GB de safetensors), lo que requiere al menos ~10-12 GB de VRAM o de memoria unificada para caber sin cuantizar.
- GGUF Q4_K_M: 2,8 GB, apto para portátiles y para GPU de consumo de ~4 GB de VRAM o de memoria compartida.
- GGUF Q8_0: aproximadamente la mitad del tamaño bf16 (el repositorio no detalla su cifra) y práctica en GPU de ~8-10 GB.
- GPU recomendadas: no se indican específicamente en la información disponible; el modelo está etiquetado como `edge`, de modo que está diseñado para consumo, no para aceleradores de centro de datos.
- Opciones de despliegue: vLLM (`language_model_only=True, max_model_len=16384`), llama.cpp (`llama-server -hf X-LawJapan/xlaw-jp-4b-GGUF:Q4_K_M --jinja -c 20480`), Ollama (`ollama run hf.co/X-LawJapan/xlaw-jp-4b-GGUF:Q4_K_M`), biblioteca transformers y la API alojada en `https://api.x-law.jp/v1` (compatible con OpenAI).
- Latencia y throughput: no disponibles; solo se conoce la magnitud de los cambios cualitativos (thinking ≈1,7x más de longitud, greedy entra en bucles).
- Muestreo recomendado que afecta al coste: hasta 8.192 tokens nuevos por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (examen de abogacía, retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLaw-JP-4B | ≈4,66 mil millones | ≈16k (`max_model_len` ≥ 16k) | 84,5-99,8 con recuperación estándar; 96,8-109,5 con amplia | Apache 2.0 | Hugging Face (safetensors, GGUF) y API alojada |
| Qwen3.5-4B (base, sin ajustar) | Base de 4B | No disponible | 68,3 / 73,8 / 69,0 | Apache 2.0 | Hugging Face |
| XLaw-JP-27B | 27B (aprox.) | No disponible | 115 (2024) y 116 (2026); LawQA-JP 0,818; 弁理士 0,473 | No disponible | Hugging Face |

El modelo de 4B mejora de forma consistente al Qwen3.5-4B sin ajustar en todos los benchmarks publicados y se aproxima al 27B en tareas con recuperación (LawQA-JP 0,720 frente a 0,818; JBE-QA 0,765 frente a MCC 0,537), a costa de una ventana de contexto documentada solo indirectamente y de una licencia específica no detallada para el modelo hermano de 27B.

## Limitaciones y advertencias

- No es asesoramiento jurídico: la model card exige que un profesional cualificado revise las salidas.
- La puntuación de JBE-QA puede estar inflada porque ese conjunto incluye exámenes anteriores de 2019-2023 cuyas respuestas sí están en los datos de entrenamiento.
- El modelo solo cubre japonés (`ja`); no hay datos de rendimiento en otros idiomas.
- La torre de visión del base no se ha modificado ni evaluado; usar el checkpoint como modelo de texto.
- La recuperación condiciona un rendimiento muy variable: sin contexto adecuado las puntuaciones bajan de 96,8-109,5 a 84,5-99,8, y se recomienda incluir 2,5-3k caracteres de artículos y resúmenes por pregunta.
- El modo thinking está desactivado por defecto; activarlo alarga las respuestas ≈1,7x y empeora el examen de 2025, por lo que no se recomienda en hardware de borde.
- La decodificación greedy produce bucles en respuestas largas; hay que usar muestreo (temperatura 0,7, top-p 0,8, top-k 20, penalización de presencia 1,5).
- El rendimiento depende de la pila de servicio: en llama.cpp el mismo modelo sin cuantizar logra 86,5 en 2024 frente a 96,8 en vLLM.
- Riesgo de alucinación en citas y normas no recuperadas: la model card no aporta tasas de error específicas.
- Licencia Apache 2.0 permitiría uso comercial del modelo, pero las fuentes gubernamentales se usan bajo PDL1.0 (versión 1.0), que exige atribución de la fuente; no hay indicaciones específicas sobre redistribución de los datos derivados.
- Sesgos lingüísticos o jurídicos específicos: no disponibles en la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/X-LawJapan/xlaw-jp-4b
- GGUF (llama.cpp / Ollama): https://huggingface.co/X-LawJapan/xlaw-jp-4b-GGUF
- Modelo mayor (27B): https://huggingface.co/X-LawJapan/xlaw-jp-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmark XLaw-Bench: https://huggingface.co/datasets/X-LawJapan/xlaw-bench
- Tabla de clasificación de XLaw-Bench: https://huggingface.co/datasets/X-LawJapan/xlaw-bench
- Servicio web y API alojada: https://x-law.jp/ (API compatible con OpenAI en `https://api.x-law.jp/v1`, modelo `xlaw-jp-4b`)
