# paradoxailab/atlas-india-v1.0

## Resumen

Atlas-India v1.0 es un modelo de series temporales espacio-temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo numero 37 de 56 publicados. Su tarea concreta es la prediccion de las siguientes 24 horas de concentracion de PM2.5 en estaciones de monitorizacion de calidad del aire de toda la India. A diferencia de la mayoria de modelos de la serie, que se entrenan por region, esta version unifica las 263 estaciones de 14 redes del CPCB (Central Pollution Control Board) en un unico modelo.

El modelo es muy compacto: 967.632 parametros, lo que lo situa en el orden de magnitud de un millon de parametros, y se distribuye como un unico fichero PyTorch de aproximadamente 4 MB. Segun la model card, alcanza un MAE de 20,99 / 20,86 en el conjunto de test de toda la India, frente a 22,35 / 21,93 de TimesFM 2.5, lo que supone una mejora modesta pero consistente sobre un modelo fundacional de series temporales de referencia.

Su relevancia radica en dos factores: por un lado, demuestra que un modelo especializado de menos de un millon de parametros puede superar a un modelo fundacional de series temporales en una tarea concreta de dominio; por otro, la licencia Apache-2.0 y el formato de pesos abierto lo hacen directamente desplegable en entornos de investigacion y produccion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de series temporales espacio-temporales; el codigo esta en el repositorio de GitHub del autor) |
| Parametros totales | 967.632 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion de 24 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`40_atlas_india_v1.0.pt`, checkpoint con claves `meta`, `weights`, `results` y `cfg`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; indica que el codigo de la arquitectura de esta version se encuentra en el repositorio de GitHub de ParadoxAI Lab y que la configuracion de entrenamiento esta almacenada dentro del propio fichero de checkpoint en la clave `cfg`. Dado el tamano (967.632 parametros) y la tarea (prediccion espacio-temporal de PM2.5 a 24 horas en 263 estaciones), se trata de una red compacta especializada, no de un transformer de gran escala. No se dispone de informacion sobre el numero de capas, tipo de atencion, mecanismo de agregacion espacial entre estaciones ni funcion de perdida.

Los datos de entrenamiento proceden de las estaciones del CPCB de toda la India, cubriendo 14 redes y 263 estaciones, extraidos del dataset de Kaggle "Time Series Air Quality Data of India (2010-2023)". El entrenamiento se realizo el 13 de noviembre de 2026 en un notebook de Kaggle denominado `atlas-india-s400`, y el modelo se publico el 17 de noviembre de 2026. No se especifica el numero de tokens, epocas, composicion exacta del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO (poco habituales en series temporales). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos se documentan en el fichero `DATA_SOURCES.md` del repositorio de GitHub.

## Capacidades

- Prediccion de series temporales: genera las siguientes 24 horas de concentracion de PM2.5 para estaciones de monitorizacion de toda la India.
- Modelado espacio-temporal: un unico modelo cubre 263 estaciones de 14 redes distintas, lo que implica capacidad de capturar dependencias entre estaciones.
- Inferencia sobre datos de calidad del aire del CPCB: el modelo esta especializado en la distribucion y estacionalidad de este tipo de datos.
- Carga sencilla en PyTorch: el checkpoint expone `meta`, `weights`, `results` y `cfg`, lo que permite inspeccionar metadatos, pesos, resultados registrados y configuracion de entrenamiento.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es un modelo puramente numerico de forecasting.
- No hay soporte multilingue ni interfaz conversacional.

## Casos de uso

