# nokkela-ai/clef-flash

## Resumen

Clef-Flash es un modelo multimodal de 9.409.813.744 parametros (aproximadamente 9,4 mil millones) desarrollado originalmente por Cloudflare y redistribuido como fork independiente por nokkela-ai. Se post-entrena a partir de Qwen/Qwen3.5-9B, conservando su codificador de vision, y anade una cabeza de esquema conjunta que transforma un estado multimodal (texto, JSON, imagenes o video) en decisiones tipadas. A diferencia de los modelos generativos convencionales, no produce texto libre: devuelve un logit por cada opcion permitida de cada pregunta definida en un esquema, de modo que la salida es directamente estructurada y no requiere parseo.

El modelo resuelve el problema de la clasificacion y decision controlada en entornos de produccion, donde la generacion libre introduce variabilidad e impredecibilidad. Al emitir probabilidades calibradas por pregunta en un unico forward pass, facilita la integracion en pipelines deterministas y en sistemas de decision automatizados. La API es compatible con Jev y SystemOne, lo que permite servirlo mediante SGLang y exponer un endpoint `/v1/systemone`.

Es relevante ahora porque combina un backbone de ultima generacion (Qwen3.5) con un paradigma de salida tipada que evita alucinaciones en tareas de clasificacion, triaje y enrutamiento. La licencia Apache-2.0 y la disponibilidad de pesos en safetensors estandar facilitan su adopcion tanto en investigacion como en despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-9B con codificador de vision) mas cabeza de esquema conjunta (joint schema head) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sharded: `model-*.safetensors`, `joint_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B, un transformer denso con codificador de vision integrado, almacenado como safetensors fragmentados. Sobre las representaciones finales del backbone se anade una cabeza de esquema conjunta (`joint_head.safetensors`), un pequeno transformer que enruta la evidencia del estado hacia cada pregunta del esquema y puntua conjuntamente todas las opciones de todas las preguntas. La salida es un logit por opcion permitida; aplicando softmax por pregunta se obtienen probabilidades. El codigo de codificacion de registros, batching y carga (`joint_schema_model.py`) se distribuye junto con los pesos como codigo personalizado.

El post-entrenamiento se realiza sobre Qwen3.5-9B segun indica la model card, aunque no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal. La innovacion principal es el paradigma de salida: decision tipada en un solo forward pass sin generacion de texto libre ni parseo posterior.

## Capacidades

- Clasificacion y decision tipada: devuelve probabilidades por opcion para preguntas de tipo `choice`, `score` y `noul` (booleana) definidas en un esquema.
- Entrada multimodal: acepta estado en texto, JSON, imagenes (PIL) y video (arrays de frames).
- Salida estructurada sin parseo: un logit por opcion permitida, con softmax por pregunta para obtener probabilidades calibradas.
- Soporte de instrucciones por pregunta (`instructions`) y criterios (`criteria`) para guiar la decision.
- Compatibilidad con la API Jev/SystemOne mediante la funcion `systemone` y el endpoint `/v1/systemone`.
- Servicio mediante SGLang con imagen Docker especifica (`lmsysorg/sglang:dev-clef`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se especifican idiomas).

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del mensaje como estado y un esquema con preguntas como `department` (choice), `urgency` (score) y `outage` (noul), devolviendo probabilidades por opcion para enrutar automaticamente cada ticket al equipo adecuado.
- Clasificacion documental con imagenes: al aceptar imagenes, puede procesar facturas o formularios escaneados junto con metadatos JSON y decidir el estado del documento (por ejemplo, `paid`, `overdue`, `draft`) sin necesidad de OCR separado ni parseo de salida.
- Moderacion de contenido: define preguntas booleanas (`noul`) sobre el estado textual o visual para obtener la probabilidad de que el contenido infrinja una politica, con umbral ajustable segun la confianza devuelta.
- Enrutamiento en atencion al cliente: con la API SystemOne, el modelo decide la categoria y la urgencia de cada conversacion en un unico forward pass, integrandose en el backend de un chatbot para derivar al agente humano o al flujo automatizado correspondiente.
- Analisis de video para decisiones operativas: al aceptar arrays de frames, puede evaluar secuencias de video y responder preguntas tipadas sobre eventos o estados, util en monitorizacion o control de calidad.
- Extraccion de decisiones en pipelines de datos: dado un estado JSON y un esquema de preguntas, produce probabilidades por opcion que se pueden almacenar directamente en bases de datos o sistemas de reglas, sin necesidad de post-procesar texto generado.
- Evaluacion comparativa de decisiones: el leaderboard Decision Index permite contrastar el comportamiento del modelo en tareas de decision estandarizadas antes de desplegarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un leaderboard externo (Decision Index) y la etiqueta `eval-results`, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,4 mil millones de parametros en bf16 se estima un uso de aproximadamente 19 GB solo para pesos, mas memoria para activaciones y el codificador de vision.
- GPU recomendadas: la model card indica pruebas en una unica H200; SGLang documenta comandos de lanzamiento para H200, B200 y B300.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de pesos en bf16, una GPU de 24 GB queda muy justa y requeriria cuantizacion no documentada.
- Opciones de despliegue: SGLang (imagen `lmsysorg/sglang:dev-clef`), carga directa con `transformers` 5.10.2 y `torch` 2.11 mediante `load_release_model`, y API Jev/SystemOne en `/v1/systemone`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-Flash (nokkela-ai fork) | 9,4 B | no disponible | Decisiones tipadas multimodales | Apache-2.0 | Hugging Face |
| Cloudflare/clef-flash (original) | 9,4 B | no disponible | Decisiones tipadas multimodales | Apache-2.0 | Hugging Face |
| Cloudflare/clef (variante mayor) | no disponible | no disponible | Decisiones tipadas multimodales | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (backbone) | 9 B aprox. | no disponible | Texto generativo libre | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde a las preguntas definidas en el esquema, por lo que no sirve para tareas generativas abiertas.
- No se detallan sesgos conocidos ni la composicion del dataset de post-entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinacion: al emitir probabilidades calibradas, el riesgo se traslada a la calibracion; conviene validar umbrales de confianza antes de automatizar decisiones.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles no esta garantizado.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con estados largos.
- El fork es una copia independiente de Cloudflare/clef-flash; conviene verificar que los pesos y el codigo personalizado coinciden con el original.
- Requiere codigo personalizado (`joint_schema_model.py`) y versiones concretas de `torch` (2.11) y `transformers` (5.10.2), lo que puede complicar la integracion en entornos con otras dependencias.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/clef-flash
- Modelo original: https://huggingface.co/Cloudflare/clef-flash
- Variante mayor Clef: https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen3.5-9B
- Anuncio en el blog de Cloudflare: https://blog.cloudflare.com/clef-decision-models
- Leaderboard Decision Index: https://clef-evals.workers-ai-mle.workers.dev
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Cloudflare/clef#hw=h200&variant=flash&quant=bf16&strategy=balanced&nodes=single
