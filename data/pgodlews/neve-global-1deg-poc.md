# pgodlews/neve-global-1deg-poc

## Resumen

Névé Global 1.0° Surface Weather Forecaster es un modelo de predicción meteorológica global de superficie desarrollado por el usuario pgodlews dentro del proyecto Névé. Se trata de una prueba de concepto (POC) que demuestra un flujo de trabajo de aprendizaje automático rápido y reproducible sobre el conjunto de datos ERA5 publicado por el mismo autor. El modelo predice diez variables meteorológicas de superficie a resolución de 1,0° (rejilla de 180 × 360 celdas) con un horizonte de hasta cinco días (120 horas) mediante despliegue autorregresivo en pasos de 6 horas.

La relevancia del modelo no reside en su rendimiento absoluto, sino en su carácter demostrativo: con solo 10,5 millones de parámetros y un entrenamiento de aproximadamente 80 minutos en una única sesión de Google Colab con GPU A100, consigue superar a las líneas base de persistencia y climatología a +72 horas en todas las variables evaluadas. Esto lo convierte en un ejemplo accesible de cómo construir un sistema de predicción meteorológica neuronal sin infraestructura de gran escala.

El modelo emplea una arquitectura de tipo U-Net residual con atención espectral de Fourier (inspirada en los operadores neuronales de Fourier) y bloques mezcladores ConvNeXt en el cuello de botella. Está entrenado exclusivamente con datos de superficie del perfil `compact` de ERA5 para los años 2023 y 2024, y evaluado sobre el año completo 2025 como conjunto de prueba retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual circular en longitud con 6 bloques de Fourier espectral 2D + ConvNeXt Mixer en el cuello de botella (GlobalWeatherNet) |
| Parametros totales | 10.481.610 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 10 variables en rejilla 180 × 360 con condicionamiento temporal) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (42 MB) |

## Arquitectura y entrenamiento

El modelo, denominado `GlobalWeatherNet`, es una U-Net residual de dos niveles que reduce la rejilla de 180 × 360 a 90 × 180 y luego a 45 × 90. En el cuello de botella incorpora seis bloques que combinan atención espectral 2D de Fourier global con mezcladores ConvNeXt. Utiliza relleno circular en la dimensión longitudinal (359°E ↔ 0°E) para respetar la periodicidad del globo, coordenadas esféricas estáticas y la máscara tierra-mar exacta de ERA5 (derivada de `~isnan(sst)`). El condicionamiento temporal se realiza mediante codificación cíclica de la hora UTC y el día del año. La salida se somete a un recorte vectorizado de límites físicos: precipitación, radiación solar, rachas de viento y vapor de agua no negativos, y cobertura nubosa en el intervalo [0, 1].

El entrenamiento se realizó en dos etapas con precisión bf16 sobre una A100 de Google Colab, usando la pérdida MSE ponderada por latitud (`cos(lat)`) de WeatherBench. La etapa 1 consistió en 10 épocas de predicción de un solo paso a 6 horas (mejor wMSE de validación a 6 h: 0,0806 frente a 0,5055 de persistencia, una reducción del 84 %). La etapa 2 aplicó ajuste fino con despliegue autorregresivo: 2 épocas con rollout de 12 horas y 2 épocas con rollout de 24 horas, con checkpointing de gradientes, lo que redujo el wMSE de validación a 24 h de 0,1897 a 0,1787. Los datos provienen exclusivamente de ERA5 final (sin ERA5T provisional) del dataset `pgodlews/neve-era5`, perfil `compact`, promediado en áreas de 4×4 a 1,0°: 5.848 fotogramas de entrenamiento (2023-2024, cada 3 horas) y 2.920 fotogramas de prueba (año 2025 completo).

## Capacidades

