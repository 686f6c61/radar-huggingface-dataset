# NigrumHodo/horizon-buho-guard

## Resumen

Horizon-Buho Guard es un clasificador de deteccion de prompt injection derivado de Horizon-Labs/prompt-injection-guard-base, un modelo de la familia mmBERT-base publicado bajo licencia Apache-2.0. El autor, NigrumHodo, lo ha adaptado y exportado a ONNX en precision FP32 para integrarlo en Buho, el asistente virtual de Bienestar Universitario de la Universidad Nacional de Colombia (Sede Bogota). Su funcion no es generar texto, sino clasificar entradas de usuario y detectar intentos de manipulacion del prompt del sistema.

El modelo resuelve un problema de seguridad concreto en despliegues de asistentes conversacionales: filtrar peticiones maliciosas antes de que lleguen al modelo generativo. Al estar exportado a ONNX y disenado para ejecutarse en CPU con ONNX Runtime, ofrece una latencia baja y un coste de infraestructura minimo, lo que lo hace adecuado como capa de preprocesado en pipelines de atencion automatizada.

La relevancia actual del modelo es acotada: se trata de un artefacto de nicho, con 53 descargas y sin likes en el momento de la consulta, orientado a un caso de uso institucional especifico. Su interes tecnico radica en el formato de despliegue (ONNX FP32 con umbral calibrado) y en la adaptacion bilingue espanol-ingles sobre una base mmBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-base (transformer encoder, clasificacion de secuencias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportacion FP32 en ONNX; otras cuantizaciones no disponibles |
| Idiomas soportados | espanol, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_fp32.onnx); tokenizer.json, tokenizer_config.json, config.json |

## Arquitectura y entrenamiento

El modelo se basa en mmBERT-base, un encoder de la familia BERT orientado a clasificacion de texto. La adaptacion de Horizon-Buho Guard consiste en una exportacion a ONNX en FP32 del checkpoint prompt-injection-guard-base, acompanada de los ficheros de tokenizacion y configuracion necesarios para su ejecucion con ONNX Runtime. El repositorio incluye un fichero buho_guard_meta.json con el umbral de decision calibrado en 0,90 y la opcion normalize_shouts activada, lo que sugiere un preprocesado que normaliza texto en mayusculas antes de la clasificacion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si la adaptacion incluyo fine-tuning adicional sobre datos de Buho o si se limita a la exportacion del modelo base. El hash SHA-256 del fichero ONNX se proporciona en la model card para verificacion de integridad.

## Capacidades

- Clasificacion binaria de prompt injection: distingue entre entradas legitimas e intentos de manipulacion del prompt del sistema.
- Deteccion bilingue en espanol e ingles, segun los idiomas declarados en la model card.
- Normalizacion de texto en mayusculas mediante la opcion normalize_shouts.
- Umbral de decision calibrado y ajustable (0,90 por defecto) para controlar el equilibrio entre falsos positivos y falsos negativos.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No genera texto, no soporta tool calling ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo en asistentes universitarios: Buho lo emplea para inspeccionar cada mensaje del estudiante antes de enviarlo al modelo generativo, bloqueando intentos de manipulacion del prompt del sistema.
- Pasarela de seguridad en atencion al cliente: se puede intercalar como microservicio ONNX entre el front-end conversacional y el LLM, con un umbral de 0,90 que reduce falsos positivos en consultas legitimas.
- Moderacion de entradas en formularios publicos: clasificar comentarios o solicitudes enviadas a traves de APIs antes de procesarlas con modelos generativos.
- Proteccion de agentes con acceso a herramientas: detectar instrucciones maliciosas que intenten forzar al agente a ejecutar acciones no autorizadas.
- Cumplimiento y auditoria: registrar las clasificaciones del modelo como evidencia de controles de seguridad en sistemas expuestos a usuarios externos.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime, encaja en infraestructura sin GPU, como servidores institucionales o contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el fichero buho_guard_meta.json contiene metricas de evaluacion, pero no se incluyen sus valores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no necesarias; el despliegue previsto es en CPU.
- Compatibilidad con GPU de consumo: no relevante para el caso de uso previsto.
- Opciones de despliegue: ONNX Runtime (CPU), con posibilidad de servir mediante un microservicio propio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El tamano del repositorio (1,3 GB) incluye el fichero ONNX FP32 y los ficheros de tokenizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Horizon-Buho Guard | no disponible (mmBERT-base) | no disponible | es, en | Apache-2.0 | ONNX FP32 |
| Horizon-Labs/prompt-injection-guard-base | no disponible (mmBERT-base) | no disponible | no disponible | Apache-2.0 | safetensors (presumiblemente) |
| Clasificadores de prompt injection genericos | no disponible | no disponible | habitualmente en | variable | variable |

La comparacion se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no puede sustituir al LLM en la conversacion, solo complementarlo como filtro.
- El umbral de 0,90 es una calibracion especifica del autor; puede requerir ajuste segun el dominio de despliegue.
- No se han publicado metricas de evaluacion en la informacion disponible, por lo que no es posible verificar su tasa de falsos positivos y falsos negativos.
- Solo cubre espanol e ingles; entradas en otros idiomas pueden clasificarse de forma poco fiable.
- Riesgo de alucinacion no aplica en sentido estricto, pero si existe riesgo de clasificaciones erroneas sobre entradas ambiguas o adversariales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de un checkpoint de terceros (Horizon-Labs) cuya model card conviene revisar.
- El modelo esta orientado a un caso de uso institucional concreto (Buho); su generalizacion a otros dominios no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/NigrumHodo/horizon-buho-guard
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
