# silly-kicks/xcross-attempt-v1

## Resumen

xCrossAttempt v1 (`sc_extended`) es un clasificador tabular basado en XGBoost que estima la probabilidad de que el equipo en posesión realice un centro en aproximadamente un segundo alrededor de un fotograma de tracking. Lo desarrolla el proyecto `silly-kicks`, un arc de investigación sobre análisis deportivo (GKDV, del inglés goalkeeper decision value), y se publica bajo licencia MIT en Hugging Face. El modelo no es una red neuronal ni un modelo de lenguaje: es un artefacto de inferencia causal aplicada a datos de seguimiento posicional de fútbol, y su interés radica en que formaliza un contrafactual concreto (el efecto de la posición del portero sobre la propensión a centrar) con garantías de integridad verificables.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual de modelo tabular con control de calidad explícito: puertas de aceptación estadística, pruebas de sustitución contrafactual y verificación criptográfica de los pesos. Por otro, expone con transparencia sus propios límites: la sonda de sustitución del portero (TF-19) no supera el umbral congelado, y la model card indica explícitamente que no debe construirse un consumidor de TF-19 sobre esta superficie. Es, por tanto, un modelo de investigación con un estado de validación parcial.

La variante aquí publicada se entrena sobre un corpus restringido de datos de proveedor (IDSSE más SkillCorner, incluyendo 98 partidos de nivel propietario) y solo se distribuye en el Hub, no dentro del paquete PyPI, por restricciones de licencia de los datos de origen. La tasa base de eventos positivos es del 5,0 %.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost determinista (clasificador de árboles con boosting de gradiente) sobre 16 características tabulares |
| Parametros totales | no disponible (el número de árboles y hojas no se publica en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de un único fotograma de tracking, 16 características) |
| Tipos de cuantizacion | no disponible (los pesos son parámetros de árbol; no se documentan cuantizaciones) |
| Idiomas soportados | en (etiquetas y documentación; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | artefacto propio de la librería `silly-kicks` (parámetros de árbol, índices de características y umbrales de split; sin datos crudos por muestra); verificación mediante SHA256SUMS |
| Pipeline declarado | tabular-classification |
| Librería | `silly-kicks` (requiere >= 4.74.0) |
| Versión de geometría | `goal-relative-2` |
| Corpus de entrenamiento | IDSSE + SkillCorner, incluidos 98 partidos de nivel propietario |
| Tasa base de positivos | 5,0 % |
| Commit de entrenamiento | `4095251` |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost determinista que opera sobre 16 características construidas a partir de coordenadas relativas a la portería, con versiones «faithful» que incluyen componentes de velocidad. La geometría se calcula mediante un helper compartido (`_geometry`) y usa la transformación `goal-relative-2`, corregida tras detectar que la anterior era quirral: aplicaba una simetría solo en el eje x en un extremo del campo e identidad en el otro, de modo que una misma escena física puntuaba distinto según el extremo atacado. Este detalle es relevante para cualquiera que replique el pipeline.

El diseño incorpora 7 de los 8 factores de confusión del trabajo de Cao et al. (arXiv:2505.11841); se omite el número 7 (posición del centrador) por no existir un proxy fiel basado solo en tracking. A ello se añade un bloque novedoso y aislable de confusión por posición del portero, que constituye el hueco declarado del paper original y la razón de ser del modelo dentro del arc GKDV (TF-17 a TF-19). El filtro de dominio es balón vivo y área amplia. El entrenamiento se realizó sobre el corpus de nivel propietario con validación cruzada de 5 pliegues fuera de pliegue; no se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo tabular.

## Capacidades

- Clasificación binaria probabilística: estima P(centro del equipo en posesión en ~1 s alrededor del fotograma).
- Inferencia causal controlada: incorpora bloques de confusión explícitos (posición del portero, posición relativa, velocidad) para aislar efectos.
- Puntuación sobre fotogramas de tracking con balón vivo en área amplia.
- Dos modos de características: «faithful» con velocidad (16 características) y solo posición (15 características, en el repo hermano).
- Verificación de integridad en tiempo de carga: SHA256SUMS antes del parseo y huella de quiralidad que reejecuta la propia geometría.
- Contrato de características fail-closed: una versión antigua de la librería rechaza los pesos con `IntegrityError`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Análisis táctico de propensión al centro: puntuar secuencias de tracking para identificar en qué estados posicionales un equipo recurre al centro, con control de confusores en lugar de correlaciones simples.
- Evaluación del efecto del portero: usar el bloque de posición del portero para estudiar cómo su ubicación modifica la probabilidad de centro rival, con la advertencia de que la sonda TF-19 no supera su umbral.
- Reclutamiento y scouting asistido: comparar la propensión a centrar de distintos equipos o laterales normalizando por estado del juego, no por conteos brutos de eventos.
- Enriquecimiento de datasets de tracking: añadir una columna de propensión por fotograma para alimentar modelos posteriores de valor de decisión (GKDV).
- Detección de anomalías tácticas: marcar fotogramas donde la propensión observada se desvía mucho de la predicha como candidatos a revisión manual de vídeo.
- Investigación reproducible en analítica deportiva: servir de referencia metodológica para construir contrafactuales con puertas de aceptación estadística y verificación de integridad, replicable con la variante `default` incluida en el wheel.
- Validación de pipelines de datos: usar la verificación fail-closed y la huella de quiralidad como prueba de regresión de la transformación geométrica en un ETL de tracking.

## Benchmarks y rendimiento

Validación cruzada retenida, 5 pliegues fuera de pliegue. Las estimaciones son de CV, no del ajuste final publicado.

| Métrica | Valor | Referencia |
|---|---|---|
| PR-AUC | 0,1896 (± 0,0105) | tasa base 0,0500 |
| Brier | 0,0436 | Brier de tasa base 0,0475 |
| Log loss | 0,1655 | no disponible |

Las cuatro puertas de aceptación se superan: `enough_usable_folds`, `pr_auc_gt_base_rate`, `brier_lt_base_rate_brier` y `log_loss_lt_uniform`. La ablación del bloque de portero reduce el PR-AUC retenido en 0,0089 al eliminarlo, lo que indica que el bloque aporta señal.

Sonda de sustitución del portero (TF-19, 200 fotogramas, puerta de dos condiciones: ratio ≥ 2,0× frente al control de defensa más cercano y suelo absoluto ≥ 0,01):

| Métrica | Valor |
|---|---|
| `gk_median_abs_delta` | 0,00625 |
| `nearest_def_median_abs_delta` | 0,00329 |
| Ratio (portero / control) | 1,90× — no alcanza el 2,0 exigido |
| Suelo absoluto | 0,00625 < 0,01 — no alcanza |
| `tf19_ready` | false |

El resultado se clasifica como `gated_clean_fail` y redirige TF-19 a ingeniería de características del portero, no a la conclusión de ausencia de señal.

## Requisitos de hardware

- Inferencia en CPU: el modelo es XGBoost tabular de 16 características; no requiere GPU y puede ejecutarse en cualquier portátil moderno.
- VRAM estimada: no aplica; el artefacto reside en memoria principal y su tamaño no se documenta en la información disponible.
- GPU recomendadas: no aplica. No se han publicado perfiles de aceleración.
- Cabe en GPU de consumo: sí, aunque no es necesario; el cuello de botella es la construcción de características, no el modelo.
- Opciones de despliegue: librería `silly-kicks` (>= 4.74.0) con el extra `[xcross]`; variante `sc_extended` descargada del Hub mediante `from_variant("sc_extended")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Características | Contexto | PR-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| xCrossAttempt `sc_extended` (este) | XGBoost tabular | 16 (con velocidad) | fotograma único | 0,1896 (CV) | MIT | Hub, requiere acceso a datos de nivel propietario para reentrenar |
| xCrossAttempt `default` | XGBoost tabular | 16 (con velocidad) | fotograma único | no disponible | MIT | Incluido en el wheel de `silly-kicks` |
| xCrossAttempt `sc_extended_position_only` | XGBoost tabular | 15 (sin velocidad) | fotograma único | no disponible en esta ficha | MIT | Hub, repo separado; requiere >= 4.94.0 |
| Cao et al. (arXiv:2505.11841) | Tratamiento a nivel de evento | 8 confusores | evento | no disponible | no disponible | Publicación académica |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda limitada a la fila de este modelo.

## Limitaciones y advertencias

- La sonda TF-19 no supera su puerta congelada (`tf19_ready: false`); la model card prohíbe explícitamente construir un consumidor de TF-19 sobre esta superficie.
- El modelo se entrena con datos de proveedor de nivel propietario no redistribuibles; solo se publican los parámetros aprendidos, sin datos crudos por muestra.
- La variante `sc_extended` no se incluye en el paquete PyPI por motivos de licencia, lo que añade una dependencia de descarga desde el Hub en producción.
- El suelo de versión `>= 4.74.0` es obligatorio: versiones anteriores fallan de forma cerrada con `IntegrityError` debido al contrato de características y a la corrección de quiralidad.
- `from_hub()` no acepta todavía un argumento `revision`; la versión de la librería actúa como pin y las revisiones previas solo son direccionables por SHA de commit.
- El modelo no procesa texto ni lenguaje natural: las etiquetas de idioma (`en`) se refieren a la documentación, no a capacidades multilingües.
- Dominio restringido a balón vivo y área amplia; los fotogramas fuera de ese filtro no son un caso de uso válido.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí el riesgo de extrapolación: predicciones fuera de la distribución del corpus de entrenamiento no están calibradas.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgos derivados de la composición de ligas y proveedores del corpus (IDSSE y SkillCorner).
- Uso comercial: la licencia del código y los pesos es MIT, pero los datos de entrenamiento subyacentes están restringidos, lo que limita el reentrenamiento y la auditoría completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/xcross-attempt-v1
- Repo hermano (solo posición): https://huggingface.co/silly-kicks/xcross-attempt-position-only-v1
- Paper de referencia: https://arxiv.org/abs/2505.11841
