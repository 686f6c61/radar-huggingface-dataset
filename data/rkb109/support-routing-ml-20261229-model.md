# RKB109/support-routing-ml-20261229-model

## Resumen

El modelo `RKB109/support-routing-ml-20261229-model` es un clasificador de texto de pequeno tamano desarrollado por el usuario RKB109, pensado como linea base transparente y reproducible para el enrutamiento de tickets de soporte. No es un modelo de lenguaje generativo ni emplea un LLM alojado: combina pesos de token por etiqueta con recuperacion de evidencia ponderada por IDF, y expone explicitamente su confianza para decidir cuando derivar los casos inciertos.

La propuesta responde a una necesidad operativa concreta: los equipos de soporte necesitan modelos de enrutamiento auditables que indiquen su nivel de certeza y escalen los casos dudosos, algo dificil de obtener con clasificadores opacos. Al publicarse con licencia MIT, dataset sintetico enlazado y codigo de entrenamiento en un repositorio de GitHub, el modelo esta orientado a prototipado de arquitectura, ejemplos de evaluacion en CI y comparaciones locales de lineas base.

Se trata de un prototipo experimental con datos sinteticos y una evaluacion muy limitada (4 ejemplos retenidos), por lo que su uso en produccion no esta respaldado por la informacion disponible. No se han publicado especificaciones sobre arquitectura de red, parametros totales, longitud de contexto ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (combinacion de pesos de token por etiqueta con recuperacion de evidencia ponderada por IDF; no se especifica si es red neuronal, lineal o hibrida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card indica que los tickets sinteticos no cubren todos los idiomas) |
| Licencia | MIT |
| Formato de pesos | no disponible (la model card menciona un formato JSON propio del modelo) |

## Arquitectura y entrenamiento

El modelo combina dos componentes: pesos de token por etiqueta para la clasificacion y recuperacion de evidencia ponderada por IDF. La model card no detalla si los pesos se aprenden mediante un modelo lineal, regresion logistica, una red pequena o una combinacion, ni especifica la dimension del vocabulario ni el mecanismo exacto de extraccion de caracteristicas. El modelo se presenta como una implementacion propia bajo libreria `custom` y no llama a ningun LLM alojado.

El entrenamiento se realizo sobre el dataset sintetico `RKB109/support-routing-ml-20261229-dataset`, generado por el autor. No se indica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables, en principio, a este tipo de clasificador). La evaluacion se realizo sobre 4 ejemplos sinteticos retenidos, con una precision reportada de 1; las metricas previstas declaradas son classification_accuracy, automation_coverage y escalation_precision, pero solo se reporta la primera. El repositorio de GitHub enlazado incluye `train.py`, el split exacto del dataset, codigo de evaluacion y el formato JSON del modelo, lo que permite reproducir el flujo completo.

## Capacidades

- Clasificacion de texto (pipeline `text-classification`): etiquetado de tickets de soporte en categorias de enrutamiento.
- Clasificacion zero-shot (tag `zero-shot-classification`), segun la cobertura de tareas declarada por el autor.
- Similitud entre frases (tag `sentence-similarity`), declarada como tarea cubierta.
- Resumen (tag `summarization`), declarado como tarea cubierta.
- Exposicion de confianza para derivar casos inciertos a revision humana (objetivo central del modelo).
- No utiliza tool calling, no es un modelo conversacional y no se declaran capacidades de agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte en entornos de staging o laboratorio: el modelo asigna una categoria y una puntuacion de confianza; si el score cae por debajo de un umbral, el ticket se deriva manualmente. Es adecuado porque el autor expone la confianza como caracteristica de diseno.
- Pruebas de regresion en CI: el repositorio incluye `train.py` y codigo de evaluacion, por lo que se puede integrar en un pipeline de integracion continua como linea base de exactitud y cobertura de automatizacion.
- Comparativa de lineas base: sirve como referencia rapida frente a clasificadores supervisados o modelos zero-shot mas grandes, dado su caracter transparente y su enfasis en metricas de derivacion (escalation_precision).
- Experimentos educativos: el formato JSON propio y la ausencia de dependencias de LLM alojado facilitan su uso en cursos y talleres sobre evaluacion de modelos y calibration de confianza.
- Prototipado rapido de arquitecturas de enrutamiento con evidencia recuperada: permite validar el flujo token-weights mas IDF-retrieval antes de sustituirlo por un modelo mas potente.
- Generacion de ejemplos de evaluacion sinteticos: el dataset enlazado y las metricas previstas pueden reutilizarse para disenar baterias de pruebas en otros enrutadores.
- Simulacion de derivacion a agentes humanos: la combinacion de clasificacion y umbral de confianza permite ensayar politicas de escalado en entornos simulados, sin riesgo para usuarios reales.

