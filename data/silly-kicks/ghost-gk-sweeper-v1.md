# silly-kicks/ghost-gk-sweeper-v1

## Resumen

Ghost-GK Sweeper v1 es un modelo de regresión tabular desarrollado por silly-kicks, integrado en la librería de analítica de fútbol silly-kicks (TF-60 rest-defense, ADR-083). Predice la posición en la que se colocaría un portero medio de liga en coordenadas relativas a la portería, cubriendo el régimen de portero-barrendero alto (high-sweeper) en posesión, que la variante estándar Ghost-GK v1 no puede representar al saturarse en un límite de 30 m.

La innovación clave es la ampliación de la rejilla de salida hasta x_max = 52,5 m, permitiendo modelar porteros que se adelantan entre 30 y 45 m para frenar contras (régimen de rest-defense / TF-19 GKDV). El modelo se sirve sin pickle (árboles + baselines en npz con sumas SHA-256) y solo publica parámetros aprendidos, sin redistribuir datos de tracking de proveedores.

Es relevante porque cubre un hueco analítico concreto: los modelos anteriores descartaban como "sweeper rush" a los porteros fuera de la caja de 30 m, sesgando el análisis contrafactual. El modelo se entrenó con 1.554.964 fotogramas de 179 partidos profesionales y presenta un MAE euclídeo de validación cruzada de 1,330 m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles (HistGradientBoostingRegressor, 500 árboles, profundidad máxima 8, CV de 5 folds) |
| Parametros totales | No disponible (tasas de trazado del modelo ajustado no publicadas; solo árboles + baselines) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de regresión tabular sobre fotogramas individuales, sin contexto secuencial) |
| Tipos de cuantizacion | No aplica (regresión tabular; artefactos npz con árboles + baselines) |
| Idiomas soportados | Inglés (`en`) en documentación y metadatos; el modelo procesa coordenadas numéricas, no texto |
| Licencia | MIT |
| Formato de pesos | npz sin pickle (árboles + baselines) + metadatos JSON + checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo es un regresor tabular basado en `HistGradientBoostingRegressor` de 500 árboles con profundidad máxima 8, validado con 5-fold CV. Sirve únicamente estimaciones puntuales (`ghost_gk_x/y`), reconstruidas sin sklearn mediante `baseline + suma de leaf_values`, con una paridad frente a sklearn de como máximo 1e-6 m en 20.000 filas. La rejilla `GhostGridSpec` es propia de cada modelo: x ∈ [0, 52,5] m, y ∈ [18, 50] m, con resolución de 0,5 m (105 × 64 celdas). La variante `sweeper` incluye 26 características con información de velocidad; existe una variante hermana `sweeper_position_only` con 21 características (sin las 5 de velocidad) para fotogramas de StatsBomb-360 sin velocidad.

Los datos de entrenamiento proceden de 179 partidos de tracking profesional con licencia: 7 de Sportec/DFL Bundesliga, 108 de SkillCorner y 64 de Gradient Sports (Mundial FIFA 2022), con un total de 1.554.964 filas (una por portero y segundo) y 1.217.013 filas con portero estimado. Los pesos se reajustaron con la corrección de reflexión del punto relativo a portería en 180° en ambos ejes (silly-kicks 4.111.0, ADR-089, `training_commit=4bda048`), que afecta especialmente a porteros del equipo visitante; los artefactos previos a 4.111.0 fallan al cargar. No se publica la densidad KDE en esta rejilla extendida: `predict_density` lanza un error y la ruta de densidad queda en la rejilla estándar de 30 m.

## Capacidades

- Predicción de la posición de un portero medio de liga en coordenadas relativas a portería (`ghost_gk_x`, `ghost_gk_y`).
- Cobertura del régimen high-sweeper hasta 52,5 m, que el modelo Ghost-GK estándar no puede representar.
- Estimación puntual determinista sin sklearn en inferencia, mediante reconstrucción de árboles.
- Soporte de dos variantes: `sweeper` (con características de velocidad) y `sweeper_position_only` (sin velocidad, para freeze-frames de StatsBomb-360).
- Integración directa en la librería silly-kicks mediante `compute_ghost_gk` y `serve_ghost_gk_positions`.
- Sin capacidad de texto, visión, tool calling, agentes ni razonamiento multilingüe: es un modelo numérico de regresión tabular.

## Casos de uso

