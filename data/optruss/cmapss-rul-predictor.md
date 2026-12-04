# Optruss/cmapss-rul-predictor

## Resumen

Optruss/cmapss-rul-predictor es un modelo de regresion tabular basado en LightGBM que estima la vida util restante (remaining useful life, RUL) de un motor turbofan, expresada en ciclos de operacion, a partir del historial de sensores del motor. Lo desarrolla Optruss, una empresa saudita de tecnologia industrial centrada en mantenimiento predictivo, gestion de activos (EAM/CMMS) y gemelos digitales. El modelo se publica como baseline abierto de referencia para tareas de prognostico industrial.

El modelo no es una red neuronal ni un transformer: es un regresor de gradient boosting con 600 arboles entrenado sobre el subconjunto FD001 del benchmark publico NASA C-MAPSS, que simula la degradacion de un motor turbofan bajo una unica condicion operativa y un unico modo de fallo (degradacion del compresor de alta presion, HPC). Su interes radica en que ofrece un punto de partida reproducible, ligero y ejecutable solo en CPU para experimentar con pipelines de mantenimiento predictivo antes de invertir en modelos mas complejos.

La relevancia actual viene de su caracter de referencia: permite validar infraestructura de ingesta de sensores, ingenieria de caracteristicas y metricas de evaluacion (RMSE, MAE y la funcion de scoring de NASA) sin depender de grandes recursos de computo. No obstante, el propio autor advierte que es un baseline de benchmark y no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles (LightGBM regressor, 600 arboles) |
| Parametros totales | no disponible (no aplica; modelo de arboles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de caracteristicas de 30 ciclos (rolling mean y std) y pendiente de 5 ciclos |
| Tipos de cuantizacion | no disponible (modelo de arboles, sin cuantizacion de pesos) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada; se distribuye via `snapshot_download` con scripts `inference.py` y `sample_engine.csv` |

## Arquitectura y entrenamiento

El modelo es un regresor LightGBM de 600 arboles que opera sobre 57 caracteristicas derivadas de 14 sensores del dataset C-MAPSS (s2, s3, s4, s7, s8, s9, s11, s12, s13, s14, s15, s17, s20, s21), seleccionados por ser los que varian con la degradacion; los sensores constantes (s1, s5, s6, s10, s16, s18, s19) se descartan. Para cada sensor se calculan el valor actual, una media movil de 30 ciclos, una desviacion estandar movil y una pendiente de 5 ciclos, lo que da 4 caracteristicas por sensor y 56 en total, mas presumiblemente la columna de ciclo hasta sumar 57.

El entrenamiento se realiza sobre los 100 motores del conjunto de entrenamiento de FD001. La variable objetivo (RUL) se trunca a un maximo de 125 ciclos, siguiendo la convencion piecewise-linear estandar del benchmark C-MAPSS, y la salida se recorta al rango 0-125. No se menciona uso de RLHF, DPO ni tecnicas de ajuste fino adicionales, algo esperable en un modelo de regresion tabular. La innovacion tecnica es la propia eleccion de un modelo de arboles ligero frente a las alternativas deep learning (LSTM, CNN, transformers) habituales en la literatura C-MAPSS, priorizando interpretabilidad y coste de inferencia minimo.

## Capacidades

- Prediccion de RUL en ciclos para un unico motor a partir de su historial de sensores (`predict_rul`).
- Generacion de trayectoria completa de RUL ciclo a ciclo (`predict_trajectory`), util para analisis de tendencia y planificacion.
- Ingenieria de caracteristicas integrada: medias moviles, desviaciones y pendientes calculadas internamente a partir del CSV de entrada.
- Inferencia solo en CPU, sin necesidad de GPU.
- Procesamiento de datos tabulares de series temporales de sensores industriales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Prototipado de pipelines de mantenimiento predictivo: sirve como referencia para validar la ingesta de telemetria, el calculo de caracteristicas rodantes y las metricas de evaluacion antes de desarrollar modelos propios sobre datos reales.
- Educacion y formacion: permite a equipos de fiabilidad y ciencia de datos experimentar con el benchmark C-MAPSS y comprender la formulacion del problema RUL sin infraestructura de GPU.
- Benchmark interno de comparacion: cualquier modelo nuevo (LSTM, transformer, etc.) puede contrastarse contra este baseline con RMSE 15,46 y MAE 11,39 ciclos en FD001.
- Estimacion de tendencia de degradacion en simulaciones: `predict_trajectory` permite visualizar como evoluciona la RUL estimada ciclo a ciclo para analizar curvas de degradacion.
- Evaluacion de estrategias de truncado de RUL: el recorte a 125 ciclos permite estudiar el impacto de la convencion piecewise-linear en las metricas.
- Integracion en demos y pruebas de concepto de plataformas CMMS/EAM: como componente de ejemplo para mostrar como se conectaria un modelo de prognostico a un sistema de gestion de activos, siempre con datos simulados.
- Validacion de la funcion de scoring de NASA: util para verificar implementaciones de la metrica asimetrica de NASA (valor reportado 361,7).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de NASA C-MAPSS FD001 (100 motores):

| Metrica | Valor | Verificado |
|---|---|---|
| RMSE (ciclos) | 15,46 | No |
| MAE (ciclos) | 11,39 | No |
| Funcion de scoring de NASA | 361,7 | No |

No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre el mismo subconjunto, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer: el modelo LightGBM de 600 arboles ocupa del orden de megabytes, aunque el tamano exacto no se especifica.
- Opciones de despliegue: uso directo mediante los scripts `inference.py` incluidos en el repositorio de Hugging Face, con dependencias `lightgbm`, `pandas`, `numpy` y `huggingface_hub`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (arboles de decision sobre 57 caracteristicas) se espera una inferencia del orden de milisegundos por motor en CPU, aunque no se confirma con datos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables (parametros, contexto, rendimiento, licencia) para construir una tabla rigurosa. Como referencia cualitativa, la literatura C-MAPSS suele emplear redes LSTM, CNN y transformers, pero no se incluyen aqui sus metricas ni especificaciones, por lo que la comparativa se declara no disponible.

| Modelo | Parametros | Contexto | RMSE FD001 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Optruss/cmapss-rul-predictor | no aplica (arboles) | ventana de 30 ciclos | 15,46 | Apache 2.0 | Hugging Face |
| Alternativas deep learning | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado unicamente en FD001: una condicion operativa y un modo de fallo (degradacion HPC). No transfiere tal cual a otros subconjuntos de C-MAPSS (FD002, FD003, FD004) ni a equipos reales.
- Es un baseline de benchmark, no un modelo de produccion; el autor indica explicitamente que los activos reales requieren reentrenamiento con su propia telemetria, calibracion y monitorizacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de predicciones erroneas fuera de la distribucion de entrenamiento (sensores con ruido, regimenes no vistos, datos faltantes).
- Dependencia de un formato de entrada estricto: columna `cycle` y las 14 columnas de sensores especificadas; entradas incompletas o con otros sensores pueden fallar o degradar la prediccion.
- El truncado de RUL a 125 ciclos implica que el modelo no distingue entre vidas utiles superiores a ese umbral.
- No procesa lenguaje natural, imagenes ni audio; su ambito es exclusivamente tabular y de series temporales de sensores.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no se ofrecen garantias de idoneidad para produccion.
- El autor declara que no contiene datos de clientes ni propietarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Optruss/cmapss-rul-predictor
- Sitio web de Optruss: https://optruss.com
- Contacto: connect@optruss.com
- Dataset NASA C-MAPSS: https://data.nasa.gov/
- Referencia del dataset: A. Saxena, K. Goebel, D. Simon y N. Eklund, "Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation", PHM 2008.
