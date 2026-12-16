# zwse/cs2-round-win-autogluon

## Resumen

`zwse/cs2-round-win-autogluon` es un modelo de clasificación tabular entrenado con AutoGluon Tabular 1.6.3 que predice la probabilidad de que un equipo gane una ronda de Counter-Strike 2 a partir de su estado económico y de equipamiento en el momento del freeze time. Lo desarrolla Rui Zhu (usuario `zwse`) como proyecto académico (AIG130 Project 3) y se publica bajo licencia MIT en Hugging Face.

No es un modelo de lenguaje ni una red neuronal profunda: es un `WeightedEnsemble_L2` de AutoGluon, un ensamblado por bagging de 5 folds agrupados por `match_id` que combina modelos LightGBM y CatBoost. Se entrenó sobre el dataset `sneakyzero/cs2-pro-round-economy` (83.508 filas válidas de equipo-ronda, repartidas 66.664/16.844 en train/test con split 80/20 por `match_id` y `seed=42`) en una instancia de Amazon SageMaker AI `ml.m5.xlarge`.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de pipeline AutoML tabular extremo a extremo (limpieza de datos, selección de features sin fuga, validación agrupada por partido, exportación compacta de ~30,91 MB con `clone_for_deployment()`) aplicado a analítica de esports. Las métricas son modestas (ROC-AUC 0,6946 en test), lo que refleja la dificultad real de predecir rondas con solo 13 features de un bando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado tabular AutoGluon (`WeightedEnsemble_L2`): bagging de 5 folds agrupados por `match_id` sobre LightGBM y CatBoost; se excluyen `RF` y `XT` sin podar para reducir el tamaño de despliegue |
| Parametros totales | No disponible (no aplica: modelo tabular basado en árboles; el artefacto de despliegue ocupa ~30,91 MB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: entrada tabular de 13 features por fila) |
| Tipos de cuantizacion | No disponible (no aplica a modelos de árboles) |
| Idiomas soportados | `en` (etiqueta declarada en la model card) |
| Licencia | MIT |
| Formato de pesos | Artefacto AutoGluon exportado con `TabularPredictor.clone_for_deployment()` (directorio cargable con `TabularPredictor.load`), ~30,91 MB |
| Libreria | `autogluon` (AutoGluon Tabular 1.6.3) |
| Pipeline | `tabular-classification` |
| Entorno de entrenamiento | Amazon SageMaker AI Notebook Instance `ml.m5.xlarge`, Python 3.12.16 |
| Dataset | `sneakyzero/cs2-pro-round-economy` (83.508 filas válidas; 66.664 train / 16.844 test) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de AutoGluon Tabular (`WeightedEnsemble_L2`) construido con bagging de 5 folds agrupados por `match_id`, combinando modelos LightGBM y CatBoost. Los modelos de bosque aleatorio (`RF`) y extra trees (`XT`) sin podar se excluyeron deliberadamente para mantener un artefacto de despliegue compacto (~30,91 MB). No hay red neuronal, tokenizador ni embeddings: la entrada es una fila tabular con 13 features numéricas o categóricas.

Las 13 features de entrada son todas de freeze time: `map_name`, `side`, `round_num`, `team_balance`, `median_balance`, `team_spend`, `median_player_spend`, `max_player_spend`, `team_round_start_equip_value`, `team_current_equip_value`, `armor_players`, `helmet_players` y `defuser_players`. La variable objetivo es `is_winner`. Las columnas posteriores a la ronda e identificadores (`winner_side`, `map_uid`, `roster_uid`, `match_id`) se excluyeron estrictamente de las entradas para evitar fuga de datos. El split es 80/20 agrupado por `match_id` con `seed=42`, de modo que ningún partido aparece a la vez en entrenamiento y test. No se documenta uso de RLHF, DPO ni técnicas de ajuste fino; es AutoML supervisado clásico.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de victoria de ronda (`is_winner`) mediante `predict_proba(..., as_multiclass=False)`.
- Predicción a partir de 13 features de estado económico y equipamiento en freeze time (dinero de equipo, mediana y máximo por jugador, gasto, valor de equipamiento al inicio y actual, número de jugadores con chaleco, casco y desactivador).
- Manejo de variables categóricas (`map_name`, `side`) y numéricas dentro del pipeline de AutoGluon.
- Inferencia por lotes sobre un `pandas.DataFrame` con el mismo esquema de columnas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento.
- No es multilingüe en sentido estricto: solo etiqueta `en` y las features categóricas son nombres de mapa y lado del juego.

## Casos de uso

