# paradoxailab/paradox-world-model-series

## Resumen

Paradox World Model Series es un repositorio agregador publicado por ParadoxAI Lab que recopila 56 modelos de la serie Paradox World Model (numerados del #01 al #59), con un tamano total de 508,6 MB. No es un unico modelo, sino un catalogo de modelos especializados en prediccion de series temporales espacio-temporales: trafico (PWM-Dyn), calidad del aire y meteorologia (PWM-W), codificadores meteorologicos (PWM-F) y modelos Atlas.

Los modelos son extremadamente pequenos (entre 316.900 y 2.385.504 parametros en la mayoria de casos, con una excepcion de 10,5 millones de parametros para el encoder PWM-F), lo que los situa en la categoria de modelos ligeros para tareas de prediccion especificas, no de modelos de lenguaje generativos. Cada modelo tiene su propio repositorio con pesos, datos de entrenamiento, resultados registrados y checksum SHA-256.

Su relevancia radica en la especializacion: cubren tareas concretas como predecir los siguientes 12 pasos de flujo de trafico en distintos sensores (PEMS08, PEMS04, PEMS03, PEMS07, METR-LA, PEMS-BAY), los siguientes 24 h de contaminantes (PM2.5, PM10, NO2, ozono) en estaciones de Delhi, o los siguientes 24 h de temperatura, humedad y viento en estaciones meteorologicas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de prediccion de series temporales; no se especifica si transformer, SSM u otra) |
| Parametros totales | Rango de 316.900 a 2.385.504 en la mayoria; 10.538.577 en PWM-F encoder |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tareas numericas de series temporales, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos. Se trata de una serie de modelos de prediccion de series temporales espacio-temporales, con familias diferenciadas: PWM-Dyn (trafico), PWM-W (calidad del aire y meteorologia), PWM-F (encoder meteorologico) y Atlas (calidad del aire en Delhi). Los tamanos de parametros (cientos de miles a unos pocos millones) son coherentes con arquitecturas ligeras especializadas, pero no se especifica si son transformers, redes recurrentes, modelos de grafos espacio-temporales o hibridos.

El entrenamiento se realizo sobre conjuntos de datos especificos por tarea: sensores de trafico PEMS y METR-LA, estaciones de calidad del aire de Delhi, estaciones meteorologicas CPCB, WMO y METAR, y datos de precipitacion IMD. Algunos modelos son hibridos: PWM-W Delhi v0.2 corrige predicciones de Chronos-2 y TimesFM 2.5 mediante el grafo de estaciones. No se indica el numero de tokens ni si hubo RLHF o DPO (no aplica a este tipo de modelos). Cada repositorio individual incluye los datos de entrenamiento y un checksum SHA-256.

## Capacidades

