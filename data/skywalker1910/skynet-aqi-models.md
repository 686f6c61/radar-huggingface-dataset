# Skywalker1910/skynet-aqi-models

## Resumen

`Skywalker1910/skynet-aqi-models` es un paquete de modelos de regresión tabular basados en LightGBM (gradient-boosted decision trees) para predecir el indice de calidad del aire (AQI) de la EPA en estaciones de monitorizacion de Estados Unidos con horizontes de 1, 6 y 24 horas. Lo desarrolla el usuario Skywalker1910 dentro del proyecto "skynet" y se publica en Hugging Face bajo licencia CC-BY-4.0.

No es un modelo de lenguaje ni una red neuronal: es un conjunto de tres boosters de LightGBM (uno por horizonte, almacenados como `model_h1.txt`, `model_h6.txt`, `model_h24.txt`) acompanados de un `metadata.json` que define el contrato exacto de 264 caracteristicas. El modelo se entrena sobre el panel horario `Skywalker1910/skynet-aqi-panel` (4.182.950 filas entre 2023-01-01 y 2026-03-31) y su relevancia radica en que documenta de forma explicita la diferencia entre rendimiento como pronostico puntual y rendimiento como sistema de alerta por superacion de umbral, algo poco habitual en model cards de modelos tabulares.