- Analítica de draft y economía en esports: estimar en directo, al final del freeze time, la probabilidad de victoria de cada bando en una ronda concreta para alimentar paneles de retransmisión o informes post-partido.
- Herramientas de entrenamiento para equipos profesionales: comparar escenarios de compra (force buy, eco, full buy) evaluando cómo cambia la probabilidad predicha al variar `team_spend`, `armor_players` o `defuser_players`.
- Detección de rondas anómalas: marcar rondas donde la probabilidad esperada según economía difiere mucho del resultado real, útil para revisar errores tácticos o momentos de remontada.
- Investigación académica sobre AutoML tabular: usar el repositorio como ejemplo reproducible de pipeline con validación agrupada por partido, selección de features sin fuga y exportación compacta con `clone_for_deployment()`.
- Benchmark de modelos tabulares clásicos: el modelo incluye comparativas frente a Dummy, Decision Tree y kNN, por lo que sirve como referencia base para probar otros algoritmos en el mismo dataset.
- Integración en pipelines de datos de esports: al cargarse con `TabularPredictor.load` y ejecutarse sobre DataFrames, puede insertarse en un job programado que procese logs de partidas y genere probabilidades por ronda.
- Prototipado docente de despliegue en SageMaker: el artefacto de ~30,91 MB y el entorno `ml.m5.xlarge` documentado facilitan reproducir el entrenamiento y el despliegue en un contexto de asignatura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test agrupado por `match_id` (20 %, `seed=42`) sobre el dataset `sneakyzero/cs2-pro-round-economy`:

| Modelo | Test ROC-AUC | Test Accuracy |
|---|---:|---:|
| Dummy (Project 2 Baseline) | 0,5000 | 0,5000 |
| Decision Tree (Project 2) | 0,6850 | 0,6290 |
| kNN (Project 2) | 0,6870 | 0,6310 |
| AutoGluon Best (`WeightedEnsemble_L2`) | 0,6946 | 0,6363 |

Métricas adicionales del modelo AutoGluon en test: Log Loss = 0,6227, F1 = 0,6554. Todas las métricas del `model-index` están marcadas como `verified: false`, es decir, declaradas por el autor y no verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo son árboles LightGBM/CatBoost y se ejecuta en CPU. No requiere GPU.
- GPU recomendadas: no disponibles ni necesarias; el entrenamiento documentado se hizo en una instancia CPU de SageMaker (`ml.m5.xlarge`).
- Cabe en cualquier equipo consumer: el artefacto de despliegue ocupa ~30,91 MB y la inferencia es CPU-only.
- Opciones de despliegue: carga local con `TabularPredictor.load(model_dir)` tras `snapshot_download` de `huggingface_hub`; también es compatible con el flujo de despliegue de AutoGluon en SageMaker. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay modelos públicos comparables en la misma categoría exacta (clasificación tabular de victoria de ronda en CS2 con AutoGluon). La comparativa más cercana es la que aporta el propio autor frente a baselines del mismo dataset:

| Modelo | Tipo | ROC-AUC (test) | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Dummy (Project 2 Baseline) | Baseline trivial | 0,5000 | 0,5000 | No disponible | No disponible como repo |
| Decision Tree (Project 2) | Árbol de decisión | 0,6850 | 0,6290 | No disponible | No disponible como repo |
| kNN (Project 2) | k-vecinos más cercanos | 0,6870 | 0,6310 | No disponible | No disponible como repo |
| `zwse/cs2-round-win-autogluon` | Ensamblado AutoGluon (LightGBM + CatBoost) | 0,6946 | 0,6363 | MIT | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó solo con partidos profesionales de torneos de CS2; las probabilidades pueden no generalizar a matchmaking casual ni a parches importantes de economía o balance del juego.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de sobreconfianza en las probabilidades cuando las features de entrada están fuera de la distribución de entrenamiento.
- Limitación de features: solo usa la economía y el equipamiento de un bando en freeze time; no incluye economía del oponente, ratings de habilidad de jugadores ni eventos a mitad de ronda, por lo que la predicción es intrínsecamente probabilística y con techo de rendimiento limitado (ROC-AUC 0,6946).
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación siempre que se conserve el aviso de copyright y la licencia. No obstante, la model card restringe explícitamente el uso a demostración académica y analítica de esports.
- Uso no previsto: el autor indica que no está destinado a apuestas ni a juegos de dinero real. Cualquier integración en productos de apuestas debe descartarse según la propia model card.
- Validación: las métricas del `model-index` están marcadas como no verificadas; conviene reproducirlas antes de usarlas como referencia en producción.
- Tamaño de muestra del test: 16.844 filas, suficiente para métricas agregadas, pero las métricas no se desglosan por mapa, lado o rango de ronda, por lo que el rendimiento por subgrupo es desconocido.
- Mantenimiento: el repositorio se creó y actualizó el 2026-12-16 con 0 descargas y 0 likes; no hay evidencia de mantenimiento continuado ni de versiones posteriores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zwse/cs2-round-win-autogluon
- Dataset de entrenamiento: https://huggingface.co/datasets/sneakyzero/cs2-pro-round-economy
- Librería AutoGluon Tabular: no se proporciona enlace en la información disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
