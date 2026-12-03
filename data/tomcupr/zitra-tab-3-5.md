# tomcupr/Zitra-Tab-3.5

## Resumen

Zitra-Tab-3.5 es un modelo fundacional para datos tabulares desarrollado por tomcupr, orientado a clasificación, regresión y regresión probabilística sobre datos estructurados (CSV, hojas de cálculo, tablas SQL). No es un transformer de lenguaje: es un sistema multi-arquitectura que combina modelos fundacionales tabulares de terceros (NVIDIA Kumo-Tabular, Inpriora, TabSil, TabICLv2) con un checkpoint post-entrenado propio y con gradient boosting clásico (CatBoost, XGBoost, LightGBM), calibrando automáticamente los intervalos de predicción.

Su propuesta de valor es la automatización del ciclo completo de modelado tabular sin ajuste manual: el usuario llama a `.fit()` y `.predict()` y el sistema selecciona, combina y calibra internamente. Según los datos declarados por el autor, ocupa el primer puesto entre los modelos de pesos abiertos en TabArena Lite (Elo 2.097,4; puesto 2 de 124) y el primer puesto por rango medio en ScoringBench (2,175 de rango CRPS medio), sobre 148 conjuntos de datos de evaluación.

La relevancia actual reside en su licencia: todo el código es Apache-2.0 y los pesos upstream no imponen restricciones comerciales (Apache-2.0, OpenMDW-1.1, BSD-3-Clause, MIT), lo que lo diferencia de alternativas con cláusulas de uso no comercial. El repositorio ocupa 0,1 GB, lo que sugiere que los pesos upstream se descargan y cachean en el primer uso en lugar de empaquetarse completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-arquitectura: ensemble de modelos fundacionales tabulares (Kumo-Tabular, Inpriora, TabSil, TabICLv2, checkpoint propio post-entrenado) + gradient boosting (CatBoost, XGBoost, LightGBM) con calibracion conforme |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del tamano de tabla y del componente interno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 (codigo); pesos upstream con Apache-2.0, OpenMDW-1.1, BSD-3-Clause y MIT |
| Formato de pesos | PyTorch; pesos upstream descargados y cacheados en el primer uso |
| Tarea | Clasificacion tabular, regresion tabular, regresion probabilistica |
| Libreria | zitra-tab |
| Tamano del repositorio | 0,1 GB |
| Presets de inferencia | frontier (por defecto), fast, max |
| Modelos base (merge) | nvidia/Kumo-Tabular, ai-for-data/inpriora, aiden-jeon/tabsil, jingang/TabICL, autogluon/mitra-classifier-2, autogluon/mitra-regressor-2 |

## Arquitectura y entrenamiento

Zitra-Tab-3.5 no entrena un unico transformer tabular, sino que orquesta un ensemble heterogeneo. Por un lado integra modelos fundacionales tabulares de terceros (NVIDIA Kumo-Tabular, Inpriora, TabSil, TabICLv2) junto con un checkpoint propio post-entrenado; por otro, combina esas predicciones con gradient boosting clasico (CatBoost, XGBoost, LightGBM). La capa de calibracion ajusta automaticamente los intervalos de prediccion, lo que habilita la salida de cuantiles calibrados (por ejemplo, percentiles 10, 50 y 90) en lugar de solo una estimacion puntual.

El sistema expone tres presets de inferencia (`frontier`, `fast`, `max`) que permiten intercambiar calidad por latencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo tabular donde el "entrenamiento" se reparte entre los componentes upstream y el post-entrenamiento propio. La innovacion destacable es la calibracion conforme integrada y la seleccion automatica de componentes, que elimina el trabajo manual de ingenieria de caracteristicas, validacion cruzada y barrido de hiperparametros que tradicionalmente requiere un pipeline tabular competitivo.

## Capacidades

- Clasificacion tabular sobre filas y columnas estructuradas (churn, fraude, riesgo, etc.).
- Regresion tabular con estimacion puntual.
- Regresion probabilistica con cuantiles calibrados mediante calibracion conforme (cobertura empirica del 90 % declarada en 0,9108).
- Prediccion sin ajuste manual: `.fit()` y `.predict()` con seleccion y combinacion automatica de componentes.
- Tres presets de inferencia (`frontier`, `fast`, `max`) para balancear calidad y latencia.
- Manejo de variables numericas y categoricas en el mismo pipeline.
- Capacidad de pronostico orientado a eventos y demanda (segun el caso de estudio de la model card).
- Robustez declarada frente a deriva de datos (seccion "Drift Proof" de la model card).
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM: es un modelo tabular, no linguistico.

## Casos de uso

