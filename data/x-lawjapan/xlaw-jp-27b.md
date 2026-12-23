# X-LawJapan/xlaw-jp-27b

## Resumen

XLaw-JP-27B es un modelo de lenguaje especializado en derecho japones, desarrollado por X-LawJapan mediante fine-tuning de Qwen/Qwen3.8-27B (licencia Apache 2.0). El modelo resuelve la necesidad de un asistente legal open source capaz de responder cuestiones de derecho japones con recuperacion de estatutos y jurisprudencia, y esta disenado para ejecutarse en una unica GPU de 48 GB en formato FP8.

Con 27.000 millones de parametros, el modelo se presenta como el mejor en ocho tareas legales japonesas entre los modelos open de 12-33B evaluados con prompts y recuperacion identicos, y el unico que aprueba la seccion de opcion multiple del examen de abogacia japones en 2024, 2025 y 2026. Incluye un adaptador LoRA opcional para revision y redaccion de contratos, y se distribuye junto a un benchmark propio (XLaw-Bench) y una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B, vision-language layout) |
| Parametros totales | 27B (no verificado en el recuento de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (para inferencia en GPU de 48 GB); bf16 en safetensors |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 mergeado); adaptador LoRA rank 32 separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, una arquitectura transformer multimodal (vision-language) cuyo tower de vision permanece sin cambios respecto al modelo base y no fue evaluado. El checkpoint se guarda en el layout del modelo base y debe servirse como modelo de texto, por ejemplo con vLLM usando `--language-model-only`. El fine-tuning se realizo con QLoRA sobre 150 respuestas verificadas del modelo base a preguntas del examen de abogacia japones (司法試験 短答式) de 2019-2023, conservando solo las que coincidian con la clave oficial, y sobre 91 revisiones de contratos de clausulas del 特許庁 OIモデル契約書. No se usaron materiales de examen de 2024 o 2026, datos de COLIEE ni items de JBE-QA.

El adaptador LoRA opcional (rank 32, E17c) se entreno con 557 revisiones de clausulas de contratos modelo gubernamentales (农林水产省、经济产业省、国土交通省) en los que se introdujeron problemas unilateralizados conocidos. El modelo no emplea tecnicas de RLHF o DPO documentadas; la mejora se basa en fine-tuning supervisado sobre datos verificados. Las fuentes gubernamentales se usan bajo la licencia 公共データ利用規約 第1.0版 (PDL1.0).

## Capacidades

- Generacion de texto y respuesta a preguntas de derecho japones (law QA).
- Razonamiento juridico y resolucion de preguntas de opcion multiple del examen de abogacia (司法試験 短答式) y del examen de agente de patentes (弁理士 短答).
- Revision y redaccion de contratos mediante el adaptador LoRA opcional.
- Recuperacion de estatutos, jurisprudencia, guias y ordenanzas municipales a traves del stack de retrieval asociado (gateway incluido en el repositorio de codigo).
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI y del servidor MCP (`https://api.x-law.jp/v1/mcp`).
- Capacidades de agente y razonamiento multi-paso mediante el modo "deep" (`xlaw-jp-deep`).
- Modo de pensamiento configurable: la decodificacion recomendada usa `enable_thinking=False`; el modelo base soporta etiquetas think.
- Capacidad multilingue limitada al japones (unico idioma declarado).
- Capacidad de vision heredada del modelo base, no evaluada.

## Casos de uso

- **Asistencia legal con recuperacion**: el modelo esta disenado para usarse con recuperacion de estatutos y jurisprudencia; sin contexto de retrieval, el modelo base pierde 20-33 puntos por ejecucion de examen. El gateway de retrieval incluido en `serve/` gestiona esta integracion.
- **Resolucion de examenes de opcion multiple**: para preguntas de examen se recomienda votacion por mayoria sobre cuatro muestras (`vote@4`), con la que el modelo alcanza 130/175 en 2026, 129/175 en 2024 y 120/175 en 2025, siendo el unico modelo open evaluado que aprueba los tres anos.
- **Revision de contratos en produccion**: con el adaptador LoRA `contract-adapter/` (rank 32), el modelo alcanza un recall de checklist de 0.240 en OI-Contract Review y una puntuacion de fila de 0.829 en OI-Contract Draft, superando a los modelos comparados en redaccion.
- **Redaccion de clausulas contractuales**: el adaptador permite generar borradores de clausulas a partir de contratos modelo gubernamentales, con una puntuacion de 0.829 en OI-Contract Draft.
- **API de atencion legal sin GPU**: el modelo se sirve como API compatible con OpenAI en `https://api.x-law.jp/v1` (modelos `xlaw-jp` y `xlaw-jp-deep`) a ¥10 por respuesta, con busquedas de estatutos, casos y ordenanzas gratuitas hasta 1.000 llamadas al mes.
- **Integracion en pipelines de agentes juridicos**: mediante el endpoint MCP y el soporte de tool calling, el modelo puede integrarse en flujos de trabajo que consulten bases de estatutos y jurisprudencia de forma automatizada.
- **Demo web de Q&A legal**: el modelo alimenta X-Law Agent Beta (`https://x-law.jp/`), con Q&A legal, revision y redaccion de contratos, y busqueda de casos y estatutos.

