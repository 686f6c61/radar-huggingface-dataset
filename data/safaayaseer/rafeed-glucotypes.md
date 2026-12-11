# SafaaYaseer/rafeed-glucotypes

## Resumen

Rafeed glucotypes es un modelo de agrupamiento (clustering) no supervisado que clasifica dias de monitorizacion continua de glucosa (CGM) en tres glucotipos fenotipicos, siguiendo la metodologia de Hall et al. (PLoS Biology, 2018). No es un modelo de lenguaje ni una red neuronal: es un pipeline de scikit-learn empaquetado en formato joblib que contiene un escalador, un modelo K-Means, la lista de caracteristicas y los nombres de los clusters. Lo desarrolla SafaaYaseer y se publica con licencia MIT.

El modelo resuelve un problema concreto de analitica clinica: dado un conjunto de series temporales de glucosa de un paciente, agrupar sus dias en patrones interpretables (estable, con excursiones altas o propenso a hipoglucemias) para apoyar la estratificacion y el analisis de variabilidad glucemica. La validacion reportada incluye estadistico de Hopkins de 0,89, comparacion de metricas para k entre 2 y 8 (silhouette, Davies-Bouldin, Calinski-Harabasz, codo y BIC de GMM), ARI de bootstrap de 0,91 con 100 remuestreos y test de Kruskal-Wallis significativo en las 9 caracteristicas (ε² entre 0,30 y 0,62).

Es relevante para equipos que trabajan en diabetes digital y CGM porque ofrece una implementacion reproducible y ligera de una taxonomia de glucotipos ya establecida en la literatura, sin dependencia de GPU ni de infraestructura de inferencia neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K-Means (scikit-learn) sobre caracteristicas derivadas de dias CGM, con escalado previo |
| Parametros totales | no disponible (modelo no neuronal; K-Means con k=3 centroides sobre 9 caracteristicas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada por dia CGM, no secuencia de texto) |
| Tipos de cuantizacion | no aplica (artefacto joblib; no hay pesos cuantizables) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (`rafeed_glucotypes_kmeans.joblib`) |

## Arquitectura y entrenamiento

El artefacto es un pipeline clasico de aprendizaje no supervisado: transformacion de caracteristicas con log1p aplicada a `tbr70`, `tar140`, `lbgi` y `hbgi`, escalado y K-Means con k=3. Las caracteristicas de entrada son 9 metricas derivadas de cada dia CGM (tiempo bajo rango, tiempo alto rango, indices de variabilidad como LBGI y HBGI, coeficiente de variacion y similares). Los centroides se interpretan como tres glucotipos: G0 estable (CV mediana 12,9; 0 % por debajo de 70 mg/dL; 0 % por encima de 140), G1 con excursiones altas (CV 19,1; 14,0 % por encima de 140) y G2 propenso a hipoglucemias (CV 20,3; 8,7 % por debajo de 70).

La seleccion de k se justifica mediante comparacion de varias metricas para k de 2 a 8, con soporte del estadistico de Hopkins (0,89, indicando estructura agrupable), ARI de bootstrap de 0,91 y deteccion de 22 dias atipicos mediante DBSCAN. No se documenta el numero de dias CGM usados en el ajuste, la procedencia del dataset ni el proceso de etiquetado, datos que no estan disponibles en la informacion proporcionada.

## Capacidades

- Agrupamiento de dias CGM individuales en tres glucotipos interpretables (G0, G1, G2).
- Calculo implicito de caracteristicas derivadas de series de glucosa (tiempo en rango, variabilidad, indices LBGI/HBGI) mediante el pipeline incluido.
- Asignacion de nuevos dias a un glucotipo mediante el K-Means ajustado y el escalador empaquetado.
- Analisis de estabilidad y calidad de clustering reproducible (metricas y graficos incluidos en el repo).
- Deteccion de dias atipicos mediante el analisis DBSCAN documentado.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No tiene capacidades multilingues ni de generacion de texto.

## Casos de uso

