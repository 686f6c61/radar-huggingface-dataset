# srinath-exe/Actuate-Inkling-2-Mini

## Resumen

Actuate-Inkling-2-Mini es un adaptador LoRA (entrenado como QLoRA) sobre el modelo base Inkling 2 Mini, un modelo de mezcla de expertos de 26.000 millones de parámetros totales y 3.400 millones activos, desarrollado originalmente por Thinking Machines. El adaptador lo publica el usuario srinath-exe dentro de la familia Actuate, cuyo objetivo es actuar como el "cerebro" de un agente de voz telefónico: en cada turno del interlocutor decide qué herramienta de negocio invocar (consultar cliente, comprobar disponibilidad, reservar, cancelar, transferir) y emite una respuesta corta que pueda leerse en voz alta. La versión documentada es la v6, de diciembre de 2026.

El modelo resuelve un problema muy concreto: convertir un LLM generalista en un planificador de llamadas a funciones fiable y con estilo conversacional telefónico. Según la model card, el ajuste no busca tanto mejorar la precisión bruta como cambiar la forma de responder: en una prueba anterior el modelo base ya alcanzaba un 71,7 % de respuestas juzgadas correctas, pero solo el 34,8 % de sus respuestas eran pronunciables y promediaba 81,2 palabras por respuesta; tras el ajuste, esas cifras pasan a 97,8 % y 31,9 palabras respectivamente. La relevancia actual está en el auge de los agentes de voz en atención al cliente y en la necesidad de adaptadores pequeños y baratos que garanticen llamadas a herramientas válidas.

El adaptador se distribuye como pesos PEFT en safetensors sobre una base cuantizada a 4 bits, con licencia Apache 2.0 y soporte únicamente de inglés. El repositorio ocupa 3,3 GB y acumula 48 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; adaptador LoRA/QLoRA sobre las capas de atención y MLP del modelo de lenguaje |
| Parametros totales | 26 000 millones (modelo base Inkling 2 Mini) |
| Parametros activos | 3400 millones (modelo base) |
| Longitud de contexto | No disponible (el ejemplo de uso configura `max_seq_length=8192`) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); el adaptador se entrena y carga en ese formato |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el modelo base cuantizado |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con mezcla de expertos de 26.000 millones de parámetros totales y 3.400 millones activos. El adaptador es un LoRA de rango 16 aplicado a las capas de atención y MLP del modelo de lenguaje, dejando intactas las capas de visión. Se entrenó como QLoRA con Unsloth sobre la versión del base cuantizada a 4 bits, durante una época, sobre un subconjunto aleatorio de 600 ejemplos de los datos de la v6 (mezcla de ejemplos normales, repetidos y con enmascaramiento de funciones).

Los datos son sintéticos pero ejecutados y evaluados: 85 negocios realistas de 34 países (clínicas, peluquerías, talleres, restaurantes, hoteles, suministros, recursos humanos) con 849 herramientas definidas en JSON Schema y bases de datos simuladas contra las que se ejecuta realmente cada llamada. Las llamadas telefónicas se simulan con un modelo que interpreta a un interlocutor con objetivo, giro argumental y estilo de habla, mientras modelos profesor (Step 5 preview, Nemotron 3.5 Super, Nemotron 3 Ultra, GLM 5.3 flash, MiniMax M3.1 flash) responden como agente con tool calling nativo. Cada turno del agente lo evalúa un juez de una familia de modelos distinta a la del profesor y solo se conserva la llamada hasta su primer turno defectuoso, lo que da 975 llamadas juzgadas y 1953 ejemplos de entrenamiento. Se aplica enmascaramiento de funciones (Hammer, ICLR 2025) en el 30 % de los ejemplos, renombrando herramientas y argumentos al azar para forzar la lectura de las descripciones, y se añade ruido real de reconocimiento de voz (NVIDIA Magpie TTS y Parakeet ASR). La v6 incorpora además escenarios de verificación de identidad, tareas multietapa, reprogramaciones, errores de herramienta y límites de política.

