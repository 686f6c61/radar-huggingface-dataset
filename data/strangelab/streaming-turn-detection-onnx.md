# strangelab/streaming-turn-detection-onnx

## Resumen

Streaming-turn-detection-onnx es una exportación a ONNX Runtime del modelo p99lab/turn-1-mini, desarrollada por strangelab, orientada a la detección de fin de turno (end-of-turn), interrupciones del hablante y actividad de voz en agentes de voz en tiempo real. El modelo consume audio sincronizado a 16 kHz mono por canal y emite puntuaciones por hablante que la aplicación debe traducir en políticas de respuesta. No es un modelo generativo: es un componente de señalización para pipelines de voz conversacional.

La relevancia práctica del artefacto reside en su empaquetado: dos grafos ONNX en FP32 que suman 21,55 MB, ejecutables en CPU sin dependencia de PyTorch, lo que reduce el espacio en disco de una instalación limpia en un 73 % según las pruebas del autor en un Mac con Apple silicon. El autor reporta paridad exacta con el runtime original de PyTorch en 46.752 decisiones de umbral sobre audio grabado, con una diferencia máxima absoluta de puntuación de 0,0001171.

No se dispone de información sobre el número de parámetros del modelo original ni sobre su arquitectura interna más allá de lo que describe la model card (dos grafos ONNX denominados encode y decide, con estado recurrente y frontend mel). El modelo está pensado exclusivamente para inglés y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (dos grafos ONNX: encode y decide, con estado recurrente y frontend mel) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de historial configurable vía history_samples; paso de 160 ms) |
| Tipos de cuantizacion | FP32 (exportación oficial); no se documentan otras variantes |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encode.onnx, decide.onnx) + frontend.npz + config.json |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base p99lab/turn-1-mini. La exportación se organiza en dos grafos ONNX: un grafo `encode` que recibe como entradas el audio y una lista de estados recurrentes (cuyos nombres se obtienen desde `encode.get_inputs()[1:]`), y un grafo `decide` que produce las puntuaciones finales. El frontend es un banco de filtros mel empaquetado en `frontend.npz` junto con la ventana de análisis, con hop de 160 muestras y FFT de tamaño `nfft = len(window)`.

El procesamiento es por pasos de 160 ms: cada paso genera ocho puntuaciones de 20 ms por canal. El modelo mantiene un historial de `history_samples` y aplica retardos (`rest_lags`) para alinear las decisiones con el contexto pasado. Soporta uno, dos y cuatro canales de habla, además de una señal de actividad de reproducción, y expone un método `stream(channels=N)` con readouts configurables (0, 2 y 3). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. La validación reportada se limita a paridad de conversión sobre dos diálogos Map Task y una reunión AMI, no a precisión en dominios nuevos.

## Capacidades

- Detección de fin de turno (end-of-turn) por hablante en audio en streaming.
- Detección de interrupciones del hablante (speaker interruption).
- Detección de actividad de voz (voice activity detection) por canal.
- Procesamiento multi-canal: uno, dos y cuatro canales de habla sincronizados.
- Soporte de señal de actividad de reproducción para distinguir habla del agente y del usuario.
- Ejecución en CPU sin PyTorch mediante ONNX Runtime, con hilos configurables (`intra_op_num_threads`).
- API de streaming con estado (`model.stream(channels=N)` y `stream.push([ch0, ch1])`), con buffering del paso parcial final.
- Salida de puntuaciones cada 20 ms (ocho por paso de 160 ms), lista para aplicar una política de respuesta en la aplicación.
- No soporta tool calling, function calling, generación de texto, visión, audio generativo ni capacidades multilingües más allá del inglés.

## Casos de uso

- Agentes de voz conversacionales en producción: el modelo permite decidir cuándo el usuario ha terminado de hablar antes de que el agente responda, reduciendo respuestas prematuras y silencios incómodos en llamadas de soporte o asistentes telefónicos.
- Detección de interrupciones en asistentes de voz: al puntuar interrupciones por hablante, la aplicación puede pausar la reproducción del agente cuando el usuario empieza a hablar, con resolución de 20 ms por puntuación.
- Endpointing en pipelines de ASR: integrado antes del reconocedor de voz, el modelo sustituye o complementa la detección de silencio por energía, mejorando el corte de turno en entornos con ruido o pausas naturales del habla.
- Reuniones y transcripción diarizada: con soporte de hasta cuatro canales, se puede alimentar con pistas de micrófono individuales de una sala (por ejemplo, corpus AMI) para segmentar turnos por participante en tiempo real.
- Atención al cliente con role-play grabado: el ejemplo de la model card usa el dataset Perit Duplex Support English para validar la detección sobre conversaciones de soporte reales, un escenario directamente trasladable a QA de agentes desplegados.
- Despliegue en dispositivos de borde o CPU-only: al ocupar 21,55 MB en FP32 y no requerir PyTorch, encaja en contenedores ligeros, Raspberry Pi o instancias sin GPU donde un modelo de voz completo no cabría.
- Telefonía y VoIP de bajo consumo: el procesamiento por pasos de 160 ms y la salida cada 20 ms permiten integrarlo en flujos de audio en tiempo real con latencia controlada, siempre que se aplique una política de respuesta adecuada.

