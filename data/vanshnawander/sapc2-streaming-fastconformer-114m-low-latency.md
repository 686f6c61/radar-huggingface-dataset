# vanshnawander/sapc2-streaming-fastconformer-114m-low-latency

## Resumen

El modelo `sapc2-streaming-fastconformer-114m-low-latency` es un sistema de reconocimiento automático del habla (ASR) en inglés, desarrollado por el usuario vanshnawander para la Track 2 del Speech Accessibility Project Challenge (SAPC2). Se trata de un ajuste fino del modelo base `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` de NVIDIA, orientado específicamente al habla disártrica y atípica, con un enfoque en inferencia en tiempo real sobre CPU.

El modelo emplea una arquitectura FastConformer híbrida RNN-T/CTC con 114 millones de parámetros y streaming cache-aware. Se publica como el punto de operación de menor latencia de una colección de tres variantes (accurate, balanced y low-latency), sacrificando aproximadamente un punto de WER respecto al modelo balanced a cambio de un tiempo hasta la primera palabra estable de 0,64 s de mediana con chunks de 160 ms.

Su relevancia radica en que aborda un nicho poco cubierto: el reconocimiento de habla con condiciones como párkinson, ELA, ictus, síndrome de Down y parálisis cerebral, con un modelo lo suficientemente ligero como para ejecutarse en CPU de consumo y con latencia compatible con aplicaciones de accesibilidad en vivo. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrida RNN-T/CTC, streaming cache-aware |
| Parametros totales | 114 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 70 frames (5,6 s); derecho de 1 frame (160 ms) o 6 frames (560 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.nemo` (NeMo) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` y se ajusta fino sobre el conjunto SAPC Train. La arquitectura FastConformer combina convoluciones con atención, y en esta variante se emplea una cabeza híbrida RNN-T/CTC con decodificación greedy RNN-T (sin beam search ni modelo de lenguaje externo). El streaming es cache-aware: el encoder mantiene un contexto izquierdo de 70 frames (5,6 s) y un contexto derecho configurable de 1 o 6 frames, lo que se traduce en chunks de 160 ms o 560 ms respectivamente. El modelo se entrenó con múltiples lookaheads (`[70, 1]` y `[70, 6]`) para servir ambos tamaños de chunk con un único conjunto de pesos.

Los datos de entrenamiento combinan audio de SAPC Train con transcripciones verbatim, el mismo audio con transcripciones de un modelo profesor offline de mayor tamaño (destilación de conocimiento a nivel de secuencia), y LibriSpeech train-clean-100. Se aplican proporciones de muestreo por etiología que sobremuestrean parálisis cerebral y síndrome de Down, junto con aumentación de velocidad y volumen sobre el habla disártrica. Entre un 4 % y un 8 % de las horas de entrenamiento corresponden a habla sintética generada por modelos TTS adaptados a cada trastorno. El entrenamiento usa AdamW con tasa de aprendizaje entre 5e-5 y 1e-4, batch efectivo de unos 6 minutos de audio y EMA de 0,9995. Destaca el uso de una penalización de retardo RNN-T más fuerte (λ 0,0125) para forzar la emisión temprana de palabras y reducir la latencia.

## Capacidades

- Reconocimiento de habla en inglés en modo streaming real, procesando audio chunk a chunk mediante la API cache-aware de NeMo (`conformer_stream_step`).
- Transcripción de habla disártrica y atípica en cinco etiologías: párkinson, ELA, ictus, síndrome de Down y parálisis cerebral.
- Decodificación greedy RNN-T de baja latencia, con emisión temprana de palabras gracias a la penalización de retardo.
- Soporte de dos configuraciones de chunk (160 ms y 560 ms) con el mismo modelo.
- Inferencia sobre CPU sin GPU, con un paso de streaming de 160 ms en aproximadamente 49 ms con 4 hilos (unas 0,3× tiempo real).
- Entrada de audio mono a 16 kHz.
- No soporta tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Subtitulación en vivo para personas con habla disártrica: el modelo puede generar transcripciones parciales estables en menos de 0,7 s de mediana, lo que permite mostrar texto en tiempo real durante conversaciones o videollamadas con latencia aceptable.
- Herramientas de accesibilidad en dispositivos de bajo coste: al ejecutarse en CPU x86 de consumo a unas 0,3× tiempo real, puede desplegarse en equipos sin GPU dedicada, como portátiles o mini-PC en entornos domésticos o clínicos.
- Transcripción de consultas médicas con pacientes con ELA o párkinson: el ajuste por etiología y el sobremuestreo de estas condiciones reducen el WER frente a modelos genéricos (9,3 % en párkinson, 13,7 % en ELA), lo que facilita la documentación clínica.
- Comunicación aumentativa y alternativa (AAC): integrado en aplicaciones de voz a texto para usuarios con parálisis cerebral o síndrome de Down, donde el modelo mantiene WER de 24,1 % y 19,7 % respectivamente, superior a un ASR estándar en estos perfiles.
- Investigación en ASR para habla atípica: sirve como punto de partida para experimentos de ajuste fino y comparación de estrategias de destilación y aumentación, dado que se publican tres puntos de operación de la misma familia.
- Sistemas de dictado en entornos con recursos limitados: para aplicaciones de escritorio o embebidas que necesitan transcripción en inglés sin depender de servicios en la nube, con la ventaja de la licencia CC-BY-4.0 para uso comercial.
- Evaluación de latencia en pipelines de streaming: el modelo y sus métricas de TTFT-stable permiten validar arquitecturas de ASR en tiempo real sobre CPU antes de escalar a otros modelos.

## Benchmarks y rendimiento

Resultados sobre el conjunto SAPC Dev completo (47.929 utterances, 106,6 h), decodificación greedy RNN-T, con el normalizador de SAPC:

| Chunk (contexto derecho) | WER % | CER % |
|---|---|---|
| 160 ms (`[70, 1]`) | 14,65 | 10,39 |
| 560 ms (`[70, 6]`) | 14,13 | 10,08 |

Desglose por etiología:

| Etiología | Utterances | WER 160 ms | CER 160 ms | WER 560 ms | CER 560 ms |
|---|---|---|---|---|---|
| Párkinson | 14.543 | 9,32 | 5,84 | 8,85 | 5,56 |
| ELA | 10.232 | 13,66 | 10,22 | 13,15 | 9,95 |
| Ictus | 3.963 | 15,77 | 11,38 | 15,49 | 11,33 |
| Síndrome de Down | 7.719 | 19,67 | 13,79 | 19,14 | 13,54 |
| Parálisis cerebral | 11.472 | 24,08 | 18,28 | 23,41 | 17,78 |
| Todos | 47.929 | 14,65 | 10,39 | 14,13 | 10,08 |

Latencia (harness de streaming de SAPC Track 2, CPU, 114 grabaciones de Dev en tiempo real):

| Chunk | TTFT-stable mediana |
|---|---|
| 160 ms | 0,642 s |
| 560 ms | 0,888 s |

Nota del autor: el modelo ha visto las voces de Dev de forma indirecta porque los modelos TTS que generaron el habla sintética se ajustaron parcialmente sobre grabaciones de SAPC Dev; los números de Dev no son una medida limpia en held-out. El habla sintética cambió el WER de Dev completo en torno a 0,1 puntos.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para inferencia en CPU y no requiere GPU.
- GPU recomendadas: no aplica para el caso de uso principal; cualquier GPU con suficiente memoria podría ejecutarlo, pero no se documentan requisitos.
- Cabe en GPU de consumo: sí, por su tamaño de 114 M de parámetros, aunque el diseño apunta a CPU.
- Opciones de despliegue: NeMo (`nemo.collections.asr`), con la API cache-aware de streaming (`conformer_stream_step`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ASR NeMo).
- Latencia y throughput: un paso de streaming de 160 ms tarda aproximadamente 49 ms con 4 hilos en CPU x86 de consumo (unas 0,3× tiempo real). La latencia TTFT-stable es de 0,642 s (160 ms) y 0,888 s (560 ms) de mediana; unos 0,40 s de ese tiempo corresponde al propio hablante diciendo la primera palabra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | WER SAPC Dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sapc2-streaming-fastconformer-114m-low-latency (este) | 114 M | 160 ms / 560 ms | 14,65 % (160 ms) | CC-BY-4.0 | Hugging Face |
| sapc2-streaming-fastconformer-114m-balanced | 114 M | no disponible en esta ficha | no disponible | CC-BY-4.0 | Hugging Face |
| sapc2-streaming-fastconformer-114m-accurate | 114 M | no disponible en esta ficha | no disponible | CC-BY-4.0 | Hugging Face |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi (base) | no disponible | streaming cache-aware | no disponible | no disponible | Hugging Face |

El autor indica que este modelo es el más rápido de los tres de la colección, con aproximadamente un punto de WER por encima del modelo balanced. No se proporcionan datos de los otros dos modelos en la información disponible.

## Limitaciones y advertencias

- El WER sigue siendo mucho mayor en parálisis cerebral (24,1 %) y síndrome de Down (19,7 %) que en párkinson (9,3 %).
- El ajuste fino sobre habla disártrica degrada la precisión en habla típica: entre 0,5 y 2 puntos de WER en la mayoría de conjuntos del Open ASR Leaderboard y unos 8 puntos en Common Voice, medido sobre un modelo anterior.
- Solo inglés y audio mono a 16 kHz.
- Las cifras de latencia provienen de un único harness en CPU y dependen del hardware y del número de hilos.
- Los números de SAPC Dev no son una medida limpia en held-out por la contaminación indirecta vía TTS sintético.
- No se distribuyen datos de entrenamiento ni de evaluación con el modelo, ni el audio sintético ni los modelos TTS utilizados.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un modelo ASR, el riesgo principal es de transcripción errónea en habla atípica, no de generación libre.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos de la licencia del modelo base de NVIDIA para el uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-low-latency
- Colección SAPC2 Track 2: https://huggingface.co/collections/vanshnawander/sapc2-track-2-streaming-asr-for-dysarthric-speech-6ae0b65a2044dff45b0fbcb2
- Variante accurate: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-accurate
- Variante balanced: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
