# vanshnawander/sapc2-streaming-fastconformer-114m

## Resumen

El modelo sapc2-streaming-fastconformer-114m es un sistema de reconocimiento automático del habla (ASR) en inglés, desarrollado por el usuario vanshnawander para la Track 2 del Speech Accessibility Project Challenge (SAPC2). Se trata de un ajuste fino del modelo base nvidia/stt_en_fastconformer_hybrid_large_streaming_multi, especializado en habla disártrica y otros tipos de habla atípica, con un enfoque explícito en accesibilidad. Su rasgo más distintivo es que funciona en modo streaming real sobre CPU, con un tamaño de solo 114 millones de parámetros y una licencia permisiva CC-BY-4.0.

La arquitectura es un FastConformer híbrido RNN-T/CTC con cache-aware streaming, es decir, mantiene contexto a la izquierda (70 frames, 5,6 s) y un número reducido de frames a la derecha, lo que permite procesar audio en trozos de 160 ms o 560 ms. Emite resultados con decodificación greedy RNN-T, sin beam search ni modelo de lenguaje externo, lo que reduce la latencia y el coste computacional. El modelo se publica en tres puntos de operación (accurate, balanced y low-latency); esta ficha corresponde a la variante balanced, que el autor presenta como la opción por defecto recomendada por su equilibrio entre precisión y latencia.