- Prediccion de los siguientes 12 pasos de flujo de trafico en redes de sensores (PEMS08, PEMS04, PEMS03, PEMS07, METR-LA, PEMS-BAY).
- Prediccion de trafico bajo condiciones de fallo de sensores (version v0.7).
- Prediccion de los siguientes 24 h de PM2.5, PM10, NO2 y ozono en estaciones de Delhi.
- Prediccion de los siguientes 24 h de temperatura, humedad y viento en estaciones meteorologicas.
- Prediccion de los siguientes dias de precipitacion en rejilla (IMD central India y west coast).
- Modelo hibrido que corrige predicciones de Chronos-2 y TimesFM 2.5 usando un grafo de estaciones.
- Encoder meteorologico de 10,5 M de parametros preentrenado sobre toda India.
- Prediccion en tiempo real de 24 h para estaciones indias (PWM-W v0.9 live).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Gestion de trafico urbano: los modelos PWM-Dyn predicen los siguientes 12 pasos de flujo en redes de sensores PEMS y METR-LA, utiles para sistemas de semaforos adaptativos y paneles de informacion vial.
- Prediccion de trafico con sensores averiados: la version v0.7 esta entrenada especificamente para predecir bajo fallos de sensores, lo que permite mantener predicciones operativas cuando parte de la red de sensores no reporta.
- Monitorizacion de calidad del aire en Delhi: PWM-W Delhi predice 24 h de PM2.5, PM10, NO2 y ozono en estaciones concretas, adecuado para alertas sanitarias y sistemas de aviso a la poblacion.
- Prediccion meteorologica a corto plazo: PWM-W Weather predice 24 h de temperatura, humedad y viento en estaciones, util para agricultura, aviacion ligera y planificacion de energia renovable.
- Correccion de predicciones base: el modelo hibrido PWM-W Delhi v0.2 corrige salidas de Chronos-2 y TimesFM 2.5 mediante el grafo de estaciones, util como capa de post-procesado sobre modelos de prediccion genericos.
- Prediccion de precipitacion en rejilla: los modelos IMD predicen los siguientes dias de lluvia en rejilla para India central y costa oeste, aplicable a gestion de recursos hidricos y alertas de inundaciones.
- Encoder meteorologico para aprendizaje por transferencia: PWM-F, con 10,5 M de parametros preentrenado sobre toda India, sirve como base para tareas meteorologicas derivadas.
- Prediccion en tiempo real: PWM-W v0.9 live ofrece predicciones de 24 h en tiempo real para estaciones indias, adecuado para paneles operativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que cada modelo tiene "resultados registrados" en su repositorio individual, pero no se proporcionan cifras concretas (MAE, RMSE, MAPE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los casos; los modelos de hasta 2,4 M de parametros ocupan unos pocos MB en punto flotante de 32 bits, y el encoder de 10,5 M de parametros ocupa aproximadamente 42 MB en FP32.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. No se documentan requisitos especificos.
- Cabe en cualquier GPU consumer y tambien en CPU y dispositivos embebidos.
- Opciones de despliegue: no se especifican en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; estos modelos no son modelos de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn (trafico) | 316.900 a 408.356 | Prediccion de trafico 12 pasos | no disponible | Apache 2.0 | Hugging Face |
| PWM-W (meteorologia/aire) | 884.204 a 2.385.504 | Prediccion 24 h de contaminantes y meteorologia | no disponible | Apache 2.0 | Hugging Face |
| PWM-F encoder | 10.538.577 | Encoder meteorologico India | no disponible | Apache 2.0 | Hugging Face |
| Chronos-2 | no disponible | Prediccion de series temporales generica | no disponible | no disponible | mencionado como base corregida |
| TimesFM 2.5 | no disponible | Prediccion de series temporales generica | no disponible | no disponible | mencionado como base corregida |

No se dispone de datos de rendimiento de Chronos-2 ni TimesFM 2.5 en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los modelos estan especializados en dominios concretos (trafico, calidad del aire, meteorologia) y regiones especificas (India, redes PEMS y METR-LA); no son modelos de proposito general.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de los conjuntos de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de los datos de entrenamiento.
- No se especifican limitaciones de contexto ni de idioma porque no son modelos de texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos de los datos de entrenamiento subyacentes (PEMS, IMD, CPCB, WMO, METAR) en cada repositorio individual.
- Varios modelos aparecen con estado "not recorded", "not adopted" o "see branch"/"see paper", lo que indica que su validacion o resultados no estan completamente documentados en la model card agregadora.
- La model card no proporciona detalles de arquitectura, cuantizacion ni formato de pesos, lo que dificulta la reproducibilidad sin consultar cada repositorio individual.

## Enlaces

- Repositorio agregador en Hugging Face: https://huggingface.co/paradoxailab/paradox-world-model-series
- Codigo fuente y registros: https://github.com/paradoxailab/paradox-world-model
- PWM-Dyn v0.4 PEMS08: https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4-pems08
- PWM-Dyn v0.7 PEMS08: https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems08
- PWM-W Delhi v0.1: https://huggingface.co/PARADOXAIlabs/pwm-w-delhi-v0.1
- PWM-W Delhi v0.2: https://huggingface.co/PARADOXAIlabs/pwm-w-delhi-v0.2
- PWM-W Weather v0.4 CPCB: https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.4-cpcb
- PWM-W v0.9 live: https://huggingface.co/PARADOXAIlabs/pwm-w-live-v0.9
- PWM-F encoder v2.0: https://huggingface.co/PARADOXAIlabs/pwm-f-encoder-v2.0
- Atlas-Delhi v1.0: https://huggingface.co/PARADOXAIlabs/atlas-delhi-v1.0
