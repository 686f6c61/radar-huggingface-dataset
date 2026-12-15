# VibeHash/laya-clinc150-GGUF

## Resumen

`laya-clinc150-GGUF` es la version cuantizada en formato GGUF del modelo `VibeHash/laya-clinc150`, un clasificador de intenciones para asistentes de voz entrenado sobre el conjunto de datos CLINC150 (150 intenciones mas la opcion "none of these"). Lo publica el usuario VibeHash como derivado cuantizado del modelo base, que a su vez es un fine-tune de Laya, un modelo de Convai Innovations con licencia Apache 2.0. El modelo resuelve una tarea muy concreta: dado un texto de entrada, asignarle una de 151 etiquetas posibles con una probabilidad por opcion calculada en un unico forward pass.

Con 421 millones de parametros totales y un repositorio de 1,3 GB, el modelo esta pensado para inferencia local en CPU mediante llama.cpp, no para generacion de texto general. Su interes practico radica en que expone la clasificacion como una "decision model" servida por el endpoint `/v1/systemone` de llama.cpp (build b13269 o posterior), lo que permite integrar un enrutador de intenciones determinista y ligero en pipelines de asistentes conversacionales sin depender de un LLM generativo.

La relevancia actual es acotada pero clara: para equipos que despliegan asistentes de voz o chatbots con enrutado de intenciones, un clasificador de 421 M en GGUF Q8_0 (449 MB) se ejecuta en CPU con un consumo de memoria minimo y ofrece probabilidades calibradas con un umbral operativo documentado (0,9687) para derivar casos ambiguos a un humano o a un fallback.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion tipo decision model; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 421.029.889 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el modelo original (truncado a la longitud de entrenamiento); llama.cpp lee el texto completo, por lo que puede diferir en textos muy largos |
| Tipos de cuantizacion | BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en formato Hugging Face) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `laya-clinc150` ni de Laya. Se sabe que es un fine-tune de Laya (Convai Innovations, Apache 2.0) y que el modelo base tiene 421.029.889 parametros. El modelo no es generativo en el sentido habitual: funciona como un "decision model" que evalua un prompt completo en un unico batch y devuelve, para una pregunta de tipo `choice` con 151 opciones, una distribucion de probabilidades sobre todas ellas.

El entrenamiento se realizo sobre CLINC150, un conjunto de consultas de dominio abierto para asistentes de voz con 150 intenciones mas la clase "none of these". No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo cuantizado indica que la conversion a GGUF se hizo con `convert_hf_to_gguf.py` (build b13269) y la cuantizacion con `llama-quantize`, y que se verifico la equivalencia con el modelo original sobre las primeras 300 consultas de test de CLINC150.

## Capacidades

- Clasificacion de intenciones en 151 clases (150 intenciones de CLINC150 mas "none of these") en un unico forward pass.
- Devuelve una probabilidad por cada opcion, lo que permite aplicar umbrales de confianza y derivar casos ambiguos.
- Evaluacion del prompt completo en un solo batch, adecuada para textos de hasta 512 tokens (longitud de entrenamiento).
- Servido mediante el endpoint `/v1/systemone` de llama.cpp, con soporte de preguntas de tipo `choice`.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Enrutado de intenciones en asistentes de voz: el modelo clasifica la transcripcion del usuario en una de las 150 intenciones de CLINC150 y devuelve la probabilidad asociada; si esta por debajo del umbral 0,9687, la consulta se deriva a un humano o a un fallback. Es adecuado porque la tarea es exactamente la de CLINC150 y el modelo cabe en CPU.
- Clasificacion de tickets o consultas de soporte: se puede mapear el texto de entrada a una categoria predefinida (las 150 intenciones) para enrutar automaticamente hacia el equipo o flujo correspondiente, usando la probabilidad para decidir si requiere revision manual.
- Filtrado de consultas fuera de dominio: la clase "none of these" permite descartar peticiones que no encajan en ninguna de las 150 intenciones conocidas, algo util en front-ends de atencion al cliente.
- Prototipado local sin GPU: con Q8_0 (449 MB) y llama-server en CPU, un equipo de desarrollo puede probar un pipeline de clasificacion de intenciones sin infraestructura de GPU.
- Pre-clasificacion antes de un LLM generativo: usar el clasificador como primera etapa para decidir si una consulta merece invocar un modelo grande, reduciendo coste y latencia en consultas claramente encuadrables.
- Evaluacion y benchmarking de modelos de decision en llama.cpp: el modelo sirve como caso de prueba reproducible del endpoint `/v1/systemone` y del flujo de conversion a GGUF con verificacion frente al modelo original.
- Moderacion o triaje de mensajes en un chatbot: aplicar el umbral de confianza para separar mensajes claros de mensajes ambiguos que requieren atencion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo cuantizado solo reporta una verificacion de equivalencia frente al modelo original sobre las primeras 300 consultas de test de CLINC150:

