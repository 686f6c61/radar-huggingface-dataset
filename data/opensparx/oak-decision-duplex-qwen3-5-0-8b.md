# OpenSparX/OAK-Decision-Duplex-Qwen3.5-0.8B

## Resumen

OAK-Decision-Duplex-Qwen3.5-0.8B es un adaptador LoRA (checkpoint de 4,07 MB con 1.017.088 parámetros entrenables) desarrollado por OpenSparX que actúa como árbitro de turno de palabra (*turn-taking*) en asistentes de voz full-duplex en mandarín. No genera texto: es un clasificador que decide, en una sola pasada forward, si el asistente debe responder, ignorar, esperar, aceptar un *backchannel* o detener la reproducción.

El problema que resuelve es concreto: una misma palabra ("好", "vale") puede ser una confirmación que exige respuesta o un simple asentimiento durante una locución en curso. El modelo se sitúa entre el ASR y el LLM de diálogo, leyendo la transcripción actual, la última intervención del asistente, el estado de reproducción y la finalidad del reconocimiento. Su decisión condiciona si se invoca al LLM y si se interrumpe la cola de audio.

Es relevante porque propone un mecanismo de arbitraje explícito y entrenado para sistemas de voz con barge-in, en lugar de heurísticas de VAD o umbrales de silencio. La versión publicada es v0.1 e incluye pesos, código de inferencia y entrenamiento, ejemplos sintéticos y resultados de evaluación por evento. Se apoya en el modelo base Qwen3.5-0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3.5-0.8B (24 capas de texto, 1.024 dimensiones ocultas); ruta de decisión con 3 consultas independientes de 256 dimensiones y scoring paralelo de opciones |
| Parametros totales | 1.017.088 parámetros entrenables en el checkpoint (4,07 MB); requiere el base Qwen3.5-0.8B completo |
| Parametros activos | No es MoE |
| Longitud de contexto | 96 tokens de entrada totales, con un máximo de 32 tokens para contexto previo; la transcripción tiene prioridad |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Mandarín (zh) para transcripciones de entrada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (duplex.safetensors) + duplex.json + runtime propio (jev_duplex/network.py) |

## Arquitectura y entrenamiento

El modelo no es un generador autoregresivo: es un cabezal de decisión acoplado al backbone Qwen3.5-0.8B. Se cachean las capas 1 a 23 y se aplica LoRA únicamente sobre Q, V y O de la capa 24, con rango 16, alpha 32 y dropout 0,05. La clasificación se realiza mediante tres consultas fijas de 256 dimensiones que leen un estado compartido de forma independiente, sin condicionarse entre sí, y puntúan opciones registradas en una sola pasada forward. El diseño toma la puntuación paralela de opciones de OAK-Decision Cabin y la lógica de turnos de Jev-Interaction.

Las decisiones cubiertas son tres: acción entre cinco clases (`reply`, `ignore`, `wait`, `backchannel`, `stop`), si se debe invocar al LLM (sí/no) y si se debe interrumpir la reproducción (sí/no). La política por defecto combina probabilidades con `reply_score = 0,6 × P(action = reply) + 0,4 × P(submit = yes)` y aplica un umbral de 0,90 para turnos finales, seleccionado sobre el conjunto de desarrollo. En transcripciones intermedias nunca se llama al LLM; durante la reproducción se permite corte anticipado si el score de parada es al menos 0,60 y el de interrupción al menos 0,55. Los hablantes de fondo conocidos, el eco y las entradas vacías se suprimen directamente. No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de cinco acciones de arbitraje conversacional: `reply`, `ignore`, `wait`, `backchannel` y `stop`.
- Decisión binaria de invocación al LLM y de interrupción de la reproducción, en la misma pasada forward que la clasificación de acción.
- Procesamiento de transcripciones parciales (interim) y finales, con marca explícita de finalidad.
- Condicionamiento por contexto: última frase del asistente, estado de reproducción, origen del audio y `turn_id` para revisiones de un mismo turno.
- Supresión de eventos no deseados: hablantes de fondo identificados, eco y entrada vacía.
- Gestión de un flujo JSONL de streaming con eventos repetidos, revisiones y barge-in.
- Solo mandarín; no cubre generación de texto, visión, audio ni tool calling (los gestiona la aplicación anfitriona).

## Casos de uso

