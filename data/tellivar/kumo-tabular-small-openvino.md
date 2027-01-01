# tellivar/Kumo-Tabular-small-OpenVINO

## Resumen

Kumo-Tabular-small-OpenVINO es una conversión a grafos OpenVINO del modelo tabular pequeño de NVIDIA (Kumo-Tabular), publicada por Tellivar. El modelo original resuelve tareas de clasificación y regresión sobre datos tabulares (por ejemplo, predicción de abandono de clientes o estimación de precios) a partir de un conjunto de filas conocidas (`x_context`, `y_context`) y filas a predecir (`x_query`), sin necesidad de reentrenar.

La versión OpenVINO mantiene los pesos de NVIDIA en otro formato para ejecutarse sobre GPU integradas Intel (Iris Xe) y CPU, con aceleraciones de entre 3 y 5 veces frente a PyTorch en el mismo portátil según las mediciones del autor. El repositorio ocupa 0,1 GB y se distribuye bajo licencia OpenMDW 1.1 para los pesos, con código de integración bajo Apache 2.0.

Es relevante porque permite ejecutar inferencia tabular de un modelo de NVIDIA en hardware consumer sin tarjeta gráfica dedicada, integrándose en el ecosistema `structured-data-models` mediante el adaptador `kumo_tabular_openvino`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tabular (arquitectura del modelo base NVIDIA Kumo-Tabular, convertida a grafo OpenVINO); detalles internos no disponibles |
| Parametros totales | No disponible (variante "small" del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el modelo procesa conjuntos de filas y columnas arbitrarias en cada llamada (`x_context`, `y_context`, `x_query`) |
| Tipos de cuantizacion | Inferencia en 32 bits por defecto; el autor indica que en 16 bits es aproximadamente el doble de rápida con desviaciones de probabilidad de hasta 0,003 |
| Idiomas soportados | No disponible (modelo tabular, no lingüístico) |
| Licencia | OpenMDW License 1.1 (pesos, copyright NVIDIA); código de integración Apache 2.0 |
| Formato de pesos | Grafo OpenVINO (IR); el modelo base se distribuye en el formato de `structured-data-models` |

## Arquitectura y entrenamiento

El modelo base NVIDIA Kumo-Tabular está descrito en el paper arXiv:2611.23001 y su código en el repositorio `NVIDIA/structured-data-models`. La versión publicada aquí no es un reentrenamiento: `make_graphs.py` convierte los pesos de NVIDIA a grafos OpenVINO, y el adaptador `on_openvino("classification")` o `on_openvino("regression")` sustituye a `sdm.models.KumoTabular(size="small")` manteniendo el pipeline de preparación de datos de NVIDIA.

El modelo opera en modo de inferencia en contexto sobre tablas: recibe filas etiquetadas (`x_context`, `y_context`) y filas sin etiquetar (`x_query`), y produce predicciones con `num_estimators` estimadores. El autor no documenta en esta ficha el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF/DPO; esos detalles corresponden al modelo base y no están disponibles en la información proporcionada.

## Capacidades

- Clasificación tabular (por ejemplo, predicción de abandono de clientes) y regresión tabular (por ejemplo, estimación de precios).
- Aprendizaje en contexto: predice sobre filas nuevas a partir de filas etiquetadas suministradas en cada llamada, sin reentrenamiento.
- Soporte de cualquier número de filas y columnas en el mismo grafo.
- Ejecución en CPU Intel y GPU integradas Intel (Iris Xe) mediante OpenVINO; el adaptador selecciona automáticamente la GPU cuando está disponible.
- Integración con el paquete `structured-data-models` de NVIDIA para la preparación de tablas.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso; es un modelo exclusivamente tabular.

## Casos de uso

- Predicción de abandono de clientes en portátil: el modelo clasifica clientes en riesgo a partir de un histórico etiquetado; el autor reporta 82,9 % de acierto en el dataset Telco Customer Churn (809 clientes juzgados desde 600 conocidos, 39 columnas, 4 estimadores) en 6,6 s sobre GPU integrada.
- Estimación de precios o demanda en hojas de cálculo locales: modo regresión sobre filas históricas para obtener valores continuos sin subir datos a la nube.
- Scoring de riesgo en entornos sin GPU dedicada: despliegue en equipos de oficina con CPU Intel o gráficos integrados usando el grafo OpenVINO.
- Prototipado rápido de modelos tabulares: sustituir `KumoTabular(size="small")` por el adaptador OpenVINO para comparar latencia y precisión sin cambiar el código de preparación de datos.
- Evaluación de sensibilidad de columnas: excluir variables posteriores al evento (por ejemplo, "motivo de baja") antes de predecir para evitar fugas de información, tal como advierte el autor.
- Inferencia por lotes en CPU: procesar tablas de cientos de filas (700 filas x 8 columnas en 0,9 s en CPU; 900 x 20 en 1,7 s) en pipelines locales.
- Validación cruzada de conversiones: usar `check_against_nvidia.py` para verificar que el grafo OpenVINO reproduce las salidas de PyTorch (diferencias máximas de 0,0006 en probabilidades en el caso medido).

## Benchmarks y rendimiento

| Prueba (Intel Core i7-1355U, Iris Xe, portátil con carga) | PyTorch CPU | OpenVINO CPU | OpenVINO GPU |
|---|---|---|---|
| Una pasada, 700 filas x 8 columnas | 1,1–1,4 s | 0,9 s | 0,22 s |
| Una pasada, 900 filas x 20 columnas | 1,9–3,0 s | 1,7 s | 0,56 s |

| Predicción completa (Telco Customer Churn, 809 clientes desde 600 conocidos, 39 columnas, 4 estimadores) | PyTorch NVIDIA | OpenVINO GPU |
|---|---|---|
| Tiempo | 14,9–22,3 s | 6,6 s |
| Acierto | 82,9 % | 82,9 % (línea base "siempre se queda": 72,6 %) |
| Consistencia | — | Coincidencia en las 809 filas, probabilidades con diferencia máxima de 0,0006 |

No se han publicado resultados de benchmarks en la información disponible más allá de las mediciones anteriores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el modelo está pensado para ejecutarse en GPU integradas y CPU.
- GPU recomendadas: GPU integrada Intel Iris Xe (medida por el autor) o cualquier CPU Intel compatible con OpenVINO; no se reportan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad consumer: sí, cabe y se ejecuta en portátiles con Intel Core i7-1355U e Iris Xe sin tarjeta NVIDIA.
- Opciones de despliegue: OpenVINO Runtime con el adaptador `kumo_tabular_openvino` del paquete `structured-data-models`; instalación mediante `pip install structured-data-models openvino`.
- Latencia y throughput estimados: 0,22 s por pasada en 700x8 y 0,56 s en 900x20 sobre GPU; 6,6 s para una predicción completa de 809 filas con 4 estimadores. La compilación del grafo en GPU en el primer arranque tarda entre 34 y 84 s; con `kept="some/folder"` los arranques posteriores tardan entre 1 y 10 s.
- Inferencia en 16 bits: aproximadamente el doble de rápida, con desviaciones de probabilidad de hasta 0,003.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Licencia | Rendimiento medido |
|---|---|---|---|---|
| tellivar/Kumo-Tabular-small-OpenVINO | Grafo OpenVINO | CPU Intel y GPU integrada Iris Xe | OpenMDW 1.1 (pesos) / Apache 2.0 (código) | 82,9 % en Telco Churn; 6,6 s en GPU integrada |
| nvidia/Kumo-Tabular (small) | Pesos originales (`structured-data-models`) | CPU/GPU con PyTorch | OpenMDW 1.1 | 82,9 % en Telco Churn; 14,9–22,3 s en CPU |
| Otros modelos tabulares (por ejemplo, XGBoost o LightGBM) | No disponible en la información proporcionada | CPU genérica | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no implementa caché de ajuste (`model.fit`): es necesario suministrar las filas conocidas en cada llamada.
- Riesgo de fuga de información: si se incluyen columnas generadas después del evento a predecir (por ejemplo, "motivo de baja"), las métricas de test resultan artificialmente buenas y las predicciones carecen de valor.
- La compilación inicial del grafo en GPU puede tardar entre 34 y 84 s; sin caché persistente (`kept`), cada arranque paga ese coste.
- La inferencia en 16 bits introduce desviaciones de probabilidad de hasta 0,003 frente a 32 bits.
- El autor no está afiliado ni respaldado por NVIDIA; los pesos son de NVIDIA bajo OpenMDW 1.1 y el código de integración es Apache 2.0, por lo que hay que respetar ambas licencias en uso comercial.
- No se documentan sesgos del modelo ni su comportamiento en dominios distintos al tabular; el modelo no procesa texto ni imágenes.
- Los benchmarks proceden de un único portátil con carga concurrente, por lo que las cifras de latencia son orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tellivar/Kumo-Tabular-small-OpenVINO
- Modelo base NVIDIA Kumo-Tabular: https://huggingface.co/nvidia/Kumo-Tabular
- Paper: https://arxiv.org/abs/2611.23001
- Código de NVIDIA: https://github.com/NVIDIA/structured-data-models
- Licencia de pesos: https://huggingface.co/nvidia/Kumo-Tabular/blob/main/LICENSE
- Tellivar: https://tellivarai.com
- Dataset Telco Customer Churn: https://huggingface.co/datasets/aai510-group1/telco-customer-churn
