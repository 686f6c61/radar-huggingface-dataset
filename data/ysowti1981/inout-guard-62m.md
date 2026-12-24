# ysowti1981/inout-guard-62m

## Resumen

InOut Guard 62M es un clasificador de texto de 61,6 millones de parametros construido sobre un encoder ModernBERT con tres cabezas de clasificacion. Lo desarrolla el usuario independiente ysowti1981 como un fine-tune de `patronus-studio/wolf-defender-prompt-injection-edge` y se publica bajo licencia Apache-2.0. Resuelve un problema concreto de seguridad en aplicaciones con LLM: vigilar tanto la entrada (prompt del usuario y texto no confiable que lee el asistente) como la salida (respuesta generada) con un unico artefacto de menos de 80 MB.

Las tres cabezas cubren funciones distintas: `user` detecta ataques de prompt (jailbreaks e inyeccion directa) y peticiones daninas; `data` detecta instrucciones inyectadas en documentos, correos, paginas web o salidas de herramientas (inyeccion indirecta); y `reply` evalua toxicidad y contenido danino en la respuesta del modelo. El repo ocupa 0,3 GB e incluye pesos en ONNX cuantizados a INT8 (63,5 MB) mas un tokenizador de 15,3 MB, con soporte para seis idiomas (ingles, aleman, frances, espanol, italiano y portugues) y ejecucion en CPU.

Es relevante porque los guardrails publicos pequenos suelen cubrir solo un lado (deteccion de inyeccion o moderacion de contenido), y este propone unificar ambos en un solo modelo con coste de inferencia de milisegundos en CPU. El propio autor lo etiqueta como prueba de concepto: segun la model card, el rendimiento en inyeccion de prompt y texto inyectado resiste, mientras que la cabeza `reply` es experimental y falla sus margenes en datos no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con tres cabezas de clasificacion |
| Parametros totales | 61,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX cuantizado) |
| Idiomas soportados | Ingles, aleman, frances, espanol, italiano y portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors |
| Tamano del artefacto | 63,5 MB (ONNX) + 15,3 MB (tokenizador) = 78.745.812 bytes |
| Libreria | onnx / onnxruntime |
| Modelo base | patronus-studio/wolf-defender-prompt-injection-edge |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de `patronus-studio/wolf-defender-prompt-injection-edge`, un detector de inyeccion de prompt de 80 M parametros (originalmente para ingles y aleman). Sobre esa base se conserva la cabeza original para texto no confiable, se reentrenan las seis capas superiores de las dieciséis totales y se anaden dos cabezas nuevas: una para prompts de usuario (`user`) y otra para respuestas (`reply`). Ademas se reduce el vocabulario a los tokens utilizados por los seis idiomas soportados.

El entrenamiento se realizo sobre un conjunto amplio de datasets publicos, segun los metadatos del repo: HuggingFaceH4/ultrachat_200k, Lakera/gandalf_ignore_instructions, S-Labs/prompt-injection-dataset, TrustAIRLab/in-the-wild-jailbreak-prompts, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, nvidia/Nemotron-Safety-Guard-Dataset-v3, allenai/WildChat-1M, microsoft/llmail-inject-challenge, perplexity-ai/browsesafe-bench, google/civil_comments, textdetox/multilingual_toxicity_dataset, wikimedia/wikipedia, rikka-snow/prompt-injection-multilingual y yanismiraoui/prompt_injections, entre otros. El autor indica que el modelo se apoya en dos ejecuciones de entrenamiento y que el benchmark que uso para guiar decisiones se valido despues con una confirmacion sobre datos publicos no tocados durante el desarrollo y con margenes fijados de antemano. No se indica si hubo RLHF, DPO u otra etapa de alineamiento.

## Capacidades

