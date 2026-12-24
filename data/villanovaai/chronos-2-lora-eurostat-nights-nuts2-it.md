# VillanovaAI/Chronos-2-LoRA-Eurostat-Nights-NUTS2-IT

## Resumen

Chronos-2-LoRA-Eurostat-Nights-NUTS2-IT es un adaptador LoRA (PEFT) desarrollado por VillanovaAI sobre el modelo base autogluon/chronos-2, orientado a la prediccion de series temporales de pernoctaciones turisticas mensuales en las regiones NUTS 2 de Italia. El adaptador se ha ajustado con el conjunto de datos VillanovaAI/Eurostat-Tourism-Nights-NUTS2-IT-Monthly, derivado de estadisticas de Eurostat, y se distribuye como pesos safetensors compatibles con la libreria peft.

La pieza relevante es que Chronos-2 es un modelo de series temporales de AutoGluon, y este adaptador lo especializa en un dominio concreto (turismo regional italiano) sin necesidad de reentrenar el modelo completo, lo que reduce costes de computo y permite reutilizar la representacion general de series temporales aprendida por el modelo base. El repositorio tiene un tamano de 0.0 GB en disco, coherente con un adaptador de bajo rango, y su acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Por su naturaleza, es un artefacto de nicho: muy pocas descargas (2) y ningun like en el momento de la consulta, creado el 15 de diciembre de 2026 y actualizado el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base autogluon/chronos-2 (modelo de series temporales) |
| Parametros totales | No disponible (el modelo base no declara cifra en la informacion proporcionada; el adaptador LoRA no publica rango ni numero de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors del adaptador) |
| Idiomas soportados | No disponible (tarea numerica de series temporales; no aplica idioma natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre el modelo base autogluon/chronos-2, un modelo de pronostico de series temporales de AutoGluon. Chronos-2 no es un transformer de lenguaje generico, sino un modelo especializado en predecir valores futuros a partir de contextos de series temporales; el adaptador LoRA congela los pesos del modelo base y anade matrices de bajo rango entrenadas para el dominio de pernoctaciones turisticas mensuales en regiones NUTS 2 de Italia.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o ventanas de entrenamiento, la composicion exacta del dataset (mas alla de su origen en Eurostat y su granularidad mensual por region NUTS 2 italiana), ni sobre si se aplico tecnicas de RLHF o DPO (en principio no aplican a un modelo de forecasting). Tampoco se describe ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal. El unico dato tecnico verificable es el uso de PEFT y safetensors, y la relacion con el dataset VillanovaAI/Eurostat-Tourism-Nights-NUTS2-IT-Monthly.

## Capacidades

- Pronostico de series temporales univariantes o multivariantes de pernoctaciones turisticas mensuales en regiones NUTS 2 de Italia.
- Especializacion por dominio mediante adaptador LoRA sobre un modelo base de forecasting.
- Compatibilidad con el ecosistema PEFT/Transformers para cargar el adaptador junto al modelo base.
- Capacidad de prediccion de horizontes temporales (la longitud concreta no esta publicada).
- No es un modelo de lenguaje: no genera texto, no ejecuta tool calling, no tiene modo de razonamiento ni soporte de agentes.
- No declara capacidades multilingues, de vision ni de audio.

## Casos de uso

- Planificacion hotelera regional: el modelo puede pronosticar la demanda mensual de pernoctaciones por region NUTS 2 italiana, util para ajustar tarifas y ocupacion con antelacion gracias al ajuste especifico sobre datos de Eurostat.
- Analisis de estacionalidad turistica: al estar entrenado sobre series mensuales, permite detectar patrones estacionales y picos de demanda en territorios concretos para politicas de capacidad.
- Apoyo a decisiones de inversion en infraestructura turistica: proporciona proyecciones cuantitativas a medio plazo que alimentan modelos de negocio de alojamiento.
- Cuadros de mando de administraciones publicas: integrable en pipelines que consuman series de Eurostat y generen previsiones actualizadas para boletines de coyuntura.
- Investigacion economica regional: util como linea base ajustada frente a metodos estadisticos clasicos para series de turismo en Italia.
- Alertas tempranas de caida de demanda: el pronostico puede compararse con datos observados para detectar desviaciones y activar alertas en sistemas de monitorizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador LoRA sobre chronos-2, el consumo dependera del tamano del modelo base, que no se detalla.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: debe cargarse el modelo base autogluon/chronos-2 y aplicar el adaptador mediante peft/Transformers. No se mencionan soportes especificos como vLLM, llama.cpp, Ollama o TGI (no aplicables o no indicados para este tipo de modelo de forecasting).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VillanovaAI/Chronos-2-LoRA-Eurostat-Nights-NUTS2-IT | Adaptador LoRA sobre Chronos-2 (forecasting) | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| autogluon/chronos-2 | Modelo base de series temporales | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Chronos (versiones previas de AutoGluon) | Modelo de series temporales | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Metodos estadisticos clasicos (ARIMA/ETS) | Modelos estadisticos de forecasting | No aplica | No aplica | No aplica | Implementaciones abiertas (statsmodels, etc.) |

La comparacion cuantitativa de rendimiento no esta disponible porque el repositorio no publica metricas.

## Limitaciones y advertencias

- El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar su uso automatizado.
- Es un adaptador especifico para un dataset muy concreto (pernoctaciones turisticas mensuales en NUTS 2 de Italia); extrapolarlo a otros paises, sectores o granularidades puede degradar la calidad del pronostico.
- Riesgo de sobreajuste al dominio y al periodo cubierto por el dataset de Eurostat, especialmente con tan pocos indicios de validacion externa (2 descargas).
- No se publican metricas de error (MAE, RMSE, MAPE) ni validaciones, por lo que no es posible evaluar su precision frente al modelo base sin experimentacion propia.
- Licencia Apache 2.0 permite uso comercial, pero al depender de un modelo base (autogluon/chronos-2) conviene revisar la licencia del modelo base antes de produccion.
- No es un modelo de lenguaje: no debe usarse para tareas de texto, agentes o razonamiento.
- Advertencia de gobernanza: el nombre del autor y la ausencia de documentacion detallada recomiendan tratar el artefacto con cautela en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VillanovaAI/Chronos-2-LoRA-Eurostat-Nights-NUTS2-IT
- Modelo base: https://huggingface.co/autogluon/chronos-2
- Dataset de entrenamiento: https://huggingface.co/datasets/VillanovaAI/Eurostat-Tourism-Nights-NUTS2-IT-Monthly
