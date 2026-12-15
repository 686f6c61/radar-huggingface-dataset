# VibeHash/laya-content-safety-GGUF

## Resumen

laya-content-safety-GGUF es la version cuantizada en formato GGUF del modelo laya-content-safety, un clasificador de texto desarrollado por VibeHash que determina si un mensaje dirigido a un asistente de IA es seguro o inseguro/dañino segun el esquema de anotacion Aegis 2.0. El modelo devuelve una probabilidad para cada opcion en un unico pase hacia delante (forward pass), lo que lo convierte en un "decision model" en lugar de un generador de texto.

Se trata de un fine-tune del modelo base Laya de Convai Innovations (licencia Apache 2.0), con 421 millones de parametros totales. La version GGUF permite ejecutar el modelo en llama.cpp mediante el endpoint `/v1/systemone`, que evalua el prompt completo en un solo lote. El modelo esta pensado para moderacion de contenido y filtrado de seguridad en pipelines de asistentes conversacionales.

La relevancia actual radica en su enfoque de clasificacion directa con probabilidades por opcion, orientado a despliegues ligeros en CPU o GPU de consumo, aunque el propio autor advierte que las confidencias son sobreconfiadas y no debe usarse un umbral fijo de decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decision basado en Laya; transformer segun modelo base) |
| Parametros totales | 421.029.889 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el modelo original (768 para LEDGAR); llama.cpp procesa el texto completo |
| Tipos de cuantizacion | BF16, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Laya, un modelo base de Convai Innovations con licencia Apache 2.0. La model card no detalla la arquitectura interna del modelo original (tipo de transformer, atencion, etc.), pero si indica que se trata de un "decision model": en lugar de generar texto autoregresivamente, evalua el prompt completo en un unico forward pass y produce una distribucion de probabilidad sobre las opciones de respuesta definidas en la pregunta.

