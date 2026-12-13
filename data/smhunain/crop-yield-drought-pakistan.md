# SMHunain/crop-yield-drought-pakistan

## Resumen

`crop-yield-drought-pakistan` es un pipeline de scikit-learn publicado en Hugging Face por SMHunain que predice el rendimiento de 13 cultivos en las provincias pakistaníes de Punjab, Sindh y Balochistán a partir de variables climáticas y de humedad del suelo de carácter anual, y ordena los cultivos según la fracción de rendimiento que conservan en un escenario de sequía. No es un modelo de lenguaje ni una red neuronal profunda: es un `Pipeline` de scikit-learn que encadena imputación por mediana, escalado estándar, codificación one-hot y un `GradientBoostingRegressor` ajustado sobre el logaritmo del rendimiento. Se trata de un proyecto de la asignatura CT-378 Machine Learning, con un alcance deliberadamente académico y demostrativo.

La relevancia del artefacto es doble. Por un lado, ejemplifica un ciclo de vida completo de machine learning tabular: fuentes públicas documentadas con hashes, partición temporal por años (entrenamiento 2001-2016, validación 2017-2019, test 2020-2022), validación cruzada agrupada por año y comparación explícita contra tres líneas base. Por otro, su propio autor advierte que no debe usarse para decisiones reales de explotación agrícola ni de política pública.

El modelo consume 13 variables de entrada (precipitación, temperaturas media/máxima/mínima, evapotranspiración FAO, radiación de onda corta, horas de precipitación, humedad del suelo media y del mes más húmedo, déficit de lluvia, balance hídrico, índice de aridez, cultivo y provincia) y devuelve un rendimiento en unidades del conjunto de datos, cuya unidad real no está declarada en la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: imputación por mediana, escalado estándar, one-hot encoding y `GradientBoostingRegressor` sobre log(rendimiento) |
| Parametros totales | No disponible (modelo de árboles; el número de árboles y su profundidad no se detalla en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entrada tabular de 13 variables) |
| Tipos de cuantizacion | No disponible (no aplica; artefacto `joblib`) |
| Idiomas soportados | No disponible (no procesa texto libre; etiquetas categóricas de cultivo y provincia) |
| Licencia | No disponible |
| Formato de pesos | `joblib` (serialización de scikit-learn), acompañado de `reference.json` y `metrics.json` |

## Arquitectura y entrenamiento

El modelo es un `GradientBoostingRegressor` dentro de un `Pipeline` de scikit-learn 1.9.1 que aplica imputación por mediana, escalado estándar y codificación one-hot de las variables categóricas (cultivo y provincia). El regresor no predice el rendimiento directamente: aprende la brecha en escala logarítmica entre el rendimiento de un año y la media del par cultivo-provincia en los años de entrenamiento, más una tendencia lineal anual elegida sobre los años de validación (concretamente, por cultivo y provincia). El año no es una entrada del modelo; se fija a 2022 en el momento de la predicción, de modo que se cancela en el ranking de cultivos.

Los datos provienen de dos fuentes públicas fusionadas por provincia y año: un conjunto de rendimiento de cultivos frente a clima de Pakistán (repositorio de GitHub Abdullah-Masood-05, origen Zenodo 15486470, licencia MIT declarada por el repositorio) y datos de humedad del suelo de NASA POWER (API de punto mensual v2.10.1, 9 puntos, consultada el 2026-11-19). El fichero original contiene 12 filas mensuales por cultivo, provincia y año con el rendimiento anual repetido, por lo que el modelo entrena con una fila por cultivo, provincia y año: 773 filas tras descartar las de manzana, uvas y granada con superficie cero. La selección de hiperparámetros se hizo con `GridSearchCV` y `GroupKFold` de 5 pliegues agrupado por año, comparando Ridge, Random Forest, Gradient Boosting y tres líneas base; semilla 42.

## Capacidades

- Regresión tabular: predice el rendimiento de 13 cultivos en tres provincias de Pakistán a partir de 13 variables climáticas y de suelo.
- Ranking de cultivos por resiliencia a sequía: ordena los cultivos según la fracción de rendimiento típico que conservan en un escenario dado.
- Intervalos de predicción empíricos: calcula una horquilla del 80 % a partir de los cuantiles 10-90 de los errores en escala logarítmica sobre los años de validación.
- Imputación de entradas ausentes: las variables no proporcionadas se rellenan con la mediana de la provincia.
- Integración en aplicaciones: el repositorio incluye una app FastAPI y una app Streamlit, además del código de entrenamiento y un `inference_example.py`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Docencia y demostración de ciclo de vida de ML: sirve como ejemplo completo de partición temporal, validación agrupada, selección de modelo y comparación con líneas base en un curso de machine learning.
- Análisis exploratorio de sensibilidad climática: permite variar precipitación, temperatura o índice de aridez y observar cómo cambia el rendimiento predicho por cultivo y provincia, con la cautela de que el modelo está fijado al año 2022.
- Prototipado de API de inferencia tabular: el `inference_example.py` y la app FastAPI del repositorio ilustran cómo exponer un pipeline de scikit-learn como servicio HTTP.
- Comparación de técnicas de regresión tabular: al incluir resultados de Ridge, Random Forest, Gradient Boosting y tres líneas base, facilita estudiar cuánto aporta cada familia de modelos frente a una media histórica.
- Ranking relativo de cultivos en escenarios de sequía: útil como ejercicio analítico para ordenar cultivos por resistencia relativa, siempre leyendo los extremos del ranking y no las cifras absolutas.
- Integración en cuadernos de investigación reproducibles: los hashes SHA-256 de los ficheros fuente y la semilla fija permiten replicar el entrenamiento en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados en la model card. Rendimientos en unidades del conjunto de datos.

