# Pierre918/maintenance-sensor-anomaly-predictor

## Resumen

`maintenance-sensor-anomaly-predictor` (etiquetado internamente como "C1 sensor anomaly detector") es un clasificador tabular basado en Random Forest, publicado por el usuario Pierre918 bajo licencia Apache 2.0 y empaquetado como pickle de scikit-learn. No es un modelo de lenguaje: su tarea es etiquetar cada lectura de un sensor industrial como `normal`, `sensor_frozen` o `sensor_spike`, dentro de un servicio de calidad de sensores denominado C1 sensor-quality.

El modelo consume ocho características derivadas (z-scores por modo de operación de cinco magnitudes físicas, un indicador de repetición reciente, la codificación del modo de operación y una medida de pérdida de resolución decimal) y produce exactamente una etiqueta por fila. Se entrenó sobre el dataset `ragjunior/predictive-maintenance-platform-dataset` con particiones cronológicas, excluyendo las filas etiquetadas como `missing_value`, que el servicio repara con reglas deterministas.

Su relevancia es acotada pero clara: es un ejemplo de modelo tabular ligero, reproducible y versionado en el Hub, pensado para cargarse en tiempo de ejecución desde un tag `champion` en lugar de hornearse en la imagen del contenedor. Las métricas declaradas son perfectas (1,0 en precisión, recall y F1 macro en validación y test), lo que obliga a leerlas con cautela dado que proceden de un generador sintético y no están verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn `RandomForestClassifier`, 200 árboles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, una fila por inferencia) |
| Tipos de cuantizacion | no aplica (pickle de scikit-learn) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | pickle de scikit-learn (versión 1.9.1) |

## Arquitectura y entrenamiento

El estimador es un `RandomForestClassifier` con `n_estimators=200`, `class_weight="balanced_subsample"` y `random_state=42`, ajustado y serializado con scikit-learn 1.9.1. No hay red neuronal ni transformer: el pipeline completo de preprocesado (medianas por modo, escalas de z-score, bandas de guardrail, resoluciones base y ventana de repetición de siete días) vive en el código del servicio C1 sensor-quality y no en el repositorio del Hub, que solo contiene el pickle.

El entrenamiento usa el dataset `ragjunior/predictive-maintenance-platform-dataset`, configuración `anomaly-detection`, fijado en el commit `739163b62263b1fbba0dbfcd1cf7f0b3815802ce`. Las particiones son cronológicas y semiabiertas: entrenamiento de 2012-01-14 a 2013-07-15, validación de 2013-07-15 a 2014-01-14 y test de 2014-01-14 a 2015-01-13. Las filas con etiqueta `missing_value` se excluyen del aprendizaje porque el servicio las repara con reglas deterministas. El año de test solo se evalúa, nunca se usa para ajustar hiperparámetros.

## Capacidades

- Clasificación tabular multiclase en tres etiquetas: `normal`, `sensor_frozen` y `sensor_spike`.
- Detección de congelación de sensor mediante la característica `repeated_recently_any`, que marca si algún sensor de la misma máquina emitió exactamente el mismo valor en los siete días anteriores (histórico causal, sin fuga de futuro ni cruce entre máquinas).
- Detección de picos fuera de rango mediante z-scores calculados respecto a medianas específicas por modo de operación (`NORMAL`, `HIGH_LOAD`, `IDLE`, `OVERLOAD`).
- Detección de pérdida de resolución decimal mediante `resolution_gap_max`, normalizada por la resolución habitual de cada sensor.
- Contrato de entrada estricto: requiere las columnas `timestamp`, `machine_id`, `operating_mode`, `pressure`, `rpm`, `temperature`, `vibration` y `power`, y consume las ocho características en un orden fijo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Monitorización de calidad de sensores en planta: el modelo etiqueta cada lectura entrante y permite descartar o marcar lecturas `sensor_frozen` y `sensor_spike` antes de que contaminen agregados de mantenimiento predictivo.
- Alerta temprana de sensor congelado: al detectar valores repetidos en la ventana de siete días por máquina, el servicio puede abrir una incidencia de calibración o sustitución antes de que el fallo afecte a la planificación de mantenimiento.
- Filtrado previo a modelos de mantenimiento predictivo: las lecturas marcadas como anómalas se excluyen o se pondera su peso a la baja en los modelos aguas abajo, reduciendo falsas alarmas por ruido de sensor.
- Despliegue versionado en producción: el servicio carga el repositorio en tiempo de ejecución y selecciona el commit apuntado por el tag `champion`, lo que permite promover o revertir modelos sin reconstruir la imagen del contenedor.
- Auditoría de resolución de instrumentación: la característica `resolution_gap_max` permite identificar sensores que han perdido precisión decimal, un fallo típico de digitalización o de firmware.
- Segmentación por modo de operación: al normalizar cada magnitud respecto a la mediana de su modo (`NORMAL`, `HIGH_LOAD`, `IDLE`, `OVERLOAD`), el modelo evita marcar como pico lo que en realidad es un régimen de carga distinto.
- Evaluación reproducible en CI: el dataset está fijado por commit y las particiones se publican en un notebook, de modo que un pipeline de integración puede reproducir las métricas declaradas antes de promover un nuevo `champion`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Partición | Tarea | Accuracy | Precision macro | Recall macro | F1 macro |
|---|---|---|---|---|---|
| Validación | Tabular anomaly detection | 1,0 | 1,0 | 1,0 | 1,0 |
| Test | Tabular anomaly detection | 1,0 | 1,0 | 1,0 | 1,0 |