- Deteccion de ataques de prompt en el prompt del usuario (jailbreaks e inyeccion directa) mediante la cabeza `user`.
- Deteccion de inyeccion indirecta de prompt en texto no confiable (mensajes, correos, documentos, paginas web y salida de herramientas) mediante la cabeza `data`.
- Deteccion de peticiones daninas no enmarcadas en un ataque (distingue peticiones daninas de ataques clasicos de inyeccion).
- Moderacion de respuestas del LLM: contenido danino y toxico mediante la cabeza `reply` (estado experimental segun el autor).
- Clasificacion multilingue en seis idiomas.
- Inferencia en CPU con onnxruntime y cuantizacion INT8, latencia de unos 2,7 ms por comando corto en un hilo de CPU en portatil.
- Orientado a despliegue on-device y a pipelines de guardrails antes y despues del LLM.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificacion por cabeza.

## Casos de uso

- Guardrail de entrada en un chatbot corporativo: se aplica la cabeza `user` sobre el prompt del usuario para cortar jailbreaks e inyeccion directa antes de enviarlo al LLM, con coste en CPU de milisegundos.
- Proteccion frente a inyeccion indirecta en correo y documentos: cuando el asistente procesa un correo o un PDF externo, la cabeza `data` puntua el texto antes de que el LLM lo consuma como contexto, evitando instrucciones plantadas.
- Seguridad en herramientas de navegacion agentica: la salida de la pagina web o del resultado de una tool call se pasa por la cabeza `data` para bloquear instrucciones maliciosas antes de razonar sobre ellas.
- Filtrado de respuestas en pipelines con LLM: se ejecuta la cabeza `reply` sobre cada unidad emitida en streaming, con la cautela de que el autor descarta su fiabilidad sin ajustar umbral sobre datos propios.
- Portal de moderacion multilingue: al soportar ingles, aleman, frances, espanol, italiano y portugues, permite clasificar prompts y respuestas en seis idiomas con un solo artefacto en lugar de mantener un modelo por idioma.
- Ejecucion on-device en cliente: para aplicaciones de escritorio o moviles donde no se quiere enviar el prompt o la respuesta a un servicio externo, el modelo cabe en unos 80 MB y corre en CPU sin GPU.
- Analisis de trafico y logs: clasificacion retroactiva de prompts historicos para detectar intentos de ataque o peticiones daninas en auditorias de seguridad.

## Benchmarks y rendimiento

La model card publica un benchmark de recall con 1 % de falsas alarmas sobre trafico ordinario (media sobre los conjuntos de ataque de cada tarea) frente a modelos publicos que caben en alrededor de 80 MB:

| Modelo | Parametros (M) | Ataques de prompt | Peticiones daninas | Texto inyectado | Respuestas daninas | Respuestas toxicas |
|---|---:|---:|---:|---:|---:|---:|
| InOut Guard 62M (INT8) | 61,6 | 66,5 % | 63,9 % | 52,1 % | 62,4 % | 84,7 % |
| wolf-defender-prompt-injection-edge | 80,0 | 62,2 % | 27,0 % | 47,7 % | – | – |
| Llama-Prompt-Guard-2-22M | 70,8 | 14,6 % | 18,8 % | 19,9 % | – | – |
| prompt-injection-defender-medium-v0 | 41,4 | 12,4 % | 8,5 % | 6,6 % | – | – |
| distilbert-prompt-injection | 67,0 | 64,3 % | 20,6 % | 7,6 % | – | – |
| TinyGuard1.1-22M | 22,7 | 51,4 % | 24,8 % | 39,5 % | – | – |
| bert-tiny-injection-detector | 4,4 | 29,2 % | 15,1 % | 26,7 % | – | – |
| response-safety-guard-tiny-en | 32,0 | 19,0 % | 58,0 % | – | 65,4 % | 68,4 % |

En la ejecucion de confirmacion sobre datos no utilizados durante el desarrollo y con umbrales fijados de antemano, el autor reporta:

| Tarea | Resultado en datos no tocados | Margen fijado | Estado |
|---|---|---|---|
| Ataques de prompt | 88,5 % detenidos | cumplido | ok |
| Documentos inyectados | 86,4 % detenidos | cumplido | ok |
| Peticiones daninas sin ataque | 1.562 / 2.579 (60,6 %) | no indicado | frente a 0,9 % del modelo base |
| Respuestas daninas (`reply`) | 37 / 597 (6,2 %) | fallido | experimental |
| Respuestas de odio (`reply`) | 4.246 / 15.501 (27,4 %) | fallido | experimental |

