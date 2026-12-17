# novetic/atlas-f1

## Resumen

Novetic Atlas f1 es una red neuronal ligera desarrollada por Novetic para el pronostico horario de alquiler de bicicletas compartidas. A diferencia de los modelos de lenguaje generativos, Atlas f1 es un modelo de series temporales especializado: recibe 168 conteos horarios previos (una semana completa) junto con la marca temporal objetivo y predice el numero de alquileres en la hora siguiente. No requiere datos meteorologicos futuros.

El modelo se distribuye en formato SafeTensors con un total de 9.407 parametros, lo que lo convierte en una pieza extremadamente compacta orientada a experimentacion de investigacion. Su arquitectura es una red feedforward con dos capas ocultas de 96 y 48 unidades, entrenada sobre 15.050 horas observadas del sistema Capital Bikeshare en Washington, DC (enero de 2011 a septiembre de 2012), con evaluacion en 2.168 horas de octubre a diciembre de 2012.

La relevancia de esta publicacion es metodologica: demuestra que una red de menos de 10.000 parametros supera ampliamente a la regresion Ridge y al baseline de "misma hora de la semana anterior" en error absoluto medio (27,49 alquileres frente a 41,76 y 72,79 respectivamente). No es un modelo de proposito general ni un LLM, y no puede cargarse con un pipeline estandar de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward (MLP) con capas ocultas de 96 y 48 unidades |
| Parametros totales | 9.407 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 168 horas de entrada (una semana de conteos horarios) mas la marca temporal objetivo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (model.safetensors) |

## Arquitectura y entrenamiento

Atlas f1 es un perceptron multicapa que toma como entrada exactamente 168 conteos horarios ordenados del mas antiguo al mas reciente, junto con caracteristicas de calendario derivadas de la hora objetivo (dia, hora, etc.). No utiliza atencion, ni mecanismos recurrentes, ni arquitectura transformer: es una red densa convencional. El modelo no necesita pronosticos meteorologicos futuros, lo que simplifica su despliegue en produccion.

El entrenamiento empleo 15.050 horas observadas del dataset de Capital Bikeshare en Washington, DC, entre el 8 de enero de 2011 y septiembre de 2012, incluyendo una particion interna de early stopping. La evaluacion se realizo sobre 2.168 horas de octubre a diciembre de 2012, usando en cada prediccion las observaciones reales hasta la hora anterior. Las horas de entrada faltantes se rellenaron con cero (lo que puede sesgar las estimaciones durante caidas del servicio) y las horas objetivo faltantes se excluyeron. La reproducibilidad se garantiza mediante un script (`model.py`) que verifica la huella del archivo original de UCI, reentrena, guarda los pesos y compara predicciones; se recomienda fijar dos hilos de OpenMP y OpenBLAS para replicar la configuracion de referencia.

## Capacidades

- Pronostico de series temporales: predice el numero de alquileres de bicicletas en la hora siguiente a partir de una semana de historial horario.
- Incorporacion de caracteristicas de calendario: utiliza la marca temporal objetivo (dia de la semana, hora, etc.) como entrada.
- Inferencia local sin dependencias de servicios externos: no requiere API ni clave; el cargador lee SafeTensors directamente.
- Ejecucion en CPU con requisitos minimos: al tener 9.407 parametros, la inferencia es practicamente instantanea en cualquier hardware.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente numerico y de un solo paso.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Prediccion operativa de demanda en sistemas de bicicletas compartidas: el modelo puede integrarse en el backend de un operador para estimar la demanda de la proxima hora por estacion o red, usando el historial de la ultima semana y la marca temporal actual.
- Planificacion de rebalanceo de flota: con la prediccion horaria, los operadores pueden decidir cuantas bicicletas y anclajes mover entre estaciones antes de picos de demanda, reduciendo estaciones vacias o saturadas.
- Experimentacion academica en series temporales: sirve como baseline reproducible para comparar metodos de forecasting (ARIMA, Ridge, LSTM, transformers temporales) sobre el dataset de UCI, con scripts de evaluacion incluidos.
- Validacion de pipelines de datos: al exigir exactamente 168 entradas horarias y una marca temporal, el modelo es util para probar la integridad de flujos ETL que alimentan sistemas de prediccion.
- Prototipado rapido en entornos con recursos limitados: por su tamano (menos de 10.000 parametros), puede desplegarse en microcontroladores, Raspberry Pi o funciones serverless sin GPU.
- Evaluacion de generalizacion entre ciudades: el script `evaluate.py` permite aplicar el modelo entrenado en Washington, DC, al dataset de Seul (sin reentrenamiento) para medir la transferencia entre dominios, con un error medio de 140,34 alquileres frente a 297,83 del baseline semanal.
- Demostracion educativa de forecasting con redes neuronales: la simplicidad de la arquitectura y la reproducibilidad completa lo hacen adecuado para cursos o talleres sobre prediccion de series temporales.