Distribución de clases declarada en la model card:

| Partición | Filas | normal | sensor_frozen | sensor_spike |
|---|---|---|---|---|
| Validación | 87.669 | 87.316 | 190 | 163 |
| Test | 174.345 | 173.643 | 356 | 346 |

Las métricas son perfectas en ambas particiones, con clases anómalas muy minoritarias (menos del 0,5 % de las filas). El propio autor advierte de que el generador es sintético; las cifras deben interpretarse como resultado sobre datos generados, no como rendimiento esperado en planta real.

## Requisitos de hardware

- VRAM: no aplica; es un modelo tabular de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier máquina: el tamaño del repositorio es de 0,0 GB (pickle de 200 árboles), ejecutable en CPU de portátil o en un contenedor pequeño.
- Opciones de despliegue: carga directa con `pickle`/`joblib` desde scikit-learn 1.9.1; el servicio C1 lo descarga del Hub en tiempo de ejecución seleccionando el commit del tag `champion`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada; para un Random Forest de 200 árboles sobre ocho características se espera latencia de milisegundos por fila en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia cualitativa, este modelo se sitúa en la categoría de clasificadores tabulares ligeros de scikit-learn (Random Forest, Gradient Boosting, XGBoost/LightGBM) para detección de anomalías en series de sensores; no hay datos de rendimiento de esos alternativos sobre el mismo dataset en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maintenance-sensor-anomaly-predictor | no disponible (Random Forest, 200 árboles) | no aplica | F1 macro 1,0 en validación y test (sintético, no verificado) | Apache 2.0 | Hugging Face |
| Alternativas tabulares (XGBoost, LightGBM, Isolation Forest) | no disponible | no aplica | no disponible | según implementación | no disponible |

## Limitaciones y advertencias

- Las métricas perfectas (1,0) proceden de un dataset sintético y están marcadas como no verificadas; no deben extrapolarse a datos reales de planta.
- El repositorio contiene solo el pickle: el preprocesado (medianas por modo, escalas, bandas de guardrail, resoluciones y ventana de repetición) vive en el código del servicio C1. Cargar el modelo fuera de ese servicio produce entradas inconsistentes.
- El contrato de entrada es rígido: ocho características en un orden exacto y columnas crudas obligatorias; cualquier cambio de esquema requiere código y configuración nuevos.
- Dependencia de versión: el pickle se generó con scikit-learn 1.9.1; versiones distintas pueden fallar al deserializar.
- Las clases anómalas son extremadamente minoritarias (190 y 163 filas en validación; 356 y 346 en test), por lo que la evaluación estadística de esas clases es frágil pese al F1 de 1,0.
- El modelo no repara valores ausentes: las filas `missing_value` se excluyen del entrenamiento y se gestionan fuera con reglas deterministas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica (no es un modelo generativo).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no hay cláusulas adicionales documentadas.
- Caveat de producción: el autor indica que el generador sintético tiene limitaciones propias; conviene validar el modelo con datos reales antes de usarlo para decisiones de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pierre918/maintenance-sensor-anomaly-predictor
- Dataset: https://huggingface.co/datasets/ragjunior/predictive-maintenance-platform-dataset
- Dataset (commit fijado): https://huggingface.co/datasets/ragjunior/predictive-maintenance-platform-dataset/tree/739163b62263b1fbba0dbfcd1cf7f0b3815802ce
- Visor del dataset (configuración anomaly-detection): https://huggingface.co/datasets/ragjunior/predictive-maintenance-platform-dataset/viewer/anomaly-detection