- **Análisis de rest-defense (TF-60)**: estimar cuánto se adelanta un portero medio cuando su equipo tiene la posesión para comparar la altura media real de cada guardameta frente al modelo de referencia.
- **Detención de contras (TF-19 GKDV)**: generar valores contrafactuales de posición en la que un portero medio frenaría una contra con una profundidad de 30-45 m.
- **Evaluación de porteros individuales**: comparar la posición observada de un portero concreto con `ghost_gk_x/y` para cuantificar su estilo de juego (más conservador o más sweeper).
- **Scouting y perfilado de porteros**: usar la discrepancia entre posición real y esperada en el régimen alto para caracterizar arquetipos de portero en bases de datos de tracking de Sportec, SkillCorner o Gradient Sports.
- **Ciencia aplicada al entrenamiento**: cuantificar cómo se comporta un portero en situaciones de posesión con alto riesgo de contra, como métrica objetiva para el cuerpo técnico.
- **Investigación académica en analítica del deporte**: usar el artefacto sin pickle y con checksums SHA-256 para reproducir resultados en estudios de tracking sin redistribuir datos del proveedor.
- **Análisis de freeze-frames de StatsBomb-360**: aplicar la variante `sweeper_position_only` a fotogramas sin velocidad para estimar la posición esperada del portero en eventos puntuales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE euclideo CV (held-out) | 1,330 m |
| MAE por proveedor: Gradient Sports | 1,374 m |
| MAE por proveedor: SkillCorner | 1,163 m |
| MAE por proveedor: Sportec | 1,693 m |
| MAE estrato high-sweeper (> 30 m) | 1,91 m |
| Paridad reconstruccion boosted vs sklearn | ≤ 1e-6 m sobre 20.000 filas |
| Corpus de entrenamiento | 179 partidos / 1.554.964 fotogramas |
| Filas con portero estimado | 1.217.013 fotogramas |

Filas por encima de 30 m en el corpus de entrenamiento: Sportec 11,5 %, SkillCorner 3,7 % (0,24 % de las filas con portero observado) y Gradient Sports 0,0 %.

## Requisitos de hardware

- **VRAM**: no aplica; es un modelo tabular de árboles que se ejecuta en CPU.
- **GPU recomendadas**: ninguna requerida. CPU de uso general es suficiente.
- **GPU de consumo**: no aplica (no necesita GPU; podría ejecutarse en cualquier máquina, incluso en un portátil).
- **Opciones de despliegue**: la propia librería `silly-kicks` (cargando el artefacto npz sin pickle) mediante `compute_ghost_gk` o `serve_ghost_gk_positions`; `from_variant("sweeper")` para seleccionar la variante.
- **Latencia y throughput**: no disponibles; el coste es el de evaluar 500 árboles de profundidad 8 sobre un vector de 26 características (muy bajo por fila, pero el coste real depende del volumen de fotogramas procesados).

## Comparativa con modelos similares

| Modelo | Tipo | Rejilla | Caracteristicas | Licencia |
|---|---|---|---|---|
| Ghost-GK Sweeper v1 (`sweeper`) | HGBR tabular | x ∈ [0, 52,5] m | 26 (con velocidad) | MIT |
| Ghost-GK Sweeper v1 `sweeper_position_only` | HGBR tabular | x ∈ [0, 52,5] m | 21 (sin velocidad) | MIT |
| Ghost-GK v1 (`default` / `full`) | HGBR tabular | x ∈ [0, 30] m | no disponible | MIT |

No se conocen otros modelos públicos comparables de posicionamiento de portero basados en tracking; el resto de la comparativa se hace dentro de la propia familia silly-kicks. Las variantes estándar `default`/`position_only`/`full` permanecen sin cambios y no se ven alteradas por esta variante aditiva; el consumidor opta por `sweeper` explícitamente.

## Limitaciones y advertencias

- Es una posición media de liga; no modela el estilo individual de un portero ni su capacidad de parada.
- **Sin densidad KDE** en la rejilla extendida: solo la ruta de media/servicio; `predict_density` lanza error.
- Hereda el ruido del sistema de tracking de cada proveedor.
- Las posiciones de portero de **Gradient Sports están limitadas a 27,5 m** desde la portería (limitación de los datos originales), por lo que GS no aporta señal en el régimen high-sweeper y cualquier análisis de profundidad de portero con GS es inválido más allá de 27,5 m. El modelo aprende el régimen alto solo de Sportec y de posiciones estimadas de SkillCorner.
- Los artefactos anteriores a silly-kicks 4.111.0 fallan al cargar por el cambio de convención de cuadrícula y las huellas de contrato de características.
- El modelo requiere que los fotogramas estén normalizados LTR (local atacando a la derecha) y todas las coordenadas son relativas a portería.
- No redistribuye datos sin procesar de los proveedores: solo publica parámetros aprendidos.
- Licencia MIT: permite uso comercial sin regalías, manteniendo el aviso de copyright.
- Al ser un modelo solo numérico, no soporta prompts en lenguaje natural, tool calling, agentes ni capacidades multilingües.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silly-kicks/ghost-gk-sweeper-v1
- Variante sin velocidad: https://huggingface.co/silly-kicks/ghost-gk-sweeper-position-only-v1
- Modelo estándar Ghost-GK v1: https://huggingface.co/silly-kicks/ghost-gk-v1
- Librería silly-kicks (GitHub): https://github.com/karsten-s-nielsen/silly-kicks
- Paper de referencia citado (arXiv:2406.17220): https://arxiv.org/abs/2406.17220
- Paper de referencia citado (arXiv:1804.05753): https://arxiv.org/abs/1804.05753
