# tetiai/euphon-vad-r

## Resumen

Euphon VAD-R es un modelo compacto de detección de actividad de voz (VAD) y gestión de turnos diseñado específicamente para agentes de voz en tiempo real. Lo desarrolla TetiAI S.r.l. (Milán) y se distribuye en formato ONNX bajo licencia Apache 2.0. A diferencia de un VAD clásico, que solo detecta si hay voz, este modelo emite cada 20 ms un conjunto de señales orientadas al diálogo: inicio y fin de habla, fin de turno, interrupción (barge-in), respuestas breves de escucha (backchannel), y señales acústicas como risa o voz elevada.

Con 6,52 millones de parámetros, el modelo procesa dos flujos de audio simultáneos (micrófono del usuario tras cancelación de eco y reproducción del agente) a 16 kHz mono, y no requiere conocer el idioma. Su relevancia actual reside en que resuelve el problema del "turn-taking" en agentes de voz full-duplex: decidir cuándo el usuario ha terminado de hablar, cuándo una interrupción es real y cuándo solo es un "mm-hm" que no debe cortar al agente. El modelo se publica con pesos int8 (9,4 MB) y fp32 (27,9 MB), umbrales de decisión incluidos, y un informe técnico en Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de streaming para audio (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 6,52 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesamiento en streaming con salida cada 20 ms sin look-ahead |
| Tipos de cuantizacion | int8 y fp32 |
| Idiomas soportados | 29 idiomas: ar, bn, da, de, en, es, fi, fr, he, hi, id, it, ja, ka, kk, ko, mr, nl, no, pl, pt, ru, sw, tr, uk, vi, xh, zh, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8: 9,4 MB; fp32: 27,9 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de capas, mecanismo de atención o diseño de la red). Sí se especifica que opera en streaming con una resolución temporal de 20 ms, sin look-ahead, y que recibe dos entradas de audio simultáneas: el micrófono del usuario (tras cancelación de eco) y la reproducción del agente. La salida es un frame cada 20 ms que el runtime convierte en eventos discretos. Los umbrales de decisión están incluidos en el modelo y se eligieron simulando el runtime sobre llamadas de validación.

El entrenamiento utilizó exclusivamente datos cuya licencia permite entrenamiento comercial, según una auditoría documentada en `DATA_SOURCES.md`. Las fuentes incluyen FLEURS (CC BY 4.0, habla leída en 102 idiomas), Smart Turn v3.2 data (CC BY 4.0, fin de turno en 23 idiomas, excluyendo subconjuntos de Orpheus TTS), Basis Conversations 1500 (Basis Data License 1.0, llamadas reales en 22 idiomas con etiquetas humanas de turn-taking) y Basis Global Emotions (Basis Data License 1.0, estilos de habla). No se indica en la información proporcionada si hubo fases de RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Detección de actividad de voz (VAD) en streaming con resolución de 20 ms.
- Detección de fin de turno (end-of-turn) para decidir cuándo el agente debe responder.
- Detección de interrupciones reales (barge-in) frente a respuestas breves del oyente (backchannel), evitando cortes innecesarios al agente.
- Emisión de eventos discretos: `speech_start`, `speech_end`, `end_of_turn`, `barge_in`, `user_backchannel`, `backchannel {concept}`, `filler`, `user_laugh`, `raised_voice`, `whisper`, `filled_pause`.
- Señales de concepto de reacción para backchannels: `continuer`, `agreement`, `understanding`, `surprise`, `empathy`, `laugh_along`, `thinking`, que la aplicación renderiza en su idioma y voz.
- Procesamiento de dos flujos de audio simultáneos (usuario y agente) para soportar diálogo full-duplex.
- Operación independiente del idioma: no recibe ni emite identificador de idioma.
- Funcionamiento con cualquier tamaño de chunk de audio a 16 kHz mono float32.
- No es un reconocedor de emociones: no produce salida de emoción ni se entrenó con etiquetas emocionales.

## Casos de uso

- Agentes de voz en atención al cliente: el modelo decide si el usuario ha terminado su turno (`end_of_turn`) o si solo ha hecho una pausa, permitiendo respuestas con latencia mediana de 600 ms con el umbral por defecto y sin cortar más del 10% de las pausas del usuario.
- Sistemas de voz full-duplex con barge-in: cuando el usuario interrumpe mientras el agente habla, el modelo distingue una interrupción real (detecta el 71% en llamadas reales) de un "sí" o "mm-hm" (`user_backchannel`), evitando que el agente se detenga ante reacciones breves.
- Asistentes de voz con reacciones naturales: el evento `backchannel {concept}` indica momentos adecuados para que el agente emita una reacción breve (confirmación, empatía, risa compartida) mientras el usuario habla, mejorando la percepción de escucha activa.
- Gestión de latencia en pipelines de voz: el evento `filler` se dispara 700 ms después de `end_of_turn` si la respuesta del LLM aún no está lista, permitiendo emitir un "hmm..." para mantener la naturalidad de la conversación.
- Integración en frameworks de agentes de voz (por ejemplo, Pipecat): el modelo se instala como paquete Python (`pip install "git+https://huggingface.co/tetiai/euphon-vad-r"`) y expone una clase `Listener` con `push(user_chunk, agent_chunk)` que devuelve eventos en JSON, facilitando su inserción en pipelines existentes.
- Despliegue en dispositivos con recursos limitados: con 6,52 M de parámetros y un modelo int8 de 9,4 MB, cabe en CPU de un solo hilo con 3,3 ms de cómputo por cada 20 ms de audio, lo que permite ejecutarlo en edge o en servidores sin GPU.
- Detección de señales acústicas para moderación o análisis: los eventos `raised_voice`, `whisper`, `user_laugh` y `filled_pause` pueden alimentar sistemas de análisis de conversaciones o ajustes dinámicos del comportamiento del agente.
- Soporte multilingüe en agentes globales: al no requerir idioma de entrada y estar evaluado en 29 idiomas, puede desplegarse en un mismo pipeline para usuarios en árabe, hindi, japonés, español, alemán, etc., sin modelos separados por idioma.

