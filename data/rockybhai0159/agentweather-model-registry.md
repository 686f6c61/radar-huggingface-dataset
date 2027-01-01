# Rockybhai0159/agentweather-model-registry

## Resumen

AgentWeather model registry es un repositorio de Hugging Face que agrupa ocho modelos de prediccion meteorologica a 24 horas vista, uno por cada metrica: calidad del aire (AQI), humedad, precipitacion, probabilidad de lluvia, temperatura, indice UV, direccion del viento y velocidad del viento. Lo publica el usuario Rockybhai0159 y el repositorio ocupa 0,1 GB, con formato de artefactos joblib en lugar de pesos de red neuronal en safetensors. No es un modelo de lenguaje: es un registro de modelos tabulares y de series temporales entrenados con scikit-learn y frameworks de deep learning.

El interes practico del proyecto esta en su mecanismo de gobiernos de versiones: cada metrica tiene un "campeon" vigente y solo se registra una nueva version cuando supera al campeon anterior en la misma ventana de validacion. El README publica, para cada campeon, el RMSE de validacion, el RMSE de la linea base naive, el MAE y el R2, lo que permite auditar de forma inmediata que modelos aportan valor real frente a una prediccion trivial. Las versiones actuales van de v2 a v6 y la ultima actualizacion del repositorio es del 31 de diciembre de 2026.

Es relevante ahora porque ilustra un patron de despliegue ligero y verificable para prevision meteorologica de corto plazo: modelos pequenos (ridge, random forest y un LSTM), sin dependencias de GPU, con metricas comparadas contra baseline y un historial completo en `registry.json`. Para un desarrollador que necesite integrar previsiones en un pipeline o un agente, el repositorio ofrece un punto de partida claro, aunque con documentacion tecnica escasa y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un unico transformer: ensemble de modelos por metrica (ridge, random forest y LSTM) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; horizonte de prediccion de 24 horas |
| Tipos de cuantizacion | No aplica; artefactos joblib (no hay cuantizacion de pesos) |
| Idiomas soportados | No disponibles (salida numerica, no texto) |
| Licencia | No disponible |
| Formato de pesos | joblib (scikit-learn), con historial de metricas en `registry.json` |

Detalle por metrica del campeon vigente:

| Metrica | Version campeona | Tipo de modelo | RMSE validacion | RMSE naive | MAE | R2 | Registrado |
|---|---|---|---|---|---|---|---|
| agentweather_aqi | v2 | ridge | 16,07 | 21,94 | 12,69 | 0,5973 | 2026-12-30T00:27 |
| agentweather_humidity | v3 | ridge | 15,02 | 16,88 | 11,79 | 0,4802 | 2026-12-30T22:04 |
| agentweather_precipitation | v3 | lstm | 0,01974 | 0,0252 | 0,005013 | -0,1723 | 2026-12-30T00:27 |
| agentweather_rain_probability | v3 | ridge | 0,1186 | 0,1606 | 0,02726 | -0,0269 | 2026-12-31T08:27 |
| agentweather_temperature | v4 | random_forest | 1,59 | 1,633 | 1,18 | 0,8682 | 2026-12-31T08:27 |
| agentweather_uv_index | v4 | random_forest | 0,1855 | 0,2197 | 0,07123 | 0,9863 | 2026-12-30T22:04 |
| agentweather_wind_direction | v6 | random_forest | 56,13 | 63,41 | 42,72 | 0,3215 | 2026-12-31T08:27 |
| agentweather_wind_speed | v2 | random_forest | 0,9424 | 1,028 | 0,7045 | 0,06649 | 2026-12-30T22:04 |

## Arquitectura y entrenamiento

El repositorio no implementa una arquitectura unica sino un registro de ocho modelos independientes, uno por variable objetivo. Los tipos declarados son `ridge` (regresion lineal regularizada, usado en AQI, humedad y probabilidad de lluvia), `random_forest` (temperatura, indice UV, direccion y velocidad del viento) y `lstm` (precipitacion, la unica metrica con modelo secuencial). Todos operan con un horizonte de 24 horas y se serializan como artefactos joblib, lo que implica modelos de escala muy pequena, sin pesos en safetensors ni cuantizacion.

