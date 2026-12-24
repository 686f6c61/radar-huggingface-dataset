# nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std

## Resumen

Qwen4-35B-A3B-B-Line-int4-std es una cuantizacion en 4 bits del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por nxtlvltech. Se trata de una copia en formato estandar (AutoRound/GPTQ) de otra cuantizacion previa del mismo autor (B-Line) que solo cargaba en su propio motor. El objetivo es ofrecer exactamente los mismos pesos de expertos en int4 bit a bit, pero en un formato que puedan leer otros motores de inferencia.

El modelo base emplea una arquitectura Mixture of Experts (MoE) con 40 capas, 256 expertos enrutados por capa y 28.920.654.483 parametros de pesos completos, ademas de una torre de vision. La cuantizacion aplica int4 simetrico con grupo 128 a los expertos enrutados, mientras que las proyecciones de atencion, Gated DeltaNet, expertos compartidos, router, mezcladores de hyper-connection, torre de vision, embeddings y lm_head quedan en BF16. La tabla de embedding por capa (engram) de 20,5B parametros tambien se conserva en BF16 original, lo que explica un repositorio de aproximadamente 66 GB.

Es relevante ahora porque permite evaluar el modelo cuantizado fuera del ecosistema propietario de B-Line. Solo se ha probado en una nightly de vLLM con soporte de Qwen4MoeForConditionalGeneration aplicado manualmente, en 3 GPU con pipeline parallel 3, con carga en 208 segundos y contexto de 64K. El estado de soporte por parte de otros motores es limitado y esta documentado de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (imagen-texto) con 40 capas, 256 expertos enrutados por capa, Gated DeltaNet, hyper-connection mixers, torre de vision y capa MTP |
| Parametros totales | 28.920.654.483 segun metadatos del Hub (repo de ~66 GB; la tabla engram de 20,5B en BF16 representa unos 41 GB) |
| Parametros activos | No disponible de forma explicita en la informacion; la denominacion A3B sugiere aproximadamente 3B activos |
| Longitud de contexto | 64K en la prueba de vLLM documentada (maximo nativo no disponible) |
| Tipos de cuantizacion | Int4 simetrico, grupo 128, AutoRound para expertos enrutados; BF16 para el resto de modulos (excepto el MTP en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; expertos enrutados en layout AutoGPTQ (qweight int32, qzeros, scales fp16); bloque alternativo con quantization_config GPTQ puro en alt/config-gptq.quantization_config.json (no probado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture of Experts con 40 capas y 256 expertos enrutados por capa, complementado con un modulo de expertos compartidos, un router y proyecciones Gated DeltaNet y hyper-connection mixers. La cuantizacion solo se aplica a los expertos enrutados (gate/up/down) mediante AutoRound con int4 simetrico y grupo 128, realizando 200 pasos de tuning sobre 296 muestras de 2048 tokens (256 para ajuste y 40 reservadas como validacion). Los pesos expertos dequantizados coinciden con los originales BF16 con aproximadamente un 11 % de error relativo, coherente con una cuantizacion int4 grupo 128 sin rotacion. La tabla engram por capa (20,5B parametros) y el resto de modulos se mantienen en BF16 original.

No hay informacion sobre el entrenamiento original del modelo base Qwen4-35B-A3B (tokens, composicion de dataset, uso de RLHF o DPO) en la documentacion disponible. La copia estandar no introduce capas MTP cuantizadas en int4 (a diferencia de B-Line) y la capa MTP queda en BF16 con expertos separados. Los ficheros de tokenizador, chat template y procesador son los originales de Qwen sin cambios.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes combinado con texto, incluyendo entrada de imagenes mediante torre de vision.
- Tool calling y function calling: en la prueba documentada, 6 de 6 tareas de agente generaron tool calls correctos.
- Uso como agente multi-paso: compatible con flujos de varios turnos (verificado en 6 tareas agente).
- Capacidad de razonamiento con presupuesto limite: el banco de pruebas usa un reasoning budget de 6144 tokens.
- Capa MTP (multi-token prediction) presente pero en BF16 y no utilizada en las pruebas realizadas.
- Multilingue: no disponible (no se documentan idiomas soportados).
- Modo thinking: no disponible la informacion explicita; el banco de pruebas aplica un limite de razonamiento.

## Casos de uso

- Atencion al cliente con imagenes: el modelo acepta entradas image-text-to-text, por lo que puede atender consultas que incluyan capturas o fotos del producto, con un contexto de 64K para conversaciones multi-turno extensas. Apropiado porque la cuantizacion int4 reduce el coste de inferencia manteniendo capacidades multimodales.

- Agentes automatizados con tool calling: las 6 tareas de agente documentadas obtuvieron tool calls correctos. Se puede integrar en pipelines de agentes que consulten APIs o ejecuten acciones estructuradas. Nota operativa: conviene lanzar vLLM con --exclude-tools-when-tool-choice-none cuando los clientes envien tool_choice: "none".

- Analisis de documentos e imagenes escaneadas: combinacion de vision y lenguaje para extraer informacion de imagenes con contexto largo, integrable en pipelines de procesamiento documental.

- Despliegue con restricciones de VRAM: al mantener los expertos en int4 y cargar la tabla engram en RAM del host, el modelo puede ejecutarse en 3 GPU con 6,8 GiB de pesos en la ultima etapa del pipeline parallel, abaratando el hardware frente al modelo BF16.

- Prototipado de investigacion en cuantizacion: el repo incluye manifiesto de calibracion y documentos de trazabilidad (calibration-manifest.json), lo que facilita reproducir o comparar errores de cuantizacion contra B-Line y contra el modelo original.

- Evaluaciones comparativas de motores: el modelo se ha probado con vLLM nightly y kernel Marlin MoE, sirviendo de caso de prueba para medir compatibilidad de motores con arquitecturas Qwen4 MoE cuantizadas. Apropiado para equipos que desarrollan kernels o integraciones.

- Servicio de inferencia de bajo coste por peticion en entornos con vLLM: la cuantizacion reduce el peso en disco a unos 61-66 GiB, con carga documentada de 208 segundos en 3 GPU; util en escenarios de sirvicion de varias peticiones concurrentes sobre modelos cuantizados.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Banco de preguntas propio (105 items) | 86 correctas (81,9 %) y 83 correctas (79,0 %) en dos ejecuciones el mismo dia | Greedy, reasoning budget 6.144 tokens, vLLM nightly con PR #71659 aplicado, 3 GPU, pipeline parallel 3 |
| Tareas de tool calling (agentes) | 6 de 6 con tool call correcto | Greedy, con tool_choice activo |
| Tool calling con tool_choice: "none" | Fallo 2 de 2 con flags por defecto; exito 2 de 2 con --exclude-tools-when-tool-choice-none | vLLM flags por defecto vs opcion habilitada; el chat template no se modifica |
| Prompts cortos (8) | 8 de 8 respuestas coherentes; 5 de 8 comparten al menos 40 caracteres iniciales con B-Line; una respuesta derivo a texto raro antes de centrarse | Greedy, 128 tokens; comparacion no exacta con B-Line |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras de la model card de B-Line corresponden a otro banco de pruebas y no son directamente comparables.

## Requisitos de hardware

- VRAM de inferencia: los expertos enrutados int4 y el resto de modulos BF16 ocupan, segun la documentacion, aproximadamente 6,8 GiB de pesos en la ultima etapa del pipeline con 3 GPU. El repo pesa unos 66 GB en disco y antes de la carga completa requiere unos 61 GiB, de los cuales unos 41 GB corresponden a la tabla engram BF16 que los motores guardan en RAM del host.
- RAM del host: importante; la tabla engram de 20,5B parametros en BF16 requiere espacio en memoria del sistema. La model card indica que en la prueba con vLLM no se midio la RAM del host.
- GPU recomendadas: probado con NVIDIA en 3 GPU con pipeline parallel 3 (modelo de GPU no especificado). No hay datos para A100, H100 o RTX 4090.
- Computo en Intel XPU: no probado; vLLM devolvio "CUDA and ROCm only" para esta arquitectura cuando se consulto el 4 de diciembre de 2026.
- Encaje en GPU consumer: no hay datos publicados; el peso completo (61 GiB + 41 GB en RAM del host) hace improbable el encaje en una unica GPU consumer.
- Motores de despliegue probados: vLLM nightly 0.35.0rc1.dev200+g708fea576 con la entrada de arquitectura Qwen4MoeForConditionalGeneration del PR #71659, y opcion --exclude-tools-when-tool-choice-none para tool_choice "none". SGLang, Transformers y vLLM XPU no probados.
- Latencia y throughput: no disponibles. Si se documenta el tiempo de carga: 208 segundos (9 de diciembre de 2026), con kernel Marlin MoE y sin decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-B-Line-int4-std (este) | MoE multimodal cuantizado int4 | 28,9B totales (approx. 3B activos por nombre A3B) | 64K (prueba vLLM) | 81,9 %/79,0 % en banco propio de 105 items; 6/6 tool calls; no hay MMLU/HumanEval | Apache 2.0 | Hugging Face |
| nxtlvltech/Qwen4-35B-A3B-B-Line-int4 | MoE multimodal cuantizado int4 en formato B-Line | 28,9B totales | No disponible | Mismo error de cuantizacion en expertos; resultados de su motor (97,1 % en su propio banco, distinto del de este repo) | Apache 2.0 (segun model card) | Solo motor B-Line |
| Qwen/Qwen4-35B-A3B | MoE multimodal BF16 original | 28,9B totales | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de terceros no esta disponible en la informacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la documentacion no menciona analisis de sesgos ni composicion detallada del dataset de calibracion.
- Riesgo de alucinacion: no cuantificado. En 8 prompts cortos se observo una respuesta que derivo a texto raro antes de volver a la tarea (prompt 3). Las respuestas no son identicas a B-Line y pueden diferir en los primeros caracteres por diferencias de kernels y de tratamiento de la tabla engram.
- Contexto e idiomas: la longitud de contexto verificada es 64K en la prueba de vLLM; el maximo nativo no esta documentado. Idiomas soportados no disponibles.
- Licencia: Apache 2.0, con link a LICENSE en el repo. No se documentan restricciones adicionales de uso comercial; conviene revisar el fichero LICENSE completo antes de desplegar.
- Produccion: el modelo solo se ha probado en una nightly de vLLM con la arquitectura Qwen4MoeForConditionalGeneration aplicada manualmente via PR #71659. Conviene verificar que el motor tenga esa arquitectura. SGLang, Transformers y XPU no estan probados.
- Configuracion de tool calling: con tool_choice: "none" y flags por defecto de vLLM, las respuestas fueron vacias en 2 de 2 casos. Es necesario pasar --exclude-tools-when-tool-choice-none o no enviar tools desde el cliente.
- Bloque GPTQ alternativo: alt/config-gptq.quantization_config.json no ha sido probado en ningun motor.
- Arquitectura con capa MTP: la capa MTP esta en BF16 con expertos separados; no se usa en las pruebas. La tabla engram ocupa unos 41 GB y debe cargarse en RAM del host, lo que puede limitar el despliegue en maquinas con poca RAM.
- Repositorio de 66 GB: el espacio en disco y el tiempo de carga (208 s verificados) son considerables para flujos de trabajo iterativos.
- Repetibilidad: el propio autor indica que greedy en vLLM no es completamente repetible con batching, lo que afecta a pruebas comparativas sobre el mismo banco.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std
- Cuantizacion B-Line original: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de vLLM que anade la arquitectura Qwen4: vLLM PR #71659 (referenciado en la model card; enlace directo no disponible en la informacion)
