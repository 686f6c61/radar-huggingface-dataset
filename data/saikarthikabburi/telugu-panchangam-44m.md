# saikarthikabburi/telugu-panchangam-44m

## Resumen

Telugu Panchangam 44M es un modelo de lenguaje de 43,8 millones de parametros con arquitectura Llama, entrenado desde cero por saikarthikabburi para responder preguntas sobre el Panchangam telugu (el calendario astronomico y ritual de tradicion hindu) en telugu, ingles y telugu romanizado. El modelo no almacena los calculos astronomicos: genera llamadas a herramientas (tool calling) que delega en un motor de calculo externo, y despues convierte el resultado en una respuesta en lenguaje natural.

Su relevancia radica en dos aspectos: demuestra que es posible especializar un modelo pequeno en un dominio muy concreto con un presupuesto de entrenamiento minimo (876 millones de tokens en menos de 10 horas sobre una RTX 4050 de 6 GB), y lo hace con un enfoque de agente basado en herramientas en lugar de memorizacion, lo que reduce las alucinaciones de fechas y horas. La ventana de contexto es de 1.024 tokens y el modelo esta pensado para una sola pregunta por turno, no para conversaciones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (RMSNorm, RoPE, SwiGLU, grouped-query attention, embeddings atados) |
| Parametros totales | 43.790.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16 safetensors; carga como float32) |
| Idiomas soportados | telugu (te), ingles (en) y telugu romanizado |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (float16) |
| Capas / anchura | 12 capas, anchura 512, 8 cabezas query y 4 key/value, feed-forward 1.408 |
| Tokenizador | BPE a nivel de byte, 16.384 tokens, entrenado para el proyecto |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de Llama con normalizacion RMSNorm, codificacion posicional rotatoria (RoPE), activacion SwiGLU, atencion con query grouping (8 cabezas query y 4 key/value) y embeddings atados entre entrada y salida. Fue escrito y entrenado en PyTorch puro y posteriormente convertido al formato Llama; segun el autor, la version convertida elige el mismo siguiente token que el original en cada paso de las 145 respuestas de prueba.

El entrenamiento se divide en dos fases. La preentrenacion consumio 876 millones de tokens en 9 horas y 45 minutos sobre una unica RTX 4050 de portatil con 6 GB de VRAM. El ajuste fino uso aproximadamente 40.000 conversaciones generadas de pregunta, llamada a herramienta y respuesta, durante 14 minutos, mezclando texto de preentrenamiento para preservar el telugu. Las fuentes de datos son AI4Bharat Sangraha (texto web telugu y telugu romanizado, CC-BY-4.0), Wikipedia en telugu y Simple English (CC-BY-SA-3.0), AI4Bharat Aksharantar (pares de palabras para grafias romanizadas, CC-BY) y texto y conversaciones de Panchangam generados con el motor del propio proyecto. El texto se limpio, filtro y romanizo parcialmente antes del entrenamiento. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto en telugu, ingles y telugu romanizado, con foco en preguntas del dominio Panchangam.
- Tool calling / function calling: el modelo emite una llamada estructurada en JSON cuando necesita datos astronomicos (por ejemplo `{"date":"tomorrow","city":"hyderabad","fields":["rahu_kalam"]}`) precedida del token especial `<|tool_call|>`.
- Razonamiento de un solo paso orientado a agentes: interpreta la pregunta, decide si llamar a la herramienta, y con el resultado redacta la respuesta final.
- Conversacion de un unico turno: el formato de mensaje de sistema debe ser exactamente `today: 2026-12-20 (Sunday). default city: hyderabad`; no gestiona chats largos.
- Capacidad de rechazo (declinar) cuando la pregunta queda fuera del dominio, aunque con tasa de exito limitada (44% en el conjunto de prueba).
- Capacidad de small talk sin invocar la herramienta (50% en el conjunto de prueba).
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta diaria de Rahu Kalam y otros periodos: un usuario pregunta en telugu romanizado ("repu rahukalam eppudu?") y el modelo genera la llamada a la herramienta con fecha y ciudad; el motor calcula los intervalos y el modelo redacta la respuesta. Es el caso de uso principal y para el que fue entrenado.
- Integracion en una app de calendario o asistente movil: el modelo ocupa menos de 100 MB en disco y responde en unos 0,8 s en CPU de portatil (Intel i7-13620H), lo que permite ejecutarlo en local sin GPU ni conexion.
- Bot de consulta para templos o comunidades telugu: con una interfaz que muestre la llamada a la herramienta junto a la respuesta, se pueden resolver preguntas sobre horas auspiciosas en las 15 ciudades cubiertas (13 de Andhra Pradesh y Telangana, mas Chennai y Bengaluru).
- Filtro de intencion en un pipeline mayor: usar el modelo como clasificador ligero que decide si una pregunta del usuario requiere el motor de calculo o es small talk, antes de invocar un modelo mayor.
- Prototipado de agentes con tool calling en entornos con recursos muy limitados: sirve como banco de pruebas para disenar formatos de llamada a herramientas y evaluar tasas de acierto sin coste de GPU.
- Educacion e investigacion sobre modelos de dominio: el proyecto documenta el pipeline completo (tokenizador propio, preentrenamiento y ajuste fino) y sirve como referencia reproducible para entrenar modelos especializados de menos de 50 millones de parametros.
- Normalizacion de telugu romanizado: al haber sido entrenado con datos de Aksharantar, puede apoyar tareas de transliteracion o generacion de variantes romanizadas dentro del dominio.

