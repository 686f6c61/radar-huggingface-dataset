# Suvir-Misra/Nyaya-Qwen4-35B-A3B-39Domain-MoE

## Resumen

Nyaya-Qwen4-35B-A3B-39Domain-MoE es un modelo de lenguaje especializado en derecho indio, desarrollado por Suvir-Misra sobre el backbone `mlx-community/Qwen4-35B-A3B-4bit-text` (arquitectura Qwen4 MoE cuantizada a 4 bits en formato MLX). El modelo combina 39 especialistas de dominio legal indio mediante LoRAs, un núcleo compartido de razonamiento jurídico IRAC de 24 capas y dos expertos adicionales: uno de crítica de borradores legales (Expert 40) y otro de arbitraje con lógica ternaria (Expert 41).

El problema que resuelve es el razonamiento jurídico estructurado en el contexto del ordenamiento indio: enrutamiento a dominios legales concretos, recuperación aumentada con ColdStore y jurisprudencia del Tribunal Supremo, y verificación de consistencia lógica en las respuestas. Es relevante porque demuestra un patrón de composición modular (soup de LoRAs + expertos de crítica y arbitraje) sobre un modelo MoE cuantizado, con evaluaciones publicadas en benchmarks legales indios.

La información disponible es limitada en cuanto a especificaciones del backbone base (parámetros, contexto, idiomas del modelo original), ya que la model card se centra en la composición de expertos y los resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`Qwen4MoeForConditionalGeneration`), cuantización afín 4-bit con `group_size=64` |
| Parametros totales | No disponible en la información proporcionada (el identificador indica 35B-A3B, dato no verificado) |
| Parametros activos | No disponible en la información proporcionada (el identificador indica A3B, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX, afín, `group_size=64`) |
| Idiomas soportados | Inglés (`en`) según los metadatos del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); repo de 73,3 GB; adaptadores LoRA en safetensors por dominio |

## Arquitectura y entrenamiento

El modelo parte de un backbone MoE Qwen4 cuantizado a 4 bits en MLX y le superpone una composición de 41 expertos: 39 especialistas por dominio legal indio (LoRAs por dominio en `domain_experts/<domain>.safetensors`), un núcleo compartido de razonamiento IRAC de 24 capas (`rank=16`, `alpha=32`), el Expert 40 (`expert40_critique`) y el Expert 41 (`expert41_arbiter`). El backbone raíz incorpora un soup de Stage 7 más los 39 dominios con pesos `0.70 / 0.30` sobre las 6 capas superiores. El enrutamiento se realiza con `scripts/domain_router_41.py` (`route_41(query)`), que selecciona el especialista de dominio junto con el núcleo IRAC y los expertos de crítica y arbitraje.

El entrenamiento de las etapas 1 a 7 combinó SFT con LogicCoT y máscara de respuesta, soup de checkpoints con SWA, DPO anclado a referencias, entrenamiento negativo y replay de RAG ColdStore sobre los 39 dominios legales indios. Se declara una descontaminación estricta: se excluyeron 75 ítems de evaluación de `adalat-ai`, 75 ítems públicos de Q&A y 100 ítems de `New-HF-100` del entrenamiento de Stage 7. Los Expert 40 y 41 se inicializaron como LoRA de 24 capas (`rank=16`, `alpha=32`, `scale=2.0`, `dropout=0.05`) warm-started desde el núcleo Stage 7, con objetivo de entropía cruzada (`label_smoothing=0.05`) más pérdida de margen por pares (`0.25 * logaddexp(0, -margin)`) y LR coseno (`2.5e-5 -> 2e-6`). El Expert 40 se entrenó 2 épocas sobre 240 ejemplos estratificados de crítica de borradores en 7 disposiciones legales indias (`cpc_13_foreign` retenido); el Expert 41, 2 épocas sobre 288 ejemplos con tríos contrafactuales, reglas de umbral `K-of-3` y reglas derrotables (`cpc_13_foreign` y `V3_transfer` retenidos).

## Capacidades

