# robertwestover/medtrack-adherence-model

## Resumen

MedTrack Adherence Risk Model es un modelo de clasificacion tabular basado en regresion logistica, implementado con scikit-learn y distribuido en formato joblib. Lo desarrolla Robert Westover como un proyecto educativo sobre datos sinteticos y estima la probabilidad de que una prescripcion medica no sea adherente, es decir, que el paciente tome menos del 80% de las dosis indicadas. El fin es generar una puntuacion de riesgo orientativa a partir de seis variables demograficas y de comportamiento de adherencia.

No es una red neuronal ni un modelo de lenguaje: es un clasificador binario ligero, con una inferencia instantanea y un coste computacional minimo. Se entrena sobre el conjunto sintetico robertwestover/medtrack-synthetic-adherence y alcanza un ROC AUC de 0,92 y una exactitud aproximada del 89% en el conjunto de test retenido (25% de los registros).

Su interes residenciala en su valor como ejemplo completo y reproducible de un pipeline tabular de salud con licencia MIT: pesos pequenos, entrenamiento reproducible y variables interpretables. Hay que recalcar que el propio autor indica que el modelo se ha desarrollado con datos sinteticos y no debe usarse para uso clinico ni para asesoramiento medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn 1.x) |
| Parametros totales | no disponible (coeficientes de regresion logistica; numero exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (joblib; se puede serializar en float32/float64 segun sklearn) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (`adherence_model.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica clasica de scikit-learn entrenada sobre seis caracteristicas tabulares: `age`, `insured`, `uses_reminder_app`, `doses_per_day`, `refill_gap_days` y `meds_per_patient`. La model card indica el sentido de los coeficientes: mas dosis por dia, retrasos en las resurtidas y un mayor numero de medicamentos incrementan el riesgo, mientras que disponer de un seguro o usar una aplicacion de recordatorio lo reducen. No se describe ningun proceso de refinamiento por RLHF o DPO, ni tecnicas de regularizacion destacables.

El entrenamiento se ha realizado sobre el conjunto de datos sintetico MedTrack, que el autor publica por separado en Hugging Face y cuyo codigo de entrenamiento (`model.py`) esta disponible tanto en el repositorio del modelo como en el repositorio de GitHub. La particion de evaluacion reserva el 25% de los registros como test retenido. La metrica de evaluacion principal es el ROC AUC, y la model card incluye una comparacion frente a un bosque aleatorio (random forest), tambien evaluado en el mismo test.

## Capacidades

- Clasificacion binaria de riesgo de no adherencia a la medicacion (menos del 80% de dosis tomadas).
- Salida de probabilidad calibrada mediante `predict_proba`, mas alla de la etiqueta binaria.
- Procesamiento de variables tabulares mixtas, numericas y binarias, sin ingesta de texto ni imagenes.
- Inferencia extremadamente rapida dado el caracter lineal del modelo.
- Interpretabilidad directa de coeficientes, al ser un modelo lineal.
- No dispone de tool calling, function calling, capacidades de agente, modo thinking ni razonamiento multilingue.
- No soporta generacion de texto ni lenguaje natural en ninguna forma.

## Casos de uso

- Priorizacion de pacientes en programas de gestion de adherencia en un entorno de investigacion o simulacion: dado un conjunto de pacientes sinteticos, el modelo asigna un riesgo y permite ordenar la cola de intervenciones (llamadas, recordatorios) en funcion del score.
- Estimacion de impacto de tener seguro o usar una aplicacion de recordatorio: al ser un modelo lineal, los coeficientes permiten analizar como cambia la probabilidad con estas variables, util para estudios de simulacion de politicas en datos sinteticos.
- Prototipado rapido de un endpoint de scoring en un servicio ligero: el modelo cabe en memoria en pocos kilobytes y se despliega como una funcion Python o un endpoint FastAPI sin necesidad de GPU.
- Docencia y formacion en pipelines tabulares de salud: sirve como base reproducible para explicar particiones, metricas ROC AUC y comparacion con random forest.
- Generacion de datos de entrenamiento mas complejos: como referencia de feature engineering y umbrales para conjuntos sinteticos relacionados.
- Integracion en cuadernos de evaluacion comparativa de modelos lineales frente a no lineales en datos tabulares con clases balanceadas adecuadamente.
- Pruebas de reproducion de resultados del repositorio de GitHub, verificando los valores de ROC AUC y exactitud reportados sobre el test retenido.

## Benchmarks y rendimiento

| Modelo | ROC AUC (test retenido 25%) |
|---|---|
| Regresion logistica (este modelo) | 0,92 |
| Bosque aleatorio (comparado) | 0,91 |

Exactitud aproximada: 89% (sin desglose publicado por clase). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no aplica a un modelo tabular.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un clasificador lineal de seis caracteristicas; cabe en cualquier CPU moderna con menos de un megabyte de RAM para los pesos.
- No requiere GPU: incluso un entorno sin aceleracion funciona con latencias del orden de microsegundos por prediccion.
- Opciones de despliegue: `joblib.load` en Python con scikit-learn 1.x, o compartido mediante un endpoint HTTP/GRPC; compatible con ONNX si se exporta, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en cualquier caso, despreciables en terminos practicos.
- Tamano del repo en Hugging Face: 0,0 GB segun metadatos.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas | ROC AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedTrack Adherence Risk Model (este) | Regresion logistica (sklearn) | 6 tabulares | 0,92 | MIT | Hugging Face |
| Bosque aleatorio comparado en la model card | Bosque aleatorio (sklearn) | 6 tabulares | 0,91 | no disponible | no disponible |
| Otros modelos publicos de adherencia a la medicacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa solo incluye el bosque aleatorio mencionado en la model card del autor. No se dispone de referencias a modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: los patrones aprendidos pueden no corresponder a poblaciones reales y el modelo no debe usarse en contexto clinico.
- El autor indica expresamente que no es un modelo medico ni sirve para asesoramiento sanitario.
- Al ser un modelo lineal con seis variables, no captura interacciones complejas entre caracteristicas ni factores sociales, economicos o de contexto no incluidos.
- Riesgo de alucinacion: no aplica como tal, pero si se usa fuera de la distribucion de entrenamiento las probabilidades pueden ser poco fiables.
- Ubicuidad de sesgos: no se documentan analisis de sesgo por edad, genero u origen, y el umbral de adherencia (80% de dosis) es una definicion operativa concreta.
- Licencia MIT: permite uso comercial, pero el descargo del autor sobre datos sinteticos y caracter educativo es una advertencia importante para produccion.
- No hay idiomas soportados porque no procesa texto; cualquier texto debe traducirse a variables numericas de antemano.
- El conjunto de datos y el modelo se publicaron el 1 de enero de 2027 con 0 descargas, por lo que su validacion por la comunidad es todavia nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robertwestover/medtrack-adherence-model
- Conjunto de datos sintetico MedTrack: https://huggingface.co/datasets/robertwestover/medtrack-synthetic-adherence
- Codigo en GitHub: https://github.com/robertwestover/medtrack
- Perfil de GitHub del autor: https://github.com/robertwestover
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/robert-westover-4a91b945a
