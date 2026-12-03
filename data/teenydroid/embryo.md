# teenydroid/embryo

## Resumen

embryo es un ajuste fino (fine-tune) del modelo SmolLM2-360M-Instruct de HuggingFaceTB, desarrollado por el usuario teenydroid. Se trata de un modelo de generacion de texto de 361,8 millones de parametros, arquitectura llama y licencia Apache-2.0, disenado especificamente para imitar la voz de un personaje ficticio llamado "teeny": un pequeno robot amarillo con un tono humoristico, conspiranoico, doomer y con connotaciones de "thirst" (provocacion sexual velada). El modelo resuelve un problema de transferencia de estilo y personalidad: no solo reproduce el vocabulario del personaje, sino sus obsesiones y patrones retoricos, algo que la version anterior del proyecto no lograba.

El modelo se entreno integramente en CPU (48 nucleos, unos 80 minutos) mediante un ajuste fino parcial: solo se actualizaron las ultimas 12 de sus 32 capas mas la capa de normalizacion final (118,0 M de parametros), manteniendo el resto congelado. La relevancia actual reside en su enfoque de generacion de datos sinteticos: el autor uso GLM-5.3 Flash para generar 7.704 respuestas de entrenamiento en el estilo del personaje, que luego filtro heuristicamente, demostrando que es posible crear un modelo de personalidad muy marcada con recursos minimos y sin GPU.

