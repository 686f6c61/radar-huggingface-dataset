# PotoSacho/epicl

## Resumen

EpICL es un modelo fundacional para datos tabulares orientado a regresión que, en lugar de devolver una única predicción puntual, aproxima una posterior sobre la ley P(Y|X). Desarrollado por PotoSacho (con autoría académica de Sacha Braun, Michael I. Jordan, Francis Bach y David Holzmüller), parte del tronco congelado de nvidia/Kumo-Tabular y reentrena únicamente sus dos últimas capas in-context para emitir un proceso Student-t sobre las filas de test.

Su relevancia radica en que descompone la incertidumbre de cada predicción en parte epistémica (reducible con más datos) y parte aleatórica (ruido irreducible), y además modela la dependencia conjunta entre múltiples filas de test mediante una covarianza densa. Aprende en contexto: condiciona sobre las filas de entrenamiento en un solo forward pass, sin entrenamiento ni ajuste de hiperparámetros.

Se distribuye en cuatro variantes (L y S, cada una en versión estándar y latente) con pesos en safetensors, licencia OpenMDW 1.1 heredada de Kumo-Tabular y una librería propia (`epicl`) para su uso en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tabular in-context (tronco Kumo-Tabular congelado + dos capas in-context reentrenadas) |
| Parametros totales | No disponible (la parte reentrenada es de 19,2 M en L y 4,9 M en S) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en tokens; condiciona sobre filas de entrenamiento (exacto hasta ~10 000 filas; lineal con `rff=1024` más allá) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | No disponible (modelo tabular, no lingüístico) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

EpICL mantiene congelado el tronco de Kumo-Tabular y reentrena una copia de sus dos últimas capas in-context para producir un proceso Student-t sobre las filas de test, en un espacio deformado fila a fila. La variante EpICL-Lat mezcla varios de estos procesos mediante una variable latente (32 muestras por defecto, parámetro `n_draws`). El conjunto de estimadores (`n_estimators`, 16 por defecto en L y 8 en S) genera vistas de la tabla a través de la receta de preprocesado de Kumo-Tabular.

El modelo condiciona sobre las filas de entrenamiento en un único forward pass, sin fase de entrenamiento adicional por parte del usuario. La condicionalidad es exacta y de coste cúbico en el número de filas de entrenamiento, viable hasta unas 10 000 filas; por encima se ofrece una aproximación lineal mediante random Fourier features (`rff=1024`). Se publica junto a un paper (arXiv:2612.04473) que detalla el procedimiento de inferencia bayesiana completa y la calibración de la descomposición epistémica/aleatórica.

## Capacidades

- Regresión tabular con predicción puntual (`predict`) e intervalos de predicción (`predict_interval`).
- Intervalos sobre la media condicional E[y|x] (`predict_mean_interval`) y cuantiles arbitrarios de dicha media (`predict_mean_quantiles`).
- Descomposición de la incertidumbre en epistémica (`predict_epistemic`) y aleatórica (`predict_aleatoric`).
- Muestreo conjunto de las etiquetas de test (`sample_joint`) y log-verosimilitud conjunta (`joint_logpdf`).
- Aprendizaje en contexto sin entrenamiento ni ajuste.
- Variante con variable latente (EpICL-Lat) para mezclar procesos.
- Modelo `KumoEpiRegressor` (KumoL-Epi) que conserva las marginales de Kumo-Tabular y añade la dependencia y descomposición de EpICL mediante cópula.
- `EpiCopulaRegressor` para acoplar la misma dependencia y descomposición a los cuantiles predictivos de cualquier otro modelo.
- No soporta clasificación de forma nativa (solo vía cópula sobre las probabilidades de un clasificador externo).

## Casos de uso

