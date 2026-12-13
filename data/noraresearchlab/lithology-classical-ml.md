# NoraResearchLab/lithology-classical-ml

## Resumen

`lithology-classical-ml` es un conjunto de modelos de aprendizaje automatico clasico (Random Forest, XGBoost y LightGBM) desarrollado por Nora Research Lab para la identificacion automatica de secuencias litologicas a partir de registros de pozo (well logs). El problema que aborda es la clasificacion punto a punto de litologias en funcion de medidas petrofisicas como gamma ray, densidad, porosidad neutronica, factor fotoelectrico, sonico, resistividad y caliper, seguida de una segmentacion por espesor minimo que convierte las predicciones en intervalos geologicamente plausibles.

A diferencia de los modelos de lenguaje, este repositorio no contiene una red neuronal ni pesos en formato safetensors o GGUF, sino artefactos serializados con `joblib` que se cargan mediante scikit-learn. El repositorio ocupa 1,6 GB e incluye tres modelos entrenados sobre un dataset de 400 pozos y evaluados sobre un benchmark independiente de 66 pozos.

Su relevancia radica en que establece una linea base solida y reproducible para una tarea de geociencia aplicada, con evaluacion tanto a nivel de muestra de profundidad como a nivel de secuencia, lo que permite comparar futuros enfoques neuronales contra referencias clasicas bien documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de ensemble clasicos: Random Forest, XGBoost y LightGBM |
| Parametros totales | No disponible (no se reporta numero de arboles ni de hojas por modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular por muestra de profundidad; la secuencialidad se modela post-hoc por segmentacion) |
| Tipos de cuantizacion | No disponible (artefactos `joblib`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (documentacion y etiquetas) |
| Licencia | MIT |
| Formato de pesos | `joblib` (Random Forest, XGBoost, LightGBM) mas JSON de parametros |
| Libreria | scikit-learn |
| Pipeline | tabular-classification |
| Tamano del repositorio | 1,6 GB |
| Features de entrada | GR, RHOB, NPHI, PEF, DT, log10(RT), CALI e indicadores de ausencia por medida |
| Dataset de entrenamiento | NoraResearchLab/Lithology-Training-Dataset (400 pozos) |
| Benchmark de evaluacion | NoraResearchLab/lithology-sequence-benchmark (66 pozos) |

## Arquitectura y entrenamiento

El repositorio no emplea una arquitectura de aprendizaje profundo. Contiene tres clasificadores de ensemble de arboles de decision entrenados sobre caracteristicas tabulares derivadas de registros de pozo. Cada muestra de profundidad se representa mediante siete medidas petrofisicas (GR, RHOB, NPHI, PEF, DT, log10(RT) y CALI) mas indicadores binarios de ausencia para cada medida, lo que permite al modelo distinguir entre un valor medido y una respuesta no disponible. Los artefactos se guardan como ficheros `joblib` acompanados de ficheros JSON con los hiperparametros de cada modelo.

El entrenamiento se realizo sobre el dataset de 400 pozos de Nora Research Lab, y la evaluacion se llevo a cabo sobre un benchmark independiente de 66 pozos no vistos durante el entrenamiento. La innovacion metodologica no esta en la arquitectura sino en el flujo de evaluacion: las predicciones punto a punto se convierten en intervalos geologicos mediante una restriccion de espesor minimo, lo que reduce el intercambio rapido e irreal de clases, y despues se evaluan tanto a nivel de muestra de profundidad (accuracy, macro F1, macro F1 confiado) como a nivel de secuencia (similitud de secuencia). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion de litologia punto a punto a partir de registros de pozo, con siete features petrofisicas y sus indicadores de ausencia.
- Segmentacion de secuencias litologicas mediante restricciones de espesor minimo, generando intervalos geologicamente coherentes.
- Manejo explicito de valores ausentes gracias a los indicadores de missingness incluidos como features.
- Evaluacion a nivel de profundidad y a nivel de secuencia, con metricas especificas para cada granularidad.
- Tres implementaciones alternativas (Random Forest, XGBoost, LightGBM) que permiten comparar sesgos inductivos y costes computacionales.
- Inferencia tabular ligera, sin requisitos de GPU ni de frameworks de deep learning.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un modelo estrictamente tabular de clasificacion supervisada.

## Casos de uso

- Interpretacion automatizada de registros de pozo en exploracion: el modelo clasifica cada muestra de profundidad en una litologia a partir de GR, RHOB, NPHI, PEF, DT, resistividad y caliper, sirviendo como primera pasada para el geologo antes de la revision manual.
- Pre-relleno de columnas litologicas en bases de datos de subsuelo: al aplicar segmentacion por espesor minimo, se obtienen intervalos listos para importar en software de interpretacion, reduciendo el trabajo repetitivo de digitalizacion.
- Control de calidad de registros: los indicadores de ausencia y la comparacion entre las predicciones de los tres modelos permiten detectar tramos con respuestas anomalas o medidas faltantes que requieren revision.
- Linea base para proyectos de aprendizaje profundo: cualquier modelo neuronal de secuencias (LSTM, transformers sobre logs) puede compararse contra estas metricas publicadas de macro F1 y similitud de secuencia sobre el mismo benchmark de 66 pozos.
- Investigacion en geociencia reproducible: la licencia MIT y los datasets publicos permiten replicar el flujo completo y extenderlo con nuevas features o nuevos pozos sin restricciones legales.
- Despliegue en entornos con recursos limitados: al ser inferencia tabular con `joblib` y scikit-learn, puede ejecutarse en CPU en estaciones de trabajo de campo o en contenedores ligeros sin GPU.
- Formacion y docencia: el flujo punto a punto, segmentacion y evaluacion secuencial es un ejemplo didactico completo de como adaptar un clasificador tabular a un problema inherentemente secuencial.

## Benchmarks y rendimiento

Evaluacion sobre el benchmark independiente de 66 pozos:

| Modelo | Pozos | Depth accuracy | Depth macro F1 | Confident macro F1 | Sequence similarity | CV macro F1 |
|---|---:|---:|---:|---:|---:|---:|
| Random Forest | 66 | 0,7914 | 0,6279 | 0,5900 | 0,5927 | 0,7599 |
| XGBoost | 66 | 0,7271 | 0,5757 | 0,5293 | 0,5173 | 0,7571 |
| LightGBM | 66 | 0,6936 | 0,5321 | 0,4834 | 0,4818 | 0,7266 |

Random Forest obtiene el mejor resultado en todas las metricas reportadas, con una precision a nivel de profundidad del 79,14 % y una similitud de secuencia de 0,5927. XGBoost y LightGBM quedan por debajo en el benchmark independiente pese a tener valores de validacion cruzada cercanos (0,7571 y 0,7266 de macro F1), lo que sugiere una menor generalizacion a pozos no vistos en esos dos modelos.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU con scikit-learn y los artefactos `joblib`.
- GPU recomendadas: ninguna. No se requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 1,6 GB en disco, pero cada modelo individual puede cargarse por separado en memoria RAM convencional.
- Opciones de despliegue: scripts de Python con scikit-learn y `joblib`, servicios REST ligeros (FastAPI, Flask) o integracion en pipelines de procesamiento por lotes.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de muestras de profundidad y del tamano de los ensembles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lithology-classical-ml (Random Forest) | Ensemble de arboles tabular | No disponible | No aplica | MIT | Hugging Face |
| lithology-classical-ml (XGBoost) | Gradient boosting tabular | No disponible | No aplica | MIT | Hugging Face |
| lithology-classical-ml (LightGBM) | Gradient boosting tabular | No disponible | No aplica | MIT | Hugging Face |

No se dispone en la informacion proporcionada de modelos de terceros comparables para la misma tarea de clasificacion litologica sobre registros de pozo, por lo que la comparativa externa se indica como no disponible. La comparacion interna entre los tres ensembles del repositorio se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- El modelo es especifico del dominio y de la distribucion de datos de entrenamiento (400 pozos de Nora Research Lab); su generalizacion a otras cuencas, operadores o protocolos de adquisicion no esta garantizada.
- Depende de la disponibilidad de las siete medidas petrofisicas; aunque los indicadores de ausencia mitigan el problema, una cobertura incompleta degrada la calidad de la prediccion.
- La evaluacion se limita a 66 pozos del benchmark independiente, un tamano de muestra moderado que puede producir intervalos de confianza amplios en las metricas.
- La clasificacion punto a punto puede generar transiciones irreales si no se aplica la segmentacion por espesor minimo; el pipeline completo debe usarse para obtener secuencias geologicamente validas.
- Riesgo de alucinacion en sentido estricto no aplica, pero si existe riesgo de predicciones erroneas con alta confianza en litologias poco representadas en el entrenamiento.
- No se documentan analisis de sesgo por cuenca, litologia o calidad de registro; conviene validar localmente antes de uso en produccion.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero no se ofrece garantia alguna sobre la idoneidad de las predicciones para decisiones geologicas.
- No es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones, por lo que no debe evaluarse con criterios de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoraResearchLab/lithology-classical-ml
- Dataset de entrenamiento: https://huggingface.co/datasets/NoraResearchLab/Lithology-Training-Dataset
- Benchmark independiente: https://huggingface.co/datasets/NoraResearchLab/lithology-sequence-benchmark
- Organizacion en Hugging Face: https://huggingface.co/NoraResearchLab
- GitHub de Nora Research Lab: https://github.com/Nora-Research-Lab
- LinkedIn: https://www.linkedin.com/company/nora-research-lab
- X: https://x.com/noraresearchlab
- Sitio web: https://noraresearchlab.site
