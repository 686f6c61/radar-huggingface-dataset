# shashwatai/Hast-v2.1-2B-GGUF-15Matrix

## Resumen
Hast v2.1-2B-GGUF-15Matrix es una colección de cuantizaciones GGUF del modelo Hast v2.1-2B-SFT-GRPO, publicada por el usuario shashwatai bajo licencia Apache 2.0. El repositorio agrupa 15 artefactos resultantes de combinar cinco métodos de cuantización (M1_DKL_MEASURED, M2_UD_STATIC, M3_BACKBONE_BOOST, M4_STANDARD_IMAT y M5_VANILLA_NO_IMAT) con tres niveles de precisión (Q2, Q4 y Q8), generados en Modal L4 y evaluados en un torneo interno.
El modelo base tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para ejecución local en portátiles y GPUs de consumo. El repositorio incluye además un proyector multimodal ``mmproj-Hast-v2.1-2B-Q8_0.gguf`` y los resultados del torneo indican que la variante M1_DKL_MEASURED-Q4 es la mejor opción para portátiles con 8 GB de memoria.
Es relevante ahora porque documenta de forma reproducible el impacto real de la técnica de cuantización sobre calidad (KLD, top-1), comandos y capacidades visuales, algo poco frecuente en modelos de este tamaño.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no detallado en la model card) |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2 (~3,7–4,2 bpw), Q4 (~5,5–5,8 bpw), Q8 (~8,55 bpw); métodos M1_DKL_MEASURED, M2_UD_STATIC, M3_BACKBONE_BOOST, M4_STANDARD_IMAT, M5_VANILLA_NO_IMAT; proyector mmproj Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix), safetensors en el modelo base |

## Arquitectura y entrenamiento
No se proporciona en la model card el detalle arquitectónico del modelo base (número de capas, dimensiones ocultas, mecanismo de atención). El nombre del modelo base, ``Hast-v2.1-2B-SFT-GRPO``, sugiere un entrenamiento en dos fases: ajuste supervisado (SFT) seguido de optimización con GRPO (Group Relative Policy Optimization), técnica de aprendizaje por refuerzo utilizada habitualmente para mejorar razonamiento y seguimiento de instrucciones. El pipeline declarado en los metadatos del Hub es ``conversational``, y el modelo se asocia a un proyector multimodal, lo que indica capacidades de visión.
La innovación principal del repositorio no está en el modelo base, sino en el proceso de cuantización: se comparan cinco estrategias de generación de matriz de importancia (imatrix) frente a una línea base sin imatrix (M5_VANILLA_NO_IMAT) en tres niveles de precisión. Los resultados muestran que M1_DKL_MEASURED obtiene el mejor equilibrio global (avg_score 75,96; KLD media 0,02) y que el uso de imatrix es determinante: la variante vanilla cae a un avg_score de 61,22 y pierde completamente las capacidades visuales en Q2 (0 % en vis_hit, vis_text y vis_icon).

## Capacidades
- Generación de texto conversacional multi-turno (pipeline ``conversational``).
- Seguimiento de comandos e instrucciones estructuradas: el torneo mide ``cmd_cmdlet_pct``, ``cmd_ast_pct`` y ``cmd_f1_pct``, lo que sugiere capacidad para generar comandos con sintaxis parseable.
- Capacidades visuales: el repositorio incluye un proyector ``mmproj-Hast-v2.1-2B-Q8_0.gguf`` y el torneo evalúa reconocimiento de texto en imagen (vis_text), iconos (vis_icon) y parseo visual (vis_parse), con tasas superiores al 80–93 % en las variantes imatrix.
- Razonamiento reforzado por GRPO en el modelo base.
- Tool calling y function calling: no disponible explícitamente en la información.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento extendido (etiquetas think): no indicado en la información.

## Casos de uso
- Ejecución local en portátiles de 8 GB: la variante M1_DKL_MEASURED-Q4 (1352,4 MB) más el proyector Q8_0 está recomendada por el autor específicamente para este escenario, con latencia media de inferencia de 0,22 s por comando en GPU L4.
- Automatización de comandos y shells: el modelo se evaluó generando comandos con tasa de parseo AST del 96–98 % en Q4/Q8, lo que lo hace apto para asistentes de CLI que transforman lenguaje natural en invocaciones parseables.
- Análisis de capturas de pantalla o interfaces: el proyector multimodal permite extraer texto de imágenes (93,33 % de acierto en Q8) e identificar iconos (70–73 % en Q4/Q8), útil en agentes de automatización de GUI.
- Desarrollo de asistentes conversacionales en dispositivos con recursos limitados: el modelo de 1,88 B en Q2 ocupa tan solo 868–986 MB, permitiendo despliegue en hardware modesto.
- Evaluación de pipelines de cuantización: el repositorio funciona como benchmark reproducible (15 combinaciones, métricas KLD, top-1, F1, visual) para investigadores que comparan estrategias de imatrix.
- Prototipado con llama.cpp u Ollama: el formato GGUF nativo y la compatibilidad con ``endpoints_compatible`` facilitan su integración en entornos de inferencia estándar.
- Selección guiada por memoria: el autor proporciona métricas ``q4_score`` para que el desarrollador elija variante según el presupuesto de memoria del despliegue.