- Generación de texto y razonamiento jurídico en el ámbito del derecho indio.
- Enrutamiento a 39 dominios legales especializados mediante router dedicado.
- Razonamiento estructurado con núcleo IRAC compartido (Issue, Rule, Application, Conclusion).
- Recuperación aumentada con ColdStore y jurisprudencia del Tribunal Supremo.
- Crítica de borradores legales (Expert 40): clasificación en `valid`, `error` (inversión de polaridad o de hechos) y `scope` (exceso de alcance o incertidumbre).
- Arbitraje final (Expert 41): lógica ternaria (`no`/`maybe`/`yes`) y consistencia contrafactual entre votos de expertos.
- Evaluación de reglas con umbral (`K-of-3`) y reglas derrotables (`A and ((not B) or C)`).
- Capacidades multilingües: no disponible (los metadatos indican solo inglés).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistencia en consultas legales sobre derecho indio: el router selecciona el especialista de dominio y el núcleo IRAC produce respuestas estructuradas; adecuado para consultas de GST, contratos, limitaciones, arbitraje, IBC, evidencia y títulos valores.
- Revisión de borradores legales: el Expert 40 clasifica borradores candidatos como válidos, erróneos o con exceso de alcance, útil en pipelines de control de calidad documental.
- Verificación de consistencia lógica en dictámenes: el Expert 41 aplica lógica ternaria y consistencia contrafactual sobre las respuestas de los especialistas, para detectar contradicciones antes de entregar el resultado.
- Sistemas RAG jurídicos: integración con ColdStore y jurisprudencia del Tribunal Supremo para respuestas fundamentadas en fuentes recuperadas (96,0 % en el benchmark de 25 casos con enrutamiento).
- Evaluación automatizada de exámenes legales: el modelo alcanza 61,3 % en `adalat-ai/indian-legal-exam-benchmark` en modo closed-book, útil para generar y corregir preguntas de preparación de oposiciones jurídicas.
- Clasificación de reglas normativas con umbral o condiciones derrotables: el Expert 41 evalúa reglas `K-of-3` y fórmulas derrotables, aplicable a sistemas de decisión jurídica automatizada.
- Análisis de los nuevos códigos penales indios (BNS/BNSS/BSA): 92,0 % en el benchmark `GSMS-B`, útil para consultas sobre la reforma penal.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Puntuación | Exactitud | Notas |
|---|---:|---:|---|
| Routed ColdStore RAG (25 casos) | 24/25 | 96,0 % | Enrutamiento de dominio 25/25 (100,0 %) |
| New-HF-100 Q&A no visto | 75/100 | 75,0 % | Traffic Law 20/20 (100,0 %); `yugarora2` 39/50 (78,0 %); `CelesteImperia` 16/30 (53,3 %) |
| `GSMS-B` BNS/BNSS/BSA | 23/25 | 92,0 % | Nuevos códigos penales retenidos |
| `jizzu/llama2_indian_law_validation` (test) | 17/20 | 85,0 % | Split de validación retenido |
| `adalat-ai/indian-legal-exam-benchmark` (closed-book) | 46/75 | 61,3 % | Pico Stage 5: 51/75 (68,0 %), Pass@5 74,7 %, Maj@5 76,0 % en `clat_pg` |

Evaluaciones de los Expert 40 y 41:

| Experto | Benchmark | Antes (zero-shot) | Después |
|---|---|---:|---:|
| `expert40_critique` | Crítica de borradores `cpc_13_foreign` retenido (/54) | 30/54 (55,6 %) | 54/54 (100,0 %) |
| `expert41_arbiter` | Benchmark lógico V6/V8 retenido de 90 ítems (/90) | 24/90 (26,7 %) | 68/90 (75,6 %) |
| — `cpc_13_foreign` (/36) | Cribado estatutario retenido | 12/36 (33,3 %) | 36/36 (100,0 %) |
| — Grupos contrafactuales de 3 vías (/12) | Tríos `absent` / `unknown` / `established` | 0/12 (0,0 %) | 12/12 (100,0 %) |
| — `V3_transfer` (/54) | Paráfrasis de políticas de 3 variables no vistas | 12/54 (22,2 %) | 32/54 (59,3 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 73,3 GB e incluye backbone más adaptadores, pero el tamaño de los pesos del backbone no está desglosado. El recuento de parámetros del identificador no debe usarse para inferir VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; requiere MLX, lo que implica hardware Apple Silicon.
- Opciones de despliegue: `mlx-lm` con soporte de `qwen4_moe` (`mlx-lm >= 0.32.3` / PR `#2140`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El único punto de referencia interno es el backbone base `mlx-community/Qwen4-35B-A3B-4bit-text`, sobre el que se añaden los 41 expertos; no hay datos de su rendimiento en los benchmarks legales para comparar.

## Limitaciones y advertencias

- Los metadatos declaran únicamente inglés (`en`), por lo que el soporte multilingüe no está garantizado.
- El modelo está especializado en derecho indio; su rendimiento fuera de ese ámbito no está evaluado.
- El Expert 41 obtiene 59,3 % en el subconjunto `V3_transfer` (paráfrasis de políticas de 3 variables no vistas), lo que indica generalización limitada a formulaciones no vistas.
- El benchmark `adalat-ai` closed-book baja de 68,0 % (pico Stage 5) a 61,3 % en la versión evaluada, y `CelesteImperia` queda en 53,3 %.
- El modelo está cuantizado a 4 bits, lo que puede degradar la precisión respecto al backbone en precisión completa.
- Dependencia estricta de `mlx-lm >= 0.32.3` con soporte `qwen4_moe`; no hay constancia de soporte en otros motores de inferencia.
- Riesgo de alucinación no cuantificado en la información disponible; el Expert 40 y el Expert 41 están diseñados para mitigar errores de polaridad, alcance y consistencia lógica, pero no hay métricas de tasa de alucinación.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base.
- El repositorio tiene 93 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Nyaya-Qwen4-35B-A3B-39Domain-MoE
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Repositorio de scripts citado en la model card: `scripts/domain_router_41.py`, `scripts/domain_router_39.py` (dentro del repositorio del modelo)
- Benchmark `adalat-ai/indian-legal-exam-benchmark` (referenciado en la model card)
- Benchmark `jizzu/llama2_indian_law_validation` (referenciado en la model card)
- PR de `mlx-lm` citado: `#2140` (soporte `qwen4_moe`)