El procedimiento de entrenamiento es de tipo champion-challenger: cada nueva version se evalua en la misma ventana de validacion que el campeon vigente y solo se registra si mejora el RMSE. Las metricas publicadas incluyen R2 y comparacion contra una linea base naive, lo que sugiere que la evaluacion se hace sobre la persistencia del ultimo valor observado. No se documentan el numero de muestras, la composicion del dataset, las estaciones o regiones geograficas cubiertas, el intervalo temporal de entrenamiento ni si hubo ajuste de hiperparametros o validacion cruzada. Tampoco consta el framework concreto de entrenamiento mas alla de lo implicado por scikit-learn y el LSTM.

Una observacion tecnica relevante: el R2 negativo en precipitacion (-0,1723) y en probabilidad de lluvia (-0,0269) indica que, aunque los modelos superan al naive en RMSE, explican menos varianza que la media en esas series, algo tipico en variables de precipitacion altamente dispersas con muchos ceros. En velocidad del viento (R2 = 0,066) y viento direccional (R2 = 0,3215) la mejora sobre la persistencia es marginal. Los modelos con senal fuerte son temperatura (R2 = 0,868), indice UV (R2 = 0,986) y AQI (R2 = 0,597).

## Capacidades

- Prediccion numerica de ocho variables meteorologicas a 24 horas: AQI, humedad, precipitacion, probabilidad de lluvia, temperatura, indice UV, direccion del viento y velocidad del viento.
- Clasificacion implicita de modelos por metrica: lineal regularizado, arboles ensamblados y red recurrente para la precipitacion.
- Gestion de versiones con criterio explicito de promocion: solo se registra un modelo si supera al campeon en la misma ventana de validacion.
- Trazabilidad de metricas: cada campeon publica RMSE, RMSE naive, MAE, R2 y marca temporal de registro; el historial completo reside en `registry.json`.
- Inferencia ligera: los artefactos joblib se cargan en CPU sin necesidad de GPU ni de librerias de inferencia de LLM.
- No tiene capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision, audio ni multilingueismo; su salida es numerica.

## Casos de uso

- Integracion en un pipeline de prevision de corto plazo: cargar el campeon de cada metrica desde el repositorio y generar predicciones a 24 horas para un dashboard meteorologico. El formato joblib permite cargarlos directamente con scikit-learn y `joblib.load`.
- Alerta temprana de calidad del aire: el modelo de AQI tiene R2 = 0,5973 y reduce el RMSE frente al naive de 21,94 a 16,07, lo que lo hace util para encender avisos preventivos en ciudades con estaciones de monitoreo.
- Planificacion de exposicion solar: el modelo de indice UV, con R2 = 0,9863 y MAE de 0,07123, admite previsiones casi exactas a 24 horas para recomendaciones de proteccion en aplicaciones de salud y ocio.
- Gestion de operaciones de campo dependientes de lluvia: los modelos de precipitacion y probabilidad de lluvia, ambos superiores al naive en RMSE, sirven para decidir ventanas de trabajo en agricultura, construccion o logistica.
- Automatizacion de avisos para agentes: el repositorio puede exponerse como una fuente de datos estructurada que un agente consulte antes de decidir tareas al aire libre, usando los ocho modelos como endpoint de prevision numerica.
- Control de confianza frente a la persistencia: al publicar RMSE naive junto al del modelo, un sistema puede decidir en tiempo de ejecucion si usar la prediccion del modelo o caer a la ultima observacion en aquellas metricas con mejora marginal, como velocidad y direccion del viento.
- Investigacion comparativa de metodos simples frente a redes: el LSTM de precipitacion frente a los modelos ridge y random forest del resto permite estudiar cuando la complejidad secuencial aporta valor en series meteorologicas.
- Evaluacion de politicas de versionado de modelos: el patron champion-challenger con ventana fija sirve como referencia metodologica para equipos que quieran auditar actualizaciones de modelos sin depender de metricas agregadas.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de validacion del campeon por metrica, recogidas en la tabla de especificaciones tecnicas. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo no ejecuta tareas de lenguaje.

