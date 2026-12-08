# OmKadam16/scn5a-lof-v7

## Resumen

scn5a-lof-v7 es un modelo computacional especializado en la predicción del efecto funcional de variantes missense en el gen SCN5A, que codifica el canal de sodio Nav1.5 (UniProt Q14524). Lo desarrolla OmKadam16 y se distribuye como un paquete de puntuaciones precalculadas para las 38.304 variantes missense posibles del gen, junto con un motor de inferencia en Rust y un servidor MCP para su uso desde agentes. No es un modelo de lenguaje generativo al uso, sino un ensemble de cabezas ESM-2/ESM-1v plegadas con un stacker y un paso de calibración que produce dos salidas: `lof_score` (probabilidad de pérdida de función) y `fraction_normal_current` (estimación calibrada de la corriente de sodio máxima respecto al tipo silvestre).

El problema que aborda es la clasificación de variantes de significado incierto en un canal iónico de relevancia clínica directa en arritmias hereditarias (síndrome de Brugada, síndrome de QT largo tipo 3). El modelo se posiciona explícitamente como herramienta de investigación, no de decisión clínica. Su valor diferencial frente a AlphaMissense no es la discriminación —donde queda en empate estadístico— sino la estimación cuantitativa de corriente, la apertura de pesos y código, la latencia de milisegundos en consultas y la exposición vía protocolo MCP.

La relevancia temporal viene de su enfoque de publicación: el autor reporta honestamente que no alcanza el umbral pre-registrado de AUROC 0,90 y documenta la comparación con AlphaMissense y con una cabeza ESM-2 650M, además de empaquetar el modelo como servidor MCP para agentes. La arquitectura subyacente combina proteína-lenguaje (ESM-2/ESM-1v) con features estructurados (AlphaFold, gnomAD v4.1, AlphaMissense) y medidas funcionales de Kroncke 2020 y O'Neill 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cabezas ESM-2/ESM-1v plegadas + stacker + calibración (bundle.json) |
| Parametros totales | no disponible (el bundle incluye cabezas ESM-2/ESM-1v; no se especifica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; opera sobre variantes puntuales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `bundle.json` (modelo exportado) y `scn5a_scores.csv` (tabla de puntuaciones); motor de inferencia en Rust |

## Arquitectura y entrenamiento

El modelo no es un transformer generativo sino un pipeline de puntuación de variantes. Combina representaciones de proteína-lenguaje (ESM-2 y ESM-1v, de Meta AI, licencia MIT) con features derivados de AlphaMissense (puntuaciones de patogenicidad), gnomAD v4.1 (recuentos alélicos) y AlphaFold (estructura AF-Q14524). Sobre estas representaciones se apilan cabezas ("folded ESM heads") y un stacker que produce la puntuación final, seguido de un paso de calibración que mapea la salida a `fraction_normal_current`.

El entrenamiento usa medidas de corriente de pico de Kroncke 2020 y O'Neill 2026. La definición operativa de pérdida de función es corriente de pico ≤ 50 % del tipo silvestre; la ganancia de función no se modela. La validación se hizo sobre 88 variantes bloqueadas (33 LoF, 55 no LoF) con bloques de 20 residuos nunca vistos en entrenamiento, lo que evita fuga de información entre posiciones cercanas. El autor indica que las variantes usadas en entrenamiento tienen puntuaciones in-sample, un caveat relevante para interpretar la tabla CSV. La reproducción se documenta en el repositorio de código mediante `python -m zoo.jobs.release_v7`.

## Capacidades

- Predicción de pérdida de función para las 38.304 variantes missense de SCN5A, con `lof_score` (mayor = más probable LoF).
- Estimación calibrada de corriente de sodio de pico respecto al tipo silvestre (`fraction_normal_current`).
- Consulta de variantes por notación HGVS o por identificador corto (p. ej. `R1193Q`, `p.Arg1193Gln`), con soporte opcional de numeración MANE (`--mane`).
- Motor de inferencia en Rust con parsing de variantes y ejecución de ESM-2/ESM-1v en Rust puro.
- Servidor MCP (`mcp_server/scn5a_server.py`) con las herramientas `score_scn5a_variants` y `scn5a_model_info`, para uso desde Claude y otros agentes compatibles con MCP.
- Las respuestas del servidor MCP incorporan automáticamente los caveats de uso (investigación, no clínico).
- No soporta tool calling genérico, agentes multi-paso, visión, audio ni capacidades multilingües: su alcance es estrictamente la puntuación de variantes.

## Casos de uso

- Triaje de variantes de significado incierto en investigación genética: dado un VUS en SCN5A, consultar `lof_score` y `fraction_normal_current` para priorizar variantes candidatas a validación funcional en laboratorio, con latencia de milisegundos frente a ensayos patch-clamp.
- Análisis por lotes en pipelines bioinformáticos: leer `scn5a_scores.csv` directamente o invocar el motor Rust para anotar cohortes completas de exoma sin dependencia de GPU.
- Asistencia a agentes LLM en genómica clínica de investigación: exponer el servidor MCP a Claude u otro agente para que consulte puntuaciones durante la redacción de informes, con los caveats embebidos en cada respuesta.
- Comparación con predictores generalistas: usar las puntuaciones como señal complementaria a AlphaMissense y a cabezas ESM-2 en estudios de concordancia, dado que el modelo reporta empate estadístico con AlphaMissense pero añade estimación cuantitativa de corriente.
- Priorización en cribado de variantes en síndrome de Brugada y QT largo tipo 3 (ámbito de investigación): filtrar variantes con alta probabilidad de LoF antes de estudios funcionales dirigidos.
- Reproducibilidad y auditoría metodológica: el bundle, el CSV y el código permiten reproducir el pipeline completo (`release_v7`), útil para grupos que quieran auditar o extender el enfoque a otros canales iónicos.
- Integración en herramientas de anotación genómica: el motor Rust puede incrustarse en pipelines existentes que necesiten puntuación local sin servicios externos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 88 variantes bloqueadas (33 LoF, 55 no LoF; bloques de 20 residuos no vistos en entrenamiento):

| Modelo | AUROC | IC 95 % |
|---|---|---|
| Este modelo (scn5a-lof-v7) | 0,862 (0,8617 en la tabla final) | 0,778-0,934 |
| AlphaMissense | 0,844 | 0,751-0,919 |
| Cabeza ESM-2 650M | 0,770 | 0,664-0,864 |

El autor califica el resultado como empate estadístico con AlphaMissense y señala que no alcanza el umbral pre-registrado de 0,90. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K no aplican a este dominio).

