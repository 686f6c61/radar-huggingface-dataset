# pgodlews/neve-global-1deg-poc

## Resumen

Névé Global 1.0° Surface Weather Forecaster es una prueba de concepto de predicción meteorológica global de superficie a 5 días, desarrollada por el usuario pgodlews dentro del proyecto Névé. Se trata de una red neuronal de 10,48 millones de parámetros que opera sobre una rejilla equirectangular de 1,0° (180 × 360 celdas) y predice 10 variables de superficie (temperatura a 2 m, punto de rocío, presión a nivel del mar, componentes del viento a 10 m, racha instantánea, vapor de agua en columna total, nubosidad total, precipitación total y radiación solar descendente).

El modelo se entrenó en una única sesión de Google Colab con una A100 durante unos 80 minutos, exclusivamente con datos ERA5 del perfil `compact` del conjunto `pgodlews/neve-era5` correspondientes a 2023 y 2024 (5.848 fotogramas a 3 horas). Su relevancia es metodológica: demuestra que un flujo de trabajo reproducible desde cero, con dos años de datos de superficie, supera de forma global a la persistencia y a la climatología a +72 h en las diez variables evaluadas, y lo hace con un checkpoint de 42 MB en formato safetensors.

La arquitectura combina una U-Net residual con longitudes circulares y seis bloques mezcladores espectrales 2D de Fourier con ConvNeXt en el cuello de botella. El proyecto se distribuye con licencia CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual circular en longitud (2 niveles: 180×360 → 90×180 → 45×90) con 6 bloques de mezcla espectral 2D Fourier + ConvNeXt en el cuello de botella, coordenadas esfericas estaticas, mascara tierra-mar ERA5 y acondicionamiento ciclico de hora UTC y dia del anio |
| Parametros totales | 10.481.610 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de series temporales, sin ventana de contexto textual; horizonte de prediccion de 120 h en pasos de 6 h) |
| Tipos de cuantizacion | No disponible (checkpoint en bf16 para entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (42 MB, sin pickle) + `modeling_neve_global.py`, `config.json`, `stats.json` |

## Arquitectura y entrenamiento

El modelo, denominado `GlobalWeatherNet` en el codigo, es una U-Net residual con dos niveles de reduccion espacial y padding circular horizontal para respetar la periodicidad 359°E ↔ 0°E. En el cuello de botella incorpora seis bloques que combinan transformadas de Fourier 2D globales con mezcladores de tipo ConvNeXt para capturar interacciones espectrales de gran alcance. Como entradas auxiliares utiliza coordenadas esfericas estaticas, una mascara tierra-mar derivada de `~isnan(sst)` en ERA5, codificaciones ciclicas de la hora UTC y del dia del anio, y aplica un recorte fisico vectorizado en la salida (`tp`, `ssrd`, `i10fg`, `tcwv >= 0`; `tcc` en [0, 1]).

El entrenamiento se realizo en `bf16` sobre A100 con funcion de perdida MSE ponderada por latitude (`cos(lat)`, estandar WeatherBench), en dos fases. La fase 1 fue de paso unico a 6 h durante 10 epocas, alcanzando un wMSE de validacion de 0,0806 frente a 0,5055 de la persistencia (−84 %). La fase 2 consistio en ajuste fino con rollout multistep: 2 epocas a 12 h y 2 epocas a 24 h con gradient checkpointing, lo que redujo el wMSE de validacion a 24 h de 0,1897 a 0,1787. Los datos provienen exclusivamente de ERA5 final (sin ERA5T provisional) del perfil `compact` (4×4 promediado de area a 1,0°), con 5.848 fotogramas de 2023-2024 para entrenamiento y 2.920 fotogramas de 2025 reservados para evaluacion.

## Capacidades

- Prediccion determinista de series temporales meteorologicas globales a 120 h (20 pasos de 6 h) sobre rejilla de 1,0° (180×360).
- Prediccion de 10 variables de superficie simultaneas: `2m_temperature`, `2m_dewpoint_temperature`, `mean_sea_level_pressure`, `10m_u_component_of_wind`, `10m_v_component_of_wind`, `instantaneous_10m_wind_gust`, `total_column_water_vapour`, `total_cloud_cover`, `total_precipitation` y `surface_solar_radiation_downwards`.
- Rollout autoregresivo multistep con horizonte configurable mediante el parametro `steps` de `NeveGlobalForecaster.forecast_from_neve`.
- Integracion directa con el conjunto de datos `pgodlews/neve-era5` para lanzar pronosticos desde cualquier fecha publicada.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Evaluacion comparativa de metodos de prediccion meteorologica: usar el modelo como linea base reproducible frente a persistencia, climatologia u otros emuladores de ERA5, dado que incluye metadatos (`rollout_metrics.json`, `summary.json`) y un cuaderno de Colab que permite replicar el entrenamiento completo en unos 80 minutos.
- Prototipado rapido de productos de prediccion a 5 dias en rejilla global de 1°: con 42 MB de checkpoint y una sola GPU, se pueden generar pronosticos para fechas arbitrarias de 2025 y consumirlos como datos de entrada en aplicaciones de visualizacion o analitica climatica.
- Investigacion sobre operadores espectrales: los seis bloques Fourier + ConvNeXt del cuello de botella sirven como banco de pruebas para estudiar el impacto de mezcladores espectrales en la modelizacion de campos atmosfericos de gran escala.
- Docencia y formacion en machine learning aplicado: el cuaderno `07_a100_global_weather_forecaster.ipynb` documenta un flujo completo (descarga de ERA5, normalizacion con `stats.json`, entrenamiento en dos fases, evaluacion con metrica ponderada por latitude), adecuado como ejemplo de extremo a extremo en cursos y talleres.
- Experimentos de destilacion o transferencia a modelos mayores: sirve como referencia ligera para comparar arquitecturas antes de escalar a resoluciones mas finas, mas niveles de presion o mas anios de entrenamiento.
- Validacion de pipelines de datos meteorologicos: al cargar de forma consistente el perfil `compact` de `pgodlews/neve-era5` y aplicar recortes fisicos de salida, el modelo puede utilizarse para detectar errores de formato, unidades o normalizacion en conjuntos propios antes de alimentar modelos operativos.

## Benchmarks y rendimiento

RMSE ponderada por latitude (WeatherBench) sobre 720 rollouts globales de 5 dias celebrados en 2025, evaluada cada 12 horas:

| Variable | 6 h | 24 h | 72 h modelo | 120 h | 72 h persistencia | 72 h climatologia |
|---|--:|--:|--:|--:|--:|--:|
| `2m_temperature` (K) | 0,98 | 1,50 | 2,76 | 3,69 | 2,97 | 6,00 |
| `2m_dewpoint_temperature` (K) | 1,16 | 1,77 | 3,14 | 4,07 | 3,95 | 5,96 |
| `mean_sea_level_pressure` (hPa) | 0,90 | 2,34 | 6,20 | 8,40 | 8,64 | 7,74 |
| `10m_u_component_of_wind` (m/s) | 0,95 | 1,76 | 3,72 | 4,66 | 4,98 | 4,08 |
| `10m_v_component_of_wind` (m/s) | 0,97 | 1,80 | 3,85 | 4,79 | 5,51 | 4,17 |
| `instantaneous_10m_wind_gust` (m/s) | 1,07 | 1,92 | 3,56 | 4,15 | 4,57 | 3,68 |
| `total_column_water_vapour` (kg/m²) | 1,65 | 3,16 | 6,13 | 7,61 | 7,98 | 8,77 |
| `total_cloud_cover` (0-1) | 0,183 | 0,246 | 0,310 | 0,337 | 0,403 | 0,311 |
| `total_precipitation` (mm/h) | 0,256 | 0,331 | 0,399 | 0,419 | 0,529 | 0,395 |
| `surface_solar_radiation_downwards` (W/m²) | 40,6 | 54,0 | 76,2 | 85,1 | 99,5 | 316,3 |

Metricas de perdida: wMSE de validacion a 6 h de 0,0806 en fase 1 (frente a 0,5055 de persistencia); wMSE de validacion a 24 h reducido de 0,1897 a 0,1787 con el ajuste fino multistep.

No se han publicado resultados de benchmarks comparativos frente a modelos operativos (GraphCast, Aurora, Pangu-Weather) en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision completa (bf16/fp32): el checkpoint ocupa 42 MB, por lo que cabe holgadamente en cualquier GPU consumer con mas de 1 GB de VRAM libre; las activaciones dependen del tamano de lote y del horizonte de rollout (20 pasos sobre 180×360 × 10 variables).
- Entrenamiento reportado: una unica sesion de Google Colab con A100 en `bf16`, aproximadamente 80 minutos para las dos fases.
- GPU recomendadas: A100 para reproducir el entrenamiento; para inferencia son suficientes GPU consumer tipo RTX 3060/4060 o superiores.
- Cabe en GPU consumer: si, cualquier GPU con capacidad bf16 o fp16 y 4-8 GB de VRAM.
- Opciones de despliegue: PyTorch con `safetensors` y `huggingface-hub`, cargando `modeling_neve_global.py` directamente desde el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / dominio | Contexto / horizonte | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Névé Global 1.0° POC | 10,48 M | Global 1,0°, solo superficie, 10 variables | 120 h (20 × 6 h) | RMSE 72 h en `2m_temperature` de 2,76 K | CC-BY-4.0 | Hugging Face (repo publico) |
| Persistencia (linea base) | 0 | Global 1,0° | Igual horizonte | RMSE 72 h en `2m_temperature` de 2,97 K | No aplica | Linea base analitica |
| Climatologia (linea base) | 0 | Global 1,0° | Igual horizonte | RMSE 72 h en `2m_temperature` de 6,00 K | No aplica | Linea base analitica |
| GraphCast | No disponible en la informacion | Global 0,25°, 37 niveles de presion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Modelo operativo de DeepMind |
| Pangu-Weather | No disponible en la informacion | Global 0,25°, 13 niveles de presion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Modelo operativo de Huawei |

La comparacion directa con GraphCast, Aurora o Pangu-Weather no es equivalente: estos modelos operan en 3D con niveles de presion y 40 anios de entrenamiento, mientras que Névé es un POC de superficie entrenado con dos anios de datos `compact`. El autor lo declara de forma explicita en la model card.

## Limitaciones y advertencias

- Alcance declarado como prueba de concepto: solo superficie, sin niveles de presion ni variables en altura, por lo que no puede sustituir a modelos operativos 3D.
- Entrenamiento con solo dos anios de datos (2023-2024), lo que limita la representatividad de eventos extremos poco frecuentes y de la variabilidad interanual.
- Evaluacion en un unico anio reservado (2025) y con metrica RMSE ponderada por latitude; no se reportan metricas por region, eventos extremos ni calibracion de incertidumbre.
- Perfil de datos `compact` con precision reducida (±1 K, ±1 hPa, ±1 m/s, ±0,1 mm para precipitacion), lo que acota la precision maxima aprovechable del modelo.
- Es un modelo determinista: no genera conjuntos de prediccion ni estimaciones de incertidumbre.
- Depende de un paquete externo (`neve[fast]`) y de una definicion de modelo propia cargada dinamicamente desde el repositorio, sin integracion con librerias estandar de transformers.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribucion y no concede garantias; para aplicaciones operativas debe comprobarse el cumplimiento de la atribucion en productos derivados.
- Advertencia de uso: no debe emplearse en la toma de decisiones criticas (aviacion, proteccion civil, seguridad) sin validacion independiente.
- Descargas muy bajas (54) y ningun like en el momento de la consulta, lo que indica escasa validacion comunitaria externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pgodlews/neve-global-1deg-poc
- Conjunto de datos ERA5: https://huggingface.co/datasets/pgodlews/neve-era5
- Cuaderno de entrenamiento y evaluacion: https://colab.research.google.com/github/pgodlews/neve/blob/main/notebooks/07_a100_global_weather_forecaster.ipynb
- Repositorio GitHub del proyecto: https://github.com/pgodlews/neve
- Archivos incluidos en el repositorio: `model.safetensors`, `modeling_neve_global.py`, `07_a100_global_weather_forecaster.ipynb`, `config.json`, `stats.json`, `land_mask_1deg.npy`, `rollout_metrics.json`, `summary.json`
