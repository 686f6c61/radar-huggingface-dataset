# tetiai/euphon-vad-r

## Resumen
Euphon VAD-R es un detector de actividad de voz (VAD) en streaming desarrollado por TetiAI S.r.l. (Milan) que amplía la detección clásica de voz con gestión de turnos de conversación y reacciones del oyente. Cada 20 ms emite un frame sin look-ahead que el runtime convierte en eventos: inicio y fin de habla, fin de turno (`end_of_turn`), interrupción (`barge_in`), respuesta breve del oyente (`user_backchannel`), punto donde encaja una reacción del agente (`backchannel`), relleno (`filler`) y señales acústicas como risa, voz elevada, susurro o pausa rellena.

El modelo lee simultáneamente el micrófono del usuario (tras cancelación de eco) y la reproducción del agente, ambos a 16 kHz mono, y no recibe ni emite información de idioma. Con 6,52 M de parámetros, se distribuye en ONNX int8 (9,4 MB) y fp32 (27,9 MB) con umbrales de decisión incluidos, y está pensado para ejecutarse en CPU (3,3 ms por cada 20 ms de audio en int8 con un hilo).

Su relevancia actual radica en resolver el problema de la toma de turno en agentes de voz full-duplex: distinguir una interrupción real de una reacción breve del oyente, decidir cuándo responder y cuándo callar, y hacerlo en 29 idiomas sin modelo de idioma explícito. La versión 1.1 reduce las pausas cortadas erróneamente del 17,3% al 9,5% con la misma espera media (0,86 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo en streaming, salida por frame cada 20 ms, sin look-ahead) |
| Parametros totales | 6,52 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por frames de 20 ms en streaming) |
| Tipos de cuantizacion | ONNX int8 (9,4 MB) y fp32 (27,9 MB) |
| Idiomas soportados | 29 idiomas en metadatos: ar, bn, da, de, en, es, fi, fr, he, hi, id, it, ja, ka, kk, ko, mr, nl, no, pl, pt, ru, sw, tr, uk, vi, xh, zh, zu (sin entrada de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32) |
| Entrada | micrófono del usuario (tras cancelación de eco) y reproducción del agente, 16 kHz mono, cualquier tamaño de chunk |
| Salida | un frame cada 20 ms, convertido en eventos por el runtime |
| Desarrollador | TetiAI S.r.l., Milan |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna del modelo en la información disponible; se describe como un modelo compacto de streaming que emite una salida por frame cada 20 ms sin look-ahead, con umbrales de decisión incluidos en los ficheros ONNX. El runtime convierte esos frames en eventos discretos (`speech_start`, `speech_end`, `end_of_turn`, `barge_in`, `user_backchannel`, `backchannel`, `filler`, `user_laugh`, `raised_voice`, `whisper`, `filled_pause`).

El entrenamiento utiliza múltiples datasets de conversaciones y audio multilingüe: `google/fleurs`, `pipecat-ai/smart-turn-data-v3.2-train`, `basis-ai/basis-conversations-1500`, `basis-ai/basis-global-emotions`, varias muestras de conversaciones de `datahiveai` (inglés, inglés US, italiano, árabe, ruso, hindi, indonesio, vietnamita y multilingüe) y `TheAgenticDataCompany/open-yap-1k`. No se especifican el número de tokens, la composición exacta del dataset ni si se aplicó RLHF o DPO. La versión 1.1 corrige un sesgo de entrenamiento de la 1.0: en las conversaciones de entrenamiento y test el canal del agente se abría 150 ms antes de que el agente hablase, una señal inexistente en llamadas reales; al medir sin ella, el AUC de fin de turno en llamadas reales es 0,672 en lugar de 0,692.