| Metrica | Modelo | RMSE validacion | RMSE naive | Mejora sobre naive | MAE | R2 |
|---|---|---|---|---|---|---|
| AQI | ridge | 16,07 | 21,94 | 26,8 % | 12,69 | 0,5973 |
| Humedad | ridge | 15,02 | 16,88 | 11,0 % | 11,79 | 0,4802 |
| Precipitacion | lstm | 0,01974 | 0,02520 | 21,7 % | 0,005013 | -0,1723 |
| Probabilidad de lluvia | ridge | 0,1186 | 0,1606 | 26,2 % | 0,02726 | -0,0269 |
| Temperatura | random forest | 1,59 | 1,633 | 2,6 % | 1,18 | 0,8682 |
| Indice UV | random forest | 0,1855 | 0,2197 | 15,6 % | 0,07123 | 0,9863 |
| Direccion del viento | random forest | 56,13 | 63,41 | 11,5 % | 42,72 | 0,3215 |
| Velocidad del viento | random forest | 0,9424 | 1,028 | 8,3 % | 0,7045 | 0,06649 |

Las cifras de mejora porcentual son calculadas a partir de los RMSE publicados; el resto de valores proceden literalmente de la model card.

## Requisitos de hardware

- VRAM: no aplica; los artefactos son modelos joblib de escala pequena y el repositorio completo ocupa 0,1 GB, por lo que la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna. No hay dependencia de CUDA ni de kernels acelerados en los tipos de modelo declarados (ridge, random forest y LSTM de tamano reducido).
- Cabe en cualquier maquina consumer: portatil con CPU, Raspberry Pi o contenedor sin GPU, siempre que el entorno tenga las versiones compatibles de scikit-learn y joblib.
- Opciones de despliegue: carga directa con `joblib.load` en Python, envoltorio en una API REST propia, o inclusion de los artefactos en un servicio de prevision. No aplican vLLM, llama.cpp, Ollama ni TGI porque no son modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por la naturaleza de los modelos, se espera inferencia en el orden de milisegundos por peticion, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay alternativas equivalentes identificadas en la informacion disponible. Los proyectos comparables serian servicios de prevision meteorologica por API (de pago o abiertos) o implementaciones propias de modelos de persistencia y regresion sobre estaciones; ninguno de ellos esta documentado con metricas en la informacion proporcionada, por lo que no se puede construir una comparativa numerica fiable.

| Aspecto | AgentWeather model registry | Alternativa de API meteorologica | Modelo naive de persistencia |
|---|---|---|---|
| Parametros | No disponible (modelos tabulares y LSTM pequenos) | No disponible | 0 |
| Horizonte | 24 horas | No disponible | 24 horas |
| Metricas publicadas | RMSE, MAE, R2 y naive por metrica | No disponible | RMSE de referencia publicado |
| Licencia | No disponible | No disponible | No aplica |
| Disponibilidad | Repositorio publico de Hugging Face, 0 descargas | No disponible | Implementacion trivial |

## Limitaciones y advertencias

- Licencia no disponible: sin licencia declarada no se puede asumir permisividad para uso comercial ni redistribucion de los artefactos; conviene contactar con el autor antes de integrarlo en produccion.
- Documentacion escasa: no se especifican regiones, estaciones, periodo de entrenamiento, numero de muestras ni metodologia de validacion, por lo que la generalizacion geografica y temporal es desconocida.
- Riesgo de sobreajuste a la ventana de validacion: el criterio de promocion usa una unica ventana fija por metrica, sin validacion cruzada documentada ni conjuntos de test independientes.
- R2 negativo en precipitacion y probabilidad de lluvia: los modelos mejoran al naive en RMSE pero explican menos varianza que la media, asi que sus predicciones pueden ser poco informativas en episodios secos o extremos.
- Mejora marginal en temperatura (2,6 % sobre el naive), velocidad del viento (8,3 %) y direccion del viento (11,5 %): en produccion conviene umbralizar y caer al naive cuando la senal sea debil.
- Sin control de versiones de dependencias: los artefactos joblib son sensibles a la version de scikit-learn con la que se serializaron; no se documenta la version.
- Sin idiomas ni salida de texto: no es un modelo apto para tareas de lenguaje, agentes conversacionales ni razonamiento simbolico.
- Repositorio con 0 descargas y un unico like: no hay evidencia de uso ni de validacion externa por parte de terceros.
- Salida numerica sin intervalos de incertidumbre documentados: no se aportan cuantiles ni bandas de confianza para las predicciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rockybhai0159/agentweather-model-registry
- Historial completo de versiones y metricas: archivo `registry.json` dentro del repositorio anterior
- Paper, blog, demo o repositorio de codigo adicional: no disponibles en la informacion proporcionada
