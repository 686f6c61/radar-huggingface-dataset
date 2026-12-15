# paradoxailab/pwm-w-weather-v0.3-wmo

## Resumen

PWM-W Weather v0.3 (league run) es un modelo de prediccion de series temporales espaciotemporales desarrollado por ParadoxAI Lab como parte de su serie Paradox World Model (modelo 22 de 56 publicados). Su tarea concreta es predecir las proximas 24 horas de temperatura, humedad y viento en estaciones meteorologicas sinopticas de la India, utilizando datos del Integrated Surface Database (ISD) de NOAA.

El modelo es extremadamente compacto: 932.348 parametros, lo que lo situa en la categoria de modelos ligeros entrenados especificamente para un dominio acotado. Se distribuye como un unico checkpoint de PyTorch (3,78 MB) bajo licencia Apache-2.0, con la configuracion de entrenamiento embebida en el propio fichero y el codigo de arquitectura disponible en el repositorio GitHub del proyecto.

Su relevancia radica en explorar un enfoque de "world model" a nivel de estacion individual, en contraste con los modelos globales de prediccion meteorologica con IA (como los de gran escala), y en hacerlo con un coste computacional minimo y licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codigo en GitHub del proyecto; configuracion en `ck['cfg']`) |
| Parametros totales | 932.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision nativa) |
| Idiomas soportados | no disponible (modelo numerico, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`.pt`, 3.788.253 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna, pero indica que el codigo de la version concreta esta en el repositorio GitHub `paradoxailab/paradox-world-model` (rama `delhi-v0.3`) y que la configuracion de entrenamiento se almacena en el propio checkpoint bajo la clave `ck['cfg']`. Por el tamano (menos de un millon de parametros) y la tarea (prediccion multivariante de series temporales por estacion), se trata presumiblemente de una red recurrente, convolucional o transformer compacta orientada a forecasting espaciotemporal, aunque no se confirma en la informacion disponible.

El entrenamiento se realizo el 7 de noviembre de 2026 en un entorno Kaggle (`pwm-weather-league-gpu`) y el modelo se publico el 17 de noviembre de 2026. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos se documentan en `DATA_SOURCES.md` del repositorio GitHub. La model card menciona una "weather league" contra modelos globales de prediccion meteorologica con IA, cuyos resultados se recogen en el documento `paper-weather` (seccion v0.3), pero no se proporcionan cifras en la informacion disponible. Esta version supone un cambio de dominio respecto a la anterior (calidad del aire) hacia meteorologia, con un enfoque de world model "station-only" frente a modelos globales.

## Capacidades

- Prediccion de las proximas 24 horas de temperatura, humedad y viento en estaciones sinopticas de la India.
- Forecasting de series temporales multivariantes por estacion (pipeline `time-series-forecasting`).
- Modelado espaciotemporal a nivel de estacion individual.
- Carga directa como state dict de PyTorch con metadatos, configuracion y resultados embebidos en el checkpoint.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes.
- No se documentan capacidades multilingues (es un modelo numerico).

## Casos de uso

- Prediccion meteorologica a corto plazo para estaciones concretas: el modelo genera las proximas 24 horas de temperatura, humedad y viento a partir del historial de una estacion sinoptica india, adecuado para sistemas de alerta local con requisitos de computo minimos.
- Integracion en plataformas de monitorizacion agricola: al predecir temperatura y humedad a 24 horas en estaciones proximas a cultivos, permite activar avisos de heladas, olas de calor o riesgo de enfermedades fungicas.
- Planificacion de operaciones en parques solares y eolicos: la prediccion de viento y temperatura a 24 horas alimenta modelos de estimacion de produccion renovable a escala de estacion.
- Sistemas de alerta temprana de bajo coste: con 932.348 parametros y un checkpoint de 3,78 MB, el modelo puede desplegarse en dispositivos con recursos limitados (Raspberry Pi, CPU) en zonas con infraestructura escasa.
- Investigacion en world models ligeros: sirve como referencia reproducible (codigo, configuracion y resultados en el repo) para comparar enfoques station-only frente a modelos globales de prediccion meteorologica con IA.
- Validacion y benchmarking de pipelines de forecasting: al incluir `ck['results']` con todos los resultados registrados y logs de ejecucion, es util como caso de prueba en la evaluacion de infraestructura de inferencia de series temporales.
- Docencia y experimentacion: su tamano reducido y licencia Apache-2.0 permiten usarlo como ejemplo practico en cursos de series temporales y aprendizaje profundo aplicado a meteorologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de la "weather league" contra modelos globales de prediccion meteorologica con IA se encuentran en el documento `paper-weather` (seccion v0.3) y en la rama `delhi-v0.3` del repositorio GitHub, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El checkpoint ocupa 3,78 MB en disco y el state dict en memoria ronda los 4 MB en fp32; con buffers de inferencia, el consumo total es minimo.
- GPU recomendadas: cualquier GPU moderna es sobrada; no requiere A100, H100 ni similares. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, incluso iGPU) y en dispositivos embebidos.
- Opciones de despliegue: carga directa con `torch.load` y `huggingface_hub.hf_hub_download` segun el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de series temporales de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU y microsegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La model card menciona una comparacion contra "modelos globales de prediccion meteorologica con IA" en `paper-weather`, pero sin cifras ni nombres concretos en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PWM-W Weather v0.3 (league run) | 932.348 | no disponible | Apache-2.0 | Hugging Face + GitHub | Station-only, India, 24 h |
| Modelos globales de prediccion meteorologica con IA | no disponible | no disponible | no disponible | no disponible | Mencionados en la model card sin datos |

## Limitaciones y advertencias

- Dominio muy acotado: solo predice temperatura, humedad y viento a 24 horas en estaciones sinopticas de la India; no es extrapolable a otras regiones o variables sin reentrenamiento.
- Tamano minimo (932.348 parametros): la capacidad representacional es limitada y no se han publicado metricas que permitan evaluar su precision frente a alternativas.
- Riesgo de alucinacion en el sentido de predicciones poco fiables fuera de la distribucion de entrenamiento (eventos extremos, estaciones con historial incompleto).
- Los datos de entrenamiento no se distribuyen con el modelo; las condiciones de uso de las fuentes (NOAA ISD) se documentan en `DATA_SOURCES.md` y deben revisarse antes de un uso comercial.
- No se documentan sesgos especificos, pero la cobertura geografica limitada a la India implica sesgo regional evidente.
- La model card remite a un paper (`paper-weather`) y a una rama de GitHub para los resultados; sin esos documentos no es posible verificar el rendimiento declarado.
- El identificador del modelo en la model card (`PARADOXAIlabs/...`) difiere en mayusculas del ID de Hugging Face (`paradoxailab/...`); conviene usar el ID exacto del repositorio al descargar.
- La fecha de creacion indicada (2026-11-18) y la de entrenamiento (2026-11-07) son las registradas en el repositorio; verificar su coherencia con el contexto de uso.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-weather-v0.3-wmo
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Rama de la version: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.3/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#21): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.3-cpcb
- Modelo siguiente (#23): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.4-cpcb
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