## Benchmarks y rendimiento

| Comprobación | Resultado |
|---|---|
| Decisiones de umbral coincidentes con el runtime original | 46.752 de 46.752 |
| Diferencia absoluta máxima de puntuación | 0,0001171 |
| Entorno Python limpio en Apple silicon (ONNX Runtime) | 202.792 KiB |
| Entorno Python limpio en Apple silicon (PyTorch) | 748.232 KiB |

Los datos provienen de dos diálogos Map Task y una reunión AMI, con uno, dos y cuatro canales de habla, actividad de reproducción y reinicio de stream. El autor indica explícitamente que la precisión en dominios nuevos no está medida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU.
- Espacio en disco: aproximadamente 21,55 MB para los dos grafos ONNX, más `frontend.npz` y `config.json`.
- Memoria en ejecución: el autor reporta 202.792 KiB de entorno Python con ONNX Runtime en Apple silicon, frente a 748.232 KiB con PyTorch.
- GPU recomendadas: no se documentan; el proveedor de ejecución es `CPUExecutionProvider`.
- Cabe en cualquier equipo consumer: Mac con Apple silicon, portátiles x86, Raspberry Pi y contenedores ligeros.
- Opciones de despliegue: ONNX Runtime con Python 3.12, `huggingface-hub==2.4.0`, `numpy==2.5.5`, `onnxruntime==1.32.0`, `scipy==1.18.1` y `soundfile==0.14.0`.
- Latencia y throughput: no se publican cifras de latencia extremo a extremo; el diseño procesa pasos de 160 ms y emite ocho puntuaciones de 20 ms por canal y paso.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| strangelab/streaming-turn-detection-onnx | Detección de turno e interrupción en ONNX | Pasos de 160 ms, historial configurable | Apache 2.0 | Hugging Face |
| p99lab/turn-1-mini | Modelo base original (PyTorch) | No disponible | No disponible | Referenciado como base_model |
| Detectores VAD clásicos (p. ej., WebRTC VAD, Silero VAD) | Detección de actividad de voz | Tramas de 10-30 ms | Varía (MIT/Apache en varios) | Amplia |

La comparación con VAD clásicos es pertinente porque el pipeline_tag del modelo es `voice-activity-detection`, pero la propuesta añade detección de fin de turno e interrupción por hablante, algo que un VAD puro no resuelve. No se dispone de datos públicos de precisión comparada entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte de otros idiomas.
- Precisión en dominios nuevos no medida: la validación se limita a paridad de conversión sobre Map Task y AMI; el rendimiento en acentos, ruido industrial o canales telefónicos es desconocido.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling; requiere una política de respuesta implementada en la aplicación.
- Dependencia de la sincronización de canales: el modelo espera audio mono a 16 kHz sincronizado por canal; desalineaciones degradan las puntuaciones.
- El paso parcial final queda en buffer: en streams en vivo hay que gestionar explícitamente el cierre para no perder la última decisión.
- Riesgo de falsos positivos y negativos en la detección de interrupciones en solapamientos de habla, no cuantificado en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base p99lab/turn-1-mini debe verificarse por separado si se redistribuye.
- El repositorio reporta 0,0 GB de tamaño y 58 descargas en el momento de la consulta; es un artefacto reciente con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/streaming-turn-detection-onnx
- Modelo base: https://huggingface.co/p99lab/turn-1-mini
- Datos de benchmark: https://huggingface.co/strangelab/streaming-turn-detection-onnx/blob/main/benchmark.json
- Corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- Audio AMI de ejemplo (track 0): https://groups.inf.ed.ac.uk/ami/AMICorpusMirror/amicorpus/IS1001c/audio/IS1001c.Headset-0.wav
- Audio AMI de ejemplo (track 1): https://groups.inf.ed.ac.uk/ami/AMICorpusMirror/amicorpus/IS1001c/audio/IS1001c.Headset-1.wav
- Dataset Perit Duplex Support English: https://huggingface.co/datasets/perit-ai/perit-duplex-support-en
- Grabación de ejemplo Perit: https://huggingface.co/datasets/perit-ai/perit-duplex-support-en/resolve/2b280ef137530d682212d33916c3b6986d0d72ab/data/96_AGT-Aldo_CUS-Michael_2m22s.wav
