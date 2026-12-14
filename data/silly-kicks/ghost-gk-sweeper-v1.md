# silly-kicks/ghost-gk-sweeper-v1

## Resumen

Ghost-GK Sweeper v1 es un modelo de regresión tabular desarrollado por silly-kicks que predice la posición de un portero medio de liga en datos de tracking de fútbol profesional. Se trata de una variante aditiva del modelo Ghost-GK v1, cuyo objetivo es representar el régimen de portero barrendero en posesión: aquel en el que el guardameta abandona su área y se adelanta hasta 30-45 metros para frenar contragolpes. El modelo original saturaba a 30 metros porque su cuadrícula de etiquetas estaba limitada a ese rango, de modo que los porteros adelantados se descartaban como carreras de barrido.

La innovación principal consiste en elevar el techo de la cuadrícula hasta x_max = 52,5 metros, manteniendo una resolución de 0,5 metros (105 × 64 celdas). El modelo se sirve como estimación puntual mediante un `HistGradientBoostingRegressor` de 500 árboles y profundidad máxima 8, reconstruido sin pickle a partir de los valores de hoja y las líneas base. Forma parte de la biblioteca de analítica de fútbol silly-kicks (TF-60 rest-defense; ADR-083) y se distribuye con licencia MIT.

Es relevante para investigadores y analistas que trabajen con marcos contrafactuales de defensa de descanso y evaluación de decisiones de porteros, ya que permite colocar porteros adelantados en escenarios donde el modelo estándar es ciego. El artefacto es solo de parámetros: no redistribuye datos de tracking de proveedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles potenciado (`HistGradientBoostingRegressor`), regresión tabular |
| Parametros totales | 500 árboles, profundidad máxima 8 (recuento de parámetros no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo por fotograma, sin contexto secuencial) |
| Tipos de cuantizacion | No disponible (artefacto npz de parámetros, sin cuantización publicada) |
| Idiomas soportados | Inglés (metadatos y documentación); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | npz (ensembles de árboles y líneas base) + JSON de metadatos + checksums SHA-256; sin pickle |

## Arquitectura y entrenamiento

El modelo es un ensemble de árboles potenciado sobre características tabulares, no una red neuronal. Concretamente, usa `HistGradientBoostingRegressor` con 500 árboles, profundidad máxima 8 y validación cruzada de 5 pliegues. La variante `sweeper` emplea 26 características con información de velocidad; existe una variante hermana `sweeper_position_only` con 21 características (sin las 5 de velocidad) para fotogramas congelados de StatsBomb-360 sin datos de velocidad. La inferencia reconstruye la media exacta del modelo sin sklearn: línea base más la suma de los valores de hoja de cada árbol, con una paridad frente a sklearn de 1,14e-13.

El corpus de entrenamiento comprende 179 partidos y 1.048.834 fotogramas de tracking profesional con licencia: Sportec/DFL Bundesliga, SkillCorner y Gradient Sports (Mundial FIFA 2022). Solo se publican los parámetros aprendidos, sin datos crudos de proveedores (ADR-044). Los pesos se reajustaron tras corregir el extractor de características para aplicar la reflexión de punto relativa a la portería de 180 grados en ambos ejes (silly-kicks 4.111.0 / ADR-089; `training_commit=4bda048`), lo que afecta principalmente a los porteros del equipo visitante; los artefactos anteriores a 4.111.0 fallan al cargar. La cobertura del estrato de portero adelantado (más de 30 metros) está dominada por IDSSE/Sportec (11,5 %), con SkillCorner al 0,24 % y Gradient Sports al 0,0 %.

## Capacidades

- Predicción de posición de portero relativa a la portería en dos coordenadas (`ghost_gk_x`, `ghost_gk_y`) como estimación puntual.
- Representación del régimen de portero barrendero adelantado hasta 52,5 metros, incluyendo el intervalo de 30 a 45 metros inaccesible al modelo estándar.
- Procesamiento de datos de tracking continuo con características de velocidad (Sportec, SkillCorner, Gradient Sports).
- Variante sin velocidad para fotogramas congelados de StatsBomb-360.
- Integración en la biblioteca silly-kicks mediante `from_variant("sweeper")`, `compute_ghost_gk` y `serve_ghost_gk_positions`.
- Soporte para brazos contrafactuales de defensa de descanso (TF-60) y evaluación de decisiones de porteros (TF-19 GKDV).
- No soporta lectura de densidad KDE en la cuadrícula extendida: `predict_density` lanza una excepción.
- No procesa texto, imagen ni audio; no dispone de tool calling ni razonamiento multi-paso.

## Casos de uso

