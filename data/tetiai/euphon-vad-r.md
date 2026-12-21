# tetiai/euphon-vad-r

## Resumen

Euphon VAD-R es un modelo compacto de 6,52 millones de parámetros desarrollado por TetiAI S.r.l. (Milán) para detección de actividad vocal (VAD) y gestión de turnos en agentes de voz. A diferencia de un VAD clásico, que solo indica si hay voz, este modelo emite una decisión cada 20 ms sobre el estado de la conversación: si el usuario habla, si ha terminado su turno, si una superposición de voz es una interrupción real o solo una reacción breve del oyente ("sí", "mm-hm", una risa) y dónde encajaría una reacción del agente.

El modelo lee dos canales de audio simultáneamente —el micrófono del usuario (tras cancelación de eco) y la reproducción del propio agente— a 16 kHz mono, y no recibe ni emite información de idioma. Está pensado para agentes de voz full-duplex en streaming, donde la latencia y la precisión del cambio de turno determinan la naturalidad de la conversación. La versión 1.1 reduce a la mitad los cortes erróneos de pausas del usuario (del 17,3% al 9,5%) manteniendo una espera media de 0,86 s, y hace utilizable en producción la señal de backchannel.

Su relevancia actual radica en que resuelve un problema específico y mal cubierto por los VAD genéricos: distinguir una pausa de un final de turno y una interrupción real de una reacción de escucha, con un coste computacional de 3,3 ms de CPU por cada 20 ms de audio en int8 y un solo hilo. Se distribuye bajo licencia Apache 2.0 con pesos en ONNX (int8 y fp32) y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de audio en streaming; la model card no detalla la topología interna) |
| Parametros totales | 6,52 M (6.519.132 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en streaming con salida cada 20 ms y sin look-ahead) |
| Tipos de cuantizacion | int8 (ONNX, 9,4 MB) y fp32 (ONNX, 27,9 MB); pesos también en safetensors (26,1 MB) |
| Idiomas soportados | Sin entrada de idioma; resultados reportados para 29 idiomas: ar, bn, da, de, en, es, fi, fr, he, hi, id, it, ja, ka, kk, ko, mr, nl, no, pl, pt, ru, sw, tr, uk, vi, xh, zh, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32) y safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención o diseño de las entradas). Sí especifica el contrato de inferencia: entrada de dos canales de audio a 16 kHz mono en cualquier tamaño de chunk (micrófono del usuario tras cancelación de eco y reproducción del agente), salida de un frame cada 20 ms sin look-ahead, que el runtime convierte en eventos. Las decisiones y umbrales están incluidos en los ficheros ONNX.

Los datos de entrenamiento se componen de varios conjuntos públicos y propietarios: google/fleurs, pipecat-ai/smart-turn-data-v3.2-train, basis-ai/basis-conversations-1500, basis-ai/basis-global-emotions, muestras de conversaciones de datahiveai en inglés, inglés de EE. UU., italiano, árabe, ruso, hindi, indonesio, vietnamita y multilingüe, y TheAgenticDataCompany/open-yap-1k. No se indican el número total de horas, la composición exacta ni si hubo fases de ajuste con RLHF o DPO.

La versión 1.1 introduce dos cambios de diseño relevantes: el modelo decide tras 0,6 s de silencio en lugar de 0,2 s (con umbral más bajo), lo que reduce los cortes erróneos de pausas del 17,3% al 9,5% con la misma espera media (0,86 s frente a 0,89 s), a costa de no responder antes de 0,6 s; y sustituye siete tipos de reacción por un único evento `backchannel` que indica dónde encaja una reacción, dejando la elección de las palabras a la aplicación. Además, se corrige un artefacto de la versión 1.0: en los datos de entrenamiento y test el canal del agente se abría 150 ms antes de que el agente hablase, una señal inexistente en una llamada real; sin ese artefacto, el AUC de fin de turno en llamadas reales es 0,672 en lugar de 0,692.

## Capacidades

