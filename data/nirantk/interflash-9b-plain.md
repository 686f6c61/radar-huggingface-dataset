# nirantk/interflash-9B-plain

## Resumen

Interflash-9B-plain es un modelo de extraccion estructurada de informacion derivado de Qwen/Qwen3.5-9B, publicado por el usuario nirantk. Se trata de un ajuste fino mediante un adaptador LoRA de rango 16 fusionado en los pesos base, entrenado especificamente sobre ejemplos de extraccion compuestos por texto de documento, pregunta, esquema JSON y respuesta JSON de referencia. El resultado es un modelo que, dada una entrada textual y un esquema, devuelve directamente el objeto JSON solicitado.

El modelo conserva la arquitectura del Qwen3.5-9B original (transformer de 32 capas en BF16, aproximadamente 9.200 millones de parametros) pero elimina la torre de vision y la cabeza de prediccion multi-token, quedando como un modelo puramente textual (`Qwen3_5ForCausalLM`). Esta orientado a tareas de extraccion sobre texto proveniente de OCR en paginas escaneadas o de transcripciones de llamadas y reuniones.

Su relevancia radica en la especializacion: en lugar de un modelo generalista que hay que forzar con prompts para producir JSON valido, Interflash-9B-plain esta entrenado para responder unicamente con el objeto JSON, sin bloque de razonamiento, lo que simplifica su integracion en pipelines de extraccion estructurada y reduce la necesidad de post-procesado. La licencia Apache-2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), 32 capas, BF16 |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de despliegue con `max_model_len=32768`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el tag incluye fp8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de 32 capas. Sobre esa base se entreno un adaptador LoRA de rango 16 con ejemplos de extraccion estructurada en el formato "plain": prompt de sistema y mensaje de usuario del harness SOB, con la respuesta escrita unicamente como objeto JSON. Posteriormente el adaptador se fusiono en los pesos del modelo base.

Durante la derivacion se eliminaron la torre de vision y la cabeza de prediccion multi-token, dejando un modelo de lenguaje causal puramente textual. Se conserva la plantilla de chat original de Qwen3.5 con una modificacion: el prompt de generacion escribe siempre un bloque de pensamiento vacio (etiquetas think), de modo que el modelo responde sin razonamiento explicito independientemente de si la peticion activa `enable_thinking`. La configuracion de generacion fija temperatura 0 y un maximo de 2.048 tokens nuevos.

## Capacidades

- Extraccion de informacion estructurada: convierte texto libre y un esquema JSON en un objeto JSON conforme al esquema.
- Generacion de texto conversacional en formato chat (pipeline text-generation).
- Salida estructurada compatible con `response_format` en la API de chat-completions de vLLM.
- Procesamiento de texto proveniente de OCR (paginas escaneadas) y de transcripciones (llamadas, reuniones).
- Respuesta sin bloque de razonamiento: genera directamente el JSON, sin cadena de pensamiento.
- No dispone de capacidades de vision (torre eliminada) ni de audio.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos en facturas y documentos escaneados: se introduce el texto OCR junto con un esquema JSON de los campos deseados (importe, fecha, proveedor) y el modelo devuelve el objeto relleno, lo que encaja con su entrenamiento sobre texto de OCR.
- Procesamiento de transcripciones de llamadas de atencion al cliente: a partir de la transcripcion y un esquema de datos (motivo, resolucion, sentimiento), el modelo genera el JSON estructurado para alimentar un CRM.
- Digitalizacion de actas de reuniones: se pasa la transcripcion y un esquema de acuerdos y responsables para obtener un JSON con las decisiones y tareas asignadas.
- Enriquecimiento de datos en pipelines ETL: el modelo actua como paso de normalizacion que transforma texto no estructurado en registros JSON validables contra un esquema.
- Extraccion de entidades en documentos legales o administrativos: con un esquema adaptado, se obtienen partes, fechas y clausulas en formato estructurado.
- Integracion via API compatible con OpenAI: al desplegarse con `vllm serve`, puede sustituir a un endpoint de chat-completions en aplicaciones existentes que usen `response_format` para forzar JSON, sin cambios de codigo en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 18,4 GB (9.197 millones de parametros), por lo que se necesita una GPU con al menos 24 GB de VRAM para cargar el modelo completo en BF16 con margen para el contexto.
- Cuantizaciones de menor precision (por ejemplo, 8 o 4 bits) no estan documentadas en la informacion disponible; el tag del repositorio menciona fp8, pero no se detallan artefactos de cuantizacion.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de gama alta con 24 GB son el minimo practico.
- Despliegue: vLLM (`LLM(...)` o `vllm serve`), con `trust_remote_code=True` y `max_model_len=32768`. Otros runners (llama.cpp, Ollama, TGI) no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Interflash-9B-plain | 9.197 M | 32.768 | Apache-2.0 | Especializado en extraccion JSON, sin vision |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | Apache-2.0 | Modelo generalista con vision y prediccion multi-token |
| Otros modelos de extraccion estructurada | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en extraccion segun el formato "plain" del harness SOB; fuera de ese formato de peticion su comportamiento puede degradarse.
- Al responder siempre sin bloque de razonamiento, tareas que requieran deduccion compleja o multi-paso pueden verse afectadas.
- No procesa imagenes: la torre de vision fue eliminada, por lo que requiere texto ya extraido (OCR o transcripcion).
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento uniforme fuera del ingles o de los idiomas presentes en los datos de entrenamiento.
- Riesgo de alucinacion en campos ausentes del texto de entrada: el modelo podria rellenar valores no presentes en el documento, por lo que conviene validar la salida contra el esquema.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion externa; no se han publicado evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirantk/interflash-9B-plain
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