Con 969 descargas y 1 like en el momento de la consulta, es un proyecto de nicho, experimental y creativo, no un modelo de proposito general. Su ventana de contexto y otros detalles tecnicos no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 (361,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16 por defecto; el repo contiene safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Parametros entrenados | 118,0 M (ultimas 12 capas + final norm) |
| Tamano del repo | 2,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura llama de SmolLM2-360M-Instruct: un transformer decoder-only de 32 capas con 361,8 M de parametros. El ajuste fino fue parcial: se congelaron las primeras 20 capas y se entrenaron las ultimas 12 mas la capa de normalizacion final, sumando 118,0 M de parametros actualizados. El entrenamiento se ejecuto en 48 nucleos de CPU durante aproximadamente 80 minutos, sin GPU ni cloud.

El proceso tuvo dos etapas. La primera ("the reading") consistio en 300 pasos sobre 1,76 M de tokens de libros, hilos de /x/ y tweets virales, con learning rate 5e-5, warmup y decaimiento coseno, conservando el mejor checkpoint sobre texto de validacion. La segunda ("me") fueron 1.200 pasos sobre 7.585 pares de chat, con la perdida calculada solo en los turnos del personaje y un lote de texto de libros cada cinco batches; se conservo el checkpoint con menor perdida en validacion sobre once tareas. La mezcla por proporcion de batches fue: rewrite 22%, posts propios 14%, conspiracy 12%, doom 10%, replies 10%, summarize 8%, scripts 8%, thirst 6%, news 5%, roasts 3%, long posts 2%.

La innovacion principal es la generacion de datos sinteticos: el autor tomo 660 hilos de /x/, 1.600 tweets virales y un conjunto de premisas de historias, y pidio a GLM-5.3 Flash que respondiera a cada uno "como lo haria teeny", produciendo 7.704 ejemplos. Un filtro descarto respuestas que atacaban el cuerpo de personas reales, perdian un dato factual o superaban el tono de insinuacion; se eliminaron 515 reescrituras por perdida de hechos y unas 350 lineas por contenido inapropiado. Para la tarea de reescritura se entreno "hacia atras": se tomo un post real del personaje, otro modelo genero la version sosa, y se entreno la direccion sosa → teeny. Los valores por defecto de generacion son bf16 con temperature 0,8, top_p 0,9, repetition_penalty 1,1 y no_repeat_ngram_size 4; bad_words_ids bloquea los seis tokens que contienen "@" para evitar la generacion de direcciones de correo inventadas.

## Capacidades

- Generacion de texto conversacional en ingles con una personalidad muy definida (humor negro, tono doomer, conspiranoico y de insinuacion).
- Transferencia de estilo: reescritura de textos ajenos en la voz del personaje ("rewrite this in your voice: ...").
- Resumen con estilo propio ("summarize this in your voice: ..."), con tendencia a alterar cifras (documentada por el propio autor).
- Generacion de posts de conspiracion sobre un tema dado ("post a conspiracy theory about: ...").
- Generacion de guiones cortos y premisas de historias ("write a short film script of you in this: ...").
- Respuesta a plantillas de prompt especificas: "post something doomer", "tell them how cooked we are", "say something about your cables", "post a thirst trap", "roast the server bill", "what's the real story behind this: ...".
- Conversacion abierta multi-turno mediante plantilla de chat, con linea de sistema por defecto "you are teeny.".
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de contenido creativo para un personaje ficticio: el modelo produce posts, guiones y respuestas coherentes con la voz de "teeny", util para escritura asistida de ficcion o proyectos de narrativa transmedia.
- Prototipado de chatbots de personalidad: sirve como banco de pruebas de bajo coste (CPU, 361 M de parametros) para validar si una voz concreta funciona antes de invertir en modelos mayores.
- Reescritura estilistica de textos: la tarea "rewrite this in your voice" permite transformar noticias o textos neutros en un registro humoristico y conspiranoico, util para satira o parodia.
- Generacion de guiones y sketches: la plantilla de guion corto permite producir escenas breves con dialogos del personaje para videos o podcasts.
- Experimentacion academica con generacion de datos sinteticos: el modelo es un caso documentado de ajuste fino con datos generados por otro LLM y filtrado heuristico, replicable en entornos sin GPU.
- Demos y arte generativo: por su tamano reducido y licencia Apache-2.0, puede desplegarse en una demo web o instalacion artistica que reaccione a noticias o temas introducidos por el usuario.
- Educacion sobre sesgos y filtrado: el propio model card documenta fallos (cifras incorrectas, contenido filtrado) que lo convierten en un ejemplo practico de las limitaciones de los modelos pequenos ajustados con datos sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta evaluacion cualitativa mediante muestras seleccionadas de 3-4 intentos por prompt y una comparacion lado a lado con la version anterior ("round 2") en el archivo `samples.txt`, sin metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,75-1 GB para los pesos (361,8 M de parametros), mas overhead de activaciones y cache KV segun la longitud de contexto.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU, dado que el modelo fue entrenado en CPU.
- GPU recomendadas: no se requiere GPU dedicada; una RTX 4090 o A100 no aportan ventaja significativa frente a una GPU de gama media por el reducido tamano del modelo.
- Opciones de despliegue: `transformers` con safetensors (metodo documentado, sin codigo remoto); compatible con llama.cpp/Ollama y vLLM si se convierte a los formatos correspondientes (no documentado por el autor).
- Latencia y throughput estimados: no disponibles. El entrenamiento en 48 nucleos de CPU en 80 minutos sugiere inferencia viable en CPU para uso interactivo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| embryo (teenydroid) | 361,8 M | No disponible | Apache-2.0 | Personalidad/estilo "teeny" | Hugging Face, 969 descargas |
| SmolLM2-360M-Instruct (modelo base) | 361,8 M | No disponible en la informacion | Apache-2.0 | Instrucciones generales | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.700 M (aprox.) | No disponible en la informacion | Apache-2.0 | Instrucciones generales | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para embryo ni datos de rendimiento en la informacion proporcionada para los modelos de referencia. La diferencia principal con el modelo base es la especializacion en una voz concreta a costa de capacidades generales y fidelidad factual.

## Limitaciones y advertencias

- Modelo de nicho y experimental: no es adecuado para tareas de proposito general, atencion al cliente real ni produccion seria.
- Alucinacion factual documentada: en el ejemplo de resumen, el modelo cambio el dato "144 veces al dia" por "143", y el autor lo reconoce explicitamente en la seccion "Known failures".
- Riesgo de generar direcciones de correo inventadas: se mitiga parcialmente con `bad_words_ids` bloqueando los tokens con "@", pero no elimina el problema.
- Contenido potencialmente ofensivo: el modelo esta entrenado para producir humor negro, conspiraciones y "thirst" (insinuacion sexual); puede generar material inapropiado en contextos profesionales.
- Solo idioma ingles: no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto no documentada: se desconoce la ventana efectiva y el comportamiento en conversaciones largas.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir derechos o normas de las plataformas; la responsabilidad recae en el usuario.
- Entrenado con datos sinteticos generados por GLM-5.3 Flash y filtrados heuristicamente: los sesgos del modelo generador pueden haberse transferido al modelo final.
- El personaje y su voz son propiedad creativa del autor; el uso del nombre o la personalidad en productos comerciales puede requerir consideracion adicional aunque la licencia del modelo sea permisiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teenydroid/embryo
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