## Benchmarks y rendimiento

| Benchmark | Valor | Conjunto de evaluacion |
|---|---|---|
| Accuracy | 1 | 4 ejemplos sinteticos retenidos |
| Automation coverage | no disponible | metrico previsto, sin valor reportado |
| Escalation precision | no disponible | metrico previsto, sin valor reportado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de clasificacion) en la informacion disponible. El unico dato numerico es una exactitud de 1 sobre 4 ejemplos, muestra demasiado pequena para ser concluyente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo no declara parametros; por su descripcion como prototipo pequeno y su formato JSON, es razonable esperar que quepa en CPU y en cualquier GPU consumer, pero no hay datos verificables).
- GPU recomendadas: no disponible. No se especifican requisitos de GPU.
- Cabe en GPU consumer: no confirmado, aunque por el tipo de implementacion (pesos de token por etiqueta e IDF) no se espera que necesite GPU dedicada.
- Opciones de despliegue: la libreria es `custom`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El despliegue se haria con el codigo del repositorio de GitHub del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RKB109/support-routing-ml-20261229-model | no disponible | no disponible | accuracy 1 en 4 ejemplos sinteticos | MIT | Hugging Face y GitHub del autor |
| Clasificadores zero-shot basados en modelos de lenguaje (familia de modelos Nli/zero-shot, p. ej. DeBERTa-MNLI) | no disponible en esta ficha | no disponible | no disponible | variable | Hugging Face |
| Modelos de enrutamiento de tickets supervisados (BERT/RoBERTa ajustados sobre datos reales) | no disponible en esta ficha | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos verificados de los modelos alternativos dentro de la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. La diferencia principal observable es que este modelo es un prototipo sintetico transparente, mientras las alternativas suelen requerir datasets reales y evaluaciones mas amplias.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos y muy pequenos; los tickets sinteticos no representan a toda la poblacion de usuarios ni a todos los idiomas.
- La evaluacion con 4 ejemplos retenidos no permite estimar generalizacion ni calibration real de la confianza.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero el modelo puede asignar etiquetas incorrectas con falsa confianza si los tickets se alejan de la distribucion sintetica de entrenamiento.
- No se declaran sesgos analizados; el autor advierte explicitamente de que los datos de produccion requieren consentimiento y analisis de sesgo.
- Restriccion de licencia: MIT, uso comercial permitido con atribucion, pero la advertencia del autor prohibe implicitamente el uso en decisiones consecuentes sin datos representativos, revision experta y evaluacion de grado produccion.
- El formato de pesos es propietario (JSON) y la libreria es `custom`; no hay soporte de herramientas estándar de inferencia como vLLM o llama.cpp.
- No hay informacion sobre longitudes maximas de entrada, tokenizacion ni manejo de entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/RKB109/support-routing-ml-20261229-model
- Dataset sintetico: https://huggingface.co/datasets/RKB109/support-routing-ml-20261229-dataset
- Repositorio GitHub del autor (train.py, split y evaluacion): mencionado en la model card, URL no disponible en la informacion proporcionada.
