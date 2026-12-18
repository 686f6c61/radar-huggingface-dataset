# saynaai/doom-v1

## Resumen

Doom v1 es un motor de audio en tiempo real a 16 kHz desarrollado por Sayna AI que integra en un único paquete ONNX cinco tareas de procesamiento de voz: reducción de ruido, extracción de hablante objetivo, detección de actividad de voz (VAD), diarización de hablantes y detección de fin de turno. Su diseño es estrictamente causal, sin lookahead futuro (0 ms de lookahead, 22 ms de enmarcado algorítmico y chunks de streaming de 40 ms), lo que lo hace apto para agentes de voz, conferencias y aplicaciones en el borde o en navegador.

La propuesta sustituye la pila habitual de cuatro o cinco modelos independientes (denoiser, extractor de hablante, VAD, diarizador y detector de fin de turno) por un único frontend compartido que mantiene alineadas temporalmente todas las predicciones a 10 ms de resolución. El bundle cuantizado en int8 ocupa 127,5 MB (21,2 MB en modo edge) y procesa chunks de 40 ms en 9,0 ms sobre CPU de portátil, ejecutándose con onnxruntime o en WebAssembly mediante onnxruntime-web sin necesidad de GPU.

Es relevante ahora porque aborda el problema de latencia acumulada y desalineación temporal de las pilas de voz multi-modelo, y porque permite ejecución 100 % cliente en navegador, algo útil cuando la privacidad o el despliegue sin servidor son requisitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de audio causal en streaming con frontend espectral compartido, enhancer/aislador causal, encoder de voiceprint y motor de contexto y metadatos; empaquetado como bundle ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de contexto rodante para diarización y fin de turno; se mencionan "varios segundos de diálogo") |
| Tipos de cuantizacion | int8 (bundle de 127,5 MB); modo edge de 21,2 MB |
| Idiomas soportados | en |
| Licencia | apache-2.0-and-openmdw-1.1 (licencia "other" con enlace a THIRD_PARTY_NOTICES.md) |
| Formato de pesos | ONNX (onnxruntime y onnxruntime-web) |

## Arquitectura y entrenamiento

Doom v1 se organiza en cuatro etapas. Primero, un frontend de audio compartido a 16 kHz convierte audio mono en características espectrales una sola vez, garantizando consistencia entre Python y WebAssembly. Segundo, un enhancer e aislador causal en streaming opera sobre chunks de 40 ms sin lookahead: en Agent Mode aísla al hablante bloqueado y en Meeting Mode limpia a todos los hablantes activos; además emite actividad de voz del hablante primario a 10 ms y detección de ancho de banda espectral para audio telefónico de 8 kHz reescalado a 16 kHz. Tercero, un encoder de voiceprint extrae un embedding de hablante de 256 dimensiones a partir de un clip enrollado de 2-5 s o del hablante primario rastreado automáticamente. Cuarto, un motor de contexto y metadatos evalúa una ventana rodante en paralelo para producir VAD de 3 clases a 10 ms, probabilidades de diarización de hasta 8 hablantes persistentes, seguimiento de hablantes y probabilidad de fin de turno (`turn_end_prob`). En modo edge (21,2 MB) este último módulo se omite.

No se dispone de información sobre el número de tokens o horas de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la unificación de cinco tareas en un solo bundle con alineación temporal compartida a 10 ms, eliminando el buffering y la latencia serializada de las pilas multi-modelo.

## Capacidades

- Reducción de ruido de voz (Meeting Mode): suprime ruido de sala, conversación de fondo e interferencia estacionaria manteniendo claros todos los hablantes activos.
- Aislamiento de hablante objetivo (Agent Mode): extrae un hablante primario mediante bloqueo automático de campo cercano o mediante voiceprint enrollado de 2-5 s.
- Detección de actividad de voz (VAD): probabilidades de 3 clases `[silencio, habla, solapamiento]` a 10 ms y puntuación de actividad del hablante primario (`primary_vad_prob`).
- Identificación y diarización de hablantes: seguimiento de hasta 8 slots persistentes a resolución de 10 ms y embedding de voiceprint de 256 dimensiones (`e_pri`).
- Detección de fin de turno: probabilidad de fin de turno conversacional (`turn_end_prob`) para decidir cuándo escuchar y cuándo responder.
- Procesamiento causal en streaming con 0 ms de lookahead, 22 ms de enmarcado algorítmico y chunks de 40 ms.
- Ejecución en CPU estándar con onnxruntime y en navegador con onnxruntime-web (WebAssembly), sin GPU.
- Detección automática de ancho de banda espectral para audio telefónico de 8 kHz reescalado a 16 kHz.

## Casos de uso

