# RKB109/clinical-rag-safety-gateway-20261213-model

## Resumen

Clinical RAG Safety Gateway Baseline Model es un prototipo de modelo pequeno y transparente publicado por el usuario RKB109 en Hugging Face. No es un transformer entrenado con descenso de gradiente, sino un clasificador basado en pesos de tokens por etiqueta combinado con recuperacion de evidencia ponderada por IDF (frecuencia inversa de documento). Su proposito declarado es servir como linea base reproducible para demostrar una arquitectura de "puerta de seguridad" en asistentes clinicos: un componente que exige recuperacion de fuentes, atribucion de citas y abstencion explicita antes de que una respuesta llegue a los equipos asistenciales.

El modelo se presenta bajo la etiqueta de pipeline `question-answering`, aunque la model card tambien declara cobertura para similitud de frases, clasificacion de texto y resumen. Se distribuye con licencia MIT y no invoca ningun LLM alojado: toda la inferencia es local y determinista. La relevancia de esta ficha es acotada: se trata de un artefacto educativo y de prototipado, no de un modelo de produccion, y la propia model card lo restringe a datos sinteticos y a experimentation.

No se dispone de informacion sobre arquitectura neuronal, numero de parametros, longitud de contexto ni idiomas soportados. Cualquier uso mas alla de la demostracion de arquitectura, la integracion en CI o la comparacion local de lineas base queda fuera del alcance declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador con pesos de tokens por etiqueta mas recuperacion de evidencia ponderada por IDF; no es un transformer neuronal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | JSON (formato de modelo propio descrito en el repositorio GitHub enlazado) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card no corresponde a una red neuronal profunda. El modelo combina dos componentes: por un lado, pesos de tokens asociados a cada etiqueta, que actuan como un clasificador lineal disperso sobre representaciones de bolsa de palabras; por otro, un modulo de recuperacion de evidencia que pondera los documentos candidatos mediante IDF antes de seleccionar la respuesta. Esta combinacion permite trazar por que se emitio una etiqueta o una abjuracion, algo que la model card presenta como requisito para el dominio clinico.

El entrenamiento se realizo sobre un dataset sintetico enlazado en el propio repositorio (`RKB109/clinical-rag-safety-gateway-20261213-dataset`). No se especifican el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo etapas de RLHF o DPO; dado el tipo de modelo, esas etapas no aplicarian. La evaluacion reportada se hizo sobre 4 ejemplos sinteticos retenidos, con una exactitud de 1, y las metricas que el autor declara como objetivo son `retrieval_accuracy`, `abstention_coverage` y `citation_coverage`. El repositorio GitHub enlazado incluye `train.py`, el split exacto del dataset, el codigo de evaluacion y el formato JSON del modelo, lo que permite reproducir el pipeline completo.

## Capacidades

- Clasificacion de texto por etiquetas mediante pesos de tokens, orientada a la deteccion de consultas que requieren abjuracion.
- Recuperacion de evidencia con ponderacion IDF para fundamentar respuestas en documentos fuente.
- Atribucion de citas: el diseno incorpora `citation_coverage` como metrica objetivo, es decir, la proporcion de respuestas que llevan fuente asociada.
- Abjuracion explicita: el modelo puede declinar responder cuando la evidencia recuperada no supera el umbral, comportamiento central en el dominio clinico.
- Respuesta a preguntas extractiva sobre el contexto recuperado (pipeline `question-answering`).
- Similitud de frases, clasificacion de texto y resumen, segun la cobertura de tareas declarada en la model card.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento extendido, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de arquitectura de puerta de seguridad en RAG clinico: el modelo se usa como componente de referencia para validar que un pipeline exige recuperacion, cita y abjuracion antes de emitir una respuesta, sin depender de un LLM alojado.
- Integracion en CI y evaluacion automatizada: al ser determinista y de pesos JSON, permite fijar pruebas de regresion sobre `retrieval_accuracy`, `abstention_coverage` y `citation_coverage` en cada cambio del pipeline.
- Comparacion local de lineas base: sirve como suelo de rendimiento contra el que medir modelos mayores en tareas de clasificacion de consultas clinicas y decision de abjuracion.
- Docencia y experimentacion educativa: el repositorio incluye `train.py` y el split exacto, lo que facilita explicar de extremo a extremo como se construye un clasificador con recuperacion y atribucion.
- Filtro previo de consultas en un asistente clinico: dado un conjunto de etiquetas, el clasificador puede marcar consultas que solicitan diagnostico, tratamiento o consejo de emergencia para derivarlas fuera del sistema.
- Demostracion de trazabilidad ante revisores: al exponer los pesos por token y la evidencia recuperada, permite auditar por que una consulta concreta fue respondida o rechazada en una sesion de validacion con expertos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Exactitud | 1,0 | 4 ejemplos sinteticos retenidos |
| `retrieval_accuracy` | no reportado | no disponible |
| `abstention_coverage` | no reportado | no disponible |
| `citation_coverage` | no reportado | no disponible |

El unico resultado numerico publicado es una exactitud de 1 sobre 4 ejemplos sinteticos, una muestra demasiado pequena para extraer conclusiones de rendimiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no ser un transformer neuronal, la huella depende del tamano del vocabulario y del indice de evidencia, no de pesos en GPU.
- GPU recomendadas: no aplica; el modelo puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU, dado que la inferencia es local y determinista.
- Opciones de despliegue: al usar `library_name: custom` y pesos en JSON, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI; requiere el codigo de inferencia del repositorio GitHub enlazado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clinical RAG Safety Gateway Baseline (este modelo) | no disponible | no disponible | Clasificador con pesos de tokens e IDF | MIT | Hugging Face |
| Modelos de abjuracion en RAG clinico basados en transformers | no disponible | no disponible | Transformer encoder con clasificador de abjuracion | variable | no disponible |
| Guardrails de contenido para LLM (p. ej., clasificadores de seguridad) | no disponible | no disponible | Clasificadores supervisados sobre texto | variable | no disponible |

No se dispone de datos verificables sobre modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa se declara no disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos y en un volumen muy reducido; la exactitud de 1 sobre 4 ejemplos no es evidencia de generalizacion.
- No debe usarse para diagnostico, tratamiento ni consejo medico de emergencia, tal como advierte la propia model card.
- No debe emplearse en decisiones con consecuencias sin datos representativos, revision experta y evaluacion de nivel produccion.
- Riesgo de alucinacion no caracterizado: al combinar recuperacion y clasificacion, una recuperacion deficiente puede producir respuestas mal fundamentadas o citas incorrectas.
- Cobertura idiomatica desconocida; no se declaran idiomas soportados.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su integracion en pipelines complejos.
- Licencia MIT: permite uso comercial y modificacion, pero la responsabilidad sobre el uso recae en el integrador.
- Sin descargas ni likes en Hugging Face en el momento de la consulta, y sin actualizaciones desde su creacion; no hay senales de mantenimiento.
- El formato de pesos JSON y la libreria `custom` implican que el modelo no es portable a runtimes estandar sin adaptar el codigo de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RKB109/clinical-rag-safety-gateway-20261213-model
- Dataset: https://huggingface.co/datasets/RKB109/clinical-rag-safety-gateway-20261213-dataset
- Repositorio GitHub con `train.py`, split del dataset, codigo de evaluacion y formato JSON: no disponible en la informacion proporcionada (la model card lo menciona sin enlace explicito)
