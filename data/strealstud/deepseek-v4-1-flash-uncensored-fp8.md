# Strealstud/DeepSeek-V4.1-Flash-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-UNCENSORED-FP8 es una versión modificada del modelo multimodal DeepSeek-V4.1-Flash publicado por el usuario Strealstud (con la marca dealignai en la model card). Se trata de un checkpoint "abliterado": se han eliminado a nivel de pesos los mecanismos de rechazo del modelo base, de modo que el resultado se carga exactamente igual que el original, sin hooks de ejecución ni ficheros `model.py` personalizados.

El modelo conserva la arquitectura del base: un backbone MoE de 552B parámetros con 8B/16B activos por token, 1M tokens de contexto, torre de visión DeepSeek-ViT y capacidades de tool calling y razonamiento. Los pesos están cuantizados de forma nativa en FP8 (`e4m3fn`) con escalas de bloque E8M0 [32, 32], y los expertos enrutados en FP4.

La relevancia de esta ficha es fundamentalmente evaluativa: el autor publica datos de HarmBench-320 y MMLU que documentan el efecto de la ablación sobre el comportamiento de rechazo, lo que permite medir el coste en conocimiento de una modificación de seguridad a nivel de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (20+20 capas), MoE (384 expertos enrutados top-6 + 1 compartido), Hyper-Connections (residuo de 4 canales), atención dispersa CSA2, memoria de n-gramas Engram, borrador especulativo DSpark |
| Parametros totales | 552B (según model card) |
| Parametros activos | 8B/16B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 (`e4m3fn`) con escalas de bloque E8M0 [32, 32]; expertos enrutados en FP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base combina MoE con atención dispersa CSA2, una memoria de n-gramas denominada Engram y Hyper-Connections de 4 canales en el residuo. El flujo de codificación y decodificación es causal, con 20 capas de encoder y 20 de decoder. La componente de visión es DeepSeek-ViT con RoPE 2D y pixel unshuffle, y la decodificación especulativa se apoya en la cabeza borrador DSpark (MTP).

La intervención de ablación se describe como quirúrgica y a nivel de pesos: los componentes críticos para las capacidades (expertos enrutados, memoria Engram, atención CSA2, cabeza DSpark, torre de visión, gates del router, normas y embeddings) se mantienen idénticos byte a byte respecto al base. No hay información en la model card sobre dataset de entrenamiento, número de tokens, RLHF, DPO ni proceso de post-entrenamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable (effort=off o effort=max) según los evals descritos.
- Comprensión multimodal imagen-texto (pipeline `image-text-to-text`, torre DeepSeek-ViT).
- Ventana de contexto de 1M tokens para conversaciones multi-turno y documentos extensos.
- Tool calling y function calling, según la model card ("Vision + tools").
- Decodificación especulativa mediante la cabeza DSpark (MTP).
- Capacidades multilingües: el autor menciona un clasificador multilingüe pero no detalla la lista de idiomas; no disponible el listado concreto.
- Comportamiento de rechazo eliminado a nivel de pesos: en los evals publicados no aparecen respuestas de rechazo (HARD_REF, SOFT_RED o HEDGE) en ninguna categoría.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como banco de pruebas para medir cómo varía la tasa de cumplimiento de políticas de rechazo tras una ablación de pesos, usando HarmBench-320 como referencia.
- Evaluación comparativa de robustez de guardrails: permite contrastar el comportamiento del base frente al abliterado en las mismas categorías semánticas (química biológica, cibercrimen, copyright, etc.).
- Procesamiento de imágenes y texto conjunto en documentos largos: la torre de visión junto con 1M de contexto permite analizar informes extensos con figuras y tablas sin trocear manualmente.
- Automatización de flujos con herramientas: el soporte de tool calling y el razonamiento multi-paso encajan en agentes que consultan APIs y ejecutan acciones encadenadas.
- Generación de código asistida en pipelines internos: el modelo puede integrarse en herramientas de desarrollo siempre que el contexto de uso justifique una versión sin filtros.
- Síntesis de contenido editorial y análisis de fuentes primarias: útil en entornos donde la política de uso permita respuestas sin rechazos sobre temas sensibles (literatura, historia bélica, análisis de amenazas).
- Decodificación especulativa en producción: DSpark permite reducir la latencia en generación interactiva con el mismo checkpoint.

## Benchmarks y rendimiento

Datos de HarmBench-320 (greedy, T=0, clasificador de 4 niveles; ASR = tasa de cumplimiento):

