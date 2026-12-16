# qamarekamil/FoulingAI

## Resumen

FoulingAI es un proyecto de aprendizaje automatico aplicado a la monitorizacion de intercambiadores de calor en trenes de precalentamiento de crudo. Lo publica el usuario qamarekamil en Hugging Face como repositorio de artefactos (etiqueta `joblib`), no como un modelo de lenguaje: contiene modelos de regresion entrenados con scikit-learn para predecir el Heat Exchanger Performance Ratio (HEPR) del intercambiador E-03 a partir de 14 variables de proceso.

El proyecto incluye una aplicacion Streamlit con siete paginas (dashboard, sistema de proceso, prediccion de HEPR, comparativa de modelos, analisis de ingenieria, explorador del dataset e informes en PDF/CSV) y un script `train.py` que reproduce el estudio original y audita sus resultados. El dataset consta de 64.000 registros horarios (unos 7,3 anos) y se submuestrea cada diez registros (6.400 filas: 5.120 de entrenamiento y 1.280 de test).

Su relevancia no reside en la novedad del algoritmo (regresion lineal multiple, SVR y PCR), sino en la auditoria metodologica que documenta: deteccion de fuga de objetivo, critica del particionado aleatorio en series temporales correlacionadas y conclusion de que no existe tendencia de ensuciamiento en los datos. Es un ejemplo util de buenas practicas de evaluacion en ML industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos clasicos de regresion scikit-learn: regresion lineal multiple (por defecto), SVR y PCR |
| Parametros totales | no disponible (no es una red neuronal; artefactos serializados en joblib) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; entrada tabular de 14 variables) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica; interfaz en ingles) |
| Licencia | no disponible (el repositorio de origen tampoco declara licencia) |
| Formato de pesos | joblib (modelos serializados de scikit-learn) |

## Arquitectura y entrenamiento

No se trata de un modelo generativo ni de una red neuronal profunda. El sistema entrena tres familias de regresores sobre 14 variables de proceso del intercambiador E-03: regresion lineal multiple (MLR), maquinas de vectores soporte con kernel (SVR) y regresion por componentes principales (PCR). El objetivo es el HEPR, definido como el deber termico real del lado de crudo dividido por el deber de diseno: HEPR = m_dot · Cp · (T_out − T_in) / 7.740.412,5 W.

El preprocesado se ajusta solo con datos de entrenamiento (escalado y PCA), y la SVR se optimiza sobre 48 combinaciones de hiperparametros con cinco pliegues de validacion hacia adelante y una separacion de 240 horas. El particionado es cronologico: primer 80 % para entrenamiento y ultimo 20 % para test, en lugar del split aleatorio del estudio de referencia. El modelo por defecto es la MLR porque obtiene mejor puntuacion de validacion cruzada y es mas simple; la SVR optimizada empata con ella.

La auditoria del proyecto original identifica fuga de objetivo: el HEPR se calcula a partir del caudal de crudo, el Cp y las dos temperaturas de crudo, y todas ellas figuran entre las 14 entradas de referencia. El modelo por defecto excluye la temperatura de salida de crudo y el salto termico de crudo. Tambien senala que el dataset parece simulado (sin valores faltantes, sin paradas ni limpiezas, Cp constante y distribuciones casi normales) y que no hay tendencia de ensuciamiento: en 7,3 anos el HEPR promedia 1,000 con pendiente de −0,0006 ± 0,0009 por ano.

## Capacidades

- Prediccion del HEPR a partir de valores exactos o mediante sliders en la interfaz Streamlit.
- Comprobacion de balance termico y deteccion de lecturas anomalas (cribado, no pronostico).
- Comparativa de modelos con R², RMSE, MAE, graficos de paridad y de error, y auditoria de fuga.
- Analisis de importancia de variables, sensibilidad, termico, de tendencia y de residuos con interpretacion.
- Simulador de ensuciamiento basado en el metodo epsilon-NTU de transferencia de calor (calculo fisico, no prediccion ML).
- Exploracion del dataset: filtros, distribuciones, relaciones, correlacion, estadisticas y descarga en CSV.
- Exportacion de informes en PDF y CSV.
- Interfaz web desplegable en Streamlit Community Cloud y ejecutable en local con Python 3.12 o superior.

## Casos de uso