## Requisitos de hardware

- Inferencia por tabla: leer `scn5a_scores.csv` no requiere GPU; es una búsqueda en fichero.
- Motor Rust (`zoo-engine`): compilación con `cd engine && cargo build --release`; ejecución en CPU. No se especifican requisitos de VRAM porque el motor está pensado para consulta de tabla y parsing de variantes.
- Inferencia ESM-2/ESM-1v en Rust puro: incluida en el motor; el coste depende del tamaño del modelo ESM cargado, no documentado en la información disponible.
- GPU recomendadas: no disponible. No se documentan requisitos de VRAM ni GPU concretas.
- Despliegue: binario Rust, CSV, servidor MCP en Python (`mcp_server/scn5a_server.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: el autor indica "millisecond lookups" para consultas de variantes; no se aportan cifras de throughput ni de latencia de inferencia ESM.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | AUROC (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scn5a-lof-v7 | Ensemble ESM + features, específico SCN5A | 38.304 variantes missense SCN5A | 0,862 | CC BY 4.0 | Pesos, CSV, código y MCP abiertos |
| AlphaMissense | Predictor de patogenicidad generalista | Genoma humano, todas las missense | 0,844 (en el mismo held-out) | CC BY 4.0 (pesos) | Pesos abiertos, sin estimación de corriente |
| Cabeza ESM-2 650M | Proteína-lenguaje con cabeza supervisada | Específica del entrenamiento | 0,770 (en el mismo held-out) | MIT (ESM-2) | Pesos abiertos |

La diferencia clave frente a AlphaMissense es la salida cuantitativa (`fraction_normal_current`), la especificidad de gen y la integración MCP; AlphaMissense ofrece cobertura genómica mucho mayor pero solo patogenicidad, no efecto funcional sobre corriente.

## Limitaciones y advertencias

- Uso exclusivo en investigación: el autor declara explícitamente "Research use only. Not for clinical decisions".
- No modela ganancia de función; solo pérdida de función (corriente de pico ≤ 50 % del tipo silvestre).
- Las variantes presentes en entrenamiento tienen puntuaciones in-sample, potencialmente optimistas; la tabla CSV no distingue claramente este caso.
- No alcanza el umbral pre-registrado de AUROC 0,90; el empate con AlphaMissense limita su valor como discriminador único.
- Sesgos conocidos: no documentados en la información disponible; el rendimiento depende de la composición de los datos de Kroncke 2020 y O'Neill 2026, con posible sesgo hacia variantes bien caracterizadas funcionalmente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las puntuaciones son estimaciones estadísticas con incertidumbre; el IC 95 % del AUROC (0,778-0,934) es amplio.
- Limitación de alcance: solo SCN5A; no extrapolable a otros canales iónicos sin reentrenamiento.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; sin embargo, la licencia no sustituye la advertencia de no uso clínico.
- Dependencia de features de terceros (AlphaMissense, gnomAD v4.1, AlphaFold) con sus propias licencias y posibles actualizaciones que alteren la reproducibilidad.
- El servidor MCP requiere configuración de variables de entorno (`ZOO_ENGINE`, `ZOO_TABLE`) y un motor Rust compilado; no es un servicio listo para producción sin ese montaje.

## Enlaces

- Hugging Face: https://huggingface.co/OmKadam16/scn5a-lof-v7
- Repositorio de código: https://github.com/OmKadam16/genomic-model-zoo
- AlphaFold protein structure database (AF-Q14524): https://alphafold.ebi.ac.uk/entry/Q14524
- AlphaMissense: https://github.com/google-deepmind/alphamissense
- gnomAD v4.1: https://gnomad.broadinstitute.org/
- ESM-2 / ESM-1v (Meta AI): https://github.com/facebookresearch/esm
- Referencia Kroncke et al. 2020 y O'Neill et al. 2026: citadas en la model card, sin URL directa disponible en la información proporcionada.
