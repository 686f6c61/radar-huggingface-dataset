# tt-hous/laya-typed-decisions-p150

## Resumen

laya-typed-decisions-p150 es un paquete de despliegue para hardware Tenstorrent que sirve el modelo convaiinnovations/laya-typed-decisions, un fine-tune de Laya construido sobre el encoder ModernBERT-large de Answer.AI. No es un modelo de generacion de texto: es un clasificador de 421 millones de parametros que responde preguntas tipadas (choice, score y noul) con probabilidades calibradas en un unico forward pass, sin decodificacion autoregresiva.

El modelo resuelve un problema concreto: tomar decisiones estructuradas y calibradas sobre un estado de entrada, en lugar de generar texto libre. Esto lo hace adecuado para flujos de observabilidad de trazas de agentes, atencion al cliente, procesamiento de facturas e incidentes de seguridad, que son los cuatro escenarios declarados por el autor. La salida incluye confianza calibrada, lo que permite umbrales operativos fiables.

Este paquete en concreto lo publica tt-hous y esta empaquetado con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) para ejecutarse en una o cuatro chips Tenstorrent Blackhole p150. Expone el servidor HTTP propio del modelo con la API `/v1/systemone` compatible con Jev, no una API de chat compatible con OpenAI. Su relevancia radica en ofrecer inferencia del modelo en aceleradores Tenstorrent con paridad casi exacta respecto a la referencia en CPU fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large): 28 capas, 1024 de hidden, activacion GeGLU, RoPE de doble theta, una capa de atencion global por cada tres; cabeza de decision de 2 capas con scorer de marcadores de opcion y cabeza de acto |
| Parametros totales | 421 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de estado; presupuesto de cabeza de 256 tokens |
| Tipos de cuantizacion | bf8w_hifi3_erf (perfil de precision del paquete en p150); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos descargados desde Hugging Face (convaiinnovations/laya-typed-decisions en revision e929ae5c); el paquete se distribuye como imagen Docker con manifiesto de tt-model-manager; no se especifica el formato de fichero de pesos |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Laya sobre el split de entrenamiento LocalLLaMA/typed-decisions, partiendo de ModernBERT-large. ModernBERT-large es un encoder transformer de 28 capas con 1024 dimensiones ocultas, activacion GeGLU y embeddings rotatorios de doble theta, con una capa de atencion global intercalada cada tres capas locales. Sobre ese encoder se anade una cabeza de decision de 2 capas que incorpora un scorer de marcadores de opcion y una cabeza de acto, con un presupuesto de 256 tokens para la cabeza.

El modelo no genera texto: en un unico forward pass responde preguntas tipadas de tipo noul, choice y score con probabilidades calibradas. El entrenamiento se realizo sobre el split de entrenamiento de LocalLLaMA/typed-decisions; la model card del paquete remite a la model card original para los detalles de entrenamiento y evaluacion, y no se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del paquete es de despliegue: compila kernels especificos para el chip (bf8w_hifi3_erf) y captura 37 trazas (176.8 MiB) antes de declararse listo, cubriendo lotes de 1, 2, 4, 5, 8, 10, 16, 32, 50 y 64 filas a 128, 256 y 512 tokens, y de 1, 2, 4, 5, 8, 10 y 16 filas a 1024 tokens, con un maximo de 16384 tokens con padding por forward.

## Capacidades