- Cuantificación de riesgo en scoring crediticio: `predict_epistemic` permite identificar solicitudes con alta incertidumbre reducible y derivarlas a revisión manual, mientras que `predict_aleatoric` acota el ruido irreducible del propio dato.
- Predicción de demanda con intervalos calibrados: `predict_interval` con cobertura configurable (por ejemplo 0,9) proporciona bandas para planificación de inventario sin reentrenar.
- Estimación de incertidumbre en modelos científicos o de ingeniería: la separación epistémica/aleatórica ayuda a decidir si conviene recoger más datos (reduce la epistémica) o si el límite es el ruido del fenómeno.
- Simulación conjunta de escenarios: `sample_joint` genera realizaciones correlacionadas de muchas filas a la vez, útil en análisis de carteras o estudios de propagación de incertidumbre donde las predicciones no son independientes.
- Aumento de un clasificador existente: `EpiCopulaRegressor` añade dependencia y descomposición de incertidumbre a los cuantiles predictivos de otro modelo sin reentrenarlo.
- Ajuste rápido sobre tablas pequeñas o medianas: con menos de 10 000 filas de entrenamiento el condicionamiento es exacto y no requiere GPU dedicada ni pipeline de entrenamiento.
- Evaluación de modelos tabulares: `joint_logpdf` sirve como métrica de verosimilitud conjunta para comparar candidatos sobre el mismo conjunto de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 1,2 GB y los pesos descargables son 0,94 GB (L) y 0,13 GB (S), lo que sugiere que ambas variantes caben en GPU de consumo con memoria modesta.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, cualquier GPU con al menos unos pocos GB de VRAM libre debería alojar el modelo.
- Cabe en GPU de consumo: previsiblemente sí para ambas variantes, aunque no se confirma en la documentación.
- Opciones de despliegue: librería `epicl` (instalación vía `pip install epicl`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste de condicionamiento es cúbico en el número de filas de entrenamiento (exacto hasta ~10 000) y lineal con `rff=1024` por encima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Incertidumbre | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EpICL (este) | No disponible (19,2 M reentrenados en L) | Filas de entrenamiento (exacto ~10 000) | Posterior completa con descomposición epistémica/aleatórica y dependencia conjunta | OpenMDW 1.1 | Hugging Face + pip |
| Kumo-Tabular (base) | No disponible | Filas de entrenamiento | Marginales, sin descomposición ni dependencia | OpenMDW 1.1 | Hugging Face (nvidia) |
| KumoL-Epi | No disponible | Filas de entrenamiento | Marginales de Kumo + dependencia y descomposición de EpICL vía cópula | OpenMDW 1.1 | Incluido en este repositorio |
| Otros TFM tabulares | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La clasificación no es óptima: los modelos están entrenados para regresión. Para etiquetas de clase hay que recurrir a la cópula sobre las probabilidades de un clasificador.
- Las columnas categóricas se codifican como códigos ordinales, lo que puede introducir supuestos de orden artificiales.
- Los valores perdidos se gestionan como en Kumo-Tabular, sin tratamiento específico adicional.
- El condicionamiento exacto es cúbico en el número de filas de entrenamiento: viable hasta unas 10 000; por encima hay que usar `rff=1024`, que aproxima el kernel.
- `sample_joint` construye una covarianza densa sobre todas las filas proporcionadas, limitando su uso a unos pocos miles de filas.
- La descomposición epistémica/aleatórica es una estimación del modelo; su calibración depende del número de filas de entrenamiento (ver paper).
- Licencia OpenMDW 1.1: conviene revisar los términos antes de uso comercial, ya que los pesos incorporan los de Kumo-Tabular de NVIDIA bajo la misma licencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo tabular, los sesgos relevantes serían los presentes en los datos de condicionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PotoSacho/epicl
- Modelo base: https://huggingface.co/nvidia/Kumo-Tabular
- Paper: https://arxiv.org/abs/2612.04473
- Código: https://github.com/ElSacho/EpICL
- Licencia: LICENSE (en el repositorio de Hugging Face)