## Capacidades
- Detección de actividad de voz (VAD) en streaming con salida cada 20 ms y sin look-ahead.
- Detección de fin de turno (`end_of_turn`) para decidir cuándo debe responder el agente.
- Detección de interrupción (`barge_in`) cuando el usuario toma la palabra mientras el agente habla.
- Distinción entre interrupción real y respuesta breve del oyente (`user_backchannel`) para que el agente siga hablando.
- Señalización de puntos donde encaja una reacción breve del agente (`backchannel`), sin elegir las palabras.
- Evento `filler` cuando la respuesta se retrasa 700 ms tras `end_of_turn`.
- Señales acústicas del habla del usuario: risa (`user_laugh`), voz elevada (`raised_voice`), susurro (`whisper`) y pausa rellena (`filled_pause`).
- Procesamiento conjunto de dos canales: micrófono del usuario y reproducción del agente.
- Multilingüe sin entrada de idioma explícita; resultados reportados para 29 idiomas.
- Ejecución en CPU con latencia baja (3,3 ms por 20 ms de audio en int8, un hilo).
- Integración mediante paquete Python (`euphon_vadr.listener.Listener`) y línea de comandos (`euphon-vad-r user.wav --agent agent.wav`).
- No incluye generación de texto, razonamiento, código, visión ni tool calling: es un modelo de audio especializado.

## Casos de uso
- Agentes de voz full-duplex en atención al cliente: el modelo decide cuándo el usuario ha terminado su turno (`end_of_turn`) y cuándo una superposición es una interrupción real (`barge_in`) frente a un "sí" o "mm-hm" (`user_backchannel`), evitando que el agente se calle o responda antes de tiempo.
- Sistemas de barge-in en asistentes de voz: con una tasa de captura del 71% de interrupciones y un 12% de paradas falsas en llamadas reales, permite cortar la reproducción del agente solo cuando el usuario toma la palabra de verdad.
- Reacciones naturales del agente: el evento `backchannel` indica dónde encaja una reacción breve ("mm-hm", "ya") mientras el usuario sigue hablando; la aplicación elige las palabras con un transcript en vivo, un modelo de decisión pequeño o un LLM rápido.
- Gestión de latencia en pipelines de voz: el evento `filler` a los 700 ms tras `end_of_turn` permite emitir un relleno ("hmm...") cuando la respuesta del LLM tarda, manteniendo la naturalidad de la conversación.
- Análisis de llamadas y control de calidad: las señales acústicas (`user_laugh`, `raised_voice`, `whisper`, `filled_pause`) permiten detectar emociones o estados del hablante en grabaciones o en tiempo real para enrutar llamadas o marcar incidencias.
- Detección de voz robusta en entornos ruidosos: con AUC 0,983 en 20 idiomas en condiciones limpias, con ruido, música y eco del agente, es adecuado como VAD previo a pipelines de ASR en aplicaciones multilingües.
- Integración en frameworks de agentes de voz: al aceptar cualquier tamaño de chunk a 16 kHz mono y ejecutarse en CPU, se puede insertar en pipelines existentes (por ejemplo, basados en Pipecat) sin GPU dedicada.
- Demos y prototipos en navegador: el modelo se ejecuta en ONNX y la demo pública procesa audio en el navegador sin enviar el audio fuera del dispositivo, útil para validar experiencias de voz antes de desplegar.

## Benchmarks y rendimiento

| Prueba held-out | Euphon VAD-R | Referencia |
|---|---|---|
| Actividad de voz, 20 idiomas, limpio / ruido / música / eco del agente (AUC) | 0,983 | Silero VAD v6.3: 0,963 |
| Fin de turno en llamadas reales (AUC) | 0,672 | Smart Turn v3.2: 0,589 |
| Pausas cortadas erróneamente / espera media, ajustes por defecto, 14 idiomas (eot-bench) | 9,5% / 0,86 s | versión 1.0: 17,3% / 0,89 s |
| Fin de turno en los clips de test propios de Smart Turn, 23 idiomas (AUC) | 0,902 | Smart Turn v3.2: 0,967 |
| Barge-in capturado mientras habla el agente / paradas falsas (llamadas reales) | 71% / 12% | no disponible |
| Reacciones a menos de un segundo de las de un oyente real, mismo número de reacciones (inglés) | 12,1% | aleatorio con las mismas reglas: 6,5% |
| CPU por 20 ms de audio (int8, un hilo) | 3,3 ms | no disponible |