## Benchmarks y rendimiento

| Prueba held-out | Euphon VAD-R | Referencia |
|---|---|---|
| Actividad de voz, 20 idiomas, limpio / ruido / música / eco del agente (AUC) | 0,983 | Silero VAD v6.3: 0,963 |
| Fin de turno en llamadas reales (AUC) | 0,692 | Smart Turn v3.2: 0,589 |
| Fin de turno en clips de test propios de Smart Turn, 23 idiomas (AUC) | 0,902 | Smart Turn v3.2: 0,967 |
| Barge-in detectado mientras el agente habla / falsos cortes (llamadas reales) | 71% / 12% | No disponible |
| CPU por 20 ms de audio (int8, un hilo) | 3,3 ms | No disponible |

Tabla de umbral de fin de turno (`eot_threshold`) y su efecto sobre la responsividad:

| `eot_threshold` | Pausas cortadas | Cambios de turno cerrados por el modelo | Latencia mediana |
|---|---|---|---|
| 0,67 | ≤ 5% | 32% | 760 ms |
| 0,57 (por defecto) | ≤ 10% | 45% | 600 ms |
| 0,47 | ≤ 20% | 61% | 480 ms |
| 0,40 | ≤ 30% | 70% | 360 ms |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa 9,4 MB y el fp32 27,9 MB en memoria.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU. Cualquier GPU moderna puede ejecutarlo, pero no es necesario.
- Cabe en cualquier equipo consumer: con 3,3 ms de CPU por cada 20 ms de audio en int8 y un solo hilo, funciona en portátiles, Raspberry Pi y servidores sin aceleración.
- Opciones de despliegue: paquete Python oficial (`euphon_vadr.listener.Listener`), línea de comandos (`euphon-vad-r user.wav --agent agent.wav`), y el formato ONNX permite integración con runtimes ONNX Runtime, vLLM/TGI no aplican (no es un LLM), y no se menciona soporte para llama.cpp u Ollama.
- Latencia y throughput: latencia mediana de fin de turno de 600 ms con el umbral por defecto (rango de 360 ms a 760 ms según umbral); 3,3 ms de CPU por frame de 20 ms en int8 con un hilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento VAD (AUC) | Fin de turno (AUC, llamadas reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Euphon VAD-R | 6,52 M | Streaming, frame de 20 ms | 0,983 | 0,692 | Apache 2.0 | Hugging Face (ONNX) |
| Silero VAD v6.3 | No disponible | Streaming | 0,963 | No disponible | No disponible en la información | No disponible en la información |
| Smart Turn v3.2 | No disponible | Streaming | No disponible | 0,589 (0,967 en sus propios clips) | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- No es un reconocedor de emociones: no produce salida de emoción ni se entrenó con etiquetas emocionales. Bajo el Reglamento de IA de la UE, inferir emociones está prohibido en el trabajo y en la educación (Art. 5(1)(f)).
- Fin de turno: con la configuración por defecto, aproximadamente la mitad de los cambios de turno los cierra el modelo; el resto se cierran por el timeout de silencio.
- Barge-in: se detectan aproximadamente siete de cada diez interrupciones reales mientras el agente sigue hablando; el 12% de los cortes son falsos.
- Conceptos de reacción: solo se predicen parcialmente, con precisión balanceada de 0,32 a 0,42 frente a un azar de 0,14.
- Idiomas fuera de los 29 listados no están medidos.
- El rendimiento en fin de turno sobre los clips de test propios de Smart Turn (0,902) es inferior al de Smart Turn v3.2 (0,967), aunque superior en llamadas reales.
- Requiere cancelación de eco previa en la señal del micrófono para funcionar correctamente en modo full-duplex.
- La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento (fases de ajuste, número de tokens), lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/tetiai/euphon-vad-r
- Informe técnico (Zenodo): https://doi.org/10.5281/zenodo.25216456
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Smart Turn v3.2: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
- Dataset Basis Conversations 1500: https://huggingface.co/datasets/basis-ai/basis-conversations-1500
- Dataset Basis Global Emotions: https://huggingface.co/datasets/basis-ai/basis-global-emotions
- Repositorio de evaluación: `evaluation/report.md` (referenciado en la model card)
- Auditoría de datos: `DATA_SOURCES.md` (referenciado en la model card)
