# silly-kicks/ghost-outfield-position-only-v1

## Resumen

Ghost-Outfield Position-Only v1 es un modelo de regresión tabular desarrollado por el autor `silly-kicks` dentro de la biblioteca de analítica de fútbol del mismo nombre. Su tarea es predecir, para cada fotograma de datos de tracking, la posición media de la línea defensiva (rearguard) de un equipo de campo, expresada en coordenadas relativas a la portería defendida. No es un modelo de lenguaje ni un transformer: es un `HistGradientBoostingRegressor` entrenado sobre características tabulares extraídas de datos de tracking profesional.

La particularidad de esta variante es que elimina las cuatro características de velocidad del vector de entrada (componentes de velocidad del balón, velocidad del balón y velocidad del centroide del delantero rival), quedando un vector de 16 características. Esto la hace válida para los freeze-frames de StatsBomb-360, que no incluyen velocidad por jugador. El modelo `default` de la familia, con 20 características, no es aplicable a ese tipo de entrada.

Es relevante porque cubre un hueco concreto en los pipelines de analítica: cuando no hay historial temporal disponible, el modelo sirve una estimación honesta de la posición defensiva media en lugar de fabricar un valor a partir del modelo equivocado. El artefacto es solo de parámetros (npz más metadatos JSON con checksums SHA-256), sin redistribución de datos de tracking de proveedores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (`HistGradientBoostingRegressor`) |
| Parámetros totales | No disponible (500 árboles, profundidad máxima 8; número de parámetros no publicado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 16 características por fila) |
| Tipos de cuantización | No disponible (no es un modelo neuronal; no hay cuantización publicada) |
| Idiomas soportados | Inglés (documentación y metadatos); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | npz más metadatos JSON con checksums SHA-256 (artefacto solo de parámetros, sin pickle) |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingRegressor` con 500 árboles y profundidad máxima 8, validado con validación cruzada de 5 folds. Predice dos salidas (`ghost_gr_x` y `ghost_gr_y`) como la media exacta del boosting, reconstruida sin pickle a partir de la línea base más la suma de los valores de hoja de los árboles; no hay estimación de densidad (KDE) ni lectura de densidad. El modelo está condicionado por posesión mediante una característica viva `team_in_possession`, de modo que un único modelo sirve tanto para la línea de rearguard en defensa de resto como para la línea defensiva propiamente dicha. El diseño es leakage-safe: ninguna entrada codifica las coordenadas de la línea defensiva del propio equipo modelado, que es el objetivo.

El entrenamiento se realizó sobre 179 partidos y aproximadamente 4.170.920 filas por combinación de fotograma, equipo y slot, a 1 fotograma por segundo. Los datos provienen de tracking profesional con licencia: Sportec/DFL Bundesliga, SkillCorner y Gradient Sports del Mundial de Fútbol de 2022 de la FIFA. Solo se publican los parámetros aprendidos, sin datos crudos de proveedores. La última recalibración (versión 4.140.0, ADR-128) se hizo sobre fotogramas almacenados en float32, ya que el redondeo de almacenamiento excede la tolerancia del contrato de características del modelo entrenado. La carga es fail-closed: verifica SHA-256, quiralidad de comportamiento y contrato de características, con un hash de fotograma de quiralidad invariante al orden de pandas.

## Capacidades

- Regresión tabular: predice la posición media de la línea defensiva de un equipo de campo por fotograma, equipo y slot lateral, en coordenadas relativas a la portería defendida.
- Condicionamiento por posesión: distingue entre situación con posesión (defensa de resto) y sin posesión (línea defensiva) mediante la característica `team_in_possession`.
- Entrada sin velocidad: opera con un vector de 16 características, válido para freeze-frames de StatsBomb-360 sin historial temporal.
- Selección automática de variante: la capa de servicio elige esta variante cuando los fotogramas declaran ausencia de velocidad; si no está empaquetada, devuelve NaN honesto en lugar de usar el modelo `default`.
- NaN honesto por campo de visión: si la región de la línea defensiva está insuficientemente observada, devuelve NaN con `ghost_outfield_source="fov_cropped"` en lugar de fabricar una posición a partir de los jugadores visibles más profundos.
- Coherencia de slots: la fracción de ordenación de slots es 1,0, es decir, la línea defensiva predicha mantiene el orden lateral esperado.
- Sin dependencia de sklearn en inferencia: la reconstrucción del boosting es exacta y verificada por ida y vuelta.

## Casos de uso

- Análisis de defensa de resto en StatsBomb-360: cuando se dispone de freeze-frames sin velocidad, el modelo estima la posición media de la línea defensiva para evaluar la organización defensiva en cada fotograma sin necesidad de datos de tracking continuo.
- Scouting y comparación de bloques defensivos: al predecir una posición media de referencia por equipo y slot, permite comparar la altura y el reparto lateral de la línea defensiva entre equipos y competiciones de forma homogénea.
- Enriquecimiento de datasets de tracking: integrado en el pipeline de `silly-kicks`, añade columnas de posición fantasma a fotogramas que carecen de datos de velocidad, habilitando análisis posteriores de estructura defensiva.
- Detección de anomalías tácticas: la diferencia entre la posición real observada y la predicción de línea media sirve como señal de desviación respecto al comportamiento de liga, útil para identificar equipos con bloques atípicos.
- Validación de proveedores de datos: al comparar las predicciones entre proveedores (Gradient Sports, SkillCorner, Sportec), se pueden auditar diferencias de calibración en las coordenadas de tracking.
- Investigación académica sobre ghosting: reproduce el concepto de Data-Driven Ghosting de Le et al. (2017) en su variante de estimación puntual de la media, sin estimación de densidad, lo que simplifica la reproducibilidad y el despliegue.
- Preprocesado para modelos posteriores: las posiciones fantasma pueden alimentar modelos de predicción de eventos o de evaluación de jugadores que requieran una referencia de línea defensiva normalizada.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| MAE euclídea en validación cruzada retenida | 6,07 m |
| MAE por proveedor: Gradient Sports | 6,20 m |
| MAE por proveedor: SkillCorner | 5,99 m |
| MAE por proveedor: Sportec | 6,39 m |
| MAE por posesión: con posesión | 7,03 m |
| MAE por posesión: sin posesión | 5,10 m |
| MAE por slot 1 / 2 / 3 / 4 | 6,03 / 6,11 / 6,09 / 6,04 m |
| Corpus de entrenamiento | 179 partidos / 4.170.920 filas |
| Coherencia de la línea defensiva (ordenación de slots) | `ordering_fraction = 1.0` |
| Paridad de reconstrucción del boosting frente a sklearn | Exacta (verificada por ida y vuelta) |

No se han publicado comparaciones con otros modelos de ghosting en la información disponible. El autor indica que el MAE es ligeramente superior al de la variante `default`, como era de esperar al eliminar las características de velocidad.

## Requisitos de hardware

- El modelo es un conjunto de 500 árboles de profundidad máxima 8; la inferencia es puramente CPU y no requiere GPU.
- VRAM estimada: no aplica (no hay inferencia en GPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo: el artefacto es solo de parámetros en npz más JSON, con tamaño de repositorio de 0,0 GB.
- Opciones de despliegue: biblioteca `silly-kicks` (v4.109.0 o superior) mediante `tracking.GhostOutfieldModel.from_variant("position_only")` y `tracking.serve_ghost_outfield_positions`. No se contemplan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de filas por fotograma, equipo y slot a procesar.

## Comparativa con modelos similares

| Modelo | Características de entrada | Uso previsto | MAE (CV) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghost-Outfield Position-Only v1 (este) | 16 (sin velocidad) | Freeze-frames de StatsBomb-360 | 6,07 m | MIT | Hugging Face |
| Ghost-Outfield v1 (`default`) | 20 (con velocidad) | Tracking continuo (Sportec, SkillCorner, Gradient Sports) | No disponible en esta ficha | MIT | Hugging Face |
| Data-Driven Ghosting (Le et al., 2017) | No disponible | Ghosting con estimación de densidad | No disponible | No disponible | Publicación académica |

No se dispone de otros modelos comparables de regresión tabular para posicionamiento de línea defensiva en la información proporcionada.

## Limitaciones y advertencias

- Posicionamiento medio de liga: no modela el estilo de un jugador o equipo concreto, sino el comportamiento promedio de la liga.
- Sin características de velocidad: el MAE es superior al de la variante `default`; debe usarse esta variante solo cuando la entrada no disponga de velocidad.
- Estimación estática por fotograma: no modela la evolución temporal de la línea defensiva.
- Normalización LTR obligatoria: los fotogramas de entrada deben estar normalizados de izquierda a derecha (el equipo local ataca hacia la derecha).
- Coordenadas relativas a la portería defendida del equipo modelado.
- NaN honesto: en regiones con observación insuficiente devuelve NaN en lugar de una estimación; los consumidores deben gestionar este caso.
- Dependencia de la biblioteca `silly-kicks`: requiere la versión 4.109.0 o superior y el contrato de características correspondiente.
- Sin datos de sesgo publicados: no se han documentado sesgos específicos más allá de la naturaleza de promedio de liga del modelo.
- Licencia MIT: permite uso comercial, pero el `NOTICE` de `silly-kicks` debe respetarse para la cita completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/ghost-outfield-position-only-v1
- Variante `default`: https://huggingface.co/silly-kicks/ghost-outfield-v1
- Repositorio GitHub de silly-kicks: https://github.com/karsten-s-nielsen/silly-kicks
- Paquete en PyPI: https://pypi.org/project/silly-kicks/
- Licencia MIT: https://opensource.org/licenses/MIT
- Referencia académica: Le et al. 2017, Data-Driven Ghosting, MIT Sloan (citada en el `NOTICE` de silly-kicks)
