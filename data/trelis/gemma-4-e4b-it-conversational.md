# Trelis/gemma-4-E4B-it-conversational

## Resumen

Trelis/gemma-4-E4B-it-conversational es un ajuste fino conversacional del modelo multimodal google/gemma-4-E4B-it, publicado por el estudio Trelis. El modelo está empaquetado como pesos fusionados independientes en BF16 (safetensors) junto con cuantizaciones GGUF solo de texto (Q8_0, Q6_K y Q4_K_M) para inferencia local con llama.cpp, Ollama o LM Studio. Su propósito declarado es doble: actuar como la persona que llama en una conversación de práctica (un comprador ficticio, un paciente simulado) o funcionar como un asistente de voz conversacional compacto con soporte de tool calling.

El modelo base, Gemma 4 E4B Instruct, pertenece a la familia Gemma 4 de Google. El ajuste de Trelis se centra en naturalidad del habla telefónica: reduce la perplejidad en un conjunto de validación de conversaciones telefónicas habladas de 57,95 (modelo base) a 13,96, y mantiene una tasa de llamadas completas correctas del 96,9 % en la suite de evaluación del autor.

La relevancia práctica reside en que ofrece un comportamiento conversacional con herramientas en un tamaño que cabe en una sola GPU de 48 GB (L40S) con cuantización FP8 en vLLM (10,84 GiB de VRAM) o incluso en GPUs de consumo con las cuantizaciones GGUF de 5,30 a 7,97 GB. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E4B Instruct); detalles internos de la arquitectura no disponibles |
| Parametros totales | 7.941.100.874 (aproximadamente 7,94 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos), FP8 en linea (vLLM), GGUF Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0, Q6_K, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo instruct multimodal google/gemma-4-E4B-it, cuyos detalles internos de arquitectura (número de capas, atención, mecanismo multimodal) no se detallan en la información disponible. El repositorio empaqueta los pesos fusionados en BF16 junto con conversiones GGUF solo de texto. La model card menciona que el modelo base tiene capacidades de imagen, texto y audio (se recomienda desactivar imagen y audio en vLLM con `--limit-mm-per-prompt`), aunque las cuantizaciones GGUF publicadas son solo de texto.

El ajuste se orienta a la naturalidad del diálogo telefónico y al uso fiable de herramientas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La evaluación del autor incluye una suite de llamadas simuladas con 32 escenarios telefónicos retenidos y dos semillas (64 llamadas completas, hasta 20 turnos cada una) frente a un agente de soporte Gemma 4 31B con cuatro personas (servicial, grosero, equivocado, interrumpiendo), además de una suite de repetición de tool calling con 789 intentos no forzados.

## Capacidades

- Generación de texto conversacional multi-turno con fraseo natural propio del habla telefónica.
- Tool calling y function calling, con un esquema de herramientas separado y validado en la suite de repetición (tasas de acierto de decisión del 90,87 % al 92,14 % según cuantización).
- Invocación de la herramienta `end_call` con un argumento `farewell` que actúa como despedida hablada.
- Role-play de persona que llama (comprador, paciente, cliente) a partir de una tarjeta de hechos y estilo.
- Role-play de agente de soporte que responde y hace preguntas según un guion.
- Capacidades multimodales heredadas del modelo base (imagen, texto y audio), desactivables en el despliegue; las GGUF publicadas son solo de texto.
- Comportamiento estable sin fugas ni bucles de repetición en las pruebas del autor (0 fugas y 0 bucles en BF16, Q8_0 y Q4_K_M).

## Casos de uso

- Formación de comerciales: el modelo interpreta a un comprador ficticio con necesidades definidas en una tarjeta y responde turno a turno, de modo que el alumno practica la entrevista de descubrimiento de necesidades.
- Simulación clínica: un profesional sanitario practica la toma de historial con un paciente simulado descrito en un caso revisado por un clínico, con respuestas en lenguaje hablado natural.
- Asistente de voz compacto con herramientas: el modelo actúa como agente de atención que consulta herramientas (por ejemplo, estado de un ticket) y cierra la llamada con `end_call`, desplegable en una L40S con FP8 en vLLM.
- Agente de soporte en taller o comercio: responde llamadas de reparación, pide el número de ticket y gestiona el flujo con tool calling, tal como se documenta en el ejemplo de la model card.
- Evaluación de sistemas conversacionales: sirve como contraparte controlada (llamante simulado) para probar agentes de voz de terceros en pipelines de evaluación automatizados con hasta 20 turnos por llamada.
- Despliegue local en estación de trabajo: con Q4_K_M (5,30 GB) o Q6_K (6,17 GB) se puede ejecutar en Ollama o LM Studio para prototipos de voz sin GPU de datacenter.
- Prácticas de entrevista y role-play genérico: cualquier escenario de simulación por turnos donde se necesite un interlocutor con hechos fijos y estilo configurable.

## Benchmarks y rendimiento