- Detección de actividad vocal (VAD) en streaming con salida cada 20 ms y sin look-ahead.
- Detección de fin de turno (end-of-turn) en conversaciones reales.
- Distinción entre interrupción real (barge-in) y reacción breve del oyente (backchannel: "sí", "mm-hm", risas).
- Señalización de dónde encajaría una reacción del agente (evento `backchannel`), sin elegir el contenido.
- Procesamiento conjunto de dos canales: micrófono del usuario y audio del agente, lo que permite detectar solapamientos y eco del agente.
- Funcionamiento independiente del idioma: no recibe ni emite identificador de idioma; resultados reportados en 29 idiomas.
- Integración con stacks de agentes de voz: Pipecat (`pipecat-euphon-vad-r`) y LiveKit Agents (`livekit-plugins-euphon-vad-r`), con extra `[reactions]` para seleccionar la reacción con el modelo compañero.
- No es un modelo de generación de texto ni de reconocimiento de voz: no transcribe ni produce lenguaje.

## Casos de uso

- Agentes de voz full-duplex en atención al cliente: el modelo decide cada 20 ms si el usuario sigue hablando o ha terminado, con una espera media de 0,86 s y solo un 9,5% de pausas cortadas erróneamente en los ajustes por defecto, lo que evita que el agente interrumpa a mitad de frase.
- Gestión de barge-in en asistentes telefónicos: cuando el usuario habla mientras el agente reproduce audio, el modelo captura el 71% de las interrupciones reales con un 12% de paradas falsas en llamadas reales, permitiendo cortar la reproducción solo cuando procede.
- Diferenciación de reacciones de escucha: en una conversación donde el usuario dice "mm-hm" o ríe mientras el agente habla, el modelo clasifica el solapamiento como backchannel en lugar de interrupción, evitando que el agente se detenga innecesariamente.
- Temporización de reacciones del agente: el evento `backchannel` indica dónde encaja una reacción breve; con el mismo número de reacciones que un oyente real, el 12,1% cae dentro de un segundo de una reacción humana real (frente al 6,5% aleatorio), lo que permite insertar "mm-hm" o "ya" en el momento adecuado.
- Pipelines de voz con Pipecat o LiveKit Agents: la instalación de `pipecat-euphon-vad-r` o `livekit-plugins-euphon-vad-r` añade actividad vocal, fin de turno, interrupciones reales y temporización de reacciones al framework sin escribir lógica de detección propia.
- Despliegue en el borde o en navegador: el modelo int8 ocupa 9,4 MB y consume 3,3 ms de CPU por cada 20 ms de audio en un solo hilo, lo que permite ejecutarlo en dispositivos con recursos limitados o en el cliente; la demo pública corre en el navegador sin enviar audio fuera del dispositivo.
- Filtrado de audio en entornos ruidosos: con AUC de 0,983 en actividad vocal sobre 20 idiomas en condiciones limpias, con ruido, con música y con eco del agente, es adecuado como etapa previa a un ASR en entornos domésticos o móviles.
- Evaluación comparativa de sistemas de turn-taking: el modelo se ha medido con el arnés público eot-bench de LiveKit, por lo que puede usarse como referencia en pruebas internas de latencia y cortes de pausa.

## Benchmarks y rendimiento