- Clasificacion y decision tipada: responde preguntas de tipo choice (eleccion entre opciones), score (puntuacion) y noul (respuesta nula o negativa) sobre un estado de entrada.
- Probabilidades calibradas: devuelve confianza calibrada por decision, con umbral configurable via `min_confidence`.
- Sin generacion de texto: una sola pasada hacia delante, sin decodificacion autoregresiva.
- Procesamiento por lotes: el endpoint `/v1/systemone/batch` acepta de 1 a 64 estados que comparten un mismo conjunto de preguntas.
- API propia del modelo: `POST /v1/systemone` y `POST /v1/systemone/batch`, con metadatos de uso (tokens de entrada, tokens de salida, tokens de estado, truncamiento) y cabeceras `X-Inference-Time-Ms`, `X-Laya-Device-Ms` y `X-Laya-Batch`.
- Integracion con agentes: el shim `shim/laya_tt_backend.py` instala un `TtBackend` sobre un Agent de la libreria pip `laya`, redirigiendo `agent.model.forward` al endpoint `/v1/forward` del servidor.
- Compatibilidad de clientes: los clientes existentes de `laya` y Jev funcionan cambiando la URL base.
- Pagina de demostracion en `/demo/` y endpoint de salud `GET /v1/health` con backend, precision, malla, buckets y comprobacion de sanidad de arranque.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Observabilidad de trazas de agentes: el modelo evalua trazas de ejecucion de agentes y emite decisiones tipadas con confianza calibrada, lo que permite marcar trazas anomalas o clasificar el resultado de cada paso sin generar texto. Su contexto de 1024 tokens encaja con trazas de agente de longitud moderada.
- Atencion al cliente: clasificacion de tickets y conversaciones en categorias tipadas (choice) y puntuacion de severidad o urgencia (score) con probabilidades calibradas, lo que permite enrutar casos por umbral de confianza en lugar de por heuristicas fragiles.
- Procesamiento de facturas: extraccion de decisiones estructuradas sobre documentos, como validacion de campos, eleccion de categoria contable o puntuacion de riesgo de la factura, aprovechando la cabeza de decision en una sola pasada.
- Incidentes de seguridad: clasificacion de alertas en tipos de incidente (choice) y puntuacion de gravedad (score), con la opcion noul para descartar falsos positivos; la calibracion permite fijar umbrales de escalado.
- Enrutado y triaje en pipelines de agentes: integracion como `TtBackend` en un Agent de `laya` para que las decisiones del agente se resuelvan en el acelerador Tenstorrent, reduciendo la dependencia de un LLM generativo para pasos de decision acotados.
- Procesamiento por lotes de decisiones: con el endpoint `/v1/systemone/batch` se pueden evaluar hasta 64 estados contra un mismo conjunto de preguntas, util para auditorias masivas de trazas, tickets o alertas.
- Servicio de clasificacion de texto general: con las mismas cabezas se obtienen resultados en AG News (4 etiquetas) y DAIR Emotion (6 etiquetas), lo que permite reutilizar el despliegue para clasificacion de noticias y emociones.

## Benchmarks y rendimiento

Evaluaciones de este paquete en una p150 con `max_len` 1024 y `head_max_len` 256, frente a la referencia de la model card de convaiinnovations/laya-typed-decisions:

| Evaluacion | Este paquete | Referencia | Items |
|---|---:|---:|---|
| LocalLLaMA/typed-decisions test, accuracy | 0.764 | 0.766 | 400 casos, 2.000 decisiones |
| typed-decisions, soft accuracy | 0.469 | 0.471 | 2.000 decisiones |
| typed-decisions, Brier | 0.062 | 0.062 | 2.000 decisiones |
| typed-decisions, ECE | 0.214 | 0.213 | 2.000 decisiones |
| typed-decisions, score MAE | 0.244 | 0.242 | 2.000 decisiones |
| AG News (4 etiquetas), accuracy | 0.953 | no disponible para este fine-tune | 400 decisiones |
| DAIR Emotion (6 etiquetas), accuracy | 0.595 | no disponible para este fine-tune | 400 decisiones |

Paridad frente a la referencia CPU fp32 del mismo checkpoint:

| Paridad | Este paquete | Items |
|---|---:|---|
| accuracy / soft accuracy / Brier / ECE / score MAE | 0.766 / 0.471 / 0.061 / 0.213 / 0.242 | 2.000 decisiones |
| Decisiones confiables (margen de referencia >= 0.10) que coinciden | 383 de 383 | corpus de paridad de 488 decisiones |

