# ragjunior/maintenance-sensor-anomaly-predictor

## Resumen

`ragjunior/maintenance-sensor-anomaly-predictor` es un clasificador tabular basado en Random Forest, publicado por el usuario ragjunior, que etiqueta cada lectura de sensor de una máquina como `normal`, `sensor_frozen` o `sensor_spike`. Forma parte del servicio C1 sensor-quality, que carga el artefacto desde el Hub en tiempo de ejecución y promociona el commit apuntado por la etiqueta `champion`, sin incluir el modelo en la imagen del contenedor.

No es un modelo de lenguaje ni una red neuronal: es un `RandomForestClassifier` de scikit-learn (200 árboles, `class_weight="balanced_subsample"`, `random_state=42`) entrenado sobre el dataset `ragjunior/predictive-maintenance-platform-dataset`, configuración `anomaly-detection`. El modelo consume ocho características derivadas (z-scores por sensor, repetición reciente, modo de operación y pérdida de resolución) y devuelve una única etiqueta por fila.

Su relevancia es acotada pero clara: muestra un caso real de mantenimiento predictivo con separación cronológica estricta de datos, preprocesado congelado fuera del repositorio y métricas perfectas declaradas por el autor (accuracy, precision, recall y F1 macro iguales a 1,0 en validación y test), lo que exige leer los resultados con cautela dado que no están verificados y el dataset es sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (`RandomForestClassifier`, 200 estimadores) sobre características tabulares derivadas |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB; número de nodos y profundidad de los árboles no declarado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular; ventana causal de repetición de 7 días por máquina) |
| Tipos de cuantizacion | No aplica (artefacto pickle de scikit-learn) |
| Idiomas soportados | No disponible (no procesa texto; etiquetas en inglés: `normal`, `sensor_frozen`, `sensor_spike`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pickle de scikit-learn 1.9.1 (sin safetensors ni GGUF) |
| Libreria | scikit-learn |
| Pipeline | `tabular-classification` |
| Caracteristicas de entrada | 8, en orden fijo: `z_score_pressure`, `z_score_rpm`, `z_score_temperature`, `z_score_vibration`, `z_score_power`, `repeated_recently_any`, `operating_mode_class`, `resolution_gap_max` |
| Columnas crudas requeridas | `timestamp`, `machine_id`, `operating_mode`, `pressure`, `rpm`, `temperature`, `vibration`, `power` |
| Modos de operacion | `NORMAL`, `HIGH_LOAD`, `IDLE`, `OVERLOAD` |
| Version de scikit-learn | 1.9.1 (usada para ajustar y serializar) |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio de 200 árboles de decisión entrenado con scikit-learn 1.9.1 y ponderación de clases `balanced_subsample`, lo que compensa el fuerte desbalance entre lecturas normales y anomalías (en test, 173.643 filas `normal` frente a 356 `sensor_frozen` y 346 `sensor_spike`). El entrenamiento se realizó sobre el split cronológico del dataset `ragjunior/predictive-maintenance-platform-dataset` (configuración `anomaly-detection`, revisión `739163b62263b1fbba0dbfcd1cf7f0b3815802ce`): train de 2012-01-14 a 2013-07-15, validación de 2013-07-15 a 2014-01-14 y test de 2014-01-14 a 2015-01-13, con intervalos semiabiertos. Las filas etiquetadas `missing_value` se excluyen porque el servicio C1 las repara con reglas deterministas en lugar de aprenderlas.

El preprocesado está congelado en el código del servicio y no en este repositorio: medianas por modo en `imputation_params.json`, escalas z-score en `MODE_SENSOR_SCALES`, bandas de guarda y resoluciones en `ZSCORE_BANDS` y `RESOLUTION_BASELINE`, y ventana de repetición `REPEAT_WINDOW` de siete días por máquina. La característica `repeated_recently_any` es causal: solo mira filas pasadas de la misma máquina. Cualquier variante con otro preprocesado requeriría una configuración propia en el Hub y un cambio de código, ya que el repositorio contiene únicamente el pickle. No se documenta uso de RLHF, DPO ni técnicas de optimización posteriores al ajuste.

## Capacidades

- Clasificación tabular multiclase con tres etiquetas: `normal`, `sensor_frozen` (sensor congelado que repite un valor obsoleto implausible) y `sensor_spike` (lectura fuera del rango esperado para el modo de operación).
- Detección de anomalías basada en z-scores por modo de operación, con normalización por mediana y escala específicas de cada modo (`NORMAL`, `HIGH_LOAD`, `IDLE`, `OVERLOAD`).
- Detección de valores repetidos de forma implausible mediante la característica `repeated_recently_any`, con ventana causal de siete días por máquina.
- Detección de pérdida de precisión decimal mediante `resolution_gap_max`, normalizada por la resolución habitual de cada sensor.
- Integración con el servicio C1 sensor-quality: carga del artefacto desde el Hub en tiempo de ejecución y promoción mediante la etiqueta `champion`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador tabular puro.

## Casos de uso

- Monitorización de calidad de sensores en planta: el modelo etiqueta cada lectura entrante como `normal`, `sensor_frozen` o `sensor_spike` antes de que llegue al pipeline de analítica, evitando que valores congelados o picos corruptos contaminen los agregados posteriores.
- Mantenimiento predictivo con alertas tempranas: las etiquetas `sensor_frozen` y `sensor_spike` permiten abrir tickets de inspección o calibrar sensores antes de que el fallo se propague a la maquinaria, aprovechando la separación por modo de operación para no confundir picos legítimos de `HIGH_LOAD` con anomalías.
- Validación de datos en ingesta IoT: el contrato de entrada (ocho columnas crudas y ocho características derivadas en orden fijo) permite usarlo como filtro previo a un data lake o a un feature store, descartando o marcando filas sospechosas.
- Control de calidad de telemetría histórica: con la ventana causal de siete días y el preprocesado congelado, se puede reprocesar un histórico de lecturas para auditar cuántas filas anómalas se colaron en los modelos de mantenimiento previos.
- Sustitución de reglas heurísticas por un clasificador: las bandas z-score y las resoluciones viven en el código del servicio, de modo que el modelo puede reemplazar umbrales manuales manteniendo la misma lógica de guarda y añadiendo la detección de repeticiones.
- Despliegue de bajo coste en el borde o en un contenedor pequeño: al ser un pickle de scikit-learn de tamaño despreciable (0.0 GB en el repositorio), la inferencia no requiere GPU y puede ejecutarse dentro del propio servicio C1 o en un microservicio cercano a la planta.
- Evaluación de la deriva de sensores: comparar la proporción de `sensor_frozen` y `sensor_spike` por máquina y por modo a lo largo del tiempo permite detectar sensores que degradan su precisión o se quedan bloqueados de forma recurrente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Particion | Filas | normal | sensor_frozen | sensor_spike | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---|---|---|---|---|---|---|---|
| Validacion | 87.669 | 87.316 | 190 | 163 | 1,0 | 1,0 | 1,0 | 1,0 |
| Test | 174.345 | 173.643 | 356 | 346 | 1,0 | 1,0 | 1,0 | 1,0 |

El autor indica que el año de test solo se evalúa y nunca se usa para ajustar hiperparámetros. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. Es un `RandomForestClassifier` de scikit-learn que se ejecuta en CPU; el repositorio ocupa 0.0 GB y no hay pesos en GPU.
- GPU recomendadas: no aplica. Cualquier CPU sirve; no se requiere A100, H100 ni RTX 4090.
- Cabe en consumer GPU: sí, pero no es necesario; el cuello de botella será la memoria RAM del proceso, no la GPU.
- Opciones de despliegue: carga directa con `pickle`/`joblib` en un servicio Python con scikit-learn 1.9.1, o dentro del servicio C1 sensor-quality. No aplica vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible en la información proporcionada. Con 200 árboles y ocho características, la inferencia por fila es del orden de microsegundos a milisegundos en CPU, pero el dato no está declarado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia conceptual, alternativas de la misma categoría serían otros clasificadores tabulares de scikit-learn (regresión logística, Gradient Boosting, HistGradientBoosting) o detectores de anomalías no supervisados (Isolation Forest, One-Class SVM), pero no hay datos de rendimiento ni de disponibilidad de esos modelos en la información disponible para construir una comparativa con cifras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ragjunior/maintenance-sensor-anomaly-predictor` | No disponible (200 arboles) | No aplica | Accuracy, precision, recall y F1 macro de 1,0 en validacion y test (declarado, no verificado) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Métricas perfectas (1,0 en todas las métricas macro en validación y test) declaradas por el autor y marcadas como `verified: false`. Con clases minoritarias de 163 a 356 filas, unos resultados perfectos son sospechosos y deben validarse en datos reales antes de llevarlos a producción.
- El dataset de entrenamiento es sintético según la propia model card ("the synthetic generator..."), por lo que el rendimiento en telemetría real de planta puede degradarse de forma significativa.
- El preprocesado no está en el repositorio: vive en el código del servicio C1 (`imputation_params.json`, `MODE_SENSOR_SCALES`, `ZSCORE_BANDS`, `RESOLUTION_BASELINE`, `REPEAT_WINDOW`). Reutilizar el pickle fuera de ese servicio exige replicar exactamente esas constantes o los z-scores y la característica de repetición dejarán de ser válidos.
- El orden de las ocho características es fijo y cualquier cambio en el contrato de entrada (columnas crudas o derivadas) invalida el modelo sin aviso.
- Dependencia estricta de la versión de scikit-learn 1.9.1 usada para el pickle; versiones distintas pueden fallar al deserializar o producir resultados diferentes.
- Las filas `missing_value` se excluyen del entrenamiento y se reparan con reglas deterministas en el servicio; el modelo no debe usarse para clasificar lecturas con valores ausentes.
- No hay información sobre sesgos, cobertura geográfica, tipos de máquina ni rangos de sensores soportados; el modelo está entrenado para el esquema concreto de presión, rpm, temperatura, vibración y potencia del dataset.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no hay restricciones adicionales declaradas, pero tampoco se ofrece soporte ni mantenimiento.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades conversacionales ni de razonamiento, y no debe evaluarse con benchmarks de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragjunior/maintenance-sensor-anomaly-predictor
- Dataset de entrenamiento: https://huggingface.co/datasets/ragjunior/predictive-maintenance-platform-dataset
- Visor del dataset (configuracion `anomaly-detection`): https://huggingface.co/datasets/ragjunior/predictive-maintenance-platform-dataset/viewer/anomaly-detection
- Revision fijada del dataset: https://huggingface.co/datasets/ragjunior/predictive-maintenance-platform-dataset/tree/739163b62263b1fbba0dbfcd1cf7f0b3815802ce