- Estratificacion de pacientes en consulta de endocrinologia: procesar los dias CGM de un paciente y asignar cada dia a G0, G1 o G2 para identificar fenotipos de variabilidad y orientar ajustes de tratamiento.
- Investigacion clinica retrospectiva: agrupar cohortes de datos CGM y comparar prevalencia de glucotipos entre subpoblaciones, usando el ARI de bootstrap como referencia de estabilidad.
- Deteccion de dias de riesgo hipoglucemico: identificar dias clasificados como G2 (8,7 % de tiempo por debajo de 70 mg/dL en el centroide) para revision prioritaria por parte del clinico.
- Analisis de calidad de datos CGM: usar el pipeline DBSCAN documentado para separar dias atipicos o artefactos antes de agregar metricas por paciente.
- Educacion y visualizacion para pacientes: presentar los glucotipos como patrones comprensibles a partir de las metricas medianas de cada cluster.
- Integracion en pipelines de analitica de salud: cargar el joblib en un servicio Python/scikit-learn para clasificar dias CGM en lote dentro de un flujo de procesamiento de datos.
- Reproduccion de literatura: replicar la taxonomia de Hall et al. (2018) en datasets propios y comparar con los centroides publicados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Estadistico de Hopkins | 0,89 |
| ARI de bootstrap (k=3, 100 remuestreos) | 0,91 |
| Kruskal-Wallis (9 caracteristicas) | significativo, ε² 0,30 a 0,62 |
| Dias atipicos (DBSCAN) | 22 |
| CV mediana G0 / G1 / G2 | 12,9 / 19,1 / 20,3 |
| % < 70 mg/dL G0 / G1 / G2 | 0 / 0 / 8,7 |
| % > 140 mg/dL G0 / G1 / G2 | 0 / 14,0 / 1,5 |

No se han publicado resultados de benchmarks comparativos con otros modelos de glucotipos en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un pipeline de scikit-learn en joblib, ejecutable en CPU.
- VRAM estimada: 0 GB.
- GPU recomendadas: ninguna; cualquier CPU sirve.
- Cabe en cualquier equipo consumer, incluidos portatiles basicos y contenedores pequenos.
- Despliegue mediante Python con scikit-learn y joblib; compatible con FastAPI, Flask o scripts por lotes.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza de K-Means con k=3 y 9 caracteristicas, la inferencia es de orden de microsegundos a milisegundos por dia CGM.

## Comparativa con modelos similares

| Modelo | Tipo | k | Validacion reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rafeed glucotypes | K-Means sobre caracteristicas CGM | 3 | Hopkins 0,89; ARI 0,91 | MIT | Hugging Face |
| Hall et al. (2018) | Metodologia de referencia (glucotipos) | 3 | Publicada en PLoS Biology | no disponible | Publicacion cientifica |
| Alternativas de clustering CGM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables empaquetados y publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts.
- Depende de la definicion exacta de las 9 caracteristicas y de la transformacion log1p documentada; un cambio en el calculo de caracteristicas invalida la asignacion de clusters.
- Los centroides y umbrales se derivan de un dataset no documentado; no se garantiza su transferibilidad a otras poblaciones, sensores o regimenes de muestreo CGM.
- No se especifica el tamano ni la composicion del conjunto de entrenamiento, lo que limita la evaluacion de sesgos poblacionales.
- Riesgo de asignacion erronea en dias con datos incompletos o artefactos; el repo documenta 22 dias atipicos, lo que sugiere la necesidad de un paso de control de calidad previo.
- Uso clinico: no es un dispositivo medico ni sustituye el juicio clinico; cualquier aplicacion en decision terapeutica requiere validacion regulatoria y local.
- Licencia MIT permite uso comercial, pero no exime de las obligaciones de validacion clinica y proteccion de datos de salud.
- No hay informacion sobre soporte de idiomas ni sobre mantenimiento del repositorio (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/SafaaYaseer/rafeed-glucotypes
- Referencia metodologica: Hall et al., "Glucotypes reveal new patterns of glucose dysregulation", PLoS Biology, 2018 (enlace no incluido en la informacion proporcionada)
- Graficos de seleccion de k: `clustering_k_selection.png` (en el repositorio)
- Grafico de estabilidad: `clustering_stability.png` (en el repositorio)
- Artefacto del modelo: `rafeed_glucotypes_kmeans.joblib` (en el repositorio)
