# VillanovaAI/Chronos-2-LoRA-Eurostat-Nights-NUTS2-IT

## Resumen

Chronos-2-LoRA-Eurostat-Nights-NUTS2-IT es un adaptador LoRA (PEFT) publicado por VillanovaAI sobre el modelo base `autogluon/chronos-2`, orientado a la prediccion de series temporales de pernoctaciones turisticas mensuales en las regiones NUTS2 de Italia. El adaptador se ha entrenado con el dataset `VillanovaAI/Eurostat-Tourism-Nights-NUTS2-IT-Monthly`, derivado de datos de Eurostat, y se distribuye en formato safetensors con licencia Apache 2.0.

El modelo no es un LLM generativo de texto, sino un modelo de forecasting de series temporales ajustado mediante LoRA para un dominio geografico y una variable concretos: las noches de alojamiento turistico desagregadas por region italiana. Su relevancia radica en que permite obtener predicciones especializadas sin reentrenar el modelo base completo, con un coste computacional minimo y un artefacto de pesos de tamano reducido (el repositorio ocupa 0.0 GB segun la metadata de Hugging Face).

La ficha se limita a los datos disponibles en la informacion proporcionada; muchos campos tecnicos del adaptador y del modelo base no estan documentados en la model card publica y se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre `autogluon/chronos-2` (modelo de series temporales); arquitectura del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (adaptador LoRA; el repositorio ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | autogluon/chronos-2 |
| Pipeline | time-series-forecasting |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Dataset de entrenamiento | VillanovaAI/Eurostat-Tourism-Nights-NUTS2-IT-Monthly |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado con la libreria PEFT, montado sobre el modelo base `autogluon/chronos-2`. Chronos-2 es un modelo de AutoGluon para forecasting de series temporales; la informacion proporcionada no detalla la arquitectura interna del base (tipo de transformer, mecanismo de tokenizacion de series, etc.), por lo que ese dato queda como no disponible.

El ajuste se ha realizado sobre el dataset `VillanovaAI/Eurostat-Tourism-Nights-NUTS2-IT-Monthly`, que contiene series mensuales de pernoctaciones turisticas en regiones NUTS2 de Italia procedentes de Eurostat. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset, el numero de pasos de entrenamiento, hiperparametros del LoRA (rank, alpha, modulos objetivo) ni sobre el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio uso de LoRA para especializacion de dominio.

## Capacidades

- Prediccion de series temporales univariadas o multivariadas de pernoctaciones turisticas mensuales en regiones NUTS2 de Italia.
- Forecasting de horizonte multiple sobre datos mensuales de Eurostat.
- Especializacion geografica y sectorial: el adaptador esta ajustado a un dominio concreto (turismo, Italia, NUTS2).
- Integracion con el ecosistema PEFT: el adaptador se carga sobre `autogluon/chronos-2` mediante la libreria `peft`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento (thinking), al tratarse de un modelo de series temporales.
- Capacidades multilingues: no aplica / no disponible.

## Casos de uso

- Planificacion turistica regional: el adaptador permite proyectar la demanda de pernoctaciones mensuales en regiones NUTS2 italianas, lo que ayuda a administraciones y operadores a dimensionar capacidad de alojamiento y campañas estacionales.
- Gestion de capacidad hotelera: cadenas y gestores de alojamiento pueden usar las predicciones por region para ajustar tarifas dinamicas y ocupacion prevista a medio plazo.
- Analisis economico y politicas publicas: investigadores y organismos publicos pueden emplear el modelo para estimar el impacto de politicas turisticas o de shocks externos sobre la actividad regional.
- Cuadros de mando de indicadores Eurostat: integracion del forecasting en pipelines de datos que alimentan dashboards con proyecciones de pernoctaciones por region.
- Deteccion temprana de anomalias: comparar las predicciones del modelo con los valores observados para identificar desviaciones significativas en regiones concretas.
- Evaluacion comparativa de modelos de forecasting: servir como referencia especializada para comparar el rendimiento de Chronos-2 base frente a la version ajustada con LoRA en el dominio turistico italiano.
- Prototipado rapido con coste reducido: al ser un adaptador LoRA ligero, permite desplegar forecasting especializado sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre Chronos-2, los requisitos dependen del modelo base y del rank del adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `peft` sobre `autogluon/chronos-2`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLMs y no aplican directamente a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Chronos-2-LoRA-Eurostat-Nights-NUTS2-IT | Adaptador LoRA sobre Chronos-2 (series temporales) | No disponible (adaptador; repo 0.0 GB) | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| autogluon/chronos-2 (modelo base) | Modelo de series temporales | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Chronos (versiones previas de Amazon) | Modelo de series temporales | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en pernoctaciones turisticas mensuales de regiones NUTS2 de Italia; su uso fuera de ese dominio o geografia no esta validado.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a shocks externos (pandemias, crisis economicas) en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de predicciones poco fiables fuera del rango temporal o geografico cubierto por el dataset de entrenamiento.
- Limitaciones de contexto o idioma: no aplica (modelo de series temporales); la longitud de contexto temporal no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es restringido (gated) y requiere aceptar condiciones en Hugging Face; ademas, deben respetarse las condiciones del modelo base `autogluon/chronos-2` y del dataset de Eurostat.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks ni metricas de error (MAE, MAPE, etc.), por lo que se recomienda validar el adaptador con datos propios antes de usarlo en produccion.
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar subidos o son extremadamente pequenos; conviene verificar la integridad del artefacto antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/Chronos-2-LoRA-Eurostat-Nights-NUTS2-IT
- Modelo base: https://huggingface.co/autogluon/chronos-2
- Dataset: https://huggingface.co/datasets/VillanovaAI/Eurostat-Tourism-Nights-NUTS2-IT-Monthly
- Eurostat (fuente de datos): https://ec.europa.eu/eurostat