## Capacidades

- Llamada a funciones y herramientas (tool calling / function calling) con esquemas JSON, orientada a la ejecución real contra backends.
- Planificación de varios pasos con varias rondas de herramientas antes de emitir la respuesta hablada.
- Generación de respuestas cortas y pronunciables (media de 26,2 palabras por respuesta en la prueba de la v6), pensadas para síntesis de voz.
- Extracción de nombres, horas, precios e identificadores a partir de los resultados de las herramientas.
- Conversación multiturno en el dominio de atención telefónica: reservas, cancelaciones, reprogramaciones, transferencias y comprobación de disponibilidad.
- Manejo de errores de herramienta y de límites de política del negocio.
- Robustez ante ruido de reconocimiento de voz, al haberse entrenado con transcripciones ruidosas.
- Modo de razonamiento desactivable mediante el parámetro `reasoning_effort="none"` en la plantilla de chat.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Atención al cliente telefónica automatizada: el adaptador decide en cada turno qué herramienta del CRM invocar (buscar cliente por teléfono o correo) y devuelve una frase breve que el front-end de voz sintetiza, reduciendo la latencia percibida frente a respuestas largas.
- Reservas en clínicas, peluquerías y restaurantes: consulta de disponibilidad, creación y cancelación de citas contra la base de datos del negocio, con extracción de fecha, hora y nombre de los resultados de las herramientas.
- Reprogramación de citas: escenario incorporado explícitamente en la v6, donde el modelo encadena la búsqueda de la cita existente, la comprobación de huecos y la actualización del registro antes de confirmar verbalmente.
- Verificación de identidad en soporte: la v6 incluye escenarios de comprobación de identidad, de modo que el agente solicita los datos necesarios y los valida contra el backend antes de dar acceso a información sensible.
- Centralita y enrutado de llamadas: el modelo puede decidir transferir a un humano o a otro departamento invocando la herramienta de transferencia, con una respuesta de cortesía de una o dos frases.
- Asistentes de voz para suministros y recursos humanos: consulta de facturas, estado de incidencias o saldo de vacaciones contra tablas simuladas, con respuestas aptas para lectura en voz alta.
- Integración en pipelines de agentes con backend propio: al emitir llamadas válidas en el 100 % de los casos medidos en la v6, resulta adecuado como capa de decisión entre el ASR y la lógica de negocio, con el parseo delegado a `actuate_parse.parse("inkling", raw)`.

## Benchmarks y rendimiento

Prueba fresca de diciembre de 2026: 236 turnos de llamadas no usadas en entrenamiento ni en la selección de versión, de 38 negocios, puntuados dos veces (texto escrito y audio pasado por reconocimiento de voz real), lo que da 405 elementos puntuados. Inkling se midió sobre un tercio fijo del conjunto (135 elementos) por lentitud del motor de generación en 4 bits. La tabla siguiente compara los tres modelos Actuate sobre esos mismos 135 elementos.

| Métrica | Actuate-Inkling v6 | Actuate-LFM3 v6 | Actuate-Spark v6 |
|---|---|---|---|
| Juzgado correcto | 71,9 % | 62,2 % | 63,7 % |
| Alucinación (menor es mejor) | 0,7 % | 3 % | 0,7 % |
| Llamadas a herramienta inválidas (menor es mejor) | 0 % | 11 % | 24,8 % |
| Respuestas pronunciables | 100 % | 94,1 % | 94,1 % |
| Llamadas perdidas (menor es mejor) | 50,8 % | 30,5 % | 39 % |

Desglose adicional de Actuate-Inkling v6 sobre la misma prueba:

| Métrica | Valor |
|---|---|
| Juzgado correcto | 71,9 |
| Alucinación | 0,7 |
| F1 de llamada a herramienta | 40,5 |
| Primera llamada exacta | 35,6 |
| Acción correcta | 72,6 |
| Llamadas perdidas | 50,8 |
| Llamadas inválidas | 0 |
| Respuesta pronunciable | 100 |
| Palabras por respuesta | 26,2 |

