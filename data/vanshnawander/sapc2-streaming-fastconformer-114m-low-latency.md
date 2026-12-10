# vanshnawander/sapc2-streaming-fastconformer-114m-low-latency

## Resumen

SAPC2 streaming FastConformer 114M — low latency es un modelo de reconocimiento automático del habla (ASR) en inglés, afinado específicamente para habla disártrica y otras formas de habla atípica. Lo desarrolla el usuario independiente vanshnawander como participación en la pista 2 del Speech Accessibility Project Challenge (SAPC2), y parte del modelo base `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` de NVIDIA. Su función es transcribir audio en tiempo real en entornos de accesibilidad, donde los modelos ASR convencionales degradan gravemente su precisión con voces afectadas por patologías neuromotoras.

La arquitectura es un FastConformer híbrido RNN-T/CTC de 114 millones de parámetros con streaming cache-aware: emplea un contexto izquierdo de 70 frames (5,6 s) y un contexto derecho configurable de 1 frame (chunks de 160 ms) o 6 frames (chunks de 560 ms). El modelo se publica en tres puntos de operación (accurate, balanced y low-latency); esta ficha corresponde al de menor latencia, que prioriza el tiempo hasta la primera palabra estable frente a una ligera pérdida de precisión.

Su relevancia radica en que demuestra que un modelo de 114M puede ejecutarse íntegramente en CPU con latencia subsegundo (mediana de 0,642 s hasta la primera palabra estable), lo que lo hace desplegable en hardware de consumo y en aplicaciones de comunicación asistida donde el retardo perceptible es crítico. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo FastConformer híbrido RNN-T/CTC, streaming cache-aware |
| Parametros totales | 114M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 70 frames (5,6 s); contexto derecho de 1 frame (160 ms) o 6 frames (560 ms) |
| Tipos de cuantizacion | no disponible (pesos en formato NeMo `.nemo`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.nemo` (checkpoint NeMo); repo de 0,5 GB |
| Frecuencia de muestreo | 16 kHz mono |
| Decodificacion | Greedy RNN-T (sin beam search ni language model) |
| Libreria | NeMo |

## Arquitectura y entrenamiento

El modelo es un FastConformer híbrido con cabezas RNN-T y CTC, configurado para streaming cache-aware mediante la API `conformer_stream_step` de NeMo. Se entrenó con múltiples lookaheads (`[70, 1]` y `[70, 6]`), de modo que un único checkpoint sirve para ambos tamaños de chunk. La decodificación publicada es greedy RNN-T, sin beam search ni modelo de lenguaje externo, lo que reduce el coste computacional y facilita el despliegue en CPU.

El ajuste fino parte de `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` y emplea: audio de SAPC Train con transcripciones verbatim; durante la mayor parte del entrenamiento, el mismo audio con transcripciones de un modelo profesor offline de mayor tamaño (destilación de conocimiento a nivel de secuencia); LibriSpeech train-clean-100; cuotas de muestreo por etiología que sobremuestrean parálisis cerebral y síndrome de Down; aumentación de velocidad y volumen sobre el habla disártrica; y un 4-8% de horas de habla sintética generada por modelos TTS afinados por trastorno (ni el audio sintético ni los modelos TTS se publican). Para reducir la latencia se aplicó una penalización de retardo RNN-T más fuerte (λ 0,0125), que empuja al modelo a emitir palabras antes. Optimización con AdamW, tasa de aprendizaje de 5e-5 a 1e-4, batch efectivo de unos 6 minutos de audio y EMA de 0,9995.

## Capacidades

- Transcripción de voz en inglés en modo streaming verdadero, chunk a chunk, con la API cache-aware de NeMo.
- Reconocimiento de habla disártrica y atípica en cinco etiologías: párkinson, ELA, ictus, síndrome de Down y parálisis cerebral.
- Dos modos de operación con el mismo checkpoint: chunks de 160 ms (baja latencia) y de 560 ms (mayor precisión).
- Emisión temprana de palabras estables gracias al entrenamiento con penalización de retardo reforzada.
- Ejecución en CPU: un paso de streaming de 160 ms tarda unos 49 ms con 4 hilos (aproximadamente 0,3× tiempo real).
- Decodificación greedy RNN-T sin modelo de lenguaje, lo que simplifica el pipeline y reduce dependencias.
- No soporta tool calling, agentes, visión, audio de entrada más allá del ASR ni capacidades multimodales; es un modelo puramente ASR.

## Casos de uso

- Comunicación asistida en tiempo real: personas con disartria pueden dictar mediante el modelo con una mediana de 0,642 s hasta la primera palabra estable, lo bastante rápido para que la conversación fluya sin pausas perceptibles.
- Subtitulado en vivo de reuniones o clases con hablantes con ELA o párkinson: el streaming por chunks de 160 ms permite generar subtítulos incrementales con latencia subsegundo en un portátil convencional.
- Integración en aplicaciones de accesibilidad en el navegador o en el escritorio: al ejecutarse en CPU con 4 hilos y ~49 ms por paso, puede empaquetarse en herramientas locales sin GPU ni conexión a la nube.
- Transcripción de consultas clínicas: las tasas de error por etiología (9,3% WER en párkinson, 13,7% en ELA) permiten documentar sesiones con pacientes neuromotores con una precisión usable para notas clínicas asistidas.
- Investigación en habla atípica: sirve como línea base reproducible en streaming para comparar técnicas de adaptación por etiología, con métricas detalladas publicadas por subconjunto.
- Sistemas de dictado personalizados para usuarios con parálisis cerebral o síndrome de Down: aunque el WER es mayor (24,1% y 19,7% respectivamente), el modelo sigue siendo útil con corrección posterior o vocabularios restringidos.
- Despliegue en dispositivos de bajo consumo: al no requerir GPU, puede integrarse en equipos de gama baja o en entornos embebidos donde otros modelos ASR no caben.

## Benchmarks y rendimiento

Resultados en SAPC Dev (47.929 enunciados, 106,6 h), decodificación greedy RNN-T en streaming real. WER y CER con el normalizador de SAPC. Aviso del autor: parte del habla sintética de entrenamiento se ajustó con grabaciones de Dev, por lo que estas cifras no son una medida limpia en held-out.

| Chunk (contexto derecho) | WER % | CER % |
|---|---|---|
| 160 ms (`[70, 1]`) | 14,65 | 10,39 |
| 560 ms (`[70, 6]`) | 14,13 | 10,08 |

Desglose por etiología:

| Etiología | Enunciados | WER 160 ms | CER 160 ms | WER 560 ms | CER 560 ms |
|---|---|---|---|---|---|
| Párkinson | 14.543 | 9,32 | 5,84 | 8,85 | 5,56 |
| ELA | 10.232 | 13,66 | 10,22 | 13,15 | 9,95 |
| Ictus | 3.963 | 15,77 | 11,38 | 15,49 | 11,33 |
| Síndrome de Down | 7.719 | 19,67 | 13,79 | 19,14 | 13,54 |
| Parálisis cerebral | 11.472 | 24,08 | 18,28 | 23,41 | 17,78 |
| Todos | 47.929 | 14,65 | 10,39 | 14,13 | 10,08 |

Latencia (harness de streaming de SAPC Track 2, CPU; 114 grabaciones de Dev en tiempo real):

| Chunk | Mediana TTFT-stable |
|---|---|
| 160 ms | 0,642 s |
| 560 ms | 0,888 s |

TTFT-stable es el tiempo hasta la primera palabra parcial que nunca se revisa después; unos 0,40 s corresponden al tiempo del propio hablante para pronunciar la primera palabra. Un paso de streaming de 160 ms tarda unos 49 ms en CPU x86 de consumo con 4 hilos (≈0,3× tiempo real).

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse sin GPU; un paso de streaming de 160 ms requiere unos 49 ms con 4 hilos en CPU x86 de consumo.
- VRAM estimada: no disponible; el checkpoint `.nemo` ocupa 0,5 GB en disco y el modelo es de 114M parámetros, por lo que en GPU cabría holgadamente en cualquier tarjeta con varios GB de memoria.
- GPU recomendadas: no se documentan; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, aunque el diseño prioriza CPU.
- Cabe en GPU de consumo: sí, con amplio margen, aunque el caso de uso principal es CPU.
- Opciones de despliegue: NeMo (`nemo.collections.asr`), con `restore_from` y `conformer_stream_step` para streaming cache-aware; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: mediana TTFT-stable de 0,642 s (160 ms) y 0,888 s (560 ms); ~0,3× tiempo real en CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | WER SAPC Dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sapc2-streaming-fastconformer-114m-low-latency | 114M | 70 frames izq.; 1 o 6 frames der. (160/560 ms) | 14,65% (160 ms) | CC-BY-4.0 | Hugging Face (NeMo) |
| sapc2-streaming-fastconformer-114m (balanced) | 114M | misma configuración | no disponible en esta ficha | CC-BY-4.0 | Hugging Face (NeMo) |
| sapc2-streaming-fastconformer-114m-accurate | 114M | misma configuración | no disponible en esta ficha | CC-BY-4.0 | Hugging Face (NeMo) |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi (base) | no disponible | streaming cache-aware | no disponible | no disponible | Hugging Face (NeMo) |

Los dos modelos hermanos de la colección (balanced y accurate) comparten arquitectura y licencia, pero el autor no publica sus cifras en esta model card; solo indica que el low-latency está aproximadamente un punto de WER por encima del balanced. Los modelos balanced y accurate se entrenaron sin habla sintética, según el autor.

## Limitaciones y advertencias

- El WER sigue siendo mucho mayor en parálisis cerebral (24,1%) y síndrome de Down (19,7%) que en párkinson (9,3%); la utilidad práctica varía mucho por etiología.
- El ajuste fino sobre habla disártrica degrada la precisión en habla típica: 0,5-2 puntos de WER en la mayoría de conjuntos del Open ASR Leaderboard y unos 8 puntos en Common Voice, medido sobre un modelo anterior.
- Solo inglés y audio mono a 16 kHz.
- Las cifras de Dev no son una medida limpia en held-out: los modelos TTS que generaron parte del habla sintética se ajustaron parcialmente con grabaciones de SAPC Dev, por lo que el modelo ha visto esas voces de forma indirecta (el autor estima un efecto de ~0,1 puntos de WER).
- Las cifras de latencia provienen de un único harness de SAPC Track 2 sobre una CPU concreta y dependen del hardware y del número de hilos.
- Decodificación greedy RNN-T sin modelo de lenguaje: no se beneficia de rescoring externo en los resultados publicados.
- No se distribuyen datos de entrenamiento ni de evaluación con el modelo; el audio sintético y los modelos TTS no se publican, lo que limita la reproducibilidad.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución; conviene revisar los términos de la licencia del modelo base de NVIDIA para el uso derivado.
- Riesgo de alucinación inherente a los modelos ASR: en audio ruidoso o con habla muy degradada puede generar texto plausible no pronunciado; no se documentan mecanismos de confianza por segmento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-low-latency
- Colección SAPC2 Track 2: https://huggingface.co/collections/vanshnawander/sapc2-track-2-streaming-asr-for-dysarthric-speech-6ae0b65a2044dff45b0fbcb2
- Variante accurate: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-accurate
- Variante balanced: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m
- Modelo base de NVIDIA: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
