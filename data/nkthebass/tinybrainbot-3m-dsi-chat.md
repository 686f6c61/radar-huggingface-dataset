# nkthebass/tinybrainbot-3m-dsi-chat

## Resumen

TinyBrainBot-3M-DSi-Chat es un modelo de lenguaje conversacional de 2,94 millones de parametros desarrollado por el usuario independiente nkthebass. Se trata de un modelo entrenado desde cero (from scratch), no un ajuste fino de un modelo mayor, cuyo objetivo declarado es caber en una consola Nintendo DSi con 16 MB de RAM. La version chat parte del modelo base TinyBrainBot-3M-v2-Base y se especializa en respuestas cortas de una o dos frases, empaquetadas en un unico fichero int8 de 3,07 MB.

Arquitectonicamente es un decoder estilo Llama de 10 capas, anchura 144, 3 cabezas de atencion que comparten una unica cabeza key/value (GQA) y SwiGLU con dimension intermedia 416. Usa un tokenizador BPE a nivel de byte de 4096 tokens con los digitos separados uno a uno. Su relevancia es fundamentalmente divulgativa y de investigacion: demuestra hasta donde se puede comprimir un modelo conversacional y como se prepara un artefacto de pesos int8 portable a hardware muy limitado.

No es un modelo para produccion ni para tareas que requieran fiabilidad. El autor lo describe explicitamente como un modelo "for-fun": responde en ingles, con un estilo casual y conversacional, y falla a menudo. Su interes tecnico esta en el ejercicio de ingenieria (formato de fichero plano, runtime de referencia en numpy, cuantizacion int8 por fila) mas que en su calidad de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama: 10 capas, anchura 144, 3 cabezas con 1 cabeza KV compartida (GQA), SwiGLU 416 |
| Parametros totales | 2.942.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero plano propietario, escala por fila); F16 en GGUF; fp32 en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), GGUF (F16), fichero plano int8 propietario (.bin) |
| Tokenizador | BPE a nivel de byte, 4096 tokens, digitos separados individualmente |
| Modelo base | nkthebass/tinybrainbot-3m-v2-base |
| Tamano del fichero int8 | 3,07 MB |
| Tamano del repo | 0,0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de tipo Llama con 10 capas, dimension oculta de 144 y 3 cabezas de atencion que comparten una sola cabeza key/value, lo que reduce el coste de memoria de la cache KV. La capa feed-forward usa SwiGLU con dimension intermedia 416. El tokenizador es un BPE a nivel de byte de 4096 tokens con separacion individual de digitos, disenado para ser compacto y reproducible en un runtime propio.

El entrenamiento se realizo en dos fases. La base (TinyBrainBot-3M-v2-Base) se entreno desde cero sobre texto general, preguntas y respuestas y aritmetica, sin haber visto nunca los tokens de chat. La fase de ajuste conversacional consistio en seis pasadas completas sobre 94.049 conversaciones cortas (179.000 intercambios, 9,0 millones de tokens), con la perdida calculada solo en el lado del modelo. La perdida de validacion bajo de 3,38 a 1,85. El corpus combina chats cotidianos generados por DeepSeek V4 Flash (29.340), EmpatheticDialogues filtrado (16.196), plantillas propias de flujo conversacional (10.462), chats informales generados por modelos locales pequenos como granite-4.0-1b, LFM3-1.7B y LFM2.5-1.2B (7.271), conversaciones multiturno (6.501), pares de small-talk (5.664), dialogo "amigo honesto" generado por Qwen3.5-9B (6.921) y una etapa final de identidad. En una cuarta parte de los chats el lado del usuario aparece en minusculas y sin puntuacion final, imitando la escritura en teclados pequenos. Cada turno de entrenamiento esta limitado a un maximo de dos frases y 30 palabras.

La innovacion tecnica destacable no esta en la arquitectura sino en el empaquetado: un unico fichero int8 plano de 3,07 MB que contiene pesos, configuracion y tokenizador, con un lector de referencia en numpy puro (dsi_ref.py) y un documento de formato (FORMAT.md) pensado para portar el modelo a hardware sin unidad de coma flotante. Cada fila de pesos se almacena como int8 con su propia escala; los pesos de normalizacion permanecen en fp32 (3 KB en total). La perdida de validacion con pesos int8 (1,9144) es practicamente identica a la de fp32 (1,9131), y las respuestas greedy coinciden en 11 de 14 prompts entre ambas precisiones.

## Capacidades

