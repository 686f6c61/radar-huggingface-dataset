# shahzaim/sunpulse-solar-rf

## Resumen

SunPulse Solar RF es un modelo de regresión tabular basado en Random Forest, publicado por el usuario shahzaim en Hugging Face, que estima la generación horaria de electricidad solar en megavatios (MW) a partir de variables meteorológicas, temporales y de país. Está desarrollado con scikit-learn como parte del curso CT-378 Machine Learning de la NED University y se distribuye como pipeline serializado con joblib.

El modelo cubre ocho países europeos (Alemania, Francia, España, Italia, Portugal, Grecia, Dinamarca y Bélgica) y toma 18 características de entrada, entre las que se incluyen temperatura, humedad relativa, nubosidad, velocidad del viento, presión superficial, radiación de onda corta, país, hora (en UTC), día de la semana, mes, día del año, indicador de fin de semana y codificaciones seno/coseno de hora, mes y día del año. El objetivo es la generación solar real en MW.

Su relevancia es limitada pero concreta: sirve como herramienta de estimación rápida y análisis para estudiantes y analistas energéticos, no como sistema de gestión de red ni de previsión para trading. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn Pipeline: imputación + escalado + one-hot + RandomForestRegressor) |
| Parametros totales | No disponible (100 árboles, min_samples_leaf=5, max_depth=25) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, 18 características de entrada) |
| Tipos de cuantizacion | No aplica (modelo tabular serializado con joblib) |
| Idiomas soportados | No aplica (no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | joblib (pipeline de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn 1.6.1 compuesto por imputación por mediana y escalado estándar para las variables numéricas, imputación por moda y codificación one-hot para la variable `country`, y un `RandomForestRegressor` con 100 árboles, `min_samples_leaf=5` y `max_depth=25`. La entrada consta de 18 características: temperatura, humedad relativa, nubosidad, velocidad del viento, presión superficial, radiación de onda corta, país, hora en UTC, día de la semana, mes, día del año, indicador de fin de semana y codificaciones seno/coseno de hora, mes y día del año. La radiación de onda corta representa la media durante la hora que se predice (W/m²), ajustada al inicio de hora de los datos de generación.

El entrenamiento se realizó sobre 350.208 registros horarios entre el 3 de octubre de 2015 y el 30 de septiembre de 2020. Las fuentes son Open Power System Data (series temporales, versión 2020-10-06) para la generación solar real y Open-Meteo Historical Weather API (datos de reanálisis, un punto por capital de país) para la meteorología. La evaluación usó una partición cronológica 70/15/15; el modelo final se reentrenó con train+validation y se evaluó una sola vez sobre el periodo de test (enero a septiembre de 2020, 52.495 filas). No se menciona uso de RLHF, DPO ni técnicas de ajuste fino.

## Capacidades

- Regresión tabular para estimar generación horaria de electricidad solar en MW.
- Entrada de 18 características meteorológicas, temporales y geográficas (país).
- Cobertura de ocho países europeos: Alemania, Francia, España, Italia, Portugal, Grecia, Dinamarca y Bélgica.
- Codificación cíclica de variables temporales (hora, mes, día del año) mediante seno y coseno.
- Manejo de valores faltantes mediante imputación por mediana (numéricas) y por moda (categóricas).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Estimación rápida de generación solar para análisis exploratorio: un analista energético puede introducir condiciones meteorológicas horarias y obtener una estimación en MW para comparar con datos históricos o escenarios hipotéticos.
- Docencia y proyectos académicos: el modelo sirve como ejemplo completo de pipeline tabular con preprocesado, codificación cíclica y validación cronológica en cursos de machine learning.
- Análisis comparativo entre países: gracias a la variable `country` y a las métricas por país publicadas, permite estudiar diferencias de escala de generación entre los ocho mercados cubiertos.
- Prototipado de cuadros de mando energéticos: puede integrarse en aplicaciones de visualización que muestren estimaciones horarias junto a datos meteorológicos, siempre con carácter indicativo.
- Evaluación de sensibilidad a variables meteorológicas: al ser un Random Forest, permite inspeccionar la importancia relativa de características como la radiación de onda corta o la nubosidad en la predicción.
- Generación de escenarios sintéticos para pruebas: útil para crear series de generación aproximadas en entornos de desarrollo sin acceso a datos reales de TSO.

## Benchmarks y rendimiento

| Métrica (test) | Valor |
|---|---|
| MAE | 421,052 MW |
| RMSE | 1106,248 MW |
| R² | 0,9254 |

Comparativa en validación (MAE, MW): Random Forest 266,4; Decision Tree 293,5; Gradient Boosting 307,6; Linear Regression (baseline) 1392,5.

MAE en test por país (MW): Portugal 50,6; Dinamarca 58,0; Grecia 79,1; Bélgica 143,2; Italia 330,3; Francia 411,5; España 1007,0; Alemania 1285,8. Los autores advierten que las escalas de generación difieren fuertemente entre países, por lo que estos valores deben compararse con el nivel de generación de cada uno.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un Random Forest de 100 árboles con profundidad máxima 25; puede ejecutarse en CPU sin GPU, con consumo de memoria del orden de cientos de MB (el repositorio ocupa 0,2 GB).
- GPU: no aplica; scikit-learn no aprovecha GPU para Random Forest en inferencia estándar.
- Cabe en cualquier equipo de consumo, incluidos portátiles sin GPU dedicada.
- Despliegue: carga directa con joblib y scikit-learn 1.6.1 (versión obligatoria según la model card); puede servirse mediante APIs Python (FastAPI, Flask) o integrarse en pipelines de datos.
- Latencia y throughput: no disponibles en la información proporcionada; para inferencia por lotes sobre miles de filas, el coste es bajo pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (MAE validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SunPulse Solar RF | Random Forest tabular | 100 árboles, max_depth=25 | No aplica | 266,4 MW | No disponible | Hugging Face (shahzaim/sunpulse-solar-rf) |
| Decision Tree (mismo estudio) | Árbol de decisión tabular | No disponible | No aplica | 293,5 MW | No disponible | No disponible como artefacto independiente |
| Gradient Boosting (mismo estudio) | Boosting tabular | No disponible | No aplica | 307,6 MW | No disponible | No disponible como artefacto independiente |
| Linear Regression (baseline) | Regresión lineal | No disponible | No aplica | 1392,5 MW | No disponible | No disponible como artefacto independiente |

No se dispone de comparativas con modelos externos de estimación solar en la información proporcionada.

## Limitaciones y advertencias

- La meteorología se toma en un único punto por país (capital), no como media nacional, lo que introduce sesgo geográfico.
- El modelo se entrenó con niveles de capacidad de 2015 a 2020 y subestima el periodo de test más reciente y con mayor capacidad (residuo medio de test +330,9 MW, positivo en todos los países y meses); los Random Forest no extrapolan más allá del rango visto en entrenamiento.
- La serie reportada de España presenta generación positiva por la noche (positiva en el 99,97 % de sus horas con radiación cero); la causa no fue verificada.
- La meteorología de entrenamiento es de reanálisis; las previsiones usadas en aplicaciones pueden diferir.
- El "tree spread" mostrado en las aplicaciones refleja la discrepancia entre árboles, no un intervalo de confianza estadístico.
- No es un sistema de gestión de red ni de previsión para trading; no ofrece garantía sobre la generación real.
- Licencia no disponible: debe verificarse antes de cualquier uso comercial.
- Requiere scikit-learn 1.6.1 para cargar el pipeline; versiones distintas pueden romper la compatibilidad.
- No procesa texto ni idiomas; no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/shahzaim/sunpulse-solar-rf
- Open Power System Data (fuente de generación): https://doi.org/10.25832/time_series/2020-10-06
- Open-Meteo (fuente meteorológica): https://open-meteo.com/
- Repositorio de scikit-learn: https://scikit-learn.org/