| Comparacion | Coincidencia de respuesta | Diferencia de confianza (mediana) | Diferencia de confianza (maxima) |
|---|---|---|---|
| BF16 frente al original | 300 de 300 | 0,0002 | 0,04 |
| Q8_0 frente al original | 297 de 300 | 0,0003 | 0,09 |

Las discrepancias que cambian la respuesta se dan en textos que el modelo puntua cerca de un empate, y tambien pueden aparecer en textos muy largos porque Laya trunca a 512 tokens mientras que llama.cpp lee el texto completo.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente, ya que el modelo esta pensado para CPU; en GPU, BF16 ocupa 844 MB y Q8_0 ocupa 449 MB de pesos, mas el overhead de contexto y batch.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de memoria libre puede cargar Q8_0; no se requiere una GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: `llama-server` de llama.cpp (build b13269 o posterior) con el endpoint `/v1/systemone`; la model card muestra el comando `llama-server -hf VibeHash/laya-clinc150-GGUF:Q8_0 -c 4096 -b 4096 -ub 4096`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica que la verificacion se hizo en CPU con `llama-server`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `VibeHash/laya-clinc150` (sin cuantizar) y el modelo original Laya de Convai Innovations son las alternativas directas, pero no se han publicado cifras comparativas de benchmarks en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| laya-clinc150-GGUF (este) | 421 M | 512 tokens (entrenamiento) | Apache 2.0 | GGUF (BF16, Q8_0) | Cuantizado para llama.cpp |
| laya-clinc150 | 421 M | 512 tokens | Apache 2.0 | Hugging Face | Modelo base sin cuantizar |
| Laya (Convai Innovations) | no disponible | no disponible | Apache 2.0 | no disponible | Modelo original del que deriva el fine-tune |

## Limitaciones y advertencias

- Es un clasificador de intenciones, no un modelo generativo: no responde preguntas ni genera texto.
- La salida depende de que la pregunta se formule exactamente como en `questions.json`: misma instruccion y mismas 151 opciones en el mismo orden.
- El umbral de confianza (0,9687) no lo aplica llama.cpp; debe aplicarlo el codigo cliente, derivando a humano o fallback las respuestas por debajo.
- Laya trunca el texto a 512 tokens (768 en LEDGAR); llama.cpp lee el texto completo, por lo que puede haber diferencias en textos muy largos.
- En Q8_0 se observaron 3 discrepancias de respuesta sobre 300 consultas de test frente al modelo original, concentradas en textos con puntuaciones cercanas a un empate.
- No hay informacion sobre sesgos, idiomas soportados ni calidad fuera del dominio CLINC150.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en entradas fuera de distribucion; el umbral mitiga parcialmente este riesgo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo `NOTICE` del modelo base para conocer los datos de entrenamiento y sus condiciones.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-clinc150-GGUF
- Modelo base: https://huggingface.co/VibeHash/laya-clinc150
- Modelo original Laya (Convai Innovations): https://huggingface.co/convaiinnovations/laya
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