El caso de uso principal es la prediccion operativa de AQI a corto plazo en estaciones de monitorizacion, con umbrales de alerta ajustados por horizonte (98,7 para h=1; 83,9 para h=6; 72,8 para h=24). El autor advierte explicitamente de que el horizonte de 24 horas no debe usarse como alerta de superacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted decision trees (LightGBM 4.6.0), un booster por horizonte |
| Parametros totales | no disponible (numero de arboles y hojas no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de features tabulares de 264 variables |
| Tipos de cuantizacion | no disponible (formato de texto nativo de LightGBM) |
| Idiomas soportados | en (etiqueta de la model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ficheros de texto LightGBM (`model_h{horizon}.txt`) y `metadata.json` |
| Pipeline | tabular-regression |
| Libreria | lightgbm |
| Tamano del repo | 0,0 GB |
| Horizontes | 1 h, 6 h, 24 h |
| Caracteristicas de entrada | 264 |
| Modo meteorologico | `observed` |
| Dispositivo de entrenamiento | CPU |
| Fecha de entrenamiento | 2026-11-02 |
| Versiones | lightgbm 4.6.0, numpy 2.3.3, pandas 2.3.3, scikit-learn 1.7.2 |
| Commit | `3ef651a` |

## Arquitectura y entrenamiento

El modelo emplea gradient boosting sobre arboles de decision (LightGBM) en lugar de una arquitectura de transformer o SSM. Se entrena un booster independiente por cada horizonte de prediccion (1, 6 y 24 horas), de modo que cada uno aprende una funcion distinta sobre el mismo espacio de 264 caracteristicas. El contrato de caracteristicas se documenta en `metadata.json`, lo que permite reproducir la inferencia sin ambiguedad sobre el orden y transformacion de las variables.

El entrenamiento se realizo el 2026-11-02 sobre 4.182.950 filas del panel horario `skynet-aqi-panel`, con una ventana temporal de 2023-01-01 05:00 UTC a 2026-03-31 00:00 UTC. El modo meteorologico es `observed`, es decir, se usan observaciones meteorologicas reales y no pronosticos, lo que condiciona la validez operativa del modelo. No se documenta en la informacion disponible el uso de tecnicas de regularizacion especificas, numero de arboles, profundidad maxima, tasa de aprendizaje ni proceso de seleccion de hiperparametros.

Un detalle metodologico relevante: el bundle publicado entrena con todo el historial y, por tanto, no puede autoevaluarse. Las metricas reportadas provienen de una ejecucion separada sobre el mismo panel y conjunto de caracteristicas, con una configuracion no identica, tal como el propio autor declara. Ademas, el bundle incluye un cutoff de decision ajustado por horizonte que no coincide con el umbral de 100 usado en el backtest, por lo que las cifras de CSI publicadas no reflejan el comportamiento real de alerta del modelo.

## Capacidades

- Prediccion de AQI a 1, 6 y 24 horas vista en estaciones de monitorizacion de EE. UU.
- Regresion tabular sobre 264 caracteristicas con contrato de features documentado en `metadata.json`.
- Clasificacion binaria implicita de superacion de umbral (AQI > 100) mediante el metodo `Bundle.alert` con cutoffs ajustados por horizonte.
- Cutoffs de alerta publicados: 98,7 (h=1), 83,9 (h=6) y 72,8 (h=24).
- Capacidad de pronostico puntual de la serie de AQI con skill medido frente a persistencia.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- Soporte multilingue: no aplica; las etiquetas y metadatos estan en ingles.

## Casos de uso

- Pronostico operativo de AQI a una hora vista para estaciones de monitorizacion: el modelo h=1 alcanza MAE 2,178 y R2 0,927, por lo que puede alimentar paneles de calidad del aire en tiempo casi real con una actualizacion horaria.
- Sistema de alerta por superacion de umbral a corto plazo: con el cutoff ajustado de 98,7 para h=1, el modelo ofrece CSI 0,728 frente a una tasa base inferior al 1 %, adecuado para disparar avisos preventivos a poblacion sensible.
- Planificacion de actividad al aire libre con horizonte de 6 horas: el modelo h=6 tiene el mayor margen de MAE sobre persistencia de los tres horizontes (MAE 6,373), util para aplicaciones que deciden si programar eventos deportivos o escolares en las proximas horas.
- Investigacion en calidad del aire: el panel de 4,18 millones de filas y el contrato de 264 caracteristicas permiten usar el modelo como linea base reproducible en estudios comparativos de tecnicas de forecasting.
- Integracion en pipelines de datos medioambientales: al ser LightGBM en formato de texto, se puede cargar con la libreria `lightgbm` en Python sin GPU y ejecutar inferencia por lotes sobre series historicas de estaciones.
- Analisis de degradacion de skill por horizonte: el proyecto documenta explicitamente donde cae la capacidad de deteccion, lo que sirve como referencia para decidir que horizontes son utiles en un sistema de alerta real.
- Evaluacion de sistemas de alerta con umbrales ajustados: el metodo `Bundle.alert` con cutoffs por horizonte (98,7 / 83,9 / 72,8) permite comparar configuraciones de alerta frente al umbral fijo de 100.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), medidos sobre el backtest rolling-origin `merra2_8f` del panel `skynet US station-hourly AQI panel` entre 2025-04-05 y 2026-03-31.

| Horizonte | MAE | RMSE | R2 | POD (AQI>100) | FAR (AQI>100) | CSI (AQI>100) |
|---|---|---|---|---|---|---|
| 1 h | 2,178 | 5,445 | 0,9273 | 0,8106 | 0,1251 | 0,7282 |
| 6 h | 6,373 | 11,390 | 0,6896 | 0,2208 | 0,3176 | 0,1965 |
| 24 h | 9,336 | 14,666 | 0,4845 | 0,0374 | 0,3226 | 0,0362 |

Notas del autor sobre estas cifras:

- El CSI se calcula con umbral fijo de 100 sobre predicciones sin ajustar, no con los cutoffs de alerta del bundle.
- Con cutoffs ajustados, la deteccion mejora sustancialmente a horizontes cortos: a h=6 el CSI sube de 0,196 a 0,296 con cutoff 90; a h=24 el techo medido es CSI 0,141 con cutoff 70, frente a 0,135 de persistencia.
- A h=24, sobre 8 folds, el modelo produjo 595 aciertos, 9.303 fallos y 277 falsas alarmas.
- Las metricas provienen de una ejecucion separada con configuracion no identica al bundle publicado.

## Requisitos de hardware

- VRAM estimada: no aplica; LightGBM en CPU, sin requisito de GPU.
- GPU recomendadas: ninguna; el entrenamiento se realizo en CPU.
- Cabe en cualquier equipo consumer: si, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: carga directa con la libreria `lightgbm` (4.6.0) en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repo: 0,0 GB, lo que indica ficheros de modelo muy pequenos (arboles en texto plano).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El autor unicamente menciona persistencia ("asumir que el siguiente periodo se parece al actual") como linea base en el analisis de skill por horizonte, con CSI 0,135 a h=24 frente al techo de 0,141 del modelo. No se dispone de datos de otros modelos de forecasting de AQI con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El horizonte de 24 horas no debe usarse como alerta de superacion: el autor lo declara explicitamente ("DO NOT use as an exceedance alert"), con CSI 0,036 sin ajustar y techo medido de 0,141, practicamente indistinguible de persistencia (0,135).
- El horizonte de 6 horas es un buen pronostico puntual pero un alerter debil: CSI 0,196 sin ajustar, aproximadamente una de cada cinco superaciones detectadas; requiere cutoff ajustado y comunicar la tasa de deteccion.
- El modo meteorologico es `observed`, no pronosticado: en produccion real habria que alimentar el modelo con pronosticos meteorologicos, lo que puede degradar el rendimiento respecto a las metricas reportadas.
- Las metricas del model-index estan marcadas como `verified: false` y provienen de una ejecucion con configuracion no identica al bundle publicado.
- El CSI publicado usa umbral fijo de 100 y no refleja el comportamiento real de alerta con los cutoffs ajustados; ambas configuraciones no deben citarse de forma intercambiable.
- La deteccion no decae de forma suave con el horizonte: se mantiene a corto plazo y cae abruptamente despues, por lo que un pronostico util a una hora puede no serlo a otra.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual; el riesgo equivalente es la compresion de predicciones hacia la media a horizontes largos, que el autor documenta como causa de los cutoffs inferiores a 100.
- Cobertura geografica limitada a estaciones de EE. UU. del panel `skynet-aqi-panel`.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Descargas y likes en Hugging Face: 0 en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skywalker1910/skynet-aqi-models
- Dataset de entrenamiento: https://huggingface.co/datasets/Skywalker1910/skynet-aqi-panel
