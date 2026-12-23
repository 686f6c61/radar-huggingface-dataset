# r0wdrunner/noxchai-flash-e4b-v2-mtp

## Resumen

NoxchAI-Flash-E4B v2.1 es un borrador especulativo (speculative drafter) de tipo Multi-Token Prediction (MTP) de 4 capas, con 23,17 millones de parametros, desarrollado por el usuario r0wdrunner sobre el modelo base google/gemma-4-E4B-it-assistant. Su funcion no es generar texto de forma autonoma, sino acelerar la decodificacion del modelo objetivo r0wdrunner/noxchai-flash-e4b-v2 proponiendo varios tokens por paso, que el modelo objetivo valida en una sola pasada de verificacion.

El modelo se entrena de extremo a extremo con autocontextualizacion acoplada al KV en dos pasos (concatenacion de la embedding del token y el estado oculto previo, estados KV compartidos y un rollout de segundo paso mediante post_projection) sobre 18.622 trayectorias on-policy de traduccion al checheno. Emplea un lm_head exacto de 48.000 tokens con use_ordered_embeddings = false, lo que corrige un fallo de divisibilidad de centroides de 2048 en vocabularios de 48K.

Su relevancia actual radica en que reduce el coste de inferencia de modelos grandes en escenarios de baja latencia: los resultados de validacion publicados por el autor muestran un aumento del acierto Top-1 del 23,71 % al 60,84 % en el paso 1 y del 22,15 % al 57,0 % en el paso 2 autocontextualizado. Se distribuye bajo licencia Apache 2.0 y con pesos en safetensors, con un tamano de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas con Multi-Token Prediction (MTP), acoplamiento KV y autocontextualizacion en dos pasos |
| Parametros totales | 23.172.612 (23,17 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, 27,55 MB); safetensors en el repositorio |
| Idiomas soportados | Checheno (ce), ingles (en), aleman (de), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de 4 capas disenado para decodificacion especulativa con prediccion multi-token. En lugar de predecir un unico token siguiente, genera propuestas para dos pasos consecutivos, que el modelo objetivo verifica en paralelo. La innovacion principal es el acoplamiento KV exacto entre pasos: la entrada del segundo paso combina la embedding del token propuesto con el estado oculto del paso anterior ([E(x_t), h_{t-1}]), reutiliza los estados KV compartidos (shared_kv_states) y aplica un rollout de segundo paso mediante post_projection. Esto permite que el segundo token propuesto se condicione sobre el primero sin recalcular el contexto completo.

El entrenamiento se realizo de extremo a extremo sobre 18.622 trayectorias on-policy generadas por el modelo objetivo NoxchAI-Flash-E4B v2.1 en tareas de traduccion al checheno. El lm_head es exacto sobre un vocabulario de 48.000 tokens, con use_ordered_embeddings = false para evitar el fallo de divisibilidad de centroides de 2048 herado del modelo base. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Prediccion multi-token (MTP) de dos pasos para decodificacion especulativa.
- Generacion de borradores de tokens para el modelo objetivo r0wdrunner/noxchai-flash-e4b-v2.
- Autocontextualizacion acoplada al KV entre pasos de prediccion.
- Soporte de traduccion al checheno como dominio principal de entrenamiento.
- Compatibilidad con los idiomas del modelo base: checheno, ingles, aleman y ruso.
- No dispone de capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido, al ser un drafter auxiliar y no un modelo generativo completo.
- No se ha documentado soporte de function calling ni de razonamiento multi-paso autonomo.

## Casos de uso