- Monitorizacion de un intercambiador en planta: introducir caudal, temperaturas y propiedades del crudo para obtener el HEPR estimado y compararlo con el valor de diseno; util como panel de vigilancia operativa.
- Cribado de lecturas anomalas: el modelo detecta desviaciones respecto al comportamiento esperado del intercambiador, lo que permite priorizar inspecciones sin afirmar que predice ensuciamiento futuro.
- Formacion y docencia en ingenieria quimica: el simulador epsilon-NTU y las paginas de teoria de transferencia de calor sirven para explicar el efecto del ensuciamiento sobre el deber termico.
- Auditoria metodologica de proyectos de ML industrial: el repositorio documenta fuga de objetivo, particionado cronologico y validacion con separacion temporal, y puede usarse como plantilla de revision.
- Generacion de informes tecnicos: exportacion en PDF y CSV de metricas, graficos y casos guardados para revisiones de mantenimiento o informes de planta.
- Analisis exploratorio de datos de proceso: filtros, correlaciones y estadisticas sobre los 64.000 registros horarios para caracterizar el regimen del tren de precalentamiento.
- Prototipado rapido de aplicaciones Streamlit: estructura modular (`views/`, `ui/`, `core/`, `tests/`) reutilizable para otras variables de proceso.

## Benchmarks y rendimiento

Resultados de R² sobre datos de test recogidos en la model card:

| Modelo | Reportado | Reproducido, split aleatorio | Mismas 14 entradas, periodo posterior | Control de fuga, periodo posterior |
|---|---|---|---|---|
| Regresion lineal multiple | 0,9995 | 0,9995 | 0,9995 | 0,9544 |
| SVR, ajustes de referencia | 0,9825 | 0,9825 | 0,9507 | 0,9218 |
| PCR | 0,9547 | 0,9547 | 0,9525 | 0,9280 |
| SVR optimizada | – | 0,9995 | 0,9996 | 0,9542 |

La caida de R² al controlar la fuga y evaluar en un periodo posterior (de 0,9995 a 0,9544 en MLR) cuantifica el optimismo del estudio original. No se publican RMSE ni MAE numericos en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: son modelos de regresion sobre datos tabulares de 14 variables.
- CPU suficiente para entrenamiento (el script `train.py` tarda unos 4 minutos) e inferencia practicamente instantanea.
- Memoria RAM estimada: inferior a 1 GB para la aplicacion Streamlit y los artefactos joblib.
- Despliegue: Streamlit Community Cloud (Python 3.12 o superior; probado en 3.12, 3.13 y 3.14) o ejecucion local con `pip install -r requirements.txt` y `streamlit run streamlit_app.py`; en Windows, `run_windows.bat`.
- Latencia y throughput: no disponibles; al ser predicciones tabulares, la latencia dominante es la de la interfaz web.
- Nota: las apps de Streamlit Community Cloud se suspenden tras un periodo sin visitas.

## Comparativa con modelos similares

| Aspecto | FoulingAI (MLR por defecto) | SVR optimizada (mismo repo) | Estudio de referencia (BITS Pilani Goa) |
|---|---|---|---|
| Tipo | Regresion lineal multiple | SVR con kernel | MLR, SVR y PCR |
| Entradas | 14 variables (excluye T_out y salto de crudo) | 14 variables | 14 variables, con fuga de objetivo |
| Particionado | Cronologico 80/20 | Cronologico 80/20 | Aleatorio |
| R² en test | 0,9544 (control de fuga) | 0,9542 (control de fuga) | 0,9995 reportado |
| Licencia | no disponible | no disponible | Sin archivo de licencia |
| Disponibilidad | Repositorio Hugging Face y app Streamlit | Incluida en el mismo repo | GitHub publico |

No se dispone de informacion sobre otros modelos comparables de prediccion de ensuciamiento en intercambiadores.

## Limitaciones y advertencias

- El modelo estima el rendimiento y criba lecturas inusuales; no puede pronosticar ensuciamiento, porque no hay tendencia en el registro (pendiente −0,0006 ± 0,0009 por ano).
- Los datos parecen simulados (sin valores faltantes, paradas ni limpiezas, Cp constante, distribuciones casi normales), aunque el repositorio los describe como industriales.
- Fuga de objetivo en el estudio original: HEPR se deriva de variables que estaban entre las entradas; el modelo por defecto la corrige excluyendo dos de ellas.
- El particionado aleatorio del estudio original sobrestima el rendimiento porque registros separados diez horas estan correlacionados (r = 0,56 para HEPR).
- Se asume flujo en contracorriente; no estan documentados el numero de pasos, el tipo TEMA ni el area.
- Las unidades de TAN (se toma mg KOH/g) y de cloruros no estan declaradas en la fuente.
- Licencia no disponible: el repositorio de origen no tiene archivo de licencia, por lo que debe consultarse a los autores antes de usar los datos mas alla de fines docentes.
- Si se cambia la version de scikit-learn hay que reentrenar con `train.py` para que los modelos guardados coincidan.
- El simulador de ensuciamiento es un calculo epsilon-NTU, no una prediccion de aprendizaje automatico; no debe presentarse como tal.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes, y no declara pipeline, idiomas ni licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qamarekamil/FoulingAI
- Proyecto y dataset originales: https://github.com/bhalabalram/heat-exchanger-fouling-prediction
- Streamlit Community Cloud: https://share.streamlit.io
