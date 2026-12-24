# tetiai/euphon-vad-r

## Resumen

Euphon VAD-R es un modelo compacto de detección de actividad de voz (VAD) y gestión de turnos (turn-taking) para agentes de voz, desarrollado por TetiAI (Italia, UE). Con 6,5 millones de parámetros, procesa audio cada 20 ms y decide si el usuario está hablando, si ha terminado su turno, si una superposición de habla es una interrupción real o solo una reacción breve de escucha ("sí", "mm-hm", una risa), y dónde encajaría una reacción corta del agente.

Es relevante ahora porque los agentes de voz full-duplex necesitan distinguir ruido, pausas y backchannels sin latencias altas ni modelos pesados; Euphon VAD-R lo resuelve con un modelo que cabe en el navegador (demo en Hugging Face Spaces) y se integra en pipelines de streaming. La versión 1.1 reduce a la mitad las interrupciones erróneas (9,5 % de pausas cortadas frente a 17,3 %) y habilita el evento `backchannel` en uso en vivo.

Admite 30 idiomas (entre ellos español, inglés, alemán, francés, portugués, árabe, hindi, chino, japonés, coreano, ruso, suajili y zulú) sin recibir ni emitir el idioma como entrada o salida. Su compañero Euphon Backchannel-R decide qué reacción encaja a partir de la transcripción; VAD-R decide cuándo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 6.519.132 (6,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento en streaming por tramas de 20 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30: ar, bn, da, de, en, es, fi, fr, he, hi, id, it, ja, ka, kk, ko, mr, nl, no, pl, pt, ru, sw, tr, uk, vi, xh, zh, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de red, capas o mecanismo de atención); solo indica que es un modelo compacto orientado a streaming con tramas de 20 ms y que la librería asociada es `euphon-vad-r`. No se especifica el número de tokens de audio ni la composición exacta de los datos de entrenamiento.

Los datasets citados en la model card incluyen `google/fleurs`, `pipecat-ai/smart-turn-data-v3.2-train`, `basis-ai/basis-conversations-1500`, `basis-ai/basis-global-emotions`, varias muestras de conversaciones de `datahiveai` (inglés, inglés de EE. UU., italiano, árabe, ruso, hindi, indonesio, vietnamita y multilingüe) y `TheAgenticDataCompany/open-yap-1k`. No se indica si hubo RLHF, DPO ni otra fase de alineación.

La innovación destacable documentada es la gestión conjunta de eventos de turno y reacciones: en la versión 1.1 se emite un único evento `backchannel` en lugar de siete tipos de reacción, dejando que la aplicación elija las palabras. Respecto a 1.0, el modelo decide tras 0,6 s de silencio (antes 0,2 s) con umbral más bajo, lo que reduce las interrupciones erróneas de 17,3 % a 9,5 % con una espera media de 0,86 s (antes 0,89 s); con tantas reacciones como hacen oyentes reales, el 12,1 % cae a menos de un segundo de una reacción real (frente al 1,0 % en 1.0 y 6,5 % al azar).

## Capacidades

- Detección de actividad de voz (VAD) en tramas de 20 ms.
- Detección de fin de turno (end-of-turn) con decisión tras 0,6 s de silencio por defecto.
- Detección de barge-in: distingue interrupciones reales de reacciones breves de escucha ("sí", "mm-hm", risas).
- Señalización de `backchannel`: indica dónde encaja una reacción corta del agente; la aplicación decide el contenido.
- Procesamiento de full-duplex: lee simultáneamente el micrófono del usuario y el audio del propio agente.
- Streaming en tiempo real con eventos discretos cada 20 ms.
- Multilingüe en 30 idiomas sin pasar el idioma como entrada ni como salida.
- Ejecución en navegador (demo en Hugging Face Spaces) sin que el audio salga del dispositivo.
- Integración con Euphon Backchannel-R para elegir la reacción concreta a partir de la transcripción en 98 idiomas.

## Casos de uso

