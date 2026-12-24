# SafaaYaseer/rafeed-glucotypes

## Resumen

Rafeed glucotypes es un modelo de agrupamiento (clustering) no supervisado publicado por SafaaYaseer en Hugging Face, entrenado con scikit-learn y serializado en formato joblib. Su objetivo es clasificar dias de monitorizacion continua de glucosa (CGM) en tres glucotipos (G0 estable, G1 alta excursion y G2 propenso a hipoglucemia), siguiendo la metodologia de Hall et al. (*PLoS Biology*, 2018). No es un modelo generativo ni una red neuronal: es un pipeline de escalado y K-Means sobre caracteristicas tabulares derivadas de datos CGM.

El problema que resuelve es la estratificacion fenotipica de pacientes diabeticos a partir de series temporales de glucosa, algo relevante para investigación clinica y para sistemas de apoyo a la decision. Su relevancia ahora es limitada pero concreta: ofrece un artefacto reproducible y validado estadisticamente (Hopkins 0.89, ARI bootstrap 0.91) para un caso de uso sanitario muy especifico. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K-Means sobre caracteristicas tabulares con escalado previo (pipeline scikit-learn) |
| Parametros totales | no disponible (modelo no neuronal; el artefacto es un joblib con scaler, K-Means y lista de caracteristicas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica a modelos scikit-learn) |
| Idiomas soportados | ingles (segun metadatos de la model card); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | joblib (`rafeed_glucotypes_kmeans.joblib`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn que combina un escalador, un K-Means con k = 3 y una transformacion log1p aplicada a las caracteristicas `tbr70`, `tar140`, `lbgi` y `hbgi`. Las caracteristicas de entrada son metricas agregadas por dia de CGM (nueve en total, segun la validacion con Kruskal-Wallis). El artefacto joblib incluye el escalador, el modelo K-Means, la lista de caracteristicas y los nombres de los clusters.

El entrenamiento es no supervisado y se valido con Hopkins statistic (0.89), comparacion de silhouette, Davies-Bouldin, Calinski-Harabasz, metodo del codo y GMM-BIC para k entre 2 y 8, ARI bootstrap de 0.91 con 100 remuestreos para k = 3, Kruskal-Wallis significativo en las 9 caracteristicas (ε² entre 0.30 y 0.62) y deteccion de 22 dias atipicos con DBSCAN. Los datos provienen del dataset `SafaaYaseer/rafeed-glucose-data` y, segun las instrucciones de reproduccion de la model card, de `CRUISEResearchGroup/CGM-JEPA-Pretraining` (`cgm_initial_cohort.csv`). No se documenta el numero de dias ni de pacientes usados en el entrenamiento.

## Capacidades

- Agrupamiento de dias de CGM en tres glucotipos: G0 estable (CV mediana 12.9, 0 % < 70, 0 % > 140), G1 alta excursion (CV 19.1, 0 % < 70, 14.0 % > 140) y G2 propenso a hipoglucemia (CV 20.3, 8.7 % < 70, 1.5 % > 140).
- Clasificacion de nuevas observaciones tabulares una vez cargado el artefacto joblib con el scaler y el K-Means.
- Transformacion log1p integrada para las caracteristicas `tbr70`, `tar140`, `lbgi` y `hbgi`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Estratificacion de cohortes en investigacion clinica: asignar cada dia de CGM a un glucotipo para comparar grupos de pacientes en estudios observacionales, aprovechando la validacion estadistica del agrupamiento (ARI bootstrap 0.91).
- Apoyo a la decision en consultas de endocrinologia: etiquetar el fenotipo glucotipico de un paciente a partir de metricas agregadas de CGM (CV, tiempo bajo rango, tiempo alto rango, LBGI, HBGI) para orientar el seguimiento.
- Deteccion de dias propensos a hipoglucemia (G2): priorizar revisiones de pacientes cuyos dias se asignan al cluster G2, con 8.7 % de mediana por debajo de 70 mg/dL.
- Control de calidad de datos CGM: identificar los 22 dias atipicos detectados con DBSCAN y excluirlos de analisis posteriores.
- Reproduccion de literatura: replicar el esquema de glucotipos de Hall et al. (2018) en nuevos conjuntos de datos mediante los scripts `s01_prepare.py` y `s02_clustering.py`.
- Integracion en pipelines de analitica sanitaria: cargar el joblib en un servicio Python para etiquetar lotes diarios de metricas CGM antes de alimentar cuadros de mando.
- Docencia y formacion: ejemplo reproducible de clustering con scikit-learn sobre datos sanitarios reales, con graficos de silhouette, codo y estabilidad incluidos en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las metricas de validacion del agrupamiento recogidas en la model card son: Hopkins statistic 0.89, silhouette/elbow comparados para k = 2 a 8, ARI bootstrap 0.91 (k = 3, 100 remuestreos) y Kruskal-Wallis significativo en las 9 caracteristicas (ε² entre 0.30 y 0.62).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un artefacto scikit-learn de tamano despreciable (repo de 0.0 GB).
- GPU recomendadas: no aplica; puede ejecutarse en CPU.
- Cabe en cualquier equipo consumer, incluidas maquinas sin GPU.
- Opciones de despliegue: Python con scikit-learn y joblib; los scripts incluidos (`s01_prepare.py`, `s02_clustering.py`) se ejecutan con `pip install -r requirements.txt`.
- Latencia y throughput: no disponibles; al ser K-Means con k = 3 sobre caracteristicas tabulares, la inferencia es de milisegundos en CPU.
- Dependencias de red para reproducir el entrenamiento: descarga de `cgm_initial_cohort.csv` desde Hugging Face.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rafeed glucotypes | K-Means tabular (scikit-learn) | no disponible | no aplica | ARI bootstrap 0.91 (k = 3) | MIT | Hugging Face (`SafaaYaseer/rafeed-glucotypes`) |
| GMM-BIC sobre las mismas caracteristicas | Modelo mixto gaussiano | no disponible | no aplica | comparado en la seleccion de k (sin cifra publicada) | no disponible | implementacion estandar en scikit-learn |
| DBSCAN sobre las mismas caracteristicas | Agrupamiento por densidad | no disponible | no aplica | usado para detectar 22 dias atipicos | no disponible | implementacion estandar en scikit-learn |

No se dispone de otros modelos comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no neuronal y no generativo: no procesa texto, imagenes ni series temporales crudas; solo caracteristicas tabulares precalculadas.
- No se documenta el tamano de la cohorte (numero de pacientes y dias) ni la composicion demografica del dataset, por lo que no se puede evaluar el sesgo poblacional.
- El clustering depende del esquema de caracteristicas y de la transformacion log1p; cambios en la definicion de `tbr70`, `tar140`, `lbgi` o `hbgi` invalidan el artefacto.
- Riesgo de asignacion erronea en dias atipicos: se detectaron 22 outliers con DBSCAN que no encajan bien en los tres glucotipos.
- Licencia MIT: permite uso comercial y modificacion, pero no implica validacion clinica; no debe usarse como dispositivo medico sin las certificaciones correspondientes.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Idioma declarado en ingles, aunque el modelo no consume texto; la documentacion y los graficos estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/SafaaYaseer/rafeed-glucotypes
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/SafaaYaseer/rafeed-glucose-data
- Dataset de origen de los datos CGM: https://huggingface.co/datasets/CRUISEResearchGroup/CGM-JEPA-Pretraining
- Referencia metodologica: Hall et al., *PLoS Biology*, 2018 (segun la model card; sin URL proporcionada)
- Ficheros auxiliares en el repositorio: `clustering_k_selection.png`, `clustering_stability.png`, `rafeed_glucotypes_kmeans.joblib`, `src/s01_prepare.py`, `src/s02_clustering.py`, `requirements.txt`