## Benchmarks y rendimiento

Evaluacion sobre 145 preguntas escritas a mano, ninguna usada en entrenamiento:

| Metrica | Este modelo | Mismo modelo base ajustado sin herramienta |
|---|---:|---:|
| Respuesta correcta (119 preguntas con respuesta valida) | 82% | 17% |
| Declina cuando debe (16 preguntas) | 44% | 31% |
| Responde small talk sin llamar a la herramienta (10 preguntas) | 50% | 70% |

"Correcto" significa que todas las horas y nombres de la respuesta son exactos y que no se inventa ninguna hora. El autor advierte que las categorias pequenas varian varios puntos por pregunta. En CPU de portatil (Intel i7-13620H) una respuesta tarda aproximadamente 0,8 s.

## Requisitos de hardware

- VRAM estimada: menos de 0,2 GB en float16 (43,8 M de parametros, unos 88 MB de pesos); en float32, unos 175 MB.
- GPU recomendadas: cualquier GPU consumer sirve; el propio autor lo entreno en una RTX 4050 de 6 GB. Tambien funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer, incluso en iGPU con memoria compartida, y en Raspberry Pi de gama media-alta.
- Opciones de despliegue: transformers (libreria principal), text-generation-inference y endpoints compatibles segun los tags del Hub; tambien es viable convertirlo a GGUF para llama.cpp u Ollama, aunque el autor no lo distribuye en ese formato.
- Latencia y throughput: aproximadamente 0,8 s por respuesta en un Intel i7-13620H en CPU; no se han publicado datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telugu Panchangam 44M | 43,8 M | 1.024 | Dominio Panchangam con tool calling | CC-BY-SA-4.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 | Modelo generalista pequeno | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Gemma 3 270M | 270 M | 32.768 | Modelo generalista multilingue | Gemma Terms | Hugging Face |

No se dispone de benchmarks comparativos directos entre este modelo y los generalistas en el dominio Panchangam; los generalistas no cubren el calendario telugu de forma fiable sin herramientas adicionales. La ventaja del modelo es su tamano minimo y su especializacion; su desventaja, la ausencia de capacidades generales y de contexto largo.

## Limitaciones y advertencias

- El modelo no conoce el Panchangam por si mismo: sin el motor de calculo externo (alojado en el repositorio de GitHub del proyecto, no incluido en la descarga), no deben fiarse las horas ni fechas que escriba.
- Puede malinterpretar la pregunta y responder con seguridad: es posible que pida a la herramienta el elemento, la fecha o la ciudad equivocados. Se recomienda mostrar la llamada a la herramienta junto a la respuesta.
- Falla a menudo al declinar: ante preguntas fuera de dominio (fechas de festivales, horoscopos, otras ciudades) tiende a responder a una pregunta distinta en lugar de decir que no.
- La herramienta cubre 15 ciudades: 13 de Andhra Pradesh y Telangana, mas Chennai y Bengaluru.
- Los Panchangams varian entre tradiciones y editores; conviene contrastar con un sacerdote o un Panchangam impreso antes de depender de una hora para una ceremonia.
- No es un modelo de chat general: fue preentrenado con texto web y no ha recibido entrenamiento de seguridad, por lo que la salida libre puede ser incorrecta u ofensiva.
- La ventana de contexto es de solo 1.024 tokens y el modelo esta entrenado para una pregunta por turno; no soporta conversaciones multi-turno largas.
- Licencia CC-BY-SA-4.0 con clausula share-alike: cubre los archivos del repositorio, no el motor, que usa Swiss Ephemeris con sus propios terminos. El uso comercial requiere cumplir la atribucion y la puesta a disposicion de obras derivadas bajo la misma licencia.
- El formato del mensaje de sistema es rigido (`today: YYYY-MM-DD (Day). default city: <ciudad>`); desviarse de el degrada el comportamiento porque el modelo solo se entreno con esa forma.
- El conjunto de evaluacion lo escribio el propio autor y las categorias pequenas tienen alta varianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saikarthikabburi/telugu-panchangam-44m
- Repositorio del proyecto (motor de calculo y pagina de chat): https://github.com/abburisaikarthik/telugu-panchangam-llm
- Dataset AI4Bharat Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset AI4Bharat Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Swiss Ephemeris: https://www.astro.com/swisseph/
