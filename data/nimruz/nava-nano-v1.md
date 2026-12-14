# Nimruz/Nava-Nano-v1

## Resumen

Nava Nano v1 es un modelo de reconocimiento automático del habla (ASR) en persa desarrollado por Nimruz, diseñado para transcripción en streaming con una latencia de chunk de 320 ms. Se trata de un transductor Zipformer2 causal de aproximadamente 69,3 millones de parámetros de inferencia, derivado del encoder streaming de Icefall para LibriSpeech y adaptado al persa mediante entrenamiento supervisado con pérdida transducer y una pérdida CTC auxiliar (cabeza CTC no incluida en el modelo distribuido).

El modelo resuelve el problema de la transcripción local de voz persa sin conexión, con un consumo de recursos muy reducido: los bundles ONNX ocupan entre 48,9 MB (Q4 mixto) y 72,9 MB (Q8), lo que lo hace apto para dispositivos de gama baja. Su encoder puede mirar hasta 2,56 segundos hacia atrás, lo que permite un compromiso entre causalidad y calidad de reconocimiento.

Es relevante ahora porque ofrece una alternativa ligera y de licencia Apache 2.0 para ASR persa en streaming, con evaluación comparativa frente a Shenava Rizeh 1.6 y resultados de WER publicados sobre conjuntos de desarrollo y held-out. El modelo se distribuye exclusivamente en formato ONNX para su uso con sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 causal con transducer (RNNT); head CTC auxiliar solo en entrenamiento |
| Parametros totales | ~69,3 millones (parámetros de inferencia); 63.718.400 parámetros float originales mapeados a la gráfica Q8 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | chunk de 320 ms por paso; lookback del encoder de 2,56 s |
| Tipos de cuantizacion | INT8 (Q8) e INT4 mixto (Q4: 4 bits en 290 multiplicaciones matriciales del encoder, decoder y joiner en INT8) |
| Idiomas soportados | persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sherpa-onnx); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer2 causal con un encoder que procesa audio en chunks de 320 ms y dispone de un lookback de 2,56 segundos. Se inicializó a partir del encoder streaming de Icefall para LibriSpeech (Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17), cargando los 827 tensores del encoder e inicializando las capas de salida persa con un vocabulario de 2.048 piezas. El entrenamiento usó pérdida transducer más una pérdida CTC auxiliar, aunque la cabeza CTC no se incluye en el modelo distribuido.

Los datos de entrenamiento partieron de una mezcla inicial de 754,75 horas de voz persa (vídeo conversacional, habla leída y grabaciones comunitarias), con FLEURS train entre las fuentes. Se realizaron varias rondas de adaptación: una primera adaptación de 52 horas (WER greedy 15,855%), una segunda pasada (15,864%), una mezcla de 73 horas (15,531%) y una continuación completa desde el modelo de 73 horas que alcanzó 15,138% de WER greedy. Un ensayo con GRPO (cuatro rutas por clip, actualizando solo la capa de salida del joiner) no mejoró el WER agrupado. El manifiesto final mezcló 737 horas de voz original filtrada con cuatro copias de 37,8 horas de material dirigido, con unas 888 horas de exposición incluyendo repeticiones. Se aplicaron enmascaramiento de features, simulación de audio telefónico, respuestas de sala y ruido.

## Capacidades

- Reconocimiento automático del habla en persa en modo streaming, con chunks de 320 ms.
- Transcripción de grabaciones completas mediante procesamiento por bloques de 5.120 muestras con 0,5 s de silencio añadido al final.
- Decodificación con búsqueda de haz modificada (cuatro rutas activas por defecto) o decodificación greedy más ligera.
- Funcionamiento totalmente local: solo la descarga requiere red; el audio permanece en el dispositivo.
- Soporte de micrófono en vivo alimentando bloques al mismo stream y llamando a `input_finished()` al final del enunciado.
- No soporta tool calling, agentes, visión ni audio más allá de ASR; no dispone de modo thinking.

## Casos de uso

- Transcripción de reuniones y conversaciones en persa: el modelo procesa audio en streaming con chunks de 320 ms y lookback de 2,56 s, adecuado para actas o subtítulos en directo con latencia baja.
- Subtitulado en tiempo real de vídeo conversacional: su naturaleza causal y su bajo consumo permiten generar subtítulos persas mientras se reproduce el contenido.
- Asistentes de voz locales en dispositivos de gama baja: los bundles de 48,9-72,9 MB y la ejecución con sherpa-onnx en CPU permiten integrar ASR persa sin conexión en aplicaciones móviles o embebidas.
- Dictado por micrófono en aplicaciones de escritorio: el script `transcribe.py` y la API de stream permiten alimentar bloques de audio en vivo y cerrar el enunciado al final.
- Indexación y búsqueda de archivos de audio persas: la transcripción por lotes de grabaciones permite generar transcripciones para motores de búsqueda o archivos documentales.
- Accesibilidad para personas con discapacidad auditiva en contenido persa: generación de transcripciones locales sin enviar audio a servicios en la nube.
- Investigación en ASR de bajos recursos: punto de partida reproducible (Apache 2.0, ONNX) para experimentos de adaptación al persa con Zipformer2.