Resultados publicados por el autor. La suite de llamadas simuladas emplea 32 escenarios retenidos y dos semillas (64 llamadas, hasta 20 turnos); la de tool calling, 789 intentos no forzados (263 casos multi-turno por 3 semillas). La perplejidad de validación se mide sobre un conjunto retenido de 600 turnos de conversación telefónica hablada.

| Modelo / precisión | Tool acc /789 (malformados) | Aperturas /32 | Rol /64 | Hechos /64 | Objetivo /64 | Entrega /64 | Llamada completa /64 | Fugas / bucles | Palabras medias por turno |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-31B-it (referencia 31B) | 95,18 % (1) | 32/32 | 64 | 63 | 64 | 64 | 63/64 | 0 / 0 | 21,0 |
| Trelis/gemma-4-31B-it-conversational (ref. 31B) | 93,16 % (2) | 27/32 | 64 | 64 | 61 | 63 | 61/64 | 0 / 3 | 14,0 |
| Esta versión (BF16, vLLM) | 91,63 % (0) | 32/32 | 64 | 64 | 63 | 64 | 63/64 | 0 / 0 | 17,0 |
| Esta versión (FP8, vLLM en línea) | 91,13 % (1) | 31/32 | 64 | 63 | 64 | 63 | 62/64 | 0 / 1 | 17,0 |
| Esta versión (Q8_0 GGUF, -fa off) | 90,87 % (0) | 32/32 | 64 | 62 | 63 | 64 | 61/64 | 0 / 0 | 19,0 |
| Esta versión (Q4_K_M GGUF, -fa off) | 92,14 % (4) | 30/32 | 64 | 62 | 64 | 64 | 62/64 | 0 / 0 | 19,0 |

Perplejidad de validación en el conjunto telefónico hablado (600 turnos): 57,95 para google/gemma-4-E4B-it y 13,96 para esta versión.

## Requisitos de hardware

- Pesos BF16 completos: 15,91 GB en disco; inferencia en GPU con vLLM en BF16 o FP8 en línea.
- FP8 en vLLM: carga en 10,84 GiB de VRAM, con margen amplio de caché KV en una única L40S de 48 GB (desactivando imagen y audio con `--limit-mm-per-prompt '{"image":0,"audio":0}'`).
- GGUF Q8_0: 7,97 GB de archivo; Q6_K: 6,17 GB; Q4_K_M: 5,30 GB. Las tres caben en GPUs de consumo con suficiente VRAM (por ejemplo, tarjetas de 8-12 GB para Q8_0 y de 6-8 GB para Q4_K_M, según longitud de contexto).
- Opciones de despliegue: vLLM (BF16 o FP8 en línea), transformers, conversión a MLX, llama.cpp, Ollama y LM Studio para las GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Se documenta el uso de `-fa off` (sin flash attention) en las pruebas GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento conversacional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trelis/gemma-4-E4B-it-conversational | 7,94 mil millones | no disponible | 63/64 llamadas completas (BF16), 91,63 % tool acc | Apache 2.0 | Hugging Face, API de Trelis |
| google/gemma-4-E4B-it (base) | 7,94 mil millones | no disponible | PPL telefónica 57,95 frente a 13,96 del ajuste | no disponible en la información | Hugging Face |
| Trelis/gemma-4-31B-it-conversational | 31B (aproximado) | no disponible | 61/64 llamadas completas, 93,16 % tool acc | no disponible en la información | Hugging Face |
| google/gemma-4-31B-it (referencia) | 31B (aproximado) | no disponible | 63/64 llamadas completas, 95,18 % tool acc | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El ajuste está especializado en diálogo telefónico y role-play; su comportamiento fuera de ese dominio no está evaluado en la información disponible.
- Las cuantizaciones GGUF publicadas son solo de texto: pierden las capacidades de imagen y audio del modelo base.
- El modelo base puede presentar sesgos heredados de sus datos de entrenamiento; no se documentan análisis de sesgo específicos para este ajuste.
- Riesgo de alucinación en hechos del role-play: el modelo genera respuestas a partir de la tarjeta de persona, pero no hay garantía de que respete todos los hechos en conversaciones largas (en las pruebas, 62-64 de 64 en la métrica de hechos).
- La evaluación se apoya en un juez automático (gemini-3.8-flash) y en suites propias del autor; los resultados no son directamente comparables con benchmarks académicos estándar como MMLU o HumanEval, que no se publican.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it, cuyos términos no se detallan en la información disponible.
- No se especifican la longitud de contexto ni los idiomas soportados; el ajuste está orientado al inglés conversacional según los ejemplos de la model card.
- En producción conviene desactivar las modalidades no usadas (imagen y audio) para reducir VRAM, y validar el comportamiento de tool calling con el esquema propio antes del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/gemma-4-E4B-it-conversational
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- API conversacional de Trelis: https://trelis.com/api/conversational-gemma/
- Consola de Trelis: https://console.trelis.com
- Esquema de llamante de referencia (caller.json): https://huggingface.co/Trelis/gemma-4-E4B-it-conversational/blob/main/caller.json
