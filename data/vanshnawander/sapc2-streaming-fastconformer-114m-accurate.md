# vanshnawander/sapc2-streaming-fastconformer-114m-accurate

## Resumen

SAPC2 streaming FastConformer 114M — accurate es un modelo de reconocimiento automático del habla (ASR) en inglés, especializado en habla disártrica y otras formas de habla atípica, desarrollado por el usuario vanshnawander para la Track 2 del Speech Accessibility Project Challenge (SAPC2). Se trata de un fine-tuning del modelo base `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` sobre el conjunto de datos SAPC Train, con el objetivo de hacer accesible la transcripción en tiempo real a personas con trastornos del habla.

El modelo emplea una arquitectura NeMo FastConformer híbrida RNN-T/CTC con 114 millones de parámetros y streaming cache-aware. Está diseñado para ejecutarse en CPU de forma eficiente: un paso de streaming de 160 ms tarda aproximadamente 49 ms con 4 hilos (unas 0,3 veces el tiempo real). Se publica como el punto de operación "accurate" de una colección de tres variantes (accurate, balanced y low-latency), priorizando la precisión sobre la latencia.

Su relevancia radica en que aborda un nicho desatendido por los ASR comerciales: el habla atípica. Con 13,23 % de WER y 9,42 % de CER en el conjunto completo de SAPC Dev (47.929 enunciados, 106,6 horas), ofrece una alternativa ligera, de licencia CC-BY-4.0 y desplegable en hardware modesto para aplicaciones de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo FastConformer híbrida RNN-T/CTC, cache-aware streaming |
| Parametros totales | 114 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 70 frames (5,6 s); contexto derecho de 1 frame (160 ms) o 6 frames (560 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.nemo` (NeMo) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer, una variante de Conformer con atención por bloques que reduce el coste computacional, combinada con una cabeza híbrida RNN-T/CTC. El streaming es cache-aware: el codificador mantiene una caché de contexto izquierdo de 70 frames (5,6 s) y un contexto derecho configurable de 1 frame (chunks de 160 ms) o 6 frames (chunks de 560 ms). El modelo fue entrenado con múltiples lookaheads (`[70, 1]` y `[70, 6]`), de modo que una sola instancia sirve para ambos tamaños de chunk. La decodificación usada es RNN-T greedy, sin beam search ni modelo de lenguaje externo.

El entrenamiento parte del modelo base `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` y se realiza un fine-tuning sobre SAPC Train, combinando audio con transcripciones verbatim y, durante la mayor parte del entrenamiento, transcripciones generadas por un modelo maestro offline de mayor tamaño (destilación de conocimiento a nivel de secuencia). Se añade LibriSpeech train-clean-100 y se aplican cuotas de muestreo por etiología que sobremuestrean parálisis cerebral y síndrome de Down, junto con aumento de velocidad y volumen sobre el habla disártrica. Se usa AdamW con tasa de aprendizaje entre 5e-5 y 1e-4, batch efectivo de unos 6 minutos de audio y EMA de 0,9995. La penalización de retardo RNN-T es nula o ligera, lo que hace que el modelo emita palabras más tarde pero con mayor precisión.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio mono a 16 kHz.
- Streaming real por chunks mediante la API cache-aware de NeMo (`conformer_stream_step`), con chunks de 160 ms o 560 ms.
- Transcripción de habla disártrica y atípica: Parkinson, ELA, ictus, síndrome de Down y parálisis cerebral.
- Decodificación híbrida RNN-T/CTC (la variante publicada usa RNN-T greedy).
- Ejecución en CPU sin GPU, apta para entornos con recursos limitados.
- No soporta tool calling, agentes, visión ni audio más allá de ASR.
- No dispone de modo de razonamiento ni capacidades multilingües (solo inglés).

## Casos de uso

- Subtitulado en tiempo real para personas con habla disártrica: el modelo emite transcripciones parciales estables con una mediana de 1,19 s hasta la primera palabra estable, lo que permite mostrar subtítulos en videollamadas o clases con latencia aceptable.
- Comunicación aumentativa y alternativa (CAA): integrado en aplicaciones de asistencia, convierte el habla atípica en texto para personas con ELA o parálisis cerebral, aprovechando que el modelo está entrenado específicamente con sobremuestreo de estas etiologías.
- Dictado clínico o de investigación: transcripción de grabaciones de pacientes con trastornos del habla en entornos de logopedia o neurología, donde los ASR genéricos fallan con WER elevado.
- Despliegue en dispositivos de bajo consumo: al ejecutarse en CPU x86 consumer a unas 0,3 veces el tiempo real con 4 hilos, es viable en portátiles, mini-PC o dispositivos embebidos sin GPU.
- Accesibilidad en atención al cliente: transcripción en vivo de llamadas de usuarios con habla atípica para agentes o sistemas de soporte, reduciendo la dependencia de operadores humanos.
- Investigación en ASR para habla atípica: punto de partida para fine-tuning adicional o para comparar estrategias de streaming y latencia dentro del ecosistema NeMo.
- Evaluación de accesibilidad en productos: validación de pipelines de voz que deben funcionar con habla no estándar antes de desplegar en producción.

## Benchmarks y rendimiento

Resultados en SAPC Dev (47.929 enunciados, 106,6 h), decodificación RNN-T greedy, streaming real por chunks, normalizador SAPC:

| Chunk (contexto derecho) | WER % | CER % |
|---|---|---|
| 160 ms (`[70, 1]`) | 13,23 | 9,42 |
| 560 ms (`[70, 6]`) | 12,69 | 9,05 |

Desglose por etiología:

| Etiología | Enunciados | WER 160 ms | CER 160 ms | WER 560 ms | CER 560 ms |
|---|---|---|---|---|---|
| Parkinson | 14.543 | 8,08 | 4,95 | 7,68 | 4,71 |
| ELA | 10.232 | 12,21 | 9,10 | 11,73 | 8,76 |
| Ictus | 3.963 | 13,93 | 10,21 | 13,18 | 9,59 |
| Síndrome de Down | 7.719 | 18,30 | 13,12 | 17,58 | 12,64 |
| Parálisis cerebral | 11.472 | 22,48 | 17,18 | 21,68 | 16,66 |
| Todos | 47.929 | 13,23 | 9,42 | 12,69 | 9,05 |

Latencia (harness Track 2 de SAPC, CPU, 114 grabaciones de Dev en tiempo real, medida desde el inicio del habla):

| Chunk | Mediana TTFT-stable |
|---|---|
| 160 ms | 1,192 s |
| 560 ms | 1,351 s |

TTFT-stable es el tiempo hasta la primera palabra parcial que nunca se revisa después; unos 0,40 s corresponden al tiempo del propio hablante para decir la primera palabra. En CPU x86 consumer, un paso de streaming de 160 ms tarda unos 49 ms con 4 hilos (aproximadamente 0,3 veces el tiempo real).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para CPU. En GPU, 114M parámetros ocupan menos de 1 GB en precisión completa.
- GPU recomendadas: no son necesarias; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero el diseño prioriza CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria; también en CPU x86 consumer.
- Opciones de despliegue: NeMo (`nemo.collections.asr`), con `model.nemo` cargado vía `restore_from`; streaming mediante `conformer_stream_step`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a ASR NeMo.
- Latencia y throughput: paso de 160 ms en unos 49 ms con 4 hilos en CPU x86 consumer (≈0,3× tiempo real); TTFT-stable mediana de 1,192 s con chunks de 160 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | WER en habla atípica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAPC2 streaming FastConformer 114M — accurate | 114M | Cache-aware, chunks de 160/560 ms | 13,23 % (SAPC Dev, 160 ms) | CC-BY-4.0 | Hugging Face (NeMo) |
| SAPC2 streaming FastConformer 114M — balanced | 114M | Cache-aware, chunks de 160/560 ms | no disponible en esta ficha | CC-BY-4.0 | Hugging Face (NeMo) |
| SAPC2 streaming FastConformer 114M — low-latency | 114M | Cache-aware, chunks de 160/560 ms | no disponible en esta ficha | CC-BY-4.0 | Hugging Face (NeMo) |
| `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` (base) | no disponible | Cache-aware streaming | no disponible | no disponible | Hugging Face (NeMo) |

No se dispone de datos de benchmarks de los modelos balanced y low-latency ni del modelo base en la información proporcionada, por lo que la comparación cuantitativa con alternativas queda limitada.

## Limitaciones y advertencias

- El WER sigue siendo mucho mayor en parálisis cerebral (22,5 %) y síndrome de Down (18,3 %) que en Parkinson (8,1 %).
- El fine-tuning sobre habla disártrica degrada la precisión en habla típica: entre 0,5 y 2 puntos de WER en la mayoría de conjuntos del Open ASR Leaderboard y unos 8 puntos en Common Voice, medido sobre un modelo anterior.
- Solo inglés y audio mono a 16 kHz.
- Las cifras de latencia provienen del harness Track 2 de SAPC en una única CPU y dependen del hardware y del número de hilos.
- Riesgo de alucinación y errores en segmentos con ruido o habla muy degradada; no se documentan sesgos específicos más allá del rendimiento desigual por etiología.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar los términos del modelo base y de los datos SAPC, que no se distribuyen con el modelo.
- No se distribuyen datos de entrenamiento ni de evaluación con el modelo.
- Sin beam search ni modelo de lenguaje externo, la decodificación greedy puede producir errores ortográficos o de puntuación que un sistema con LM corregiría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-accurate
- Colección SAPC2 Track 2: https://huggingface.co/collections/vanshnawander/sapc2-track-2-streaming-asr-for-dysarthric-speech-6ae0b65a2044dff45b0fbcb2
- Variante balanced: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m
- Variante low-latency: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-low-latency
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
