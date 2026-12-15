# silly-kicks/ghost-gk-sweeper-position-only-v1

## Resumen

Ghost-GK Sweeper (position-only) v1 es un modelo de regresión tabular desarrollado por silly-kicks que estima la posición óptima de un portero en situaciones de "barrido alto" (high sweeper), es decir, cuando el guardameta se adelanta más de 30 metros desde su portería. El modelo predice coordenadas (ghost_gk_x, ghost_gk_y) relativas a la portería a partir de 21 características extraídas de datos de tracking de fútbol, sin requerir características de velocidad.

Es la variante "velocity-less" del modelo ghost-gk-sweeper-v1: elimina las 5 características de velocidad (ball_vx, ball_vy, ball_speed, defensive_line_speed, defending_centroid_vx) para poder puntuar en freeze-frames de StatsBomb-360, que no incluyen historial temporal por jugador. Además, eleva el techo de la rejilla de 30 m a 52,5 m, permitiendo representar porteros adelantados más allá del rango de las variantes anteriores.

El modelo emplea un HistGradientBoostingRegressor (500 árboles, profundidad máxima 8) entrenado sobre un corpus de 179 partidos y 1.048.834 fotogramas procedentes de Sportec/DFL, SkillCorner y Gradient Sports (WC2022). Se distribuye como artefactos libres de pickle (npz + JSON + SHA-256) bajo licencia MIT, integrado en la librería silly-kicks (v4.111.0+).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HistGradientBoostingRegressor (árboles de decisión con boosting de gradiente) |
| Parametros totales | No disponible (500 árboles, profundidad máxima 8; número de parámetros no declarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular por fotograma estático) |
| Tipos de cuantizacion | No aplica (artefactos npz + JSON, sin cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | npz + JSON + SHA-256 (sin pickle) |

## Arquitectura y entrenamiento

El modelo es un regresor de boosting de gradiente sobre histogramas (HistGradientBoostingRegressor) con 500 árboles, profundidad máxima 8 y validación cruzada de 5 pliegues. Toma 21 características por fotograma (las 26 originales menos las 5 de velocidad, que se eliminan en lugar de imputarse: el contrato de características lanza un error ante entradas no finitas). La rejilla de salida cubre x ∈ [0, 52,5] m e y ∈ [18, 50] m con resolución de 0,5 m, y produce únicamente una estimación puntual (media), sin densidad KDE en la rejilla extendida.

Se entrenó sobre el mismo corpus licenciado de 179 partidos (1.048.834 fotogramas) que la variante sweeper fiel, procedente de Sportec/DFL, SkillCorner y Gradient Sports (WC2022). Los pesos se reajustaron tras corregir el extractor de características para aplicar la reflexión completa de 180° relativa a la portería en ambos ejes (ADR-089, training_commit=4bda048); los artefactos anteriores a la versión 4.111.0 fallan al cargarse. Un reajuste posterior (4.140.0 / ADR-128) sobre fotogramas almacenados en float32 es el que reflejan las métricas publicadas.

## Capacidades

- Regresión tabular para estimar la posición (x, y) de un portero en coordenadas relativas a la portería.
- Funcionamiento en fotogramas sin velocidad (freeze-frames tipo StatsBomb-360), gracias a la eliminación de las 5 características de velocidad.
- Cobertura de porteros adelantados hasta 52,5 m desde la portería (estrato > 30 m).
- Integración con la librería silly-kicks mediante `GhostGkModel.from_variant("sweeper_position_only")` y selección automática en el punto de servicio para peticiones `sweeper` sobre fotogramas declarados sin velocidad.
- Predicción determinista y reproducible (paridad de reconstrucción frente a sklearn de 1,78e-13).
- No soporta `predict_density` en la rejilla extendida (lanza una excepción).
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Análisis de defensa de resto (rest-defense): estimar dónde debería situarse el portero como barrendero cuando el equipo tiene la posesión, comparando la posición real con la predicha para evaluar el ajuste táctico.
- Scouting de porteros: cuantificar la tendencia de un guardameta a adelantarse más allá de 30 m usando datos de tracking sin velocidad (por ejemplo, freeze-frames de StatsBomb-360).
- Evaluación post-partido con proveedores sin velocidad: puntuar fotogramas congelados de partidos donde no hay historial temporal por jugador, algo imposible con la variante de 26 características.
- Modelado de riesgo en transiciones: identificar situaciones en las que el portero está muy adelantado y el equipo queda expuesto a un disparo a puerta vacía.
- Investigación académica en analítica deportiva: reproducir y extender estudios de posicionamiento de porteros (Le et al. 2017; Dutta et al. 2024; Pospisil & Lee 2018) con un modelo abierto y sin redistribución de datos crudos.
- Integración en pipelines de análisis táctico: alimentar dashboards o informes automáticos con coordenadas ghost_gk_x/y normalizadas LTR y relativas a la portería.
- Comparación entre proveedores de datos: el modelo reporta MAE por proveedor (Gradient Sports 1,086 m; SkillCorner 1,216 m; Sportec 1,721 m), útil para auditar la calidad del tracking.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE euclídea en CV retenida | 1,156 m |
| MAE por proveedor: Gradient Sports | 1,086 m |
| MAE por proveedor: SkillCorner | 1,216 m |
| MAE por proveedor: Sportec | 1,721 m |
| MAE en estrato > 30 m (high-sweeper) | ~1,96 m |
| Paridad de reconstrucción frente a sklearn | 1,78e-13 |
| Corpus de entrenamiento | 179 partidos / 1.048.834 fotogramas |

Cobertura del estrato > 30 m: dominada por IDSSE/Sportec (11,5 %), SkillCorner 0,24 % y Gradient Sports 0,0 %. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un conjunto de árboles en npz/JSON de tamaño de repositorio 0,0 GB, por lo que cabe en RAM de CPU sin GPU.
- GPU recomendadas: no aplica; la inferencia es de CPU (scikit-learn / librería silly-kicks).
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: librería silly-kicks (v4.111.0+ para estos pesos); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghost-gk-sweeper-position-only-v1 | No disponible (HGBR, 500 árboles) | No aplica | MAE CV 1,156 m; >30 m ~1,96 m | MIT | Hugging Face (silly-kicks) |
| ghost-gk-sweeper-v1 | No disponible (HGBR) | No aplica | No disponible en la información | MIT (misma librería) | Hugging Face (silly-kicks) |
| Variantes default / position_only / full de ghost-gk | No disponible | No aplica | No disponible en la información | MIT (misma librería) | Hugging Face (silly-kicks) |

La diferencia clave frente a ghost-gk-sweeper-v1 es que esta variante usa 21 características (sin velocidad) y eleva el techo de la rejilla a 52,5 m, mientras que la variante de 26 características requiere tracking continuo con velocidad y satura a 30 m. Las variantes default/position_only/full permanecen sin cambios y son aditivas; la selección se hace con `from_variant("sweeper")` en fotogramas sin velocidad.

## Limitaciones y advertencias

- Posicionamiento medio de la liga, no el estilo de un portero concreto; no modela capacidad de parada.
- Diseñado sin velocidad (21 características): para tracking continuo con velocidad debe usarse ghost-gk-sweeper-v1 (26 características).
- Sin densidad KDE en la rejilla extendida; `predict_density` lanza una excepción.
- Las posiciones de portero de Gradient Sports están limitadas a 27,5 m desde la portería por una restricción del proveedor; cualquier análisis de profundidad del portero de GS más allá de 27,5 m es inválido (señalizado con `validate_gk_position_clamp` / `GoalkeeperClampWarning`).
- La cobertura del estrato > 30 m está dominada por Sportec (11,5 %), con SkillCorner en 0,24 % y Gradient Sports en 0,0 %, por lo que la generalización a otros proveedores en ese rango es limitada.
- Requiere normalización LTR de los fotogramas de entrada; las coordenadas son relativas a la portería.
- Estimación estática por fotograma, sin modelado temporal.
- Los artefactos anteriores a silly-kicks 4.111.0 fallan al cargarse por el cambio en el contrato de características y las huellas de quiralidad.
- Licencia MIT: uso comercial permitido, sin restricciones declaradas adicionales.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de extrapolación fuera de la rejilla x ∈ [0, 52,5] m, y ∈ [18, 50] m.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/ghost-gk-sweeper-position-only-v1
- Variante con velocidad: https://huggingface.co/silly-kicks/ghost-gk-sweeper-v1
- Repositorio GitHub de silly-kicks: https://github.com/karsten-s-nielsen/silly-kicks
- Paquete PyPI: https://pypi.org/project/silly-kicks/
- Paper Dutta et al. 2024: https://arxiv.org/abs/2406.17220
- Paper Pospisil & Lee 2018: https://arxiv.org/abs/1804.05753
- Licencia MIT: https://opensource.org/licenses/MIT