- Predicción meteorológica global de superficie a 1,0° de resolución para diez variables: temperatura a 2 m, temperatura de punto de rocío a 2 m, presión media a nivel del mar, componentes u y v del viento a 10 m, racha instantánea de viento a 10 m, vapor de agua en columna total, cobertura nubosa total, precipitación total y radiación solar descendente en superficie.
- Despliegue autorregresivo hasta 120 horas (20 pasos de 6 horas) partiendo de una fecha publicada en el dataset `pgodlews/neve-era5`.
- Condicionamiento temporal cíclico (hora UTC y día del año) que permite generar predicciones para cualquier momento del año.
- Respeto de la geometría esférica mediante relleno circular en longitud y ponderación por latitud en la pérdida.
- Recorte físico de variables para garantizar rangos válidos (no negatividad, cotas de cobertura nubosa).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingües; es un modelo puramente numérico de predicción meteorológica.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación rápida de técnicas de predicción meteorológica neuronal: el modelo sirve como banco de pruebas reproducible para investigadores que quieran experimentar con arquitecturas espectrales o estrategias de rollout sin necesidad de clústeres GPU, ya que se entrena en una sola sesión de Colab A100 en unos 80 minutos.
- Generación de líneas base para comparativas: al superar a persistencia y climatología a +72 h en todas las variables, puede usarse como referencia mínima en estudios que evalúen modelos operativos como GraphCast o Pangu-Weather, especialmente en regímenes de pocos datos (2 años).
- Docencia y formación en ML meteorológico: el notebook de entrenamiento y el script de inferencia autocontenido permiten ilustrar el ciclo completo de un sistema de predicción por aprendizaje profundo, desde la normalización hasta la evaluación con métricas de WeatherBench.
- Prototipado de productos de predicción de superficie: para aplicaciones que solo requieran variables de superficie (temperatura, viento, precipitación, radiación) a resolución de 1,0° y horizontes de hasta 5 días, el modelo ofrece una alternativa ligera (42 MB) que cabe en cualquier GPU consumer.
- Análisis de sensibilidad a la longitud del entrenamiento: al estar entrenado solo con 2023-2024, permite estudiar cómo escala el rendimiento con el número de años de datos y qué variables se benefician más del aumento del histórico.
- Integración en pipelines de investigación sobre rejillas globales: la salida en tensores de forma (20, 180, 360) por variable facilita su incorporación en flujos de posprocesado, visualización o comparación con reanálisis ERA5.
- Experimentación con condicionamiento temporal: la codificación cíclica de hora y día del año permite analizar el efecto del ciclo diurno y estacional en la calidad de la predicción, un aspecto poco explorado en modelos de superficie ligeros.

## Benchmarks y rendimiento

Evaluación con RMSE ponderado por latitud de WeatherBench sobre 720 despliegues globales de 5 días a lo largo del año 2025 (conjunto retenido), muestreado cada 12 horas:

| Variable | 6 h | 24 h | 72 h modelo | 120 h | 72 h persistencia | 72 h climatología |
|---|--:|--:|--:|--:|--:|--:|
| `2m_temperature` (K) | 0,98 | 1,50 | 2,76 | 3,69 | 2,97 | 6,00 |
| `2m_dewpoint_temperature` (K) | 1,16 | 1,77 | 3,14 | 4,07 | 3,95 | 5,96 |
| `mean_sea_level_pressure` (hPa) | 0,90 | 2,34 | 6,20 | 8,40 | 8,64 | 7,74 |
| `10m_u_component_of_wind` (m/s) | 0,95 | 1,76 | 3,72 | 4,66 | 4,98 | 4,08 |
| `10m_v_component_of_wind` (m/s) | 0,97 | 1,80 | 3,85 | 4,79 | 5,51 | 4,17 |
| `instantaneous_10m_wind_gust` (m/s) | 1,07 | 1,92 | 3,56 | 4,15 | 4,57 | 3,68 |
| `total_column_water_vapour` (kg/m²) | 1,65 | 3,16 | 6,13 | 7,61 | 7,98 | 8,77 |
| `total_cloud_cover` (0–1) | 0,183 | 0,246 | 0,310 | 0,337 | 0,403 | 0,311 |
| `total_precipitation` (mm/h) | 0,256 | 0,331 | 0,399 | 0,419 | 0,529 | 0,395 |
| `surface_solar_radiation_downwards` (W/m²) | 40,6 | 54,0 | 76,2 | 85,1 | 99,5 | 316,3 |