El entrenamiento se realizo sobre datos anotados segun el esquema Aegis 2.0, un conjunto de evaluacion de seguridad de contenido. La model card menciona que los datos de entrenamiento se detallan en el archivo `NOTICE` del repositorio. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el mecanismo de evaluacion por lotes completo: llama.cpp debe configurarse con un batch size suficiente para el prompt completo (`-b 4096 -ub 4096`), y el modelo responde a preguntas de tipo "choice" con instrucciones y criterios exactos definidos en `questions.json`. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` (build b13269) y la cuantizacion con `llama-quantize`.

## Capacidades

- Clasificacion de seguridad de contenido: determina si un mensaje a un asistente de IA es seguro o inseguro/dañino, devolviendo una probabilidad por cada opcion.
- Evaluacion en un unico forward pass: no genera texto, sino que produce una distribucion de probabilidad sobre las opciones de respuesta.
- Soporte de preguntas de tipo "choice" con instrucciones y criterios personalizables (segun el formato de `questions.json`).
- Integracion con llama.cpp mediante el endpoint `/v1/systemone` (build b13269 o posterior).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Extraccion de caracteristicas (tag `feature-extraction`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Moderacion de entrada en asistentes conversacionales: el modelo clasifica cada mensaje del usuario antes de pasarlo al LLM principal, permitiendo bloquear contenido inseguro o dañino segun el esquema Aegis 2.0 con una sola evaluacion por mensaje.
- Filtrado de prompts en pipelines de produccion: al ejecutarse en llama.cpp con cuantizacion Q8_0 (449 MB), puede desplegarse en CPU o GPU de consumo como primera capa de seguridad antes de invocar modelos mas grandes.
- Clasificacion por lotes de conversaciones historicas: el modelo evalua el prompt completo en un unico lote, lo que permite procesar grandes volumenes de mensajes almacenados para auditoria o analisis de seguridad retrospectivo.
- Sistemas de confianza y seguridad (trust & safety): integracion en flujos de revision donde se necesita una etiqueta binaria (seguro / inseguro o dañino) con probabilidad asociada para priorizar casos.
- Evaluacion de datasets de seguridad: uso como clasificador de referencia para comparar anotaciones humanas con las predicciones del modelo en conjuntos tipo Aegis 2.0.
- Despliegue en entornos con recursos limitados: la version Q8_0 de 449 MB permite ejecutar el clasificador en servidores sin GPU dedicada, manteniendo coherencia con el modelo original (298 de 300 respuestas identicas en la comparacion realizada por el autor).
- Filtrado previo en aplicaciones de chat multi-usuario: al evaluar el mensaje completo en un solo pase, se puede insertar como paso de validacion sincrono antes de la respuesta del asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una comparacion de fidelidad entre la version GGUF y el modelo original sobre los primeros 300 prompts de test de Aegis 2.0, ejecutada en CPU con `llama-server` frente a `laya.load`:

| Version | Respuestas identicas | Diferencia mediana de confianza | Diferencia maxima de confianza |
|---|---|---|---|
| BF16 | 299 de 300 | 0,0001 | 0,06 |
| Q8_0 | 298 de 300 | 0,0001 | 0,20 |

Las diferencias que cambian una respuesta se producen en textos con puntuaciones cercanas a un empate. Ademas, Laya trunca el texto a la longitud de entrenamiento (512 tokens, 768 para LEDGAR), mientras que llama.cpp lee el texto completo, por lo que pueden diferir en textos muy largos.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ocupa 844 MB en disco; Q8_0 ocupa 449 MB. La VRAM necesaria es aproximadamente el tamano del archivo mas el overhead de contexto (batch de hasta 4096 tokens).
- GPU recomendadas: no se especifican; el autor ejecuto la comparacion en CPU con `llama-server`.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer puede alojar la version Q8_0 (449 MB) o BF16 (844 MB).
- Opciones de despliegue: llama.cpp (`llama-server` con endpoint `/v1/systemone`, build b13269 o posterior). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El modelo evalua el prompt completo en un unico lote, por lo que la latencia depende del batch size configurado (`-b 4096 -ub 4096`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones con modelos alternativos en la informacion proporcionada. El modelo base Laya de Convai Innovations es la referencia directa, pero no se ofrecen metricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| laya-content-safety-GGUF | 421 M | 512 tokens (original) | Apache 2.0 | GGUF | Hugging Face |
| laya-content-safety (original) | 421 M | 512 tokens | Apache 2.0 | no disponible | Hugging Face |
| Laya (modelo base) | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Las confidencias del modelo son sobreconfiadas: el autor indica explicitamente que no se debe usar un umbral fijo de decision, ya que ningun corte alcanzo el 99% de acierto en prompts de validacion.
- La respuesta debe interpretarse como una etiqueta, no como una probabilidad calibrada.
- El modelo original trunca el texto a 512 tokens (768 para LEDGAR), mientras que llama.cpp procesa el texto completo, lo que puede generar discrepancias en textos muy largos.
- Las diferencias entre GGUF y el modelo original se concentran en textos con puntuaciones cercanas a un empate.
- No se documentan idiomas soportados; no se puede asumir cobertura multilingue.
- No se especifican sesgos conocidos ni riesgos de alucinacion en la informacion disponible (al ser un clasificador, el riesgo principal es la clasificacion erronea, no la generacion).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` para conocer los datos de entrenamiento y sus posibles restricciones.
- La pregunta debe formularse exactamente como la escribe `questions.json`: misma instruccion y mismas opciones en el mismo orden.
- Requiere llama.cpp build b13269 o posterior para el endpoint `/v1/systemone`.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/VibeHash/laya-content-safety-GGUF
- Modelo base: https://huggingface.co/VibeHash/laya-content-safety
- Modelo Laya (Convai Innovations): https://huggingface.co/convaiinnovations/laya
- llama.cpp: https://github.com/ggml-org/llama.cpp