- Generacion de texto conversacional breve: respuestas de una o dos frases, maximo 30 palabras.
- Dialogo multiturno corto con seguimiento basico del contexto inmediato (por ejemplo, recordar el nombre de un perro mencionado en el turno anterior).
- Respuestas empaticas simples ante emociones del usuario ("i had a bad day").
- Small talk, saludos, despedidas y preguntas de seguimiento.
- Chistes y respuestas ingeniosas muy simples.
- Identidad entrenada: afirma estar ejecutandose en una Nintendo DSi independientemente del hardware real.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento, vision ni audio.
- Capacidad multilingue inexistente: solo ingles.
- Aritmetica basica heredada del modelo base, sin garantias de fiabilidad.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: sirve para ilustrar en clases o articulos el ciclo completo de un modelo de lenguaje, desde el tokenizador hasta el ajuste conversacional, con un coste computacional minimo y un corpus documentado.
- Prueba de concepto de despliegue en hardware embebido: el fichero int8 de 3,07 MB y el lector de referencia en numpy permiten experimentar con portar inferencia a consolas o microcontroladores sin FPU, usando aritmetica de punto fijo.
- Banco de pruebas de runtimes de inferencia: al ser tan pequeno, es util para validar implementaciones propias de atencion, GQA o cuantizacion comparando salidas contra transformers y contra el lector de referencia.
- Prototipado de interfaces conversacionales minimalistas: para maquetas de chatbot donde el objetivo es el flujo de UI y no la calidad del texto, permite iterar sin coste de GPU.
- Juguete o easter egg en aplicaciones: un chatbot de 3 MB puede incrustarse en demos, ROM hacks o homebrew de consola como funcionalidad divertida.
- Estudio de cuantizacion int8: el modelo documenta perdida de validacion y coincidencia de salidas entre fp32 e int8, lo que lo convierte en un caso de estudio reproducible de cuantizacion por fila con escalas independientes.
- Generacion de respuestas empaticas de formato fijo: en entornos controlados donde se busca una reaccion breve y amable ante un mensaje corto, el estilo entrenado (validacion, seguimiento) puede aprovecharse aunque la coherencia global sea limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas internas de entrenamiento y validacion:

| Metrica | Resultado |
|---|---|
| Perdida de validacion, pesos fp32 | 1,9131 |
| Perdida de validacion, pesos int8 | 1,9144 |
| Perdida de validacion al inicio del ajuste conversacional | 3,38 |
| Perdida de validacion al final del ajuste conversacional | 1,85 |
| Coincidencia del tokenizador de referencia con el de Hugging Face | 22.004 de 22.004 textos |
| Respuestas greedy, numpy vs transformers (mismos pesos int8) | identicas en 14 de 14 prompts |
| Respuestas greedy, int8 vs fp32 | identicas en 11 de 14 prompts; las otras 3 difieren en una o dos palabras |
| Coste por token nuevo | aproximadamente 2,9 millones de multiply-adds, mas atencion sobre el contexto |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cualquier precision; el fichero int8 ocupa 3,07 MB y el safetensors fp32 11,8 MB.
- GPU recomendadas: cualquier GPU, incluida una iGPU o una CPU moderna; no requiere acelerador dedicado.
- Cabe en cualquier GPU de consumo, desde una GTX 1050 hasta una RTX 4090; tambien en Raspberry Pi y en el propio objetivo declarado, una Nintendo DSi de 16 MB de RAM (con un port a punto fijo que no se incluye).
- Opciones de despliegue: transformers (safetensors), llama.cpp, LM Studio y Jan mediante el GGUF F16, y un runtime propio en numpy puro con dsi_ref.py y el fichero .bin. El tag del repo indica compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles de forma medida; el autor solo indica el coste aritmetico por token (unos 2,9 millones de MAC). En cualquier hardware moderno la generacion es practicamente instantanea.
- Nota: el modelo no incluye ningun programa para DSi; las cifras del autor proceden de un PC.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Cualitativamente, el modelo se situa en la categoria de modelos ultra pequenos entrenados desde cero (por debajo de 10 millones de parametros), un nicho con muy pocos ejemplos publicos y sin evaluaciones estandar comparables. Frente a modelos pequenos de proposito general de 100-500 millones de parametros, este modelo es entre uno y dos ordenes de magnitud menor y su calidad de lenguaje es correspondientemente inferior; frente a modelos destilados o ajustados a partir de modelos mayores, su interes esta en la trazabilidad completa del entrenamiento y en el empaquetado portable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| TinyBrainBot-3M-DSi-Chat | 2,94 M | no disponible | Apache 2.0 | safetensors, GGUF, int8 plano |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de lenguaje muy limitada: con 2,94 millones de parametros el modelo falla con frecuencia, como reconoce el propio autor ("it also gets things wrong a lot").
- Solo ingles: no soporta castellano ni otros idiomas.
- Longitud de contexto no documentada; el modelo esta entrenado para turnos cortos y conversaciones de pocos intercambios.
- Respuestas limitadas por diseno a dos frases y 30 palabras; no sirve para generar texto largo, resumir documentos ni responder preguntas complejas.
- Riesgo alto de alucinacion y de respuestas incoherentes o fuera de tema, especialmente fuera del dominio conversacional.
- Sin soporte de tool calling, agentes ni razonamiento multietapa.
- Sesgos: el corpus incluye dialogos generados por modelos (DeepSeek V4 Flash, Qwen3.5-9B, modelos locales) y EmpatheticDialogues, por lo que puede heredar sesgos de esas fuentes; no se documenta ninguna mitigacion.
- El modelo afirma estar ejecutandose en una Nintendo DSi aunque corra en otro hardware; esa afirmacion esta entrenada y no debe tomarse como informacion veraz.
- Licencia Apache 2.0: permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion real.
- No se incluye ningun programa para DSi; el fichero plano es solo el artefacto dependiente del modelo y el port a la consola queda por hacer.
- El tamano del repo aparece como 0,0 GB en Hugging Face, lo que puede indicar que los ficheros no estan todos alojados o que la metrica no se ha actualizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-3m-dsi-chat
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base
- Dataset EmpatheticDialogues (Estwld/empathetic_dialogues_llm): https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm
- Dataset SmolTalk2 (HuggingFaceTB/smoltalk2): https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Ficheros del repo (dsi_ref.py, FORMAT.md, GGUF, samples.md): https://huggingface.co/nkthebass/tinybrainbot-3m-dsi-chat/tree/main