- Análisis de defensa de descanso: el modelo coloca al portero en posiciones de 30 a 45 metros cuando su equipo está en posesión, lo que permite evaluar si la altura del guardameta mitiga contragolpes en marcos contrafactuales TF-60.
- Evaluación de decisiones de porteros (GKDV): comparar la posición real del portero con la posición media de liga predicha por el modelo para cuantificar desviaciones en la altura de barrido.
- Scouting y comparación de estilos: al ser una línea base de liga, las diferencias sistemáticas entre la posición real y la predicha permiten caracterizar el estilo de un guardameta concreto sin depender de su habilidad de parada.
- Enriquecimiento de datasets de tracking: generar columnas `ghost_gk_x/y` para proveedores con datos de velocidad, habilitando análisis posteriores de estructura defensiva.
- Modelado de contrafactuales defensivos: usar la posición predicha como entrada en simulaciones de defensa de descanso para estimar el espacio cubierto por el portero ante una transición rápida.
- Investigación con StatsBomb-360: la variante `sweeper_position_only` permite aplicar el mismo marco a fotogramas sin velocidad, ampliando el análisis a competiciones sin tracking continuo.
- Docencia y reproducción metodológica: el artefacto sin pickle y con checksums SHA-256 facilita la verificación y reproducción de resultados en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE euclidiana en validación cruzada retenida | 1,135 m |
| MAE por proveedor: Gradient Sports | 1,071 m |
| MAE por proveedor: SkillCorner | 1,166 m |
| MAE por proveedor: Sportec | 1,717 m |
| MAE en estrato de portero adelantado (más de 30 m) | 1,96 m |
| Paridad de reconstrucción potenciada frente a sklearn | 1,14e-13 |
| Corpus de entrenamiento | 179 partidos / 1.048.834 fotogramas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el ensemble de 500 árboles con profundidad 8 es ligero y se ejecuta en CPU sin GPU; el tamaño del repositorio es de 0,0 GB.
- VRAM estimada: no aplica; no requiere GPU para inferencia.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, aunque no es necesario; el coste dominante es la carga de datos de tracking, no el modelo.
- Opciones de despliegue: biblioteca silly-kicks en Python (`compute_ghost_gk`, `serve_ghost_gk_positions`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del volumen de fotogramas y del pipeline de extracción de características.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghost-GK Sweeper v1 (este) | 500 árboles, profundidad 8 | No aplica | MAE CV 1,135 m; MAE más de 30 m 1,96 m | MIT | Hugging Face |
| Ghost-GK v1 (`default`/`full`) | Ensemble de árboles | No aplica | MAE no disponible en la información | MIT | Hugging Face |
| Ghost-GK Sweeper Position-Only v1 | Ensemble de árboles, 21 características | No aplica | No disponible | MIT | Hugging Face |

La comparación con modelos de lenguaje no procede; las alternativas naturales son las otras variantes de la familia Ghost-GK del mismo autor.

## Limitaciones y advertencias

- Posicionamiento medio de liga, no el estilo de un portero concreto; no modela la habilidad de parada.
- Sin densidad KDE en la cuadrícula extendida: solo está disponible la ruta de media y servicio; `predict_density` lanza una excepción.
- Hereda el ruido de los sistemas de tracking de cada proveedor.
- Las posiciones de portero de Gradient Sports están limitadas a 27,5 metros desde la portería por una restricción del dato de origen; cualquier análisis de profundidad de portero con GS más allá de 27,5 metros es inválido, y GS no aporta señal de entrenamiento para el régimen de portero adelantado.
- Requiere normalización LTR (el equipo local ataca hacia la derecha); la estimación es estática por fotograma.
- Los artefactos anteriores a silly-kicks 4.111.0 fallan al cargar por el cambio en el contrato de características y las huellas de quiralidad.
- Riesgo de alucinación no aplica al no ser un modelo generativo; el riesgo equivalente es la extrapolación fuera de la distribución de entrenamiento, especialmente en el estrato de más de 30 metros, dominado por un solo proveedor.
- Licencia MIT: permite uso comercial, pero no se redistribuyen datos crudos de proveedores, por lo que el uso comercial debe respetar las licencias de los datos de tracking de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/ghost-gk-sweeper-v1
- Variante position-only: https://huggingface.co/silly-kicks/ghost-gk-sweeper-position-only-v1
- Modelo Ghost-GK v1: https://huggingface.co/silly-kicks/ghost-gk-v1
- Repositorio de la biblioteca silly-kicks: https://github.com/karsten-s-nielsen/silly-kicks
- Le et al. 2017, Data-Driven Ghosting (MIT Sloan): no disponible
- Dutta et al. 2024, NFL Ghosts: https://arxiv.org/abs/2406.17220
- Pospisil & Lee 2018: https://arxiv.org/abs/1804.05753