Rendimiento de servicio medido en el perfil p150x4 (build 2 de la imagen empaquetada): 12,7 / 16,1 / 23,8 / 68,5 ms para 1 / 5 / 10 / 50 preguntas, y de 309 a 936 preguntas por segundo en lote. Una sola pregunta es mas lenta en p150x4 que en una unica p150 (12,7 frente a 10,8 ms) por el sobrecoste de host de la malla.

## Requisitos de hardware

- Hardware obligatorio: chips Tenstorrent Blackhole p150 (un chip) o p150x4 (malla 1x4, paralelismo de datos sobre filas, sin fabric).
- No se ejecuta en GPU convencionales (A100, H100, RTX 4090) ni se documenta un perfil de inferencia en CPU para produccion; la referencia CPU fp32 se usa solo para paridad.
- VRAM: no aplica; el modelo corre en memoria del acelerador Tenstorrent. El repositorio ocupa 0,9 GB y los pesos se descargan aparte en la cache de Hugging Face.
- Despliegue: `tt serve tt-hous/laya-typed-decisions` con la CLI de Tenstorrent (`uv tool install tenstorrent`), o `tt-model serve tt-hous/laya-typed-decisions`. Requiere Docker.
- El primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Perfil p150: precision bf8w_hifi3_erf, 37 trazas capturadas (176.8 MiB), maximo de 16384 tokens con padding por forward.
- Perfil p150x4: malla 1x4, paralelismo de datos sobre filas; de 309 a 936 preguntas por segundo en lote y 12,7 ms para una sola pregunta.
- Latencia y throughput en p150: no se publican cifras de latencia por peticion en la informacion disponible, solo los datos de evaluacion.
- Opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI: no disponibles; el paquete expone el servidor HTTP propio del modelo en el puerto 20000 (o el siguiente libre).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Hardware |
|---|---|---|---|---|---|
| laya-typed-decisions-p150 (este paquete) | 421 M | 1024 tokens de estado + 256 de cabeza | Decision tipada calibrada (choice, score, noul) | Apache 2.0 | Tenstorrent p150 / p150x4 |
| convaiinnovations/laya-typed-decisions | 421 M | 1024 tokens de estado + 256 de cabeza | Decision tipada calibrada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| answerdotai/ModernBERT-large | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Encoder de texto general (clasificacion, retrieval) | no disponible en la informacion proporcionada | GPU y CPU convencionales |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde preguntas tipadas con probabilidades.
- La API no es compatible con OpenAI: los formatos de peticion y respuesta son propios del modelo, lo que exige adaptar los clientes.
- Contexto limitado a 1024 tokens de estado y 256 tokens de cabeza; los estados mas largos se truncan y el servidor informa de ello en `usage.truncated` y `usage.truncated_questions`.
- Calibracion moderada: ECE de 0.214 y Brier de 0.062 en el conjunto de evaluacion; la confianza no es perfectamente fiable y conviene validar umbrales en el dominio de produccion.
- Rendimiento en tareas generales limitado: 0.595 de accuracy en DAIR Emotion (6 etiquetas), lo que sugiere cautela fuera de los dominios de entrenamiento.
- Dependencia de hardware propietario: requiere chips Tenstorrent Blackhole p150 o p150x4 y Docker; no hay perfil documentado para GPU convencionales.
- Primer arranque lento por compilacion de kernels (varios minutos).
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de decisiones erroneas con alta confianza; se recomienda combinar con umbrales y revision humana en casos criticos.
- Licencia Apache 2.0, que permite uso comercial; el paquete incluye pesos descargados de un modelo base cuya licencia no se detalla en la informacion proporcionada, por lo que conviene verificar la cadena de licencias antes de un despliegue comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/tt-hous/laya-typed-decisions-p150
- Modelo original: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Modelo base del fine-tune: https://huggingface.co/answerdotai/ModernBERT-large
- Revision de pesos servida: e929ae5cf69bc34259cd2f95c9e91145b818b1f0
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Dataset de entrenamiento (split LocalLLaMA/typed-decisions): no disponible como enlace en la informacion proporcionada