No hay cifra del modelo base en este conjunto de prueba: su ejecución agotó el tiempo límite y no hubo presupuesto para repetirla. En una prueba anterior más pequeña, el base ya obtenía un 71,7 % de respuestas juzgadas correctas frente al 67,4 % del adaptador v1, con un 34,8 % de respuestas pronunciables y 81,2 palabras por respuesta que el ajuste llevó a 97,8 % y 31,9 palabras.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4 bits ronda los 13-15 GB de pesos; con caché KV para 8192 tokens conviene reservar entre 20 y 24 GB para inferencia cómoda. No hay cifra oficial publicada.
- GPU recomendadas: H100 (usada en la medición de la model card) y L40S (usada para el resto de comparativas). Para el adaptador sobre base 4 bits, una RTX 4090 de 24 GB es suficiente; una RTX 3090 de 24 GB también debería servir.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con la base cuantizada a 4 bits. En tarjetas de 16 GB el margen es ajustado y dependerá de la longitud de contexto.
- Opciones de despliegue: Unsloth y Hugging Face `generate` (usados en la model card), vLLM (recomendado por el autor para uso en tiempo real), llama.cpp y Ollama si se dispone de una conversión GGUF del base más el adaptador, TGI como alternativa de servidor.
- Latencia y throughput: la model card reporta unos 14 segundos por turno con `generate` sobre el modelo en 4 bits, y atribuye esa cifra al motor de generación, no al modelo. No hay benchmark de vLLM publicado; el autor lo anuncia como próxima actualización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Actuate-Inkling-2-Mini v6 | 26B totales / 3,4B activos (MoE) | No disponible | Agente de voz telefónico con tool calling | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Actuate-LFM3 v6 | No disponible | No disponible | Agente de voz telefónico con tool calling | No disponible en la información | Hugging Face |
| Actuate-Spark v6 | No disponible | No disponible | Agente de voz telefónico con tool calling | No disponible en la información | Hugging Face |
| Inkling-2-Mini (base) | 26B totales / 3,4B activos (MoE) | No disponible | LLM generalista multimodal | No disponible en la información | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |

## Limitaciones y advertencias

- El modelo es cauteloso en exceso: pierde el 50,8 % de las llamadas a herramienta que hace la referencia, a menudo porque pregunta primero al interlocutor. El juez acepta muchos de esos turnos, de ahí que su porcentaje de acierto sea alto pese a un F1 de llamada a herramienta (40,5) inferior al de Spark.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de alucinación bajo pero no nulo (0,7 % en la prueba de la v6), y el propio autor advierte de que el modelo "se equivoca" al extraer nombres, horas, precios e identificadores de los resultados de las herramientas.
- La latencia de 14 segundos por turno con `generate` en 4 bits lo hace inviable para producción en tiempo real sin servir con vLLM u otro motor optimizado.
- No hay cifra de referencia del modelo base en el conjunto de prueba de la v6, por lo que no puede aislarse cuánto del rendimiento corresponde al ajuste y cuánto al base.
- El adaptador se entrenó sobre una base cuantizada a 4 bits; usarlo con pesos en otra precisión puede degradar el comportamiento esperado.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base original antes de desplegar en producción.
- El adaptador está entrenado para el dominio estrecho de negocios simulados (clínicas, talleres, hoteles, etc.); su comportamiento fuera de ese dominio no está evaluado.
- El repositorio tiene muy poca adopción (48 descargas, 0 likes) y no hay validación independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srinath-exe/Actuate-Inkling-2-Mini
- Modelo base cuantizado: https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de referencia: https://huggingface.co/datasets/nvidia/When2Call
- Paper de enmascaramiento de funciones (Hammer, ICLR 2025): no disponible en la información proporcionada
- Repositorio del código de parseo (`actuate_parse`): no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