- Aceleracion de inferencia en traduccion al checheno: el drafter propone dos tokens por paso y el modelo objetivo los verifica, reduciendo el numero de pasadas del modelo grande en produccion de traduccion checheno-ingles, checheno-ruso y checheno-aleman.
- Servicios de baja latencia con modelos Gemma-4-E4B: integrar el drafter en un servidor de inferencia (por ejemplo, con un motor compatible con decodificacion especulativa) para reducir el tiempo por token en aplicaciones conversacionales.
- Despliegue en entornos con recursos limitados: con 23,17 M de parametros y 27,55 MB en Q8_0, el drafter puede ejecutarse en CPU o en GPU de gama baja junto al modelo objetivo, sin aumentar significativamente el consumo de memoria.
- Pipelines de generacion por lotes: en tareas de traduccion masiva, el ahorro por token se multiplica, reduciendo el coste computacional total del modelo objetivo.
- Evaluacion de tecnicas de decodificacion especulativa: el modelo sirve como referencia reproducible para investigar acoplamiento KV y autocontextualizacion en MTP, dado que el autor publica metricas de validacion por paso.
- Prototipado de asistentes multilingues en contextos de bajos recursos linguisticos: combinado con el modelo objetivo, permite ofrecer respuestas en checheno con latencia reducida en aplicaciones de atencion al ciudadano o documentacion.
- Integracion en entornos de investigacion sobre Gemma 4: el drafter es compatible con el ecosistema gemma4_assistant y puede usarse para experimentar con decodificacion especulativa sobre variantes de Gemma 4.

## Benchmarks y rendimiento

| Metrica | Valor anterior | Valor con NoxchAI-Flash-E4B v2.1 |
|---|---|---|
| Acierto Top-1 en paso 1 (validacion) | 23,71 % | 60,84 % |
| Acierto Top-3 en paso 1 (validacion) | 77,37 % | No disponible |
| Acierto Top-1 en paso 2 autocontextualizado | 22,15 % | 57,0 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 0,1 GB en Q8_0 (27,55 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el cuello de botella es el modelo objetivo, no el drafter.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp y formatos GGUF para el drafter; motores de inferencia compatibles con decodificacion especulativa que acepten un drafter separado para el modelo objetivo. No se documentan integraciones especificas con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo publica tasas de acierto de validacion, no mediciones de velocidad en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rol |
|---|---|---|---|---|
| NoxchAI-Flash-E4B v2.1 (este modelo) | 23,17 M | No disponible | Apache 2.0 | Drafter MTP de 4 capas para Gemma-4-E4B |
| google/gemma-4-E4B-it-assistant | No disponible | No disponible | Apache 2.0 (segun modelo base) | Modelo base asistente sobre el que se construye |
| r0wdrunner/noxchai-flash-e4b-v2 | No disponible | No disponible | No disponible | Modelo objetivo que consume las propuestas del drafter |

No se dispone de datos suficientes en la informacion proporcionada para comparar el rendimiento frente a otros drafters especulativos (por ejemplo, borradores EAGLE o Medusa), por lo que esa comparativa se considera no disponible.

## Limitaciones y advertencias

- El modelo es un drafter auxiliar: no genera texto de forma autonoma ni debe usarse como modelo conversacional independiente.
- Su entrenamiento se limita a 18.622 trayectorias de traduccion al checheno, por lo que su tasa de acierto fuera de ese dominio (otros idiomas o tareas) no esta documentada y previsiblemente sera menor.
- Las metricas de acierto publicadas son de validacion sobre el conjunto de entrenamiento; no hay evaluacion en produccion ni en dominios externos.
- Riesgo de alucinacion: al proponer tokens sin verificacion propia, cualquier token erroneo debe ser descartado por el modelo objetivo; un mal acoplamiento con el modelo objetivo degradaria la velocidad en lugar de mejorarla.
- La longitud de contexto no esta documentada, lo que impide garantizar su comportamiento en secuencias largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it-assistant debe verificarse por separado para confirmar que sus terminos son compatibles con el uso previsto.
- El modelo tiene 0 likes y 118 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documentan sesgos conocidos especificos; al heredar el vocabulario y el dominio del modelo base, puede reflejar los sesgos de este.

## Enlaces

- Hugging Face: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v2-mtp
- Modelo objetivo: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v2
- Modelo base: google/gemma-4-E4B-it-assistant (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
