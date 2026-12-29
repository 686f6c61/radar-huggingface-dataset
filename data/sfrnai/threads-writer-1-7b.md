# SFRNai/Threads-Writer-1.7B

## Resumen

Threads-Writer-1.7B es un modelo de generacion de texto de 1.7B parametros desarrollado por SFRNai, afinado sobre HuggingFaceTB/SmolLM2-1.7B-Instruct mediante adaptadores LoRA de rango 32 fusionados en los pesos. Está especializado en tres tareas de escritura para mensajería en telefono: reescribir un texto en un estilo concreto (12 estilos predefinidos), sugerir respuestas breves a una conversacion en un tono determinado (12 tonos) y continuar un borrador a medio escribir. Forma parte de la rodzin Threads Models de SFRNai y se distribuye en formato ONNX cuantizado a 4 bits para ejecutarse completamente en el dispositivo, sin acceso a red.

Su relevancia radica en que empaqueta un modelo instructivo de 1.7B en un archivo de pesos de 1,43 GB (`writer_q4f16.onnx_data`) pensado para integrarse en el teclado SFRN SpiritBoard (funciones Spindle y Spindle Edit) en telefonos Android. El autor reporta unos 23 tokens por segundo generados y unos 150 tokens por segundo de lectura en un Snapdragon 8 Gen 3 con 4 hilos y ONNX Runtime 1.28. Publicado bajo Apache 2.0 el 26 de diciembre de 2026, es un ejemplo de modelo de escritura asistida para movil con foco en latencia y privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1,7 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el autor indica que los ejemplos de entrenamiento tenian como maximo unos 210 tokens de conversacion |
| Tipos de cuantizacion | 4 bits para matrices de pesos con activaciones en media precison (formatos q4f16 en ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`writer_q4f16.onnx` + `writer_q4f16.onnx_data`), tokenizer.json |
| Tamano del repositorio | 4,3 GB |
| Tamano del archivo de pesos | 1,43 GB (q4f16) |
| SHA-256 del archivo de pesos | 13bae4e986f40e001008f9034796d92ef19518fd8d8c8d4c9a77be623ab0cde6 |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B-Instruct de Hugging Face TB y se ha afinado con adaptadores LoRA de rango 32 entrenados en tres tareas de escritura para mensajeria: reescritura de texto con estilo, sugerencia de respuestas con tono y continuacion de borradores. Los adaptadores se fusionaron en los pesos base y posteriormente el modelo se convirtio a ONNX con matrices de pesos en 4 bits y activaciones en media precison. El tokenizer es identico al de SmolLM2.

Los datos de entrenamiento fueron generados internamente por el autor y no se detalla su composicion ni el numero de tokens. Se sabe que los ejemplos tenian como maximo unos 210 tokens de conversacion, por lo que entradas mas largas quedan fuera de la distribucion vista durante el ajuste. El modelo emplea el formato de chat ChatML de SmolLM2-1.7B-Instruct y espera prompts estructurados como `Rewrite as {Style}: {text}` o `{conversation}\n\nReply ({Tone}):`. Una particularidad destacable es que admite matices granulares de estilo o tono anadiendo una clausula descriptiva tras el estilo (por ejemplo, `Rewrite as Polite and Apologetic (saying sorry for the trouble of asking):`), sin reentrenamiento adicional.

## Capacidades

- Reescribir texto en 12 estilos: Professional, Formal, Confident, Firm, Persuasive, Polite, Friendly, Casual, Witty, Simpler, Shorter, Longer.
- Reescribir teniendo en cuenta la conversacion previa para resolver referencias, devolviendo una sola linea.
- Sugerir respuestas breves a una conversacion en 12 tonos: Agree, Decline, Not sure, Ask more, Thanks, Sorry, Warm, Funny, Excited, Formal, Casual, Brief.
- Continuar borradores a medio escribir, con conversacion o sin ella.
- Proponer seguimientos a un mensaje propio cuando el usuario habla en ultimo lugar (formulario Continue con borrador vacio).
- Devolver varias sugerencias breves en lineas separadas (una sugerencia por linea).
- Aceptar matices finos de estilo o tono mediante una clausula descriptiva.
- Capacidades multilingues: solo ingles.
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agentes multi-paso.

## Casos de uso

- Autocompletado en teclado movil: integrar el modelo en un teclado Android (como el SFRN SpiritBoard) para continuar borradores y sugerir respuestas sin salir del dispositivo ni enviar datos a un servidor, gracias a que el archivo q4f16 de 1,43 GB cabe en memoria y se ejecuta a unos 23 tokens/s en un Snapdragon 8 Gen 3.
- Reescribir mensajes antes de enviarlos: el usuario escribe un borrador y pide una reescritura en un estilo concreto (por ejemplo, Professional o Shorter) para ajustar el registro o reducir longitud.
- Sugerencia de respuestas contextuales en chats: con la conversacion reciente como entrada (hasta ~210 tokens), el modelo propone varias respuestas breves en el tono elegido (Agree, Decline, Thanks, etc.) para responder con un toque.
- Seguimiento proactivo de conversaciones: cuando el usuario ha sido el ultimo en escribir, el modelo sugiere lineas que continuan desde su lado, util para mantener el hilo en chats de mensajeria.
- Asistencia a personas con dificultades de redaccion: generacion de mensajes claros en tonos concretos (Polite, Apologetic, Firm) para comunicaciones personales o profesionales de baja exigencia.
- Prototipado de funciones de escritura para aplicaciones de mensajeria: desarrolladores que quieran incorporar reescritura o sugerencia de respuestas pueden evaluar el modelo en entorno movil via ONNX Runtime antes de integrarlo, con una API de prompts sencilla basada en ChatML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor presenta mediciones propias internas:

