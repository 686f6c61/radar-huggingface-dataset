# silly-kicks/ghost-gk-sweeper-position-only-v1

## Resumen

Ghost-GK Sweeper (position-only) v1 es un modelo de regresión tabular desarrollado por el usuario silly-kicks dentro de la biblioteca de analítica de fútbol silly-kicks. Estima la posición esperada del portero (coordenadas `ghost_gk_x` y `ghost_gk_y`) en un marco de juego dado, con el objetivo específico de colocar porteros que actúan como líbero alto (high sweeper) más allá de los 30 m desde su portería. A diferencia de las variantes principales del bundle Ghost-GK, que saturan a 30 m, este modelo amplía el techo hasta x_max = 52,5 m.

La peculiaridad que define esta variante es que elimina las cinco características de velocidad (21 features en lugar de 26), lo que la hace válida sobre freeze-frames de StatsBomb-360, que no arrastran historial temporal por jugador. No se rellenan con NaN: la característica simplemente se excluye y el contrato de entrada lanza un error si recibe valores no finitos. Es un artefacto de solo parámetros (npz + JSON + SHA-256), sin datos crudos de proveedor, y se redistribuye bajo licencia MIT.

Es relevante porque cubre un hueco concreto en el análisis de estructura defensiva: los porteros que se adelantan a 30-45 m para cubrir el espacio a la espalda de la línea defensiva. El modelo se integra en la biblioteca silly-kicks mediante `from_variant("sweeper_position_only")`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión tabular con `HistGradientBoostingRegressor` (500 árboles, profundidad máxima 8, validación cruzada de 5 folds) |
| Parámetros totales | No disponible (no se reporta el número de parámetros del ensamblado de árboles) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de regresión por frame; no procesa secuencias) |
| Tipos de cuantización | No aplica (regresión tabular; artefacto npz + JSON sin cuantización) |
| Idiomas soportados | inglés (etiqueta de la model card) |
| Licencia | MIT |
| Formato de pesos | npz + JSON + SHA-256 (solo parámetros, sin pickle) |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingRegressor` entrenado con 500 árboles y profundidad máxima de 8, evaluado con validación cruzada de 5 folds. La entrada son 21 características construidas sobre el contexto de juego en coordenadas relativas a portería (tras normalización LTR); las 5 características de velocidad ausentes son `ball_vx`, `ball_vy`, `ball_speed`, `defensive_line_speed` y `defending_centroid_vx`. La rejilla de salida cubre x ∈ [0, 52,5] m y y ∈ [18, 50] m con resolución de 0,5 m, y solo produce estimación puntual (no densidad KDE: `predict_density` lanza una excepción en la rejilla extendida según ADR-083).

El corpus de entrenamiento son 179 partidos procedentes de datos licenciados (Sportec/DFL, SkillCorner y Gradient Sports de la Copa del Mundo 2022), con 1.529.405 filas en total (una por portero y segundo) y 1.197.088 filas con un portero estimado. Se descartaron 25.333 filas sin tiempo de acción en fase abierta y 2.479 sin marcador abierto. El peso se reajustó en silly-kicks 4.111.0 (ADR-089; `training_commit=4bda048`) tras corregir el extractor de características para aplicar la reflexión completa de 180° relativa a portería en ambos ejes, lo que provocó que los artefactos anteriores a 4.111.0 fallen al cargarse. El último reajuste documentado corresponde a la versión 4.164.0 de la biblioteca.

## Capacidades

- Regresión tabular de posición: predice la posición esperada del portero como punto exacto (`ghost_gk_x`, `ghost_gk_y`).
- Soporte para freeze-frames sin velocidad: válido sobre datos StatisticsBomb-360 que no incluyen historial temporal por jugador (21 features frente a 26).
- Cobertura de portero adelantado: maneja porteros en el rango 30-45 m, con un estrato superior a 30 m; el MAE en ese estrato es ~1,91 m.
- Salida determinista y verificable: reconstrucción boosted con paridad frente a sklearn dentro de 1e-6 m sobre 20.000 filas, con aborto del ajuste ante diferencias mayores.
- Selección automática en el punto de servicio: se selecciona automáticamente para peticiones `sweeper` sobre frames declarados sin velocidad.
- No soporta densidad KDE en la rejilla extendida.
- No modela estilo individual del portero ni capacidad de evitar goles.

## Casos de uso

- Análisis de estructura defensiva de partidos: estimar la posición esperada del portero en cada freeze-frame y comparar la posición real con la esperada para detectar si un portero actúa más o menos adelantado que la media de la liga. La resolución de 0,5 m y el techo de 52,5 m lo hacen apto para estudiar coberturas altas.
- Scouting de porteros con perfil líbero: calcular la diferencia media entre posición real y `ghost_gk_x/y` en jugadas de posesión del rival para identificar porteros que cubren agresivamente el espacio a la espalda de la línea defensiva.
- Análisis de StatsBomb-360 sin tracking continuo: al eliminar las features de velocidad, se puede aplicar a conjuntos de datos de freeze-frames, donde las variantes de 26 features no son válidas.
- Integración en pipelines de la biblioteca silly-kicks: el modelo se activa con `from_variant("sweeper_position_only")` y se consume con `compute_ghost_gk(frames, model=model, home_team_id=1)`, lo que permite incorporarlo a análisis de rest-defense existentes sin reentrenar.
- Segmentación de fases defensivas: los frames clasificados por encima de 30 m en la rejilla extendida permiten aislar las fases de alta cobertura del portero y compararlas con fases de bloque bajo.
- Investigación comparativa entre proveedores de tracking: el modelo reporta MAE desglosado por proveedor (Gradient Sports 1,424 / SkillCorner 1,201 / Sportec 1,710 m), útil para estudios de fiabilidad entre fuentes de datos.
- Docencia y validación de metodología: el contrato de entrada estricto (fallo ante valores no finitos en lugar de imputación) y la verificación SHA-256 hacen el modelo adecuado para ejercicios de reproducibilidad en analítica deportiva.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| MAE euclídeo de validación cruzada (held-out) | 1,369 m |
| MAE por proveedor: Gradient Sports | 1,424 m |
| MAE por proveedor: SkillCorner | 1,201 m |
| MAE por proveedor: Sportec | 1,710 m |
| MAE en estrato de portero adelantado (> 30 m) | ~1,91 m |
| Paridad de reconstrucción boosted vs sklearn | ≤ 1e-6 m sobre 20.000 filas |
| Corpus de entrenamiento | 179 partidos / 1.529.405 frames |
| Frames con portero estimado | 1.197.088 |
| Frames descartados (sin tiempo de acción) | 25.333 en fase abierta, 2.479 sin marcador abierto |
| Frames > 30 m en el corpus: Sportec | 11,5 % |
| Frames > 30 m en el corpus: SkillCorner | 3,5 % (0,24 % de los frames con portero visto) |
| Frames > 30 m en el corpus: Gradient Sports | 0,0 % |

No se han publicado comparaciones de benchmarks con modelos similares (tipo MMLU, HumanEval, GSM8K) en la información disponible; el modelo no es de lenguaje.

## Requisitos de hardware

- No requiere GPU: es un ensamblado de `HistGradientBoostingRegressor` de 500 árboles, ejecutable en CPU.
- VRAM estimada: no aplica (inferencia en CPU; el ensamblado de árboles no se despliega en GPU típicamente).
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier equipo de consumo: con profundidad máxima de 8 y 500 árboles, la inferencia es ligera; no se publican cifras de latencia ni de memoria.
- Opciones de despliegue: mediante la biblioteca silly-kicks (v4.164.0+ recomendada; versiones previas a 4.150.0 emiten una advertencia por la entrada de marcador de la regla antigua). No se documenta vLLM, llama.cpp, Ollama ni TGI, por no tratarse de un LLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Features | Techo de rejilla | MAE CV (m) | Salida | Licencia | Entrada válida |
|---|---|---|---|---|---|---|
| ghost-gk-sweeper-position-only-v1 | 21 (sin velocidad) | 52,5 m | 1,369 | Punto (sin KDE) | MIT | Freeze-frames sin velocidad |
| ghost-gk-sweeper-v1 | 26 (con velocidad) | 52,5 m | No disponible | Punto y densidad | MIT | Tracking continuo con velocidad |
| Variantes default / position_only / full (bundle Ghost-GK) | No disponible | 30 m (saturación dura) | No disponible | No disponible | MIT | No disponible |
| Otros modelos de ghosting de portero | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Representa la posición media de la liga, no el estilo de un portero concreto, y no modela la capacidad de evitar goles.
- Es intrínsecamente sin velocidad (21 features): debe usarse la variante de 26 features `ghost-gk-sweeper-v1` sobre tracking continuo con velocidad.
- No produce densidad KDE en la rejilla extendida; `predict_density` lanza una excepción.
- El contrato de entrada exige normalización a izquierda-derecha (LTR) y coordenadas relativas a portería; no imputa valores no finitos (falla de manera controlada).
- La estimación es estática por frame, sin consistencia temporal entre frames consecutivos.
- Gradiente Sports limita la posición del portero a 27,5 m desde la portería por una restricción del dato origen: cualquier análisis de profundidad de portero de GS por encima de 27,5 m es inválido (se avisa con `validate_gk_position_clamp` / `GoalkeeperClampWarning`).
- Los artefactos anteriores a silly-kicks 4.111.0 fallan al cargarse tras la corrección de reflexión de ambos ejes (ADR-089); hay que usar la versión 4.164.0 o superior para obtener el ajuste más reciente.
- Licencia MIT: permite uso comercial con atribución y sin garantía; conviene revisar el `NOTICE` de silly-kicks para las citas completas de los datos licenciados (Sportec/DFL, SkillCorner, Gradiente Sports) y de los papers de referencia.
- Riesgo de alucinación bajo, al ser un modelo de regresión; el riesgo principal es de error sistemático en ligas o proveedores diferentes del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/ghost-gk-sweeper-position-only-v1
- Variante con velocidad: https://huggingface.co/silly-kicks/ghost-gk-sweeper-v1
- Repositorio GitHub de silly-kicks: https://github.com/karsten-s-nielsen/silly-kicks
- Paquete en PyPI: https://pypi.org/project/silly-kicks/
- Licencia MIT: https://opensource.org/licenses/MIT
- Referencia Dutta et al. 2024: https://arxiv.org/abs/2406.17220
- Referencia Pospisil & Lee 2018: https://arxiv.org/abs/1804.05753
- Referencia Le et al. 2017 (MIT Sloan): no disponible
- ADR-067 / ADR-083 / ADR-089 y documentación de la biblioteca: no disponible como enlace directo; se remite al repositorio GitHub
- Análisis del clamp de portero de Gradient Sports (`docs/research/gs_keeper_clamp/`): no disponible como enlace directo; se remite al repositorio GitHub