Métricas de validación del entrenamiento: wMSE a 6 h de 0,0806 (etapa 1, frente a 0,5055 de persistencia) y wMSE a 24 h de 0,1787 tras el ajuste fino con rollout (frente a 0,1897 antes del mismo).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El checkpoint en bf16 ocupa 42 MB y la entrada por paso es una rejilla de 180 × 360 con 10 variables; el despliegue de 20 pasos mantiene en memoria únicamente los tensores de estado y predicción.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. El entrenamiento de referencia se realizó en una NVIDIA A100, pero la inferencia funciona en GPUs consumer modestas.
- Cabe en cualquier GPU consumer: GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc. También puede ejecutarse en CPU para inferencia puntual, aunque con mayor latencia.
- Opciones de despliegue: PyTorch nativo con safetensors y el helper `NeveGlobalForecaster` incluido en el repositorio; el paquete `neve[fast]` facilita la instalación. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo (dos etapas, ~14 épocas) se completó en aproximadamente 80 minutos en una A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Variables | Contexto temporal | Licencia | Entrenamiento |
|---|---|---|---|---|---|---|
| Névé Global 1.0° POC | 10,5 M | 1,0° | 10 de superficie | 120 h | CC-BY-4.0 | 2 años, solo superficie |
| GraphCast (DeepMind) | ~36 M | 0,25° | 37 niveles de presión + superficie | 240 h | no disponible en la información | 40 años, 3D completo |
| Pangu-Weather (Huawei) | ~256 M | 0,25° | 3D completo | 168 h | no disponible en la información | 39 años, 3D completo |
| Aurora (Microsoft) | no disponible | 0,25° | 3D completo + variables adicionales | 240 h | no disponible en la información | datos diversos a gran escala |

La comparación debe interpretarse con cautela: Névé Global es un POC de superficie con dos años de datos, mientras que GraphCast, Pangu-Weather y Aurora son modelos operativos entrenados con décadas de reanálisis y niveles de presión en altitud. El propio autor señala explícitamente que el modelo no pretende competir con ellos. La comparativa relevante es frente a las líneas base de persistencia y climatología, donde Névé Global las supera a +72 h en las diez variables.

## Limitaciones y advertencias

- Modelo de superficie únicamente: no predice variables en niveles de presión ni perfiles verticales, lo que limita su uso en aplicaciones que requieran estructura atmosférica tridimensional.
- Entrenado solo con dos años (2023-2024): la cobertura de regímenes climáticos extremos y de variabilidad interanual es reducida, lo que puede degradar el rendimiento en años con anomalías no representadas en el entrenamiento.
- Resolución de 1,0°: insuficiente para predicción local o regional; los fenómenos de mesoescala no están resueltos.
- Riesgo de deriva en despliegues largos: aunque el ajuste fino con rollout mitiga la acumulación de error, el RMSE crece de forma apreciable entre 72 h y 120 h en todas las variables.
- Sesgos conocidos: no se documentan análisis específicos de sesgo por región, estación o variable en la información proporcionada. La ponderación por latitud en la pérdida favorece las regiones polares en la métrica, pero no se han publicado evaluaciones desagregadas.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es una prueba de concepto y no debe presentarse como sistema operativo.
- Sin garantías de fiabilidad operativa: no ha sido validado frente a sistemas de predicción numérica del tiempo (NWP) convencionales ni sometido a protocolos de verificación operativa.
- Dependencia del dataset `pgodlews/neve-era5`: la inferencia requiere acceso a fechas publicadas en ese dataset para inicializar el despliegue.
- No apto para aplicaciones de seguridad crítica sin validación adicional: la naturaleza de POC y la ausencia de benchmarks frente a modelos operativos desaconsejan su uso directo en toma de decisiones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/neve-global-1deg-poc
- Dataset ERA5 de Névé: https://huggingface.co/datasets/pgodlews/neve-era5
- Notebook de entrenamiento en Colab: https://colab.research.google.com/github/pgodlews/neve/blob/main/notebooks/07_a100_global_weather_forecaster.ipynb
- Notebook en GitHub: https://github.com/pgodlews/neve/blob/main/notebooks/07_a100_global_weather_forecaster.ipynb
- Repositorio GitHub del proyecto: https://github.com/pgodlews/neve