## Benchmarks y rendimiento

Evaluacion en Washington, DC (2.168 horas de octubre a diciembre de 2012):

| Metodo | MAE (alquileres) | RMSE |
|---|---:|---:|
| Atlas f1 (96 y 48 unidades ocultas) | 27,49 | 44,34 |
| Regresion Ridge | 41,76 | 63,68 |
| Misma hora de la semana anterior | 72,79 | 122,14 |

Evaluacion adicional en Seul (8.592 horas posteriores a la primera semana, incluyendo horas de cierre, sin datos de Seul en el entrenamiento):

| Metodo | MAE (alquileres) |
|---|---:|
| Atlas f1 | 140,34 |
| Misma hora de la semana anterior | 297,83 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los pesos ocupan unos pocos kilobytes (9.407 parametros en float32 rondarian los 38 KB).
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta (incluso integrada) sirve.
- Cabe en cualquier GPU consumer, incluida una Raspberry Pi o un microcontrolador con suficiente memoria.
- Opciones de despliegue: inferencia local con Python 3.12 y el script `model.py` incluido en el repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI, y un pipeline estandar de Transformers no puede cargar esta arquitectura. El cargador lee SafeTensors directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (DC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas f1 (Novetic) | 9.407 | 168 horas + marca temporal | 27,49 | Apache 2.0 | SafeTensors en Hugging Face |
| Regresion Ridge (baseline) | no disponible | 168 horas | 41,76 | no aplica | Implementacion propia |
| Baseline "misma hora semana anterior" | 0 (regla) | 168 horas | 72,79 | no aplica | Regla trivial |
| Modelos de forecasting genericos (ARIMA, LSTM, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos publicados de forecasting de alquiler de bicicletas en la informacion proporcionada.

## Limitaciones y advertencias

- Horizonte limitado: solo se ha probado el pronostico a una hora; no se ha evaluado la prediccion a plazos mayores.
- Generalizacion geografica limitada: entrenado en Washington, DC; al aplicarse a Seul el error asciende a 140,34 alquileres, mas de cinco veces el error en DC.
- Sesgo por datos faltantes: las horas de entrada ausentes se rellenan con cero, lo que puede infraestimar la demanda durante caidas del servicio.
- Dependencia del historial exacto: requiere exactamente 168 conteos horarios previos; entradas incompletas o mal alineadas degradan la prediccion.
- Sin datos meteorologicos: no incorpora clima futuro, lo que limita la precision en condiciones atipicas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe usarse para tareas linguisticas.
- Restricciones de licencia: el codigo y los pesos se distribuyen bajo Apache 2.0, pero los datasets originales de UCI mantienen sus propias licencias (CC BY 4.0); el repositorio no incluye datos crudos.
- Caveat de produccion: el modelo es una publicacion de investigacion (release 1.0); el autor recomienda verificar las condiciones locales antes de confiar en un pronostico.
- Sin cuantizacion documentada: no se han publicado variantes cuantizadas ni formatos alternativos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novetic/atlas-f1
- Notas de version: https://huggingface.co/novetic/atlas-f1/blob/main/RELEASE_NOTES.md
- Archivos y versiones: https://huggingface.co/novetic/atlas-f1/tree/main
- Dataset original de Washington, DC (UCI): https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip
- DOI del dataset de Washington, DC: https://doi.org/10.24432/C5W894
- Dataset de Seul (UCI): https://archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip
- DOI del dataset de Seul: https://doi.org/10.24432/C5F62R
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