- Agentes de voz full-duplex en atención al cliente: VAD-R decide cuándo el usuario ha terminado para disparar la respuesta del agente, reduciendo cortes en pausas naturales (9,5 % de pausas cortadas frente a 17,3 % en la versión anterior).
- Detección de barge-in en asistentes de voz: separa interrupciones reales de respuestas de escucha ("sí", "mm-hm"), evitando que el agente se detenga ante reacciones breves.
- Backchanneling natural en agentes conversacionales: la señal `backchannel` indica el instante en que encaja una reacción; la aplicación (o Backchannel-R) elige el contenido, lo que mejora la sensación de escucha activa.
- Pipelines de telefonía y centros de contacto: al procesar tramas de 20 ms y 6,5 M de parámetros, puede ejecutarse en el borde o en servidores modestos para segmentar llamadas y detectar turnos de habla.
- Aplicaciones web en navegador: la demo oficial ejecuta el modelo en el cliente sin enviar audio al servidor, útil para interfaces de voz con requisitos de privacidad.
- Transcripción y diarización previa a ASR: VAD-R segmenta el audio en turnos de habla antes de pasar fragmentos a un modelo de reconocimiento, reduciendo audio silencioso y falsos inicios.
- Sistemas de subtitulado o grabación de reuniones: detección de actividad de voz multilingüe (30 idiomas) para marcar segmentos activos y pausas en grabaciones largas.
- Integración con agentes conversacionales sobre Pipecat y datos de smart-turn: los datasets de entrenamiento incluyen `pipecat-ai/smart-turn-data-v3.2-train`, lo que facilita su uso en pipelines de agentes de voz basados en Pipecat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento documentados son las métricas de la versión 1.1 frente a 1.0: pausas del usuario cortadas (9,5 % frente a 17,3 %), espera media de 0,86 s (antes 0,89 s), y aciertos de backchannel en menos de un segundo del 12,1 % (frente a 1,0 % en 1.0 y 6,5 % al azar).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 6,5 M de parámetros el modelo es muy pequeño y el tamaño del repositorio es 0,2 GB (incluye pesos ONNX y safetensors).
- GPU recomendadas: no disponible; por tamaño, el modelo no requiere GPU dedicada de gama alta.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (6,5 M); no se detallan modelos concretos.
- Opciones de despliegue: ejecución en navegador mediante la demo oficial en Hugging Face Spaces; formato ONNX para inferencia; los demás motores (vLLM, llama.cpp, Ollama, TGI) no están documentados para este modelo.
- Latencia y throughput estimados: no disponibles; sí se documenta la cadencia de decisión en streaming (tramas de 20 ms y decisión de fin de turno tras 0,6 s de silencio por defecto).

## Comparativa con modelos similares

No hay datos de benchmarks comparativos en la información proporcionada. El único modelo relacionado documentado es su compañero Euphon Backchannel-R (de TetiAI), que se complementa con VAD-R para elegir la reacción concreta en 98 idiomas. No se dispone de comparaciones con otros VAD o modelos de turn-taking (Silero VAD, por ejemplo) en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphon VAD-R | 6,5 M | no disponible (streaming 20 ms) | no disponible (solo métricas de 1.1 frente a 1.0) | Apache 2.0 | Hugging Face (tetiai/euphon-vad-r) y demo en Space |
| Euphon Backchannel-R (compañero) | no disponible | no disponible | no disponible | no disponible | Hugging Face (tetiai/euphon-backchannel-r) |
| Alternativas (otros VAD/turn-taking) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí hay riesgo de clasificación errónea (interrupciones falsas, cortes de pausas o backchannels mal ubicados); las métricas de 1.1 indican un 9,5 % de pausas cortadas y un 12,1 % de aciertos de backchannel a menos de un segundo.
- Limitación de latencia: en la configuración por defecto de 1.1 no se responde antes de 0,6 s, ya que la decisión de fin de turno espera ese silencio; aplicaciones que requieran respuestas más rápidas deben ajustar umbrales y asumir más interrupciones erróneas.
- Idiomas: cubre 30 idiomas, pero las métricas de reducción de interrupciones solo se documentan para 14 idiomas medidos; el rendimiento en el resto no está detallado.
- Licencia: Apache 2.0, sin restricciones de uso comercial indicadas en la model card.
- Caveats de producción: el modelo no recibe ni emite el idioma; el contenido de las reacciones lo elige la aplicación (o Backchannel-R); no se documentan la arquitectura interna, la cuantización ni los requisitos de hardware, por lo que el despliegue exige validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetiai/euphon-vad-r
- Demo en vivo (Hugging Face Space): https://huggingface.co/spaces/tetiai/euphon-vad-r
- Informe técnico (Zenodo): https://doi.org/10.5281/zenodo.25344354
- Modelo compañero Euphon Backchannel-R: https://huggingface.co/tetiai/euphon-backchannel-r
- Licencia: https://huggingface.co/tetiai/euphon-vad-r/blob/main/LICENSE