| Comprobacion | Resultado |
|---|---|
| Perdida en datos reservados (pesos fusionados antes de la cuantizacion, menor es mejor) - rewrite | 0,741 |
| Perdida en datos reservados - reply | 1,184 |
| Perdida en datos reservados - continue | 1,318 |
| Perdida en datos reservados - rewrite con conversacion | 0,540 |
| Perdida en datos reservados - follow-up | 1,823 (2,401 en la ronda anterior) |
| Prueba aproximada sobre los archivos finales con 40 prompts variados (respuestas sin bucles ni formato incorrecto) | 40/40 |
| Reescrituras con conversacion, 24 casos (respuestas que toman un numero ausente en el texto) | 0/24 |
| Seguimientos en 8 chats donde el usuario habla al final (sugerencias desde el lado del usuario) | 8/8 |
| Velocidad en Snapdragon 8 Gen 3, 4 hilos, ONNX Runtime 1.28 | ~23 tokens/s generados, ~150 tokens/s leidos |

El propio autor aclara que estas cifras son comprobaciones internas, no benchmarks publicos.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo de pesos q4f16 ocupa 1,43 GB; se necesita margen adicional para la activacion y el runtime ONNX (el modelo cabe con comodidad en telefonos con 6-8 GB de RAM).
- Dispositivos de referencia: Snapdragon 8 Gen 3 con 4 hilos de ejecucion via ONNX Runtime 1.28, donde el autor reporta ~23 tokens/s de generacion.
- GPU de escritorio: no disponible informacion especifica; por tamano (1,7B en 4 bits) cabe en GPUs consumer como RTX 3060 o superiores, aunque el autor no reporta datos de esas configuraciones.
- En consumer GPU: si, teoricamente cualquier GPU con al menos 2-3 GB de VRAM libre, aunque no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (entorno previsto por el autor); llama.cpp, vLLM, Ollama o TGI no estan soportados por el formato de pesos publicado (ONNX).
- Latencia y throughput estimados: ~23 tokens/s generados y ~150 tokens/s leidos en Snapdragon 8 Gen 3 con 4 hilos, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Threads-Writer-1.7B (SFRNai) | 1,7B | no disponible (~210 tokens de conversacion en entrenamiento) | ONNX 4 bits | Apache 2.0 | Afinado para reescritura, sugerencia y continuacion en movil |
| SmolLM2-1.7B-Instruct (Hugging Face TB) | 1,7B | 2.048 tokens (segun model card de origen; no confirmado en la informacion proporcionada) | safetensors y ONNX | Apache 2.0 | Modelo base instructivo generalista, sin las tareas especificas de escritura para mensajeria |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | safetensors | Apache 2.0 | Alternativa multilingue generalista; no afinado para estas tareas |
| Gemma 3 1B | 1B | no disponible | safetensors | Gemma Terms | Alternativa generalista; licencia no Apache |

La diferenciacion de Threads-Writer-1.7B frente a los modelos generalistas de su tamano reside exclusivamente en el ajuste fino para tareas de escritura en mensajeria y en el empaquetado ONNX 4 bits orientado a movil.

## Limitaciones y advertencias

- Solo soporta ingles; no dispone de capacidades multilingues.
- El entrenamiento se realizo con ejemplos de hasta ~210 tokens de conversacion; entradas mas largas quedan fuera de la distribucion vista y la calidad puede degradarse.
- Las mediciones publicadas son internas del autor, no benchmarks estandar; no se ha validado con evaluaciones independientes.
- Riesgo de alucinacion: el modelo puede introducir numeros o referencias en reescrituras con conversacion; el autor reporta 0/24 en su prueba, pero no hay validacion externa.
- Las etiquetas think no estan presentes en este modelo; no dispone de modo razonamiento ni tool calling.
- Instrucciones de estilo o tono largas pueden filtrarse en la respuesta; el autor recomienda una sola clausula descriptiva.
- Licencia Apache 2.0: redistribuciones y modelos derivados deben conservar el archivo NOTICE y acreditar "Threads Models by SFRNai".
- El modelo esta disenado para el teclado SFRN SpiritBoard, que valida tamano y SHA-256 del archivo de pesos; otras aplicaciones deben integrar ONNX Runtime manualmente.
- Repositorio recien creado (0 descargas, 1 like) sin comunidad que haya reportado uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SFRNai/Threads-Writer-1.7B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- ONNX Runtime: https://onnxruntime.ai/