- Agentes de voz en producción: el modelo proporciona `turn_end_prob` para decidir cuándo el agente debe responder y `primary_vad_prob` para evitar barge-ins falsos en salas ruidosas, gracias a su procesamiento causal con 40 ms de chunks y 0 ms de lookahead.
- Centros de contacto y atención al cliente: en Agent Mode con voiceprint enrollado de 2-5 s, el modelo bloquea al cliente desde t = 0 y rechaza voces cercanas; en pruebas de call centers redujo el WER dual-ASR de 33,30 % a 20,34 % con 37,3 dB de supresión de fondo.
- Conferencias y reuniones multiparte: en Meeting Mode elimina ruido de fondo manteniendo a todos los hablantes activos, con diarización de hasta 8 hablantes y VAD de solapamiento para transcripción posterior.
- Preprocesado para ASR: el audio limpio sale del pipeline de inmediato mientras la diarización y el fin de turno ven varios segundos de diálogo, reduciendo el WER aguas abajo (en oficinas abiertas, de 26,66 % a 21,93 %).
- Aplicaciones de navegador con privacidad: el bundle int8 de 127,5 MB (o 21,2 MB en modo edge) se ejecuta en WebAssembly con onnxruntime-web, permitiendo demos y pruebas de micrófono 100 % en cliente sin servidor.
- Dictado de un solo usuario y auriculares: Agent Mode con bloqueo automático de hablante de campo cercano aísla la voz del usuario y suprime voces próximas sin necesidad de enrollment.
- Audio telefónico: la detección de ancho de banda espectral gestiona automáticamente audio de 8 kHz reescalado a 16 kHz, útil en pipelines de telefonía VoIP.
- Detección de actividad y segmentación en el borde: el modo edge de 21,2 MB permite denoising ligero y aislamiento de hablante enrollado en dispositivos con recursos limitados.

## Benchmarks y rendimiento

| Escenario | Metrica | Resultado |
|---|---|---|
| Call centers (6 grabaciones por entorno) | WER dual-ASR | 33,30 % -> 20,34 % (-12,96 puntos) |
| Call centers | Supresion de fondo | 37,3 dB |
| Call centers | VAD AUC hablante primario | 0,961 |
| Call centers | Ganancia MOS | +0,65 (3,46 -> 4,11) |
| Oficinas abiertas | Supresion de conversacion | 43,1 dB |
| Oficinas abiertas | WER dual-ASR | 26,66 % -> 21,93 % (-4,73 puntos) |
| Oficinas abiertas | VAD AUC hablante primario | 0,988 |
| GigaSpeech limpio (Meeting Mode) | WER | 5,77 % -> 5,87 % (+0,10 %) |
| GigaSpeech limpio (Meeting Mode) | STOI | 0,984 |
| Rendimiento en CPU | Chunk de 40 ms | 9,0 ms en CPU de portatil |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en consumer GPU: no aplica (ejecución en CPU).
- CPU: procesa chunks de 40 ms en 9,0 ms en CPU de portátil; el bundle int8 ocupa 127,5 MB y el modo edge 21,2 MB.
- Opciones de despliegue: onnxruntime (Python) y onnxruntime-web (WebAssembly en navegador).
- Latencia: 0 ms de lookahead, 22 ms de enmarcado algorítmico y chunks de streaming de 40 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Tareas | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doom v1 (saynaai) | Motor de audio en tiempo real | Denoising, extraccion de hablante, VAD, diarizacion, fin de turno | 10 ms de resolucion, chunks de 40 ms, 0 ms lookahead | apache-2.0-and-openmdw-1.1 | ONNX, onnxruntime-web |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de audio, pero las probabilidades de VAD, diarizacion y fin de turno pueden producir falsos positivos o negativos en entornos ruidosos o con solapamiento de hablantes.
- Limitaciones de contexto o idioma: solo soporta ingles (`en`); la ventana de contexto para diarizacion y fin de turno abarca varios segundos de dialogo, no disponible el valor exacto.
- Restricciones de licencia: la licencia es "other" con identificador apache-2.0-and-openmdw-1.1 y enlace a THIRD_PARTY_NOTICES.md; es necesario revisar los terminos de OpenMDW 1.1 antes de uso comercial.
- Caveats para produccion: el modo edge (21,2 MB) omite el modulo de contexto y metadatos, por lo que pierde VAD de 3 clases, diarizacion de 8 hablantes y deteccion de fin de turno; el modelo esta disenado para audio mono a 16 kHz; el audio telefonico de 8 kHz se reescala a 16 kHz mediante deteccion de ancho de banda espectral, lo que puede introducir artefactos.
- El repositorio tiene 0 descargas y 9 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saynaai/doom-v1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/saynaai/doom-v1
- Aviso de terceros y licencia: https://huggingface.co/saynaai/doom-v1/blob/main/THIRD_PARTY_NOTICES.md
- Perfil del autor: https://huggingface.co/saynaai
- Paper (arXiv): https://arxiv.org/abs/2611.12246