## Benchmarks y rendimiento

Resultados del paper (mismos prompts y retrieval para todos los modelos; baselines con una sola ejecucion):

| Benchmark | Este modelo | Gemma 4 12B | LLM-jp-4.1 33B (thinking) | Qwen3-Swallow 32B (thinking) |
|---|---|---|---|---|
| 司法試験 短答式 2026, puntos /175 (aprobado 99) | **130** (vote@4) | 101 | 92 | 82 |
| 司法試験 短答式 2024, puntos /175 (aprobado 93) | **129** (vote@4) | 90 | 100 | 96 |
| 司法試験 短答式 2025, puntos /175 (aprobado 81) | **120** (vote@4) | 87 | 88 | 85 (suspende) |
| Benrishi-MC (弁理士 短答 2024-25), exactitud | **0.517** (vote@4) | 0.350 | 0.383 | 0.383 |
| LawQA-JP, exactitud | 0.821 (vote@4) | 0.821 | 0.793 | 0.800 |
| JBE-QA (muestra de 200 items), MCC | 0.537 | 0.534 | 0.600 | **0.660** |
| OI-Contract Review, recall de checklist (con adaptador) | 0.240 | 0.228 | 0.169 | 0.173 |
| OI-Contract Draft, puntuacion de fila (con adaptador) | **0.829** | 0.794 | 0.759 | 0.692 |

Ejecuciones unicas (sin votacion): media de 115.8 (2026) y 115.0 (2024). Claude Opus 5.5, a libro cerrado, obtiene 171 y 173; en revision de contratos alcanza 0.475.

## Requisitos de hardware

- VRAM estimada para inferencia: 48 GB en FP8 para una unica GPU (requisito declarado por el autor); en bf16 el repo ocupa 56.5 GB.
- GPU recomendadas: una GPU de 48 GB (por ejemplo, A6000, L40S o A100 40GB no confirmada); el autor indica explicitamente "one 48 GB GPU (FP8)".
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en FP8 segun los requisitos declarados.
- Opciones de despliegue: vLLM con `--language-model-only` (script `serve/start_vllm.sh` incluido), gateway de retrieval con uvicorn (`serve.gateway:app`), y API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 司法試験 2026 (vote@4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLaw-JP-27B | 27B | no disponible | 130/175 | Apache 2.0 | Hugging Face + API |
| Gemma 4 12B | 12B | no disponible | 101/175 | no disponible | no disponible |
| LLM-jp-4.1 33B (thinking) | 33B | no disponible | 92/175 | no disponible | no disponible |
| Qwen3-Swallow 32B (thinking) | 32B | no disponible | 82/175 | no disponible | no disponible |

XLaw-JP-27B supera a los tres modelos comparados en el examen de 2026, es el unico que aprueba los tres anos evaluados (2024-2026) y lidera en seis de las ocho tareas legales del benchmark. En JBE-QA (MCC), sin embargo, Qwen3-Swallow 32B obtiene 0.660 frente al 0.537 de XLaw-JP-27B.

## Limitaciones y advertencias

- No es asesoramiento legal: las salidas deben ser revisadas por un profesional cualificado.
- Las puntuaciones publicadas dependen del contexto de retrieval; sin el, el modelo base pierde 20-33 puntos por ejecucion de examen.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el autor advierte que las respuestas son informacion de referencia y no asesoramiento legal; las respuestas deben verificarse.
- Limitacion de idioma: solo japones (ja); no se declara soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el modelo base Qwen3.8-27B tambien es Apache 2.0. Las fuentes gubernamentales usadas en el entrenamiento estan bajo PDL1.0, con obligacion de atribucion.
- El adaptador de contratos no debe usarse para preguntas de examen.
- La decodificacion greedy entra en bucle en respuestas largas; se recomienda temperature 0.7, top-p 0.8, top-k 20, min-p 0, presence penalty 1.5 y 8.192 tokens nuevos para respuestas de examen.
- El tower de vision no fue evaluado; el modelo debe servirse como modelo de texto.
- El recuento de parametros no esta verificado por Hugging Face; no se debe inferir tamano de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/X-LawJapan/xlaw-jp-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2610.39227
- Benchmark XLaw-Bench: https://huggingface.co/datasets/X-LawJapan/xlaw-bench
- Leaderboard: https://huggingface.co/spaces/X-LawJapan/xlaw-bench-leaderboard
- Demo web: https://x-law.jp/
- Documentacion API: https://x-law.jp/api
- OpenAPI: https://x-law.jp/openapi.json
- Endpoint MCP: https://api.x-law.jp/v1/mcp
