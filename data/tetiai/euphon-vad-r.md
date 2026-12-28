# tetiai/euphon-vad-r

## Resumen

Euphon VAD-R es un modelo compacto de detección de actividad vocal (VAD) orientado a la gestión de turnos y reacciones del oyente en agentes de voz, desarrollado por TetiAI (Italia, Unión Europea). Con 6.519.132 parámetros, emite decisiones cada 20 ms indicando si el usuario está hablando, si ha terminado su turno, si una superposición de voz es una interrupción real (barge-in) o una respuesta breve de escucha (backchannel), y dónde encajaría una reacción corta del agente. Procesa simultáneamente el micrófono del usuario y el audio del propio agente, sin depender de ningún idioma de entrada o salida.

Es relevante porque resuelve un problema crítico en agentes de voz full-duplex: distinguir pausas de fin de turno frente a vacilaciones, y diferenciar interrupciones legítimas de muletillas de escucha como "sí", "mm-hm" o una risa. La versión 1.1 reduce las interrupciones erróneas del 17,3 % al 9,5 % de las pausas del usuario (decidiendo tras 0,6 s de silencio en lugar de 0,2 s) manteniendo una espera media de 0,86 s, y mejora la colocación de backchannels del 1,0 % al 12,1 % dentro del segundo de una reacción real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 6.519.132 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento en streaming con decisiones cada 20 ms) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX y safetensors) |
| Idiomas soportados | 30 idiomas: ar, bn, da, de, en, es, fi, fr, he, hi, id, it, ja, ka, kk, ko, mr, nl, no, pl, pt, ru, sw, tr, uk, vi, xh, zh, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer, CNN, SSM o híbrido). Sí se conoce que es un modelo de streaming capaz de emitir eventos cada 20 ms y que consume dos flujos de audio simultáneos: el micrófono del usuario y el audio del agente. El repositorio ocupa 0,2 GB e incluye pesos en ONNX y safetensors, lo que permite inferencia tanto en navegador como en servidor.

El entrenamiento emplea un conjunto de datasets multilingües: google/fleurs, pipecat-ai/smart-turn-data-v3.2-train, basis-ai/basis-conversations-1500, basis-ai/basis-global-emotions, open-yap-1k de TheAgenticDataCompany y múltiples muestras de conversaciones de datahiveai (inglés, en-us, italiano, árabe, ruso, hindi, indonesio, vietnamita y multilingüe). No se dispone de datos sobre el número de tokens, la composición porcentual ni si se aplicó RLHF o DPO. Como innovación destacable de la versión 1.1, el modelo emite un único evento de posición de reacción en lugar de siete tipos de reacción, delegando la elección de las palabras a la aplicación; el modelo complementario Euphon Backchannel-R se encarga de seleccionar la reacción concreta en 98 idiomas.

## Capacidades

- Detección de actividad vocal (VAD) en streaming con resolución de 20 ms.
- Detección de fin de turno (end-of-turn) con umbral de silencio configurable (por defecto 0,6 s en v1.1).
- Discriminación de barge-in: distingue una interrupción real de una respuesta breve de escucha.
- Detección de backchannel: identifica "sí", "mm-hm", risas y otras reacciones del oyente.
- Señalización de dónde encajaría una reacción corta del agente.
- Procesamiento dual: lee simultáneamente el micrófono del usuario y el audio del propio agente.
- Multilingüe sin recibir ni emitir información de idioma (30 idiomas).
- Uso en modo full-duplex para agentes de voz.

## Casos de uso