Su relevancia actual radica en que aborda un nicho poco cubierto por los ASR comerciales: personas con enfermedades como párkinson, ELA, parálisis cerebral o síndrome de Down, cuya habla suele degradar gravemente los sistemas convencionales. El modelo logra un 13,45 % de WER y un 9,18 % de CER en el conjunto de desarrollo completo del SAPC con chunks de 160 ms, con un tiempo mediano hasta la primera palabra estable de 0,76 s, lo que lo hace viable para aplicaciones de subtitulado en tiempo real y comunicación asistida en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo FastConformer híbrido RNN-T/CTC con cache-aware streaming |
| Parametros totales | 114 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | contexto izquierdo de 70 frames (5,6 s); contexto derecho de 1 frame (chunks de 160 ms) o 6 frames (chunks de 560 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | NeMo (.nemo); repositorio de 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de nvidia/stt_en_fastconformer_hybrid_large_streaming_multi, un FastConformer con cabezas híbridas RNN-T y CTC, y se ajusta fino sobre el conjunto de entrenamiento del Speech Accessibility Project (SAPC Train). El entrenamiento combina el audio del SAPC con sus transcripciones verbatim y, durante la mayor parte del proceso, con transcripciones generadas por un modelo profesor offline de mayor tamaño, aplicando destilación de conocimiento a nivel de secuencia. Además se incluye LibriSpeech train-clean-100 y se aplican cuotas de muestreo por etiología que sobremuestrean parálisis cerebral y síndrome de Down, junto con aumentación de velocidad y volumen sobre el habla disártrica.

Para el streaming, el modelo se entrena con múltiples lookaheads ([70, 1] y [70, 6]), de modo que una sola instancia sirve para ambos tamaños de chunk. Se añade una penalización de retardo en la pérdida RNN-T (λ entre 0,005 y 0,01) que empuja al modelo a emitir palabras antes, reduciendo el tiempo hasta la primera palabra. La optimización usa AdamW con tasa de aprendizaje entre 5e-5 y 1e-4, batch efectivo de unos 6 minutos de audio y EMA de 0,9995. La decodificación es greedy RNN-T, sin beam search ni modelo de lenguaje.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de transcripción en streaming, chunk a chunk, mediante la API cache-aware de NeMo (conformer_stream_step).
- Manejo de habla disártrica y atípica: el modelo está específicamente ajustado para párkinson, ELA, ictus, síndrome de Down y parálisis cerebral.
- Dos modos de operación con el mismo checkpoint: chunks de 160 ms (baja latencia) y de 560 ms (mayor precisión), seleccionables mediante el contexto de atención.
- Decodificación híbrida: cabeza RNN-T para streaming y cabeza CTC disponible en la arquitectura base.
- Emisión temprana de palabras gracias a la penalización de retardo entrenada, con tiempos de primera palabra estable por debajo de 1 s.
- Ejecución en CPU: no requiere GPU para inferencia en tiempo real.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá del ASR ni modos de razonamiento extendido; es un modelo puramente ASR.

## Casos de uso

- Subtitulado en tiempo real para personas con habla disártrica: el modelo procesa audio en chunks de 160 ms y emite texto con una latencia mediana de 0,76 s hasta la primera palabra estable, lo que permite mostrar subtítulos casi simultáneos en conversaciones cara a cara o videollamadas.
- Comunicación asistida en dispositivos de bajo coste: al ejecutarse en CPU x86 con unos 49 ms por paso de streaming (aproximadamente 0,3× tiempo real con 4 hilos), puede integrarse en equipos sin GPU dedicada, como portátiles o mini-PC usados en clínicas y domicilios.
- Transcripción de consultas médicas con pacientes con ELA o párkinson: el ajuste por etiología reduce el WER al 12,37 % en ELA y al 8,34 % en párkinson, lo que hace viable generar notas clínicas automáticas a partir de la voz del paciente.
- Accesibilidad en videoconferencias y aulas: integración en pipelines de captura de audio que envían fragmentos al modelo y publican transcripciones parciales, con la posibilidad de elegir chunks de 560 ms cuando prima la precisión sobre la latencia.
- Investigación en ASR para habla atípica: sirve como línea base reproducible y ligera (114 M de parámetros, licencia CC-BY-4.0) para comparar técnicas de adaptación, destilación o aumentación en el corpus SAPC.
- Sistemas de dictado personal para usuarios con parálisis cerebral o síndrome de Down: aunque el WER es más alto en estas etiologías (22,53 % y 18,64 % respectivamente), el modelo sigue siendo utilizable para dictado asistido con corrección posterior, y su naturaleza streaming permite retroalimentación inmediata.
- Despliegue en el borde (edge computing) para aplicaciones de accesibilidad offline: el tamaño reducido del repositorio (0,5 GB) y la inferencia en CPU permiten empaquetar el modelo en aplicaciones locales sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados en el conjunto completo SAPC Dev (47.929 enunciados, 106,6 h), decodificación greedy RNN-T en streaming real, normalizador SAPC y cada enunciado puntuado contra su mejor referencia:

| Chunk (contexto derecho) | WER % | CER % |
|---|---|---|
| 160 ms ([70, 1]) | 13,45 | 9,18 |
| 560 ms ([70, 6]) | 12,90 | 8,85 |

Desglose por etiología:

| Etiología | Enunciados | WER 160 ms | CER 160 ms | WER 560 ms | CER 560 ms |
|---|---|---|---|---|---|
| Párkinson | 14.543 | 8,34 | 4,91 | 7,96 | 4,73 |
| ELA | 10.232 | 12,37 | 8,97 | 11,83 | 8,70 |
| Ictus | 3.963 | 14,27 | 9,67 | 13,67 | 9,18 |
| Síndrome de Down | 7.719 | 18,64 | 12,72 | 18,05 | 12,31 |
| Parálisis cerebral | 11.472 | 22,53 | 16,57 | 21,63 | 15,93 |
| Todos | 47.929 | 13,45 | 9,18 | 12,90 | 8,85 |

Latencia medida en el harness de streaming de SAPC Track 2 sobre CPU, con 114 grabaciones de Dev emitidas en tiempo real y tiempos contados desde el inicio del habla (onset por alineamiento forzado):

| Chunk | TTFT-stable mediana | TTFT-stable p90 | TTFT mediana | TTLT mediana |
|---|---|---|---|---|
| 160 ms | 0,762 s | 1,535 s | 0,745 s | 0,110 s |
| 560 ms | 0,989 s | 1,928 s | 0,975 s | 0,110 s |

Según la model card, unos 0,40 s del TTFT corresponden al tiempo que tarda el propio hablante en pronunciar la primera palabra. En CPU x86 de consumo, un paso de streaming de 160 ms tarda unos 49 ms con 4 hilos (aproximadamente 0,3× tiempo real). No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, ya que el modelo está diseñado para ejecutarse en CPU; con 114 M de parámetros, una ejecución en GPU requeriría muy poca memoria (del orden de menos de 1 GB en precisión completa), aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU x86. Cualquier GPU con soporte NeMo podría ejecutarlo, pero no hay datos de rendimiento publicados.
- ¿Cabe en GPU de consumo? Sí, por tamaño (114 M de parámetros), aunque el caso de uso previsto es CPU.
- Opciones de despliegue: NeMo (restore_from con model.nemo y API conformer_stream_step para streaming cache-aware); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo ASR NeMo.
- Latencia y throughput: un paso de streaming de 160 ms tarda unos 49 ms con 4 hilos en CPU x86 de consumo (aproximadamente 0,3× tiempo real); TTFT-stable mediana de 0,762 s y TTLT mediana de 0,110 s en el harness de SAPC Track 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | WER SAPC Dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sapc2-streaming-fastconformer-114m (balanced) | 114 M | cache-aware, chunks de 160/560 ms | 13,45 % (160 ms) | CC-BY-4.0 | Hugging Face |
| sapc2-streaming-fastconformer-114m-accurate | 114 M | cache-aware, misma arquitectura | no disponible en esta ficha | CC-BY-4.0 | Hugging Face |
| sapc2-streaming-fastconformer-114m-low-latency | 114 M | cache-aware, misma arquitectura | no disponible en esta ficha | CC-BY-4.0 | Hugging Face |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi (base) | no disponible en esta ficha | cache-aware streaming | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

Las tres variantes publicadas comparten arquitectura y tamaño; difieren en el punto de operación (precisión frente a latencia). No se dispone de datos de benchmarks del modelo base ni de otras alternativas en la información proporcionada, por lo que la comparación cuantitativa con modelos de fuera de esta familia queda como no disponible.

## Limitaciones y advertencias

- El WER sigue siendo mucho más alto en parálisis cerebral (22,5 %) y síndrome de Down (18,6 %) que en párkinson (8,3 %), lo que limita su uso sin corrección en estas poblaciones.
- El ajuste fino sobre habla disártrica degrada la precisión en habla típica: entre 0,5 y 2 puntos de WER en la mayoría de conjuntos del Open ASR Leaderboard y unos 8 puntos en Common Voice, medido sobre un modelo anterior.
- Solo admite inglés y audio mono a 16 kHz.
- Las cifras de latencia proceden del harness de SAPC Track 2 sobre una única CPU y dependen del hardware y del número de hilos.
- La decodificación es greedy RNN-T sin beam search ni modelo de lenguaje, lo que limita la corrección contextual frente a sistemas con LM externo.
- No se distribuyen datos de entrenamiento ni de evaluación con el modelo.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo base de NVIDIA puede tener condiciones adicionales que conviene revisar antes de un despliegue en producción.
- Riesgo de alucinación y de errores de transcripción en audio ruidoso o con solapamiento de hablantes no documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m
- Variante accurate: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-accurate
- Variante low-latency: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-low-latency
- Colección SAPC2 Track 2: https://huggingface.co/collections/vanshnawander/sapc2-track-2-streaming-asr-for-dysarthric-speech-6ae0b65a2044dff45b0fbcb2
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