## Requisitos de hardware
- Inferencia en CPU: 3,3 ms por cada 20 ms de audio en int8 con un solo hilo, lo que deja margen amplio para tiempo real en CPU convencional.
- VRAM: no requiere GPU; el modelo int8 ocupa 9,4 MB y el fp32 27,9 MB en disco/memoria.
- GPU recomendadas: no aplica; no se reportan requisitos de GPU. Cualquier GPU puede ejecutar ONNX Runtime, pero no es necesaria.
- Cabe en cualquier equipo consumer, incluidos dispositivos de borde y navegadores (la demo oficial funciona en el navegador).
- Opciones de despliegue: ONNX Runtime a través del paquete Python `euphon_vadr` (instalable con `pip install "git+https://huggingface.co/tetiai/euphon-vad-r"`) y línea de comandos `euphon-vad-r`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de audio de este tipo.
- Latencia y throughput: 3,3 ms de CPU por cada 20 ms de audio (int8, un hilo); el modelo emite una salida cada 20 ms sin look-ahead. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphon VAD-R | 6,52 M | streaming por frames de 20 ms | VAD AUC 0,983 (20 idiomas); fin de turno en llamadas reales AUC 0,672; barge-in 71% / 12% | Apache 2.0 | Hugging Face, ONNX int8/fp32, demo en navegador |
| Silero VAD v6.3 | no disponible | no disponible | VAD AUC 0,963 (referencia en la prueba de 20 idiomas) | no disponible | no disponible en la información proporcionada |
| Smart Turn v3.2 | no disponible | no disponible | Fin de turno AUC 0,967 en sus propios clips (23 idiomas); 0,589 en llamadas reales | no disponible | no disponible en la información proporcionada |

Euphon VAD-R se diferencia de los VAD clásicos como Silero por añadir gestión de turnos, barge-in, backchannel y señales acústicas, y de modelos de fin de turno como Smart Turn por combinar esas funciones en un único modelo compacto con salida en streaming cada 20 ms y ejecución en CPU.

## Limitaciones y advertencias
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí hay errores de decisión: con los ajustes por defecto se corta erróneamente el 9,5% de las pausas del usuario y la espera media hasta responder es de 0,86 s; no se responde antes de 0,6 s de silencio.
- En llamadas reales, el AUC de fin de turno es 0,672, inferior al 0,902 obtenido en los clips de test de Smart Turn; el rendimiento depende del dominio y del tipo de conversación.
- El evento `backchannel` solo indica dónde encaja una reacción, no qué decir; con el mismo número de reacciones que un oyente real, solo el 12,1% cae a menos de un segundo de una reacción real (6,5% al azar). La elección de palabras requiere un componente adicional (transcript en vivo, modelo de decisión o LLM).
- En la versión 1.0 los tipos de reacción (siete categorías) no eran fiables y se sustituyeron por un único evento `backchannel`; no deben usarse los tipos de la 1.0.
- La corrección de la 1.0 indica que los resultados de reacción de esa versión estaban inflados por una señal de entrenamiento inexistente en llamadas reales (apertura del canal del agente 150 ms antes); conviene no mezclar métricas de ambas versiones.
- Requiere cancelación de eco previa en el canal del micrófono del usuario; la entrada debe ser 16 kHz mono.
- No se especifican sesgos conocidos, número de tokens de entrenamiento ni composición detallada del dataset.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- No es un modelo de propósito general: no genera texto, no hace razonamiento, código, visión ni tool calling.

## Enlaces
- Hugging Face: https://huggingface.co/tetiai/euphon-vad-r
- Demo en vivo (Hugging Face Space): https://huggingface.co/spaces/tetiai/euphon-vad-r
- Informe técnico (Zenodo): https://doi.org/10.5281/zenodo.25344354
- Licencia: https://huggingface.co/tetiai/euphon-vad-r/blob/main/LICENSE
- eot-bench (LiveKit): https://github.com/livekit/eot-bench
- Instalación del paquete: `pip install "git+https://huggingface.co/tetiai/euphon-vad-r"`