- Asistentes de voz full-duplex con barge-in: el modelo se coloca entre el ASR y el LLM y decide si el usuario está pidiendo la palabra o solo asintiendo, evitando disparos prematuros de generación.
- Atención al cliente por voz: durante la locución de un menú o una explicación, "嗯嗯" no debe cortar y "帮我把早上好翻译成法语" sí, lo que reduce reseteos innecesarios del diálogo.
- Traducción e interpretación en tiempo real: el mismo enunciado ("好") se resuelve como confirmación tras una pregunta del asistente y como backchannel durante una locución, lo que permite enrutar correctamente la petición al LLM.
- Interrupción explícita de reproducción: una orden como "先别说了" activa `stop` sin abrir un nuevo turno de generación, útil en altares de narración larga donde el coste de una respuesta completa es alto.
- Enrutado de peticiones en pipelines de voz con coste por token: al bloquear llamadas al LLM en backchannels y transcripciones parciales, se reduce el gasto en inferencia y la latencia percibida.
- Filtrado de ruido conversacional en entornos con terceros: los hablantes de fondo conocidos y el eco se suprimen, lo que evita suplantaciones accidentales en oficinas o espacios compartidos.
- Evaluación y depuración de sistemas de voz: la versión 0.1 incluye trazas por evento y un conjunto de evaluación independiente que permite auditar decisiones de corte en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El checkpoint propio ocupa 4,07 MB y puede ejecutarse en CPU; su coste dominante es el modelo base Qwen3.5-0.8B, que debe cargarse completo.
- Con un base de 0,8B, la inferencia cabe en cualquier GPU de consumo; en fp16 el peso del base ronda los 1,6 GB de VRAM, más el estado de KV para hasta 96 tokens, lo que se mantiene muy por debajo de los 8 GB de tarjetas integradas como la RTX 3060 de 8 GB o superiores.
- Para despliegue de alto throughput en servidor se recomienda GPU de datacenter (A100, H100) o L40S, aunque el margen frente a una RTX 4090 es amplio.
- Opciones de despliegue: runtime propio `jev_duplex` (incluye `demo`, `serve` y `Judge`); el servicio de streaming acepta un endpoint compatible con OpenAI (`--base-url`, `--llm`) para el LLM downstream. No se documenta soporte para llama.cpp, vLLM u Ollama en la información disponible.
- Latencia y throughput no disponibles en la documentación. La arquitectura se describe como de una sola pasada forward sin decodificación autoregresiva, y las transcripciones intermedias no invocan al LLM, lo que reduce el coste por evento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OAK-Decision-Duplex-Qwen3.5-0.8B | 1.017.088 entrenables sobre base 0,8B | 96 tokens de entrada | Arbitraje de turno en mandarín (5 acciones + 2 binarias) | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| OAK-Decision Cabin (Qwen3.5-0.8B) | No disponible | No disponible | Puntuación paralela de opciones compartida; referencia de diseño | No disponible en la información | Hugging Face |
| Jev-Interaction | No disponible | No disponible | Lógica de decisiones de turno (base conceptual) | No disponible en la información | GitHub (native-bond-lab) |
| Alternativas de detección de turno por VAD (familia Silero, WebRTC VAD) | No aplica | Ventana temporal | Detección de actividad de voz, no arbitraje semántico | Varía | Ecosistema web |

La diferencia clave frente a un VAD es que OAK-Decision-Duplex usa contenido semántico y contexto de la última frase del asistente; un VAD solo detecta energía acústica y no distingue un backchannel de un mandato. Frente a OAK-Decision Cabin, aquí las preguntas están fijadas a tres consultas registradas en lugar de ser un mecanismo general de scoring.

## Limitaciones y advertencias

- Solo consume transcripciones en mandarín; el rendimiento con otros idiomas no está documentado.
- La ventana es de 96 tokens totales, con 32 para contexto previo, por lo que no maneja historiales largos ni referencias anafóricas a turnos antiguos.
- El umbral 0,90 se seleccionó sobre un conjunto de desarrollo concreto; puede requerir recalibración en otros dominios y acentos, y no hay datos de generalización fuera de ese conjunto.
- El modelo no gestiona audio, AEC, diarización ni reproducción: la aplicación anfitriona debe proveerlos y reportar correctamente los campos `playing`, `final` y `source`.
- Los hablantes de fondo solo se suprimen si llegan identificados; un tercero no etiquetado puede ser tratado como usuario.
- Riesgo de falso positivo en saludos ambiguos o respuestas cortas ("好", "嗯") cuando el contexto del asistente está vacío o es muy corto.
- Es un modelo v0.1 con 0 descargas y 1 like en el momento del registro, por lo que conviene tratarlo como experimental antes de ponerlo en producción.
- Los pesos publicados son solo el adaptador; sin el Qwen3.5-0.8B base (y su licencia correspondiente) no funciona.
- La licencia Apache 2.0 del adaptador no exime de cumplir la licencia y condiciones del modelo base.

## Enlaces

- [OpenSparX/OAK-Decision-Duplex-Qwen3.5-0.8B en Hugging Face](https://huggingface.co/OpenSparX/OAK-Decision-Duplex-Qwen3.5-0.8B)
- [Modelo base Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [OAK-Decision Cabin (referencia de arquitectura)](https://huggingface.co/OpenSparX/OAK-Decision-cabin-qwen3.5-0.8b)
- [Jev-Interaction (repositorio, guía en chino)](https://github.com/native-bond-lab/Jev-Interaction/blob/main/README.zh-CN.md)
- [Jev-Interaction (repositorio raíz)](https://github.com/native-bond-lab/Jev-Interaction)
- Alternativas del propio repositorio: `assets/cover.png`, `assets/architecture.png`, `docs/stream.md`, `docs/guide.en.md`, `model/duplex.safetensors`, `model/duplex.json` y `jev_duplex/network.py` dentro del repositorio del modelo.
