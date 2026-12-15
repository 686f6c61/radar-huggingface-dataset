# silly-kicks/ghost-outfield-v1

## Resumen

Ghost-Outfield v1 es un modelo de regresión tabular desarrollado por el usuario `silly-kicks` dentro de la librería de analítica de fútbol del mismo nombre. Predice la posición media de liga de cada defensor de la retaguardia (rearguard) de un equipo en cada fotograma de datos de tracking, condicionada a la posesión del balón. No es un modelo de lenguaje: es un estimador de punto (`ghost_gr_x/y`, en coordenadas relativas a la portería) servido como la media exacta de un `HistGradientBoostingRegressor` sin dependencia de pickle en inferencia.

El modelo resuelve un problema concreto de análisis de "rest-defense": establecer una línea base de posicionamiento medio de liga contra la que comparar la forma real de la retaguardia de un equipo durante la posesión (o la línea defensiva que enfrenta un ataque). Es el hermano de campo de Ghost-GK v1 y forma parte del módulo de tracking de silly-kicks (TF-60, ADR-087).

Su relevancia radica en que ofrece una referencia cuantitativa reproducible y con licencia MIT para métricas de organización defensiva, entrenada sobre 179 partidos profesionales (Sportec/DFL Bundesliga, SkillCorner y Gradient Sports FIFA World Cup 2022) y con un MAE euclídeo de validación cruzada de 6,00 m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles potenciados (`HistGradientBoostingRegressor`, 500 árboles, profundidad máxima 8) para x e y |
| Parametros totales | No disponible (artefacto de parámetros en formato npz: dos ensembles x/y + baselines) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (regresión tabular por fotograma; vector de 20 características en la variante `default`) |
| Tipos de cuantizacion | No aplica (no es una red neuronal; artefacto float en npz) |
| Idiomas soportados | Inglés (documentación y etiquetas); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | npz (dos ensembles potenciados x/y + baselines) + metadatos JSON + checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingRegressor` con 500 árboles, profundidad máxima 8 y validación cruzada de 5 folds, entrenado a 1 fotograma por segundo (el tracking a 25 fps es altamente autocorrelado y 1 fps supone ~25 veces menos filas casi duplicadas sin pérdida de señal relevante para un modelo de posicionamiento medio). La variante `default` usa 20 características con velocidad; existe una variante `position_only` con 16 características (sin las 4 de velocidad) para freeze-frames de StatsBomb-360 sin velocidad.

El vector de características es "leakage-safe por construcción": ninguna entrada codifica las coordenadas de la propia retaguardia modelada (el objetivo). Incluye estado del balón, geometría de la amenaza de contraataque del rival, contexto de juego y el rango lateral (`slot_index`). El modelo está condicionado a la posesión mediante la característica `team_in_possession`, de modo que un único modelo sirve para ambos regímenes. La carga es fail-closed: verifica SHA-256, una huella de quiralidad (rechaza un modelo espejado en y) y una huella de contrato de características; el hash de quiralidad es invariante al orden de pandas (carga igual en pandas 2 y 3). Para StatsBomb-360 aplica FOV honest-NaN: si la región de la retaguardia no está suficientemente observada, devuelve NaN (`ghost_outfield_source="fov_cropped"`) en lugar de fabricar un fantasma con los jugadores visibles más profundos.

El corpus de entrenamiento son 179 partidos y ~4.170.920 filas por (fotograma, equipo, slot) a 1 fps de tracking profesional con licencia. Solo se publican los parámetros aprendidos; no se redistribuyen datos crudos de los proveedores. El último re-fit (4.140.0, ADR-128, `training_commit=a1a3b52`) se hizo sobre velocidades de suelo corregidas por rejilla densa (TF-65 eliminó velocidad fabricada a través de huecos en proveedores de broadcast).

## Capacidades

- Regresión tabular por fotograma: predice posición media de liga de cada defensor de la retaguardia en coordenadas relativas a la portería (`ghost_gr_x/y`).
- Condicionamiento a posesión: un solo modelo cubre tanto la retaguardia del equipo con balón como la línea defensiva que enfrenta un ataque.
- Ordenación lateral por `slot_index`: las posiciones predichas de forma independiente se ordenan como una línea (`ordering_fraction = 1.0`).
- Selección automática de variante según la disponibilidad de velocidad declarada por los fotogramas.
- Manejo honesto de FOV incompleto en StatsBomb-360 mediante NaN en lugar de estimaciones fabricadas.
- Reconstrucción sin pickle: `baseline + suma de leaf_value` de los árboles, sin sklearn en inferencia; paridad exacta verificada frente a sklearn.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Análisis de rest-defense en posesión: comparar la forma real de la retaguardia de un equipo con la línea base de liga predicha por el modelo para cuantificar "cuánto se aleja la forma real de la media" en cada fotograma.
- Evaluación de líneas defensivas ante contraataques: usar la predicción como referencia de posicionamiento esperado de la línea que enfrenta un ataque y medir desviaciones por slot lateral.
- Scouting y comparación entre equipos: agregar las diferencias frente al fantasma por partido o por posesión para caracterizar estilos tácticos defensivos de forma objetiva.
- Investigación académica en analítica de fútbol: reproducir el concepto de "ghosting" de Le et al. (2017) en su variante de estimación de punto (media potenciada), con artefacto de solo parámetros y licencia MIT.
- Integración en pipelines de datos de tracking: servir posiciones por (fotograma, equipo, slot) desde la librería silly-kicks en flujos con Sportec, SkillCorner o Gradient Sports, con selección automática de variante.
- Análisis con freeze-frames de StatsBomb-360: emplear la variante `position_only` cuando no hay velocidad disponible, con NaN explícito en fotogramas con FOV insuficiente para no sesgar métricas.
- Validación de proveedores de tracking: el MAE por proveedor (Gradient Sports 6,14 m / SkillCorner 5,91 m / Sportec 6,33 m) permite contextualizar la calidad de la señal de cada fuente.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| MAE euclídeo en CV held-out | 6,00 m |
| MAE por proveedor | Gradient Sports 6,14 m / SkillCorner 5,91 m / Sportec 6,33 m |
| MAE por posesión | en posesión 6,97 m / fuera de posesión 5,03 m |
| MAE por slot (slots 1-4) | 5,96 / 6,05 / 6,02 / 5,97 m |
| Corpus de entrenamiento | 179 partidos / 4.170.920 filas |
| Coherencia de retaguardia (ordenación por slot) | `ordering_fraction = 1.0` |
| Paridad de reconstrucción potenciada vs sklearn | exacta (verificada en ida y vuelta) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; es un ensemble de árboles en npz, sin requisitos de GPU.
- GPU recomendadas: no aplica; la inferencia es CPU-only.
- Cabe en cualquier equipo consumer: el artefacto de parámetros es ligero (el tamaño del repo figura como 0.0 GB en la ficha de Hugging Face).
- Opciones de despliegue: librería `silly-kicks` (v4.109.0+), API `tracking.GhostOutfieldModel.from_variant("default")` y `tracking.serve_ghost_outfield_positions(...)`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Características / contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghost-Outfield v1 | Regresión tabular (HGBR, 500 árboles) | 20 características (variante `default`); 16 en `position_only` | MAE CV 6,00 m | MIT | Hugging Face + silly-kicks |
| Ghost-GK v1 | Regresión tabular (hermano para portero) | No disponible | No disponible | MIT (según repo) | Hugging Face |
| Ghost-Outfield position-only v1 | Regresión tabular sin velocidad | 16 características | No disponible | MIT (según repo) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modela posicionamiento medio de liga, no el estilo táctico de un jugador o equipo concreto.
- Estimación estática por fotograma; hereda el ruido del sistema de tracking.
- Requiere normalización LTR (el equipo local ataca hacia la derecha).
- Solo salida de estimación de punto: no hay lectura de densidad KDE.
- El artefacto es solo de parámetros; no se redistribuyen datos crudos de los proveedores.
- La variante `default` requiere características de velocidad; un freeze-frame sin velocidad y sin variante `position_only` devuelve NaN honesto, nunca el modelo de velocidad (inválido).
- En StatsBomb-360, los fotogramas con FOV insuficiente devuelven NaN (`fov_cropped`).
- Licencia MIT: permite uso comercial con atribución; consultar el `NOTICE` del repositorio para la cita completa.
- No es un modelo de lenguaje ni generativo: no debe evaluarse con benchmarks de texto, código o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/silly-kicks/ghost-outfield-v1
- Variante position-only: https://huggingface.co/silly-kicks/ghost-outfield-position-only-v1
- Ghost-GK v1: https://huggingface.co/silly-kicks/ghost-gk-v1
- GitHub de silly-kicks: https://github.com/karsten-s-nielsen/silly-kicks
- Paquete PyPI: https://pypi.org/project/silly-kicks/
- Licencia MIT: https://opensource.org/licenses/MIT
- Referencia: Le et al. 2017 (Data-Driven Ghosting, MIT Sloan)
