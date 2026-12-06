# Seeaixyz/see-1.0

## Resumen

See 1.0 es un modelo de generacion de texto en arabe desarrollado por el equipo de See AI en Egipto, con un enfoque declarado en atencion al cliente y respuestas concisas en arabe estandar (MSA) y dialecto egipcio, ademas de ingles. Se distribuye en Hugging Face bajo el identificador `Seeaixyz/see-1.0` y esta construido sobre el modelo base `inception42/Jais-3-3.7B`, un transformer decoder-only de la familia Jais orientado al arabe. El checkpoint publicado contiene 5.058.255.360 parametros en safetensors (10,1 GB en bfloat16), lo que sugiere que el autor ha ampliado o reajustado el modelo base de 3,7B.

La propuesta diferencial del modelo no es tanto su escala como su formato de salida: cada respuesta termina con tres lineas de confianza (probabilidad de acierto, necesidad de revision humana y probabilidad de error), y el modelo esta ajustado para dar respuestas cortas proporcionadas a la pregunta y para explicar su razonamiento en pasos breves cuando se le pide. Tambien incorpora un `chat_template.jinja` propio y requiere `trust_remote_code=True`, lo que implica codigo personalizado en el repositorio.

Es relevante ahora porque cubre un nicho poco atendido: modelos conversacionales arabes con enfasis en dialecto egipcio y flujos de servicio al cliente. Sin embargo, la model card es transparente sobre sus limitaciones: rinde mucho peor cuando se le plantean varias preguntas a la vez (6/20 frente a 15/20 una a una en su propio test), la gramatica arabe clasica (i'rab) es un punto debil (5,5/10) y la evaluacion de codigo es superficial. La licencia es propietaria y restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Jais-3-3.7B), con codigo personalizado (`custom_code`) |
| Parametros totales | 5.058.255.360 (5,06B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | Arabe (MSA y dialecto egipcio) e ingles |
| Licencia | Propietaria ("other"): todos los derechos reservados, uso solo con permiso escrito previo |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento

See 1.0 parte del modelo `inception42/Jais-3-3.7B`, un transformer decoder-only de la familia Jais entrenado originalmente para arabe e ingles. El checkpoint publicado tiene 5,06B de parametros, por encima de los 3,7B del base, lo que apunta a una expansion o a un reajuste sustancial de los pesos; la model card no detalla el proceso. El repositorio incluye codigo personalizado (`trust_remote_code=True`), por lo que la carga del modelo depende de scripts del autor que no se documentan en la ficha.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. La model card si describe el comportamiento esperado del ajuste: respuestas cortas calibradas al tamano de la pregunta, razonamiento en pasos breves bajo demanda y un sufijo fijo de tres lineas de confianza al final de cada respuesta. Tambien menciona capacidades de traduccion de registro formal a dialecto y manejo de casos de garantias, quejas y limites de compensacion, lo que sugiere un ajuste orientado a dominios de servicio al cliente.

## Capacidades

- Generacion de texto conversacional en arabe estandar y dialecto egipcio, con respuestas en ingles cuando se solicita.
- Respuestas de longitud adaptada a la pregunta (respuestas cortas para preguntas simples).
- Explicacion de razonamiento en pasos breves en arabe cuando se le pide "pensar".
- Sufijo de calibracion en cada respuesta: tres lineas con probabilidad de acierto, necesidad de revision humana y probabilidad de error.
- Manejo de escenarios de atencion al cliente: garantias, reclamaciones, limites de compensacion.
- Traduccion de arabe formal (MSA) a dialecto egipcio.
- Generacion de codigo basica: el autor incluye 5 preguntas cortas de funciones Python en su evaluacion, pero la califica explicitamente como no fiable.
- Plantilla de chat propia (`chat_template.jinja`) compatible con `apply_chat_template`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Atencion al cliente en arabe egipcio: el modelo esta ajustado para gestionar consultas sobre garantias, quejas y compensaciones, y su formato de respuesta corta encaja en interfaces de chat de soporte donde el usuario espera respuestas directas.
- Triaje con revision humana: el sufijo de tres lineas de confianza permite enrutar respuestas de baja confianza a un agente humano, util en flujos de soporte donde el coste de un error es alto.
- Traduccion de MSA a dialecto egipcio: para adaptar comunicaciones corporativas formales a un registro coloquial comprensible para el publico egipcio.
- Asistencia a agentes humanos: generar borradores de respuesta en arabe que el agente revisa y envia, aprovechando la explicacion de razonamiento breve para auditar la logica.
- Chatbot de FAQ en comercio electronico egipcio: respuestas cortas y en dialecto para preguntas frecuentes sobre pedidos, devoluciones y plazos.
- Educacion linguistica basica: practica de conversacion en arabe egipcio con respuestas concisas, aunque no es adecuado para ensenar gramatica clasica (i'rab) dado su bajo rendimiento declarado en esa prueba.
- Prototipado rapido de asistentes arabes: al ser un modelo de 5B, puede desplegarse en hardware modesto para validar productor antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la model card del autor, medidos sobre tests propios pequenos y no estandarizados (20 preguntas "duras" y 10 de gramatica). Se reproducen tal cual, sin validacion independiente.

| Modelo | Hard-20 (una a una) | Hard-20 (todas a la vez) |
|---|---|---|
| See 1.0 | 15 / 20 | 6 / 20 |
| DeepSeek V4.1 Flash | 20 / 20 | 20 / 20 |
| Claude Sonnet 5.5 | 20 / 20 | 20 / 20 |
| Gemini 3.8 Flash | 20 / 20 | 20 / 20 |
| Mistral Small 4 | 18 / 20 | 18 / 20 |
| GPT-20B | 13,5 / 20 | 13,5 / 20 |

Desglose por categoria de See 1.0 (una a una): arabe 4,5/5, codigo 4,5/5, razonamiento 2,5/5, servicio 3,5/5. En la prueba de gramatica arabe (i'rab) de 10 preguntas: 5,5/10 una a una y 5/10 todas a la vez.

El propio autor advierte que la evaluacion de codigo es superficial (solo 5 funciones cortas en Python) y no constituye un benchmark fiable, y que las respuestas largas son un punto debil conocido. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 5,06B de parametros ocupan unos 10,1 GB, por lo que se necesita una GPU con al menos 12-16 GB para dejar margen al contexto y a las activaciones. En cuantizacion de 8 bits bajaría a unos 5-6 GB y en 4 bits a unos 3-4 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia individual en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y previsiblemente en GPUs de 12 GB si se cuantiza, aunque no hay GGUF oficial.
- Opciones de despliegue: al requerir `trust_remote_code=True`, la via mas directa es `transformers` con `AutoModelForCausalLM`. No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama, y la ausencia de pesos GGUF oficiales complica el uso en llama.cpp sin conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| See 1.0 | 5,06B | No disponible | Arabe (MSA y egipcio), atencion al cliente | Propietaria, todos los derechos reservados | Hugging Face, requiere permiso escrito para uso |
| Jais-3-3.7B (base) | 3,7B | No disponible en esta ficha | Arabe e ingles general | Ver licencia del modelo base | Hugging Face |
| Mistral Small 4 | No disponible en esta ficha | No disponible | Proposito general, multilingue | Ver licencia del autor | Hugging Face |
| DeepSeek V4.1 Flash | No disponible en esta ficha | No disponible | Proposito general | Ver licencia del autor | API / Hugging Face |

La comparacion cuantitativa solo es posible con los datos del propio autor (tabla de benchmarks), que situan a See 1.0 por debajo de DeepSeek V4.1 Flash, Claude Sonnet 5.5, Gemini 3.8 Flash y Mistral Small 4 en su test Hard-20. No hay comparaciones independientes con modelos arabes como Jais, AceGPT o SILMA.

## Limitaciones y advertencias

- Licencia propietaria y muy restrictiva: prohibido el uso, copia, distribucion, modificacion o despliegue sin permiso escrito previo del autor. No es apta para uso comercial sin acuerdo explicito.
- Rendimiento muy degradado en modo multi-pregunta: 6/20 frente a 15/20 en el propio test del autor, lo que indica poca robustez ante prompts largos o multiples tareas simultaneas.
- Gramatica arabe clasica debil: 5,5/10 en la prueba de i'rab, insuficiente para aplicaciones educativas o de correccion linguistica formal.
- Razonamiento limitado: 2,5/5 en la categoria de razonamiento del test del autor.
- Tendencia a la sobreconfianza en preguntas dificiles, segun reconoce la propia model card, lo que reduce la fiabilidad del sufijo de calibracion.
- Riesgo de alucinacion no cuantificado; el autor no publica tasas de error en dominios abiertos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor no auditado; revisar los scripts antes de desplegar en produccion.
- Contexto maximo no documentado, lo que impide planificar aplicaciones con ventanas largas.
- Evaluacion de codigo no fiable y sin benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- Comunidad muy pequena: 78 descargas y 1 like en el momento de la consulta, sin validacion independiente.
- Idiomas limitados a arabe e ingles; sin soporte documentado de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Seeaixyz/see-1.0
- Sitio oficial: https://seeai.xyz
- Modelo base: https://huggingface.co/inception42/Jais-3-3.7B
- Contacto del autor (licencia): seeaixyz@mail.com