- Prediccion operativa de calidad del aire en la India: el modelo genera el pronostico de PM2.5 a 24 horas para cualquiera de las 263 estaciones del CPCB, lo que permite alimentar paneles de alerta temprana para poblaciones expuestas a episodios de contaminacion.
- Sistemas de alerta sanitaria: integrado en un pipeline que consulta las ultimas observaciones de una estacion y produce el pronostico a 24 horas, el modelo puede disparar avisos cuando se superan umbrales de PM2.5 definidos por las autoridades sanitarias.
- Planificacion de actividades al aire libre: aplicaciones ciudadanas que recomiendan ventanas horarias con menor exposicion a particulas finas, usando la prediccion a 24 horas como entrada.
- Investigacion en contaminacion atmosferica: el modelo sirve como linea base compacta (menos de un millon de parametros) para comparar tecnicas de forecasting espacio-temporal en el dominio de calidad del aire, con la ventaja de ser reproducible y de codigo abierto.
- Evaluacion comparativa frente a modelos fundacionales: al superar a TimesFM 2.5 en el test de toda la India, puede utilizarse como referencia especializada en estudios que evalúen modelos generalistas de series temporales sobre datos de contaminacion.
- Despliegue en entornos con recursos limitados: con 4 MB de pesos y 967.632 parametros, el modelo puede ejecutarse en CPU o en dispositivos de borde dentro de una estacion de monitorizacion o de un centro de datos modesto.
- Integracion en pipelines de analitica ambiental: como componente de un sistema mayor que combine datos meteorologicos y de trafico con el pronostico de PM2.5 para generar informes diarios.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado (par 1 / par 2) |
|---|---|---|
| Atlas-India v1.0 | MAE en test, toda la India | 20,99 / 20,86 |
| TimesFM 2.5 | MAE en test, toda la India | 22,35 / 21,93 |

Los dos valores separados por barra corresponden a los dos registros reportados en la model card; no se especifica en la informacion disponible a que configuracion o split corresponde cada uno de ellos. No se han publicado resultados adicionales de benchmarks (por ejemplo, por estacion, por red o por horizonte horario) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El checkpoint pesa 3.995.365 bytes (aproximadamente 4 MB) y el modelo tiene 967.632 parametros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso una CPU moderna es suficiente. No hay datos de latencia ni throughput publicados.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load` y `huggingface_hub.hf_hub_download`, tal como indica la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / horizonte | Rendimiento (MAE test India) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Atlas-India v1.0 | 967.632 | Forecasting PM2.5 24 h, 263 estaciones India | Horizonte 24 h | 20,99 / 20,86 | Apache-2.0 | Hugging Face + GitHub |
| TimesFM 2.5 | no disponible | Forecasting de series temporales generalista | no disponible | 22,35 / 21,93 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Atlas-Delhi v1.2 (modelo previo de la serie) | no disponible | Forecasting PM2.5 en Delhi | no disponible | no disponible | Apache-2.0 (segun la serie) | Hugging Face |
| Atlas v1.3 (pretrain, 13 redes) | no disponible | Forecasting PM2.5, preentrenamiento en 13 redes | no disponible | no disponible | Apache-2.0 (segun la serie) | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de forecasting de calidad del aire para ampliarla.

## Limitaciones y advertencias

- Especializacion geografica y de variable: el modelo solo predice PM2.5 en estaciones de la India incluidas en el dataset del CPCB; no es extrapolable a otros contaminantes, regiones ni dominios sin reentrenamiento.
- Horizonte fijo: la tarea declarada es la prediccion de las siguientes 24 horas; no se documenta soporte para horizontes mayores ni para prediccion por intervalos.
- Datos de entrenamiento no incluidos: el repositorio no contiene los datos de entrenamiento, solo las referencias a sus fuentes y terminos, lo que dificulta la reproduccion exacta.
- Repositorio vacio en Hugging Face: el tamano del repo figura como 0.0 GB y las descargas y likes son 0 en el momento de la consulta; la distribucion real se realiza a traves del fichero `.pt` referenciado en la model card, y la ruta del ejemplo de carga usa `PARADOXAIlabs/atlas-india-v1.0` frente al ID `paradoxailab/atlas-india-v1.0`, lo que conviene verificar antes de integrarlo.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones poco fiables en estaciones con datos escasos o episodios extremos no representados en el entrenamiento.
- Sin informacion sobre sesgos: no se documentan sesgos por region, estacion o periodo temporal, ni evaluaciones por subgrupos.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no obstante, los datos fuente del CPCB tienen sus propios terminos recogidos en `DATA_SOURCES.md`, que deben respetarse.
- Sin garantias de produccion: el modelo se marca como "reported" y no se documentan pruebas de robustez, calibracion de incertidumbre ni monitorizacion de deriva.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-india-v1.0
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro de la serie Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Indice de la serie completa: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes y terminos de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (Atlas-Delhi v1.2): https://huggingface.co/PARADOXAIlabs/atlas-delhi-v1.2
- Modelo siguiente (Atlas v1.3 pretrain): https://huggingface.co/PARADOXAIlabs/atlas-india-v1.3-pretrain
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio web del autor: https://paradoxailab.com