## Benchmarks y rendimiento

| Conjunto / configuración | WER |
|---|---|
| Q8, 96 clips de desarrollo | 9,99% |
| Q4 mixto, 96 clips de desarrollo | 10,28% |
| Held-out pareado (Nano vs Rizeh, INT8 streaming, decoder de 4 rutas) | 4.228 errores de palabra vs 4.262 (diferencia de 34 sobre 38.272 palabras, 0,089 pp; sin significancia establecida) |
| Desarrollo amplio, Nano | 14,506% |
| Desarrollo amplio, Rizeh | 13,441% |
| Chequeo de precisión Q8 (1.371 palabras) | 137 errores |
| Chequeo de precisión Q4 (1.371 palabras) | 141 errores |
| WER greedy en desarrollo, epoch 9 original | 17,439% |
| WER greedy, primera adaptación de 52 h | 15,855% |
| WER greedy, segunda pasada | 15,864% |
| WER greedy, mezcla de 73 h | 15,531% |
| WER greedy, ensayo GRPO | 15,572% |
| WER greedy, continuación completa desde 73 h | 15,138% |
| WER greedy, media de seis checkpoints tardíos | 15,141% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR. Los datos de WER anteriores son los únicos disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del bundle (48,9-72,9 MB) el modelo cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no se especifican; la evaluación se realizó con sherpa-onnx en CPU Linux. Cualquier GPU con soporte ONNX Runtime sería suficiente.
- Cabe en GPU consumer: sí, con amplio margen (tamaño de pesos inferior a 100 MB).
- Opciones de despliegue: sherpa-onnx (evaluado), ONNX Runtime; el Q4 requiere soporte del operador `MatMulNBits` de ONNX Runtime.
- Latencia y throughput: no medidos; la RAM y la velocidad en teléfonos de gama baja están sin medir según el autor. El chunk de 320 ms define la granularidad temporal del streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | WER desarrollo | Licencia | Formato |
|---|---|---|---|---|---|
| Nava Nano v1 (Q8) | ~69,3 M | chunk 320 ms, lookback 2,56 s | 9,99% (96 clips) / 14,506% (amplio) | Apache 2.0 | ONNX |
| Shenava Rizeh 1.6 (INT8 streaming) | no disponible | no disponible | 13,441% (amplio) | no disponible | ONNX (sherpa-onnx) |
| Icefall LibriSpeech streaming Zipformer (base) | no disponible | streaming | no disponible (inglés) | no disponible | no disponible |

La comparación directa disponible se limita a Shenava Rizeh 1.6 en configuración INT8 streaming con decoder de cuatro rutas; el autor advierte que otros runtimes y modelos de lenguaje de Rizeh pueden dar resultados distintos.

## Limitaciones y advertencias

- Solo soporta persa (fa); no es multilingüe.
- El WER en el conjunto de desarrollo amplio (14,506%) es peor que el de Rizeh (13,441%), aunque en held-out la diferencia no es estadísticamente significativa.
- El chequeo de precisión Q8 vs Q4 es pequeño (32 clips, 1.371 palabras) y no permite establecer una diferencia general de precisión; el Q4 es experimental y requiere el operador `MatMulNBits`.
- La cobertura exacta de clips únicos en entrenamiento es desconocida; el log registra unas 888 horas de exposición con repeticiones.
- El ensayo con GRPO no mejoró el WER; el checkpoint final es supervisado.
- Los benchmarks no miden calidad de puntuación; la normalización cubre ortografía, espaciado, números y puntuación persas.
- RAM y velocidad en teléfonos de gama baja no están medidas.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un modelo ASR, los errores se manifiestan como sustituciones, inserciones y omisiones de palabras.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nimruz/Nava-Nano-v1
- Colección Nava v1: https://huggingface.co/collections/Nimruz/nava-v1-persian-speech-recognition-6b1f9e69ca922dbeaf9f5b35
- Nava Realtime v1: https://huggingface.co/Nimruz/Nava-Realtime-v1
- Nava Offline v1: https://huggingface.co/Nimruz/Nava
- Modelo base: https://huggingface.co/Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17
- Shenava Rizeh 1.6: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-sherpa-onnx
- Benchmarks JSON: benchmarks.json (incluido en el repositorio)
- Chequeo de precisión: precision-check.json (incluido en el repositorio)