- Agentes de voz full-duplex en atención al cliente: el modelo decide cada 20 ms si el usuario sigue hablando o ha terminado, con un umbral de silencio de 0,6 s que reduce los cortes erróneos al 9,5 % de las pausas, permitiendo conversaciones multi-turno fluidas.
- Gestión de barge-in en asistentes telefónicos: cuando el usuario interrumpe al agente, VAD-R distingue si es una interrupción legítima o una muletilla de escucha, evitando que el agente se detenga ante un "mm-hm".
- Reacciones naturales del agente (backchanneling): el modelo indica dónde encajaría una reacción breve; combinado con Euphon Backchannel-R, la aplicación selecciona las palabras ("ya veo", "oh no...") en el idioma correspondiente.
- Integración en navegador para demos y prototipos: con pesos ONNX y 6,5 M de parámetros, el modelo se ejecuta íntegramente en el cliente sin enviar audio a servidores, como demuestra el Space oficial.
- Pipelines de agentes de voz con Pipecat u orquestadores similares: al estar entrenado con smart-turn-data-v3.2-train de pipecat-ai, encaja en arquitecturas de turn-taking ya existentes.
- Sistemas de transcripción con segmentación de hablantes: los eventos de actividad vocal permiten trocear el audio en turnos limpios antes de pasarlo a un ASR, reduciendo transcripciones partidas.
- Call centers multilingües: cubre 30 idiomas (entre ellos español, catalán no incluido, árabe, hindi, japonés o zulú) sin necesidad de configurar el idioma por llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados por el autor son métricas internas de la versión 1.1:

| Metrica | Version 1.0 | Version 1.1 |
|---|---|---|
| Pausas del usuario cortadas | 17,3 % | 9,5 % |
| Espera media | 0,89 s | 0,86 s |
| Backchannels dentro de 1 s de una reacción real | 1,0 % | 12,1 % (6,5 % al azar) |
| Umbral de silencio para decidir | 0,2 s | 0,6 s |

Estas cifras se midieron en 14 idiomas y no se comparan con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantización razonable, dado que el modelo tiene 6,5 M de parámetros y el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o incluso CPU es suficiente.
- Compatible con GPU de consumo: sí, en todas las gamas, incluidas GPU integradas y dispositivos móviles.
- Opciones de despliegue: inferencia en navegador vía ONNX (la demo oficial funciona en el cliente), servidores con safetensors, y cualquier runtime que soporte ONNX. No se mencionan integraciones específicas con vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput: decisiones cada 20 ms; el autor no publica cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros detectores de actividad vocal o modelos de turn-taking en la información proporcionada. Como referencia cualitativa, la mayoría de VAD populares (por ejemplo, Silero VAD) se limitan a detectar voz y no cubren barge-in, backchannel ni señalización de reacciones; Euphon VAD-R añade estas capacidades y cobertura de 30 idiomas. No obstante, no hay datos de benchmarks que permitan una comparación numérica rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Euphon VAD-R | 6,5 M | no disponible | Apache 2.0 | Hugging Face (ONNX y safetensors) |
| Alternativas de VAD | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican sesgos conocidos ni evaluaciones de robustez por acento, ruido o calidad de canal en la información disponible.
- El modelo no genera texto; su salida son eventos. Cualquier riesgo de alucinación se traslada a la capa de aplicación que interpreta esos eventos.
- La ventana de contexto no está documentada; el modelo opera en streaming y su memoria efectiva no se especifica.
- La versión 1.1 introduce un retardo mínimo de 0,6 s antes de cualquier respuesta del agente, lo que puede ser inaceptable en casos de uso que requieran reacción inmediata.
- Aunque cubre 30 idiomas, no se detalla el rendimiento por idioma; los 14 idiomas medidos en las métricas de 1.1 no se enumeran.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los datasets de entrenamiento (por ejemplo, google/fleurs y los conjuntos de datahiveai) si redistribuye derivados.
- No se especifica la arquitectura interna, lo que dificulta auditorías técnicas detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/tetiai/euphon-vad-r
- Demo en vivo (Space): https://huggingface.co/spaces/tetiai/euphon-vad-r
- Informe técnico (Zenodo): https://doi.org/10.5281/zenodo.25344354
- Modelo complementario Euphon Backchannel-R: https://huggingface.co/tetiai/euphon-backchannel-r
- Licencia: https://huggingface.co/tetiai/euphon-vad-r/blob/main/LICENSE