## Benchmarks y rendimiento
El autor publica un torneo interno de 15 combinaciones. La tabla siguiente resume los resultados agregados por método (tres niveles Q2/Q4/Q8):

| Método | Avg size (MB) | Avg KLD | Avg top-1 (%) | Avg AST (%) | Avg F1 (%) | Avg vis (%) | Avg icon (%) | Avg score | Q4 score |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M1_DKL_MEASURED | 1442,37 | 0,02 | 97,88 | 97,78 | 39,59 | 81,67 | 71,11 | 75,96 | 75,52 |
| M4_STANDARD_IMAT | 1427,80 | 0,04 | 97,02 | 96,67 | 39,35 | 80,00 | 70,00 | 74,84 | 75,79 |
| M2_UD_STATIC | 1452,03 | 0,03 | 97,49 | 98,33 | 38,35 | 78,33 | 67,78 | 74,27 | 74,32 |
| M3_BACKBONE_BOOST | 1416,83 | 0,03 | 97,40 | 96,11 | 39,22 | 78,33 | 67,78 | 73,77 | 75,25 |
| M5_VANILLA_NO_IMAT | 1427,80 | 0,22 | 93,67 | 97,78 | 31,22 | 53,33 | 45,56 | 61,22 | 73,89 |

A nivel individual destacan: M1_DKL_MEASURED-Q4 con KLD 0,004086 y top-1 del 98,706 %, y M4_STANDARD_IMAT-Q8 con top-1 del 99,725 % (KLD 0,000394). En Q4, M4_STANDARD_IMAT obtiene el mejor ``q4_score`` (75,79). Las métricas MMLU, HumanEval o GSM8K no están disponibles.

## Requisitos de hardware
- Q2 (868–986 MB): holgada en cualquier GPU de consumo con 2–4 GB de VRAM o CPU con RAM moderada.
- Q4 (1285–1352 MB): apta para portátiles con 8 GB de memoria compartida, como recomienda el autor; holgada en GPUs con 6–8 GB.
- Q8 (2012 MB): apta en GPUs con 4 GB o superior; requiere aproximadamente 2,5–3 GB de memoria total incluyendo el proyector Q8_0.
- GPU empleada para la evaluación: Modal L4; latencias medidas de 0,12–0,29 s por comando y 0,385–0,496 s en tareas visuales.
- Despliegue: formato GGUF, compatible con llama.cpp, Ollama y servidores compatibles con ``endpoints_compatible``; vLLM y TGI no se mencionan explícitamente en la información.
- Throughput y latencia fuera de L4: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hast v2.1-2B-GGUF-15Matrix | 1,88 B | no disponible | Apache 2.0 | HF, GGUF | 15 variantes, proyector multimodal |
| Gemma 2 2B | ~2,6 B | 8K | Gemma Terms | HF, GGUF | Modelo multilingüe oficial de Google |
| Phi-3 Mini | 3,8 B | 4K/128K | MIT | HF, GGUF, ONNX | Fuerte en razonamiento y código |
| Qwen2 1.5B | 1,5 B | 32K | Apache 2.0 | HF, GGUF | Multilingüe, sin proyector multimodal |

La comparativa con modelos de terceros no aporta cifras de rendimiento porque no hay benchmarks comparables en la información disponible; la tabla se limita a datos públicos habituales y no a resultados de este repositorio.

## Limitaciones y advertencias
- El ID del modelo indica descargas 0 y likes 0: no hay validación externa ni comunidad que haya verificado el rendimiento.
- Los benchmarks provienen únicamente del torneo interno del autor y miden tareas muy específicas (comandos y visión); no hay resultados en benchmarks estándar.
- La variante sin imatrix (M5_VANILLA_NO_IMAT) en Q2 pierde por completo las capacidades visuales (0 % en vis_hit, vis_text y vis_icon) y reduce su ``cmd_f1`` a 13,81 %: evitar en producción.
- La model card no documenta el contexto máximo, idiomas, datos de entrenamiento ni arquitectura interna del base; no es posible evaluar sesgos ni calidad multilingüe.
- Riesgo de alucinación no cuantificado; las métricas de F1 (39–41 %) indican margen de mejora en generación de comandos precisos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base ``Hast-v2.1-2B-SFT-GRPO`` procede del mismo autor y su documentación es igualmente escasa; conviene revisar el repositorio base antes de producción.
- El contexto y latencias solo se han medido en L4; en hardware doméstico el rendimiento será sustancialmente distinto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/shashwatai/Hast-v2.1-2B-GGUF-15Matrix
- Modelo base: https://huggingface.co/shashwatai/Hast-v2.1-2B-SFT-GRPO
- Otros enlaces (paper, blog, demo): no disponible.