| Prueba held-out | Euphon VAD-R | Referencia |
|---|---|---|
| Actividad vocal, 20 idiomas, limpio / ruido / música / eco del agente (AUC) | 0,983 | Silero VAD v6.3: 0,963 |
| Fin de turno en llamadas reales (AUC) | 0,672 | Smart Turn v3.2: 0,589 |
| Pausas cortadas erróneamente / espera media, ajustes por defecto, 14 idiomas (eot-bench) | 9,5% / 0,86 s | versión 1.0: 17,3% / 0,89 s |
| Fin de turno en los clips de test propios de Smart Turn, 23 idiomas (AUC) | 0,902 | Smart Turn v3.2: 0,967 |
| Barge-in capturado mientras habla el agente / paradas falsas (llamadas reales) | 71% / 12% | no disponible |
| Reacciones dentro de un segundo de las de un oyente real, mismo número de reacciones (inglés) | 12,1% | aleatorio con las mismas reglas: 6,5% |
| CPU por 20 ms de audio (int8, un hilo) | 3,3 ms | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo int8 ocupa 9,4 MB y el fp32 27,9 MB en disco; la huella en memoria es del orden de decenas de MB, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090 o inferior) es sobrada y no aporta una ventaja relevante frente a CPU para este tamaño.
- Cabe en GPU consumer y en dispositivos embebidos: sí, con amplio margen; también se ejecuta en navegador según la demo oficial.
- Opciones de despliegue: paquete Python `euphon-vad-r` (runtime propio sobre ONNX), línea de comandos `euphon-vad-r user.wav --agent agent.wav`, integraciones con Pipecat (`pipecat-euphon-vad-r`) y LiveKit Agents (`livekit-plugins-euphon-vad-r`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,3 ms de CPU por cada 20 ms de audio en int8 con un solo hilo, es decir, aproximadamente 6 veces más rápido que tiempo real en esas condiciones. La latencia de decisión de fin de turno es de 0,6 s de silencio por defecto en la versión 1.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphon VAD-R | 6,52 M | Streaming, frame de 20 ms, sin look-ahead | VAD AUC 0,983 (20 idiomas); fin de turno en llamadas reales AUC 0,672 | Apache 2.0 | Hugging Face, ONNX int8/fp32, safetensors |
| Silero VAD v6.3 | No disponible | Streaming | VAD AUC 0,963 (20 idiomas, mismas condiciones) | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Smart Turn v3.2 | No disponible | No disponible | Fin de turno en llamadas reales AUC 0,589; en sus propios clips, 23 idiomas, AUC 0,967 | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Euphon Backchannel-R (compañero) | No disponible | No disponible | Selecciona qué reacción encaja, en 98 idiomas | No disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- No responde antes de 0,6 s de silencio con los ajustes por defecto de la versión 1.1; si se necesita una respuesta más rápida hay que bajar ese umbral, a costa de más cortes erróneos de pausas.
- En los clips de test propios de Smart Turn (23 idiomas), su AUC de fin de turno es 0,902 frente a 0,967 de Smart Turn v3.2: no es el mejor modelo en esa condición concreta.
- El evento `backchannel` solo indica dónde encaja una reacción, no qué decir; los siete tipos de reacción de la versión 1.0 se retiraron porque no eran fiables.
- La tasa de acierto de reacciones es baja en términos absolutos: 12,1% dentro de un segundo de una reacción humana real (frente al 6,5% aleatorio), por lo que no debe presentarse como una capacidad de conversación natural plena.
- En llamadas reales, el 12% de las paradas por barge-in son falsas y el 29% de las interrupciones reales no se capturan.
- Requiere cancelación de eco previa en el canal del micrófono; el modelo asume que la señal de entrada ya está limpia de la reproducción del agente.
- No recibe ni emite idioma: no hay control explícito por idioma y los resultados solo están reportados para los 29 idiomas listados.
- No se han publicado datos sobre sesgos, tasas de alucinación (no genera texto) ni comportamiento fuera de los dominios de audio evaluados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados si se va a redistribuir el modelo o derivados.
- La model card documenta una corrección importante respecto a la versión 1.0 (el artefacto de 150 ms en el canal del agente); cualquier comparación con resultados de 1.0 debe hacerse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetiai/euphon-vad-r
- Demo en vivo (Hugging Face Space): https://huggingface.co/spaces/tetiai/euphon-vad-r
- Informe técnico (Zenodo): https://doi.org/10.5281/zenodo.25344354
- Licencia: https://huggingface.co/tetiai/euphon-vad-r/blob/main/LICENSE
- Modelo compañero Euphon Backchannel-R: https://huggingface.co/tetiai/euphon-backchannel-r
- Paquete Pipecat: https://pypi.org/project/pipecat-euphon-vad-r/
- Plugin LiveKit Agents: https://pypi.org/project/livekit-plugins-euphon-vad-r/
- Arnés de evaluación eot-bench: https://github.com/livekit/eot-bench