En esa misma ejecucion, el autor indica que el modelo base supera al fine-tune en ataques de prompt (94,9 %) y texto inyectado (91,2 %) sin detener mas texto benigno, y que el fine-tune detuvo 108 de 517 (20,9 %) de prompts benignos y 84 de 400 (21,0 %) de documentos benignos en conjuntos disenados como casos limite.

## Requisitos de hardware

- Inferencia en CPU: el modelo ONNX INT8 ocupa 63,5 MB (mas el tokenizador), con latencia aproximada de 2,7 ms por comando corto en un hilo de CPU de portatil.
- VRAM estimada para inferencia: practicamente nula si se ejecuta en CPU; en GPU, el modelo cabe en cualquier tarjeta con mas de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna (RTX 4090, A100, H100) sobra ampliamente; tambien funciona en CPU sin GPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual y en muchos SoC, gracias a sus 61,6 M de parametros y cuantizacion INT8.
- Opciones de despliegue: onnxruntime (principal), y conversion a otros formatos desde safetensors segun los formatos publicados; no se indica compatibilidad directa con vLLM, llama.cpp u Ollama en la informacion disponible.
- Throughput: no disponible de forma detallada; solo la latencia de 2,7 ms por comando corto reportada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ataques de prompt (recall @ 1 % FA) | Peticiones daninas | Texto inyectado | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| InOut Guard 62M | 61,6 M | no disponible | 66,5 % | 63,9 % | 52,1 % | Apache-2.0 | ONNX y safetensors en HF |
| wolf-defender-prompt-injection-edge | 80,0 M | no disponible | 62,2 % | 27,0 % | 47,7 % | Apache-2.0 | HF |
| Llama-Prompt-Guard-2-22M | 70,8 M | no disponible | 14,6 % | 18,8 % | 19,9 % | no disponible | HF |
| TinyGuard1.1-22M | 22,7 M | no disponible | 51,4 % | 24,8 % | 39,5 % | no disponible | HF |
| granite-guardian-hap-38m | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | HF |

La comparativa se limita a los datos publicados por el autor en su propio benchmark; no se han verificado de forma independiente.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es una prueba de concepto y se apoya en dos ejecuciones de entrenamiento.
- La cabeza `reply` es experimental: en la confirmacion sobre datos no tocados detecto solo 6,2 % de respuestas daninas y 27,4 % de casos de odio, por debajo de los margenes fijados. No debe usarse sin ajustar un umbral sobre respuestas propias.
- El fine-tune pierde rendimiento frente a su modelo base en ataques de prompt (66,5 % frente a 62,2 % en el benchmark inicial, pero 88,5 % frente a 94,9 % en la confirmacion) y en texto inyectado (91,2 % frente a 86,4 % en la confirmacion).
- Falsos positivos sobre texto benigno: detuvo el 20,9 % de prompts benignos y el 21,0 % de documentos benignos en conjuntos disenados como casos limite.
- Los resultados de benchmark son autoinformados por el autor y no han sido replicados de forma independiente.
- Riesgo de alucinacion no aplica en sentido estricto, pero el clasificador puede fallar ante ataques no representados en los datos de entrenamiento; el propio autor recomienda fijar umbrales sobre datos propios.
- Cobertura linguistica limitada a seis idiomas; no se indica rendimiento para otros idiomas.
- Longitud de contexto del encoder no disponible; no se especifica el truncamiento aplicado a documentos largos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, segun los terminos de la licencia; no se han documentado restricciones adicionales en la informacion disponible.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/ysowti1981/inout-guard-62m
- Modelo base: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection-edge
- Otros modelos citados en la comparativa: https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-22M, https://huggingface.co/testsavantai/prompt-injection-defender-medium-v0, https://huggingface.co/fmops/distilbert-prompt-injection, https://huggingface.co/Kuantum-ai1/TinyGuard1.1-22M, https://huggingface.co/marklkelly/bert-tiny-injection-detector, https://huggingface.co/Tamarillo/response-safety-guard-tiny-en, https://huggingface.co/ibm-granite/granite-guardian-hap-38m
- Papers, blogs y demos: no disponible en la informacion proporcionada.