- Prediccion de churn: el modelo se ajusta con el historial de clientes (variables numericas y categoricas) y devuelve probabilidad de baja por cliente; la calibracion conforme permite fijar umbrales con cobertura conocida.
- Deteccion de fraude: clasificacion sobre transacciones tabulares con variables mixtas; el ensemble con gradient boosting captura interacciones no lineales que un modelo lineal no detectaria.
- Pricing y estimacion de demanda: regresion probabilistica que entrega percentiles 10/50/90, util para fijar precios con bandas de incertidumbre en lugar de una unica estimacion.
- Estimacion de ETA y tiempos de entrega: regresion sobre datos operativos con intervalos calibrados, lo que permite comunicar rangos realistas al cliente.
- Pronostico de demanda por eventos: el caso de estudio de la model card ("Operational Holiday Case Study") describe su uso en planificacion de demanda estacional; el modelo combina senales historicas y categoricas sin ingenieria manual.
- Scoring de riesgo crediticio: clasificacion binaria sobre tablas de solicitantes, con la ventaja de que la licencia Apache-2.0 y la ausencia de restricciones comerciales facilitan el despliegue en entornos regulados.
- Pipeline de analitica interna: sustitucion de flujos de AutoML con un unico objeto `ZitraTab` que reduce el codigo de validacion cruzada y ajuste de hiperparametros.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| TabArena Lite (51 datasets IID, snapshot nov 2026) | Elo Rating | 2.097,4 |
| TabArena Lite | Pairwise Win Rate | 94,37 |
| TabArena Lite | Average Rank | 7,92 |
| TabArena Lite | Median Rank | 6 |
| TabArena Lite | Improvability | 4,08 |
| TabArena Lite | Runtime mediano en B300 (s) | 13,54 |
| ScoringBench Univariate (97 datasets x 5 folds, nov 2026) | Mean CRPS Rank | 2,175 |
| ScoringBench | CRPS Delta vs. Causilo-1.5 | -0,48 % |
| ScoringBench | Win Rate vs. Kumo-Large (CRPS) | 68 % |
| ScoringBench | Win Rate vs. TabPFN-3.5 (CRPS) | 88,7 % |
| ScoringBench | Cobertura empirica agregada al 90 % | 0,9108 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo combina componentes de distinto tamano y descarga pesos upstream en el primer uso.
- GPU recomendadas: la model card reporta tiempos medianos de 13,54 s sobre una NVIDIA B300; no se especifican requisitos minimos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; los componentes de gradient boosting (CatBoost, XGBoost, LightGBM) pueden ejecutarse en CPU, mientras que los modelos fundacionales tabulares upstream pueden requerir GPU.
- Opciones de despliegue: libreria `zitra-tab` sobre PyTorch; instalacion via `pip install torch numpy pandas scikit-learn huggingface-hub catboost xgboost lightgbm tabicl inpriora tabsil`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular).
- Latencia y throughput: unica cifra publicada es el runtime mediano de 13,54 s en B300 sobre TabArena Lite; no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zitra-Tab-3.5 | Ensemble tabular multi-arquitectura | no disponible | no disponible | Elo 2.097,4 (TabArena Lite); rango CRPS 2,175 (ScoringBench) | Apache-2.0, sin restricciones comerciales | Hugging Face |
| TabPFN-3.5 | Modelo fundacional tabular | no disponible | no disponible | Win rate del 88,7 % a favor de Zitra-Tab-3.5 en CRPS | no disponible en la informacion | Referenciado en benchmarks |
| Kumo-Large (NVIDIA) | Modelo fundacional tabular | no disponible | no disponible | Win rate del 68 % a favor de Zitra-Tab-3.5 en CRPS | no disponible en la informacion | Upstream de Zitra |
| Causilo-1.5 | Regresion probabilistica | no disponible | no disponible | CRPS delta de -0,48 % a favor de Zitra-Tab-3.5 | no disponible en la informacion | Referenciado en benchmarks |

No se dispone de datos de parametros, contexto ni licencia de los modelos comparados mas alla de lo que aparece en los benchmarks del autor.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); no hay validacion independiente en la informacion disponible.
- Es un modelo tabular, no linguistico: no procesa texto libre ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni procesos de mitigacion.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si existe riesgo de sobreajuste o de intervalos mal calibrados fuera de la distribucion de entrenamiento; la cobertura del 90 % es un agregado y puede no cumplirse en subconjuntos concretos.
- Limitaciones de idioma no aplicables; las limitaciones relevantes son de tamano de tabla y de tipos de columna, no documentadas en detalle.
- Dependencia de pesos upstream descargados en el primer uso: requiere conectividad o un `weights_root` offline preparado; el repositorio de 0,1 GB no contiene los pesos completos.
- Restricciones de licencia: el codigo es Apache-2.0 y los pesos upstream declarados no imponen restricciones comerciales, pero conviene revisar el fichero NOTICE antes de un despliegue en produccion.
- El modelo base es un merge de seis modelos, lo que complica la trazabilidad de errores y la reproducibilidad exacta entre versiones.
- No hay datos publicados sobre latencia en GPU de consumo ni sobre throughput, lo que dificulta planificar capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomcupr/Zitra-Tab-3.5
- Demo de pronostico Zitra 3.5: https://huggingface.co/spaces/tomcupr/zitra-demo
- Leaderboard de TabArena: https://huggingface.co/spaces/TabArena/leaderboard
- Leaderboard de ScoringBench: https://scoringbench.com/
- Modelo relacionado Zitra-Titan-3.5: https://huggingface.co/tomcupr/Zitra-Titan-3.5
- Modelo relacionado Zitra-Core-3.5: https://huggingface.co/tomcupr/Zitra-Core-3.5
- Modelo base NVIDIA Kumo-Tabular: https://huggingface.co/nvidia/Kumo-Tabular
- Modelo base ai-for-data/inpriora: https://huggingface.co/ai-for-data/inpriora
- Modelo base aiden-jeon/tabsil: https://huggingface.co/aiden-jeon/tabsil
- Modelo base jingang/TabICL: https://huggingface.co/jingang/TabICL
- Modelo base autogluon/mitra-classifier-2: https://huggingface.co/autogluon/mitra-classifier-2
- Modelo base autogluon/mitra-regressor-2: https://huggingface.co/autogluon/mitra-regressor-2
