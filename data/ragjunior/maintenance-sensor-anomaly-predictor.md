# ragjunior/maintenance-sensor-anomaly-predictor

## Resumen

`maintenance-sensor-anomaly-predictor` (publicado internamente como "C1 sensor anomaly detector") es un clasificador tabular basado en `RandomForestClassifier` de scikit-learn, desarrollado por el usuario `ragjunior`. No es un modelo de lenguaje ni una red neuronal: es un artefacto de machine learning clásico empaquetado como pickle y publicado en Hugging Face para que un servicio de calidad de sensores lo cargue en tiempo de ejecución. Su tarea es etiquetar cada lectura de sensor como `normal`, `sensor_frozen` o `sensor_spike`.

El modelo resuelve un problema acotado de mantenimiento predictivo: detectar lecturas de sensores defectuosas (congeladas o con picos fuera de rango) antes de que contaminen los datos de una plataforma industrial. Consume ocho características derivadas (z-scores por modo operativo, repetición reciente, codificación del modo y pérdida de resolución) y produce una única etiqueta por fila. El repositorio pesa 0.0 GB y contiene únicamente el pickle; toda la lógica de preprocesado vive en el código del servicio, no en el Hub.

Es relevante como ejemplo de publicación de modelos tabulares con contratos de entrada explícitos, splits cronológicos y trazabilidad de dataset mediante revisión fijada. No obstante, sus métricas perfectas (1.0 en accuracy, precision, recall y F1) proceden de un generador sintético y no están verificadas por terceros, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random forest (`RandomForestClassifier`) de scikit-learn |
| Parametros totales | no disponible (200 arboles; numero de nodos no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; ventana causal de repeticion de 7 dias) |
| Tipos de cuantizacion | no aplica (pickle de scikit-learn; sin cuantizacion) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | pickle de scikit-learn (`.pkl`), version de ajuste 1.9.1 |

## Arquitectura y entrenamiento

El estimador es un `RandomForestClassifier(n_estimators=200, class_weight="balanced_subsample", random_state=42)` ajustado con scikit-learn 1.9.1. No hay red neuronal, atencion, MoE ni mecanismo de decodificacion: es un ensamblado de arboles de decision sobre ocho features tabulares. El balanceo de clases se realiza mediante `balanced_subsample`, critico dado el fuerte desbalance del dataset (por ejemplo, en test: 173.643 filas `normal` frente a 356 `sensor_frozen` y 346 `sensor_spike`).

El entrenamiento usa el dataset `ragjunior/predictive-maintenance-platform-dataset`, configuracion `anomaly-detection`, fijado en el commit `f672bcce`. Los splits son cronologicos y de intervalos semiabiertos: train de 2012-01-14 a 2013-07-15, validation de 2013-07-15 a 2014-01-14 y test de 2014-01-14 a 2015-01-13. Las filas etiquetadas como `missing_value` se excluyen porque el servicio las repara con reglas deterministas. Las features incluyen z-scores por modo operativo, un indicador de repeticion causal en ventana de 7 dias por maquina (`repeated_recently_any`), la codificacion entera del modo (`NORMAL`, `HIGH_LOAD`, `IDLE`, `OVERLOAD`) y la maxima perdida de precision decimal normalizada (`resolution_gap_max`). El preprocesado (medianas por modo en `imputation_params.json`, escalas en `MODE_SENSOR_SCALES`, bandas en `ZSCORE_BANDS` y `RESOLUTION_BASELINE`) reside en el codigo del servicio, no en el repositorio del modelo.

## Capacidades