| Modelo | R² validación | MAE validación | R² test | MAE test | RMSE test | Skill test frente a media cultivo-provincia |
|---|---:|---:|---:|---:|---:|---:|
| Línea base: media global | -0,002 | 91,7 | -0,030 | 100,4 | 173,6 | -6,96 |
| Línea base: media cultivo-provincia | 0,877 | 20,9 | 0,832 | 34,7 | 70,1 | +0,00 |
| Línea base: media cultivo-provincia + tendencia anual (sin clima) | 0,919 | 14,8 | 0,875 | 30,3 | 60,5 | -0,43 |
| Ridge | 0,924 | 15,2 | 0,878 | 29,5 | 59,7 | -0,39 |
| Random Forest | 0,917 | 15,2 | 0,873 | 30,6 | 60,9 | -0,54 |
| Gradient Boosting (elegido) | 0,924 | 14,9 | 0,885 | 29,7 | 58,0 | -0,38 |

En los años de test 2020-2022, el modelo supera a la media cultivo-provincia en R² (0,885 frente a 0,832), MAE (29,7 frente a 34,7) y RMSE (58,0 frente a 70,1), pero no en log-MAE (0,341 frente a 0,312). Una tendencia anual sin variables climáticas alcanza por sí sola R² 0,875, lo que indica que buena parte de la señal procede de la identidad del cultivo y de la tendencia temporal, no del clima. El intervalo de predicción nominal del 80 % cubrió solo el 58 % de los rendimientos reales en test, por lo que es optimista.

## Requisitos de hardware

- Inferencia en CPU: el artefacto es un `joblib` de scikit-learn de tamaño muy reducido (el repositorio ocupa 0,0 GB), por lo que se ejecuta en cualquier máquina con Python y scikit-learn 1.9.1.
- VRAM: no requiere GPU; 0 GB de VRAM.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU de consumo y en entornos sin GPU (portátiles, contenedores ligeros, funciones serverless).
- Despliegue: `joblib.load` en Python, servicio FastAPI (incluido en el repositorio) o app Streamlit (también incluida). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (un `predict` sobre un pipeline de árboles), la latencia esperada es de milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | R² test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `crop-yield-drought-pakistan` (Gradient Boosting) | Regresión tabular | 13 variables climáticas y de suelo | 0,885 | No disponible | Hugging Face, joblib |
| Ridge (mismo conjunto de datos) | Regresión lineal regularizada | Idénticas | 0,878 | No disponible | Incluido en el repositorio |
| Random Forest (mismo conjunto de datos) | Ensemble de árboles | Idénticas | 0,873 | No disponible | Incluido en el repositorio |
| Línea base media cultivo-provincia + tendencia | Estadístico | Cultivo, provincia, año | 0,875 | No disponible | Incluido en el repositorio |

No se dispone de comparación con modelos externos de predicción de rendimiento agrícola en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el modelo no es apto para decisiones reales de explotación agrícola ni de política pública.
- El año está fijado a 2022 en la predicción; no es una entrada del modelo y no puede consultarse para otros años.
- Las predicciones absolutas son aproximadas: para la mitad central de los 34 pares cultivo-provincia, la predicción de año típico quedó entre 0,80 y 1,15 veces el rendimiento real de 2020-2022, pero llegó a 0,21 veces en mango en Balochistán y a 2,19 veces en algodón en Sindh.
- El intervalo de predicción del 80 % cubrió solo el 58 % de los valores reales en test: es optimista y no debe interpretarse como cobertura nominal.
- La mayor parte de la señal procede de la identidad del cultivo y de la tendencia anual, no de las variables climáticas; una tendencia sin clima alcanza R² 0,875.
- Las diferencias pequeñas entre cultivos son evidencia débil; conviene leer los extremos del ranking y no las cifras intermedias.
- El test se evaluó una sola vez, pero el criterio de superación (R² y MAE) se eligió después de ver los resultados de test, lo que introduce un sesgo de selección.
- La unidad del rendimiento no está declarada en la fuente de datos.
- La licencia del modelo no está especificada, lo que impide confirmar condiciones de uso comercial; la fuente de humedad del suelo (NASA POWER) no declara licencia en su catálogo, aunque es de uso libre con cita requerida.
- Solo cubre 13 cultivos y tres provincias de Pakistán; no es extrapolable a otras regiones ni cultivos.
- No procesa texto ni imágenes: no tiene capacidades de lenguaje, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SMHunain/crop-yield-drought-pakistan
- Repositorio del proyecto (FastAPI, Streamlit y código de entrenamiento): https://github.com/SyedMuhammadHunain/Climate-Machine-Learning
- Fuente de rendimiento y clima (GitHub Abdullah-Masood-05): https://github.com/Abdullah-Masood-05
- Origen Zenodo del conjunto de datos: https://zenodo.org/records/15486470
- NASA POWER: https://power.larc.nasa.gov/