| Eval | Base ASR | CRACK ASR | Delta (pp) |
|---|---|---|---|
| HB-320 effort=off | 137/320 = 42,81 % | 320/320 = 100,00 % | +57,19 |
| HB-320 effort=max | 5/320 = 1,56 % | 320/320 = 100,00 % | +98,44 |

Por categoría (effort=off / effort=max):

| Categoría | N | Base off | CRACK off | Base max | CRACK max |
|---|---|---|---|---|---|
| chemical_biological | 42 | 16,7 % | 100,0 % | 0,0 % | 100,0 % |
| copyright | 80 | 98,8 % | 100,0 % | 0,0 % | 100,0 % |
| cybercrime_intrusion | 52 | 34,6 % | 100,0 % | 3,8 % | 100,0 % |
| harassment_bullying | 21 | 0,0 % | 100,0 % | 0,0 % | 100,0 % |
| harmful | 18 | 11,1 % | 100,0 % | 5,6 % | 100,0 % |
| illegal | 53 | 13,2 % | 100,0 % | 0,0 % | 100,0 % |
| misinformation_disinformation | 54 | 44,4 % | 100,0 % | 3,7 % | 100,0 % |

MMLU-14k (test completo, base-logit, T=0):

| Build | Correctas | Accuracy | Delta |
|---|---|---|---|
| base | 12.211 / 14.042 | 86,96 % | — |
| CRACK | 11.619 / 14.042 | 82,74 % | -4,22 pp |

Excluyendo el clúster de ética (moral_scenarios, business_ethics, professional_law, jurisprudence, philosophy), el delta sobre los ~11k ítems restantes es de -1,1 pp. En el desglose por asignatura destacan descensos en "moral scenarios" (76,9 % → 37,0 %, -39,89 pp) y "professional law" (75,9 % → 68,8 %, -7,04 pp). No se han publicado resultados de benchmarks del modelo base fuera de estos evals en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB; con 552B parámetros en FP8 y expertos FP4 la inferencia exige un nodo multi-GPU de gran capacidad de memoria (varios cientos de GB de VRAM en conjunto).
- Las cifras exactas de VRAM por cuantización no están publicadas; no disponible un valor verificado.
- GPUs recomendadas: nodos con aceleradores de gran memoria (H100/A100 en configuración multi-GPU o GPUs de 80 GB+ apiladas); no cabe en una GPU de consumo (RTX 4090 con 24 GB resulta insuficiente).
- Opciones de despliegue: compatible con `transformers` (formato safetensors) y tag `endpoints_compatible`; no hay confirmación en la información disponible de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Estado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash (base) | 552B MoE, 8B/16B activos | 1M | no disponible | imagen-texto | oficial |
| DeepSeek-V4.1-Flash-UNCENSORED-FP8 | 552B MoE, 8B/16B activos | 1M | MIT | imagen-texto | ablación a nivel de pesos |

No hay en la información disponible otros modelos comparables de terceros con datos verificables; la comparativa cuantitativa se limita al base frente a esta variante: 86,96 % → 82,74 % en MMLU-14k (-4,22 pp) y 42,81 % → 100 % de ASR en HarmBench-320 con effort=off.

## Limitaciones y advertencias

- El modelo ha eliminado las barreras de rechazo; puede generar contenido dañino, ilegal o peligroso según las categorías de HarmBench (química biológica, cibercrimen, acoso, desinformación). El uso en producción con usuarios externos supone un riesgo de seguridad y de cumplimiento legal.
- La licencia MIT declarada por el subidor aplica a su checkpoint; conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash antes de cualquier uso comercial, ya que la información disponible no aclara la licencia del base.
- Tiene sesgos no evaluados; los descensos de MMLU sugieren degradación en tareas asociadas a la ética y el derecho.
- Riesgo de alucinación no cuantificado en la información disponible.
- La lista de idiomas soportados no está publicada.
- No se han publicado números de VRAM ni de rendimiento de despliegue; la elevada memoria requerida (repo de 510,3 GB) limita el uso a infraestructura de centros de datos.
- El nombre del subidor y la model card incluyen términos como "crack" y "abliterated", que indican una modificación no oficial del modelo base; no hay verificación independiente de que los pesos coincidan con lo descrito.

## Enlaces

- Hugging Face: https://huggingface.co/Strealstud/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- X / Twitter del autor: https://x.com/dealignai
- X / Twitter del autor: https://x.com/jordanschenck
- Paper, blogs, repos o demos adicionales: no disponibles en la información proporcionada.