- Clasificacion tabular multoclase en tres etiquetas: `normal`, `sensor_frozen`, `sensor_spike`.
- Deteccion de sensores congelados mediante la feature `repeated_recently_any` (repeticion exacta en ventana causal de 7 dias por maquina).
- Deteccion de picos fuera de rango mediante z-scores especificos por modo operativo.
- Deteccion de perdida de resolucion decimal mediante `resolution_gap_max`.
- Integracion como artefacto cargado en runtime por un servicio (patron champion/challenger via tag `champion`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No procesa texto, imagen ni audio; solo filas tabulares con el contrato de columnas especificado.

## Casos de uso

- Monitorizacion de calidad de sensores en planta: el servicio carga el pickle y etiqueta cada lote de lecturas entrantes, descartando o marcando filas `sensor_frozen` y `sensor_spike` antes de que lleguen a los dashboards de produccion.
- Preprocesado de pipelines de mantenimiento predictivo: el clasificador actua como filtro previo para que los modelos de prediccion de fallos no se entrenen con lecturas corruptas.
- Alertas operativas en tiempo real: al detectar `sensor_frozen` (valor repetido durante 7 dias), el servicio puede disparar una orden de inspeccion del sensor antes de que se pierdan datos.
- Validacion de integridad en ingesta de datos: el contrato de entrada (ocho features en orden fijo) permite validar lotes y rechazar registros que no cumplen el esquema.
- Despliegue champion/challenger: el tag `champion` del repositorio permite promover o revertir versiones del modelo sin reconstruir la imagen del contenedor.
- Auditoria de resolucion de sensores: `resolution_gap_max` permite identificar sensores que han perdido precision decimal y requieren recalibracion.
- Baseline para modelos mas complejos: al ser un random forest ligero, sirve como referencia de rendimiento frente a alternativas neuronales en la misma tarea.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados por terceros):

| Particion | Filas | normal | sensor_frozen | sensor_spike | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---|---|---|---|---|---|---|---|
| validation | 87.669 | 87.316 | 190 | 163 | 1.0 | 1.0 | 1.0 | 1.0 |
| test | 174.345 | 173.643 | 356 | 346 | 1.0 | 1.0 | 1.0 | 1.0 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no requiere GPU. Cualquier CPU moderna es suficiente para inferencia sobre lotes tabulares.
- Cabe en cualquier entorno consumer: el repositorio pesa 0.0 GB y el pickle de 200 arboles es de pocos megabytes.
- Despliegue: carga directa con `pickle`/`joblib` en Python con scikit-learn 1.9.1 (version exacta de ajuste); no es compatible con vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada; para un random forest de 200 arboles sobre 8 features se espera inferencia por fila en el orden de microsegundos a pocos milisegundos, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maintenance-sensor-anomaly-predictor | Random forest tabular | 200 arboles | no aplica | Apache 2.0 | Hugging Face |
| Isolation Forest (scikit-learn) | Deteccion de anomalias no supervisada | configurable | no aplica | BSD-3 | scikit-learn |
| Autoencoder tabular (generico) | Red neuronal | variable | no aplica | variable | multiple |

No se dispone de comparativas de rendimiento publicadas frente a estas alternativas en la informacion proporcionada. La comparacion cualitativa: a diferencia de Isolation Forest, este modelo es supervisado y multoclase (distingue frozen de spike), lo que requiere etiquetas; frente a autoencoders, es mas ligero y determinista pero no captura relaciones no lineales complejas entre sensores.

## Limitaciones y advertencias

- Metricas perfectas (1.0) sobre un generador sintetico: la propia model card advierte que "the synthetic generator makes the frozen signal trivially" detectable, por lo que el rendimiento en datos reales sera previsiblemente inferior.
- Desbalance extremo de clases: `sensor_frozen` y `sensor_spike` representan menos del 0.5% de las filas; el macro F1 puede ocultar un mal rendimiento en clases minoritarias si cambia la distribucion.
- Dependencia estricta del preprocesado externo: el pickle solo no es autosuficiente; requiere `imputation_params.json`, `MODE_SENSOR_SCALES`, `ZSCORE_BANDS`, `RESOLUTION_BASELINE` y `REPEAT_WINDOW` del codigo del servicio. Un cambio de preprocesado invalida el modelo.
- Acoplamiento a la version de scikit-learn 1.9.1: cargar el pickle con otra version puede fallar o producir resultados distintos.
- Contrato de entrada rigido: ocho features en orden exacto; cualquier desviacion del esquema de columnas provoca errores.
- Sin soporte de texto ni multilingue: no aplica a tareas de NLP.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero el modelo puede clasificar erroneamente lecturas atipicas legitimas como `sensor_spike` (falsos positivos) si el modo operativo no esta bien representado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ragjunior/maintenance-sensor-anomaly-predictor
- Dataset: https://huggingface.co/datasets/ragjunior/predictive-maintenance-platform-dataset
- Dataset (revision fijada): https://huggingface.co/datasets/ragjunior/predictive-maintenance-platform-dataset/tree/f672bccea9ee79b777f2ee99f07f4a1e15e51e41
- Dataset viewer (config anomaly-detection): https://huggingface.co/datasets/ragjunior/predictive-maintenance-platform-dataset/viewer/anomaly-detection
