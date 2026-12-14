# rocky250/PACE

## Resumen

PACE-SME es un clasificador tabular de riesgo de credito para pequenas y medianas empresas (SME), desarrollado por el usuario rocky250 y publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje ni una red neuronal profunda: es un artefacto de scikit-learn que combina dos componentes de gradient boosting (CatBoost y LightGBM, ambos sin ponderacion) mediante un esquema de simplex de probabilidad con validacion cruzada cruzada (cross-fitted) y calibracion isotonica. El problema que aborda es la prediccion del evento `target_missed_payment` (impago) sobre un conjunto de datos de SME de Bangladesh.

El artefacto incluye el modelo ajustado, un helper de inferencia (`pace_inference`), el esquema de caracteristicas (`feature_schema.json`), las dependencias de ejecucion y los activos de evaluacion agregados. Se entreno con 960 filas y se evaluo sobre un conjunto de test bloqueado de 240 filas, con un umbral de decision seleccionado en validacion de 0,22682374. El autor lo declara explicitamente como material de investigacion retrospectiva, no como sistema de alerta temprana prospectivo validado.

Su relevancia actual es limitada pero concreta: sirve como referencia reproducible de un pipeline de clasificacion calibrada en dominios tabulares de credito, con trazabilidad de umbral, calibracion y metricas agregadas. No debe confundirse con un modelo fundacional ni con un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Simplex de probabilidad de dos componentes con cross-fitting; componentes CatBoost_Unweighted y LightGBM_Unweighted |
| Parametros totales | no disponible (modelo de arboles, no aplica conteo de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular por fila, no secuencial) |
| Tipos de cuantizacion | no disponible (no se documentan tecnicas de cuantizacion) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | artefacto serializado con cloudpickle (dependiente de versiones exactas de `requirements.txt`) |

## Arquitectura y entrenamiento

La arquitectura es un simplex de probabilidad de dos componentes construido con cross-fitting: se combinan las salidas de dos clasificadores de gradient boosting (CatBoost sin ponderacion y LightGBM sin ponderacion) seleccionados a partir de resultados out-of-fold agrupados solo sobre el conjunto de desarrollo. La salida combinada se calibra con regresion isotonica y se umbraliza con un valor de 0,22682374 elegido en validacion. El modelo devuelve una puntuacion de clase positiva y una etiqueta binaria.

El entrenamiento uso 960 filas y se reservo un conjunto de test bloqueado de 240 filas. El estado actual del nested-CV figura como COMPLETED. No se detalla el numero de tokens (no aplica), la composicion del dataset ni si hubo tecnicas de refuerzo tipo RLHF/DPO (no aplica a este tipo de modelo). La innovacion tecnica destacable es el uso de cross-fitting para reducir el sesgo de seleccion de componentes y la calibracion isotonica posterior para que la puntuacion sea interpretable como probabilidad.

## Capacidades

- Clasificacion binaria tabular: devuelve una puntuacion de clase positiva y una etiqueta segun umbral.
- Clasificacion calibrada: la salida pasa por calibracion isotonica, lo que permite interpretar la puntuacion como probabilidad aproximada.
- Inferencia por registro individual mediante `predictor.predict(record)`, con validacion estricta del esquema de caracteristicas.
- Validacion de esquema: todas las columnas de `feature_schema.json` son obligatorias; las columnas extra se ignoran y las faltantes lanzan error.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No tiene modo thinking, vision ni audio.
- No genera texto: su unica salida es la puntuacion y la etiqueta de clasificacion.

## Casos de uso

- Investigacion academica en riesgo de credito SME: el modelo sirve como baseline reproducible para comparar tecnicas de calibracion y cross-fitting sobre el dataset de Bangladesh, gracias a que incluye metricas agregadas y graficos de ROC, precision-recall, calibracion y curvas de decision.
- Prototipado de scoring de impago en entornos controlados: un equipo de riesgo puede usar la puntuacion como senal de cribado preliminar para priorizar revision manual de expedientes, nunca como decision automatica.
- Evaluacion de pipelines de calibracion: el artefacto permite estudiar el efecto de la calibracion isotonica y del umbral seleccionado (0,22682374) sobre la sensibilidad y la capacidad operativa, usando los graficos de threshold-sensitivity y capacity incluidos.
- Docencia y formacion interna: sirve para ilustrar un flujo completo de clasificacion tabular con esquema de caracteristicas, helper de inferencia y activos de evaluacion en un caso de credito realista.
- Benchmarking de ensembles de boosting: al fijar CatBoost y LightGBM sin ponderacion, permite comparar frente a otras combinaciones o ponderaciones en experimentos de investigacion.
- Auditoria de reproducibilidad: el repositorio documenta dependencias exactas y serializacion con cloudpickle, lo que facilita replicar el entorno de inferencia en un sandbox aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas agregadas de validacion y test bloqueado estan en `performance/metrics.json` y las tablas comparativas en el mismo directorio, pero no se incluyen sus valores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de arboles con scikit-learn, la inferencia se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica; el artefacto no esta disenado para aceleracion por GPU.
- Cabe en GPU consumer: no aplica (no usa GPU).
- Opciones de despliegue: ejecucion directa con Python y scikit-learn segun `requirements.txt`, cargando el predictor con `load_predictor('.')`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del volumen de registros, y no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PACE-SME | Ensemble CatBoost + LightGBM con simplex y calibracion isotonica | no aplica | no aplica | MIT | Hugging Face (rocky250/PACE) |
| CatBoost solo | Gradient boosting | no aplica | no aplica | Apache 2.0 | Libreria publica |
| LightGBM solo | Gradient boosting | no aplica | no aplica | MIT | Libreria publica |
| XGBoost | Gradient boosting | no aplica | no aplica | Apache 2.0 | Libreria publica |

No se dispone de resultados de rendimiento comparativos entre PACE-SME y estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor prohibe representarlo como sistema de alerta temprana prospectivo validado, ya que la procedencia de los datos y el horizonte temporal de prediccion no estan plenamente verificados.
- No usar como base unica para aprobacion, denegacion, precios, reestructuracion u otras decisiones crediticias con consecuencias para el prestatario; requiere revision humana cualificada.
- No estima efectos causales de reestructuracion ni identifica la intervencion optima.
- Riesgo de sesgo: el dataset es de SME de Bangladesh y no se documenta su composicion demografica ni su representatividad; los sesgos del dataset se trasladan al modelo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la puntuacion puede ser erronea fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: no procesa texto ni lenguaje natural; no soporta multilinguismo.
- Restricciones de licencia: licencia MIT, pero la model card advierte que la licencia y los permisos de redistribucion del dataset deben verificarse antes de hacer publico el repositorio.
- Dependencia estricta de versiones: el artefacto se serializa con cloudpickle y depende de las versiones exactas de `requirements.txt`; cambios de version pueden romper la carga.
- Seguridad: no cargar archivos pickle de fuentes no confiables.
- No se incluyen datasets crudos, registros a nivel de fila ni predicciones de test a nivel de fila, lo que limita la auditoria externa.
- El umbral 0,22682374 esta fijado en validacion y puede no ser optimo para otras poblaciones o costes operativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rocky250/PACE
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
