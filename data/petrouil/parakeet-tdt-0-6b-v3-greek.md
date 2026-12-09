# Petrouil/parakeet-tdt-0.6b-v3-greek

## Resumen

Parakeet TDT 0.6B v3 — Greek es un modelo de reconocimiento automático del habla (ASR) bilingüe griego-inglés desarrollado por Petrouil como continuación del fine-tune griego de Myned AI sobre el Parakeet TDT 0.6B v3 de NVIDIA. Se trata de un transductor token-and-duration (TDT) con encoder Conformer de 24 capas y 627,1 millones de parámetros totales, diseñado para transcribir audio en griego e inglés con una única pasada greedy y sin modelo de lenguaje externo.

El problema que resuelve es concreto: el fine-tune griego original de Myned AI degradó severamente el rendimiento en inglés (75,75 % de WER en LibriSpeech test-clean, con transcripciones vacías en el 36 % de los enunciados). Esta versión recupera el inglés hasta un 9,05 % de WER en test-clean y mejora el griego en hablantes no vistos, manteniendo la misma arquitectura, el mismo vocabulario extendido de 8.225 tokens y el mismo procedimiento de decodificación, de modo que los pipelines existentes de NeMo y ONNX Runtime siguen funcionando sin cambios.

La relevancia actual reside en que ofrece un artefacto bilingüe validado en dos formatos (NeMo `.nemo` en FP32 y ONNX en FP32, FP16 e INT8 dinámico) con licencia CC-BY-4.0, lo que facilita su integración en producción sin necesidad de adaptadores ni operadores personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor token-and-duration (TDT): encoder Conformer de 24 capas (d_model 1024, 8 cabezas de atencion, atencion de posicion relativa, kernel de convolucion 9, BatchNorm en los modulos convolucionales) + red de prediccion LSTM de 2 capas (640) + red conjunta (640, ReLU) |
| Parametros totales | 627,1 M (encoder 608,9 M, red de prediccion 11,8 M, red conjunta 6,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de cualquier duracion; una trama del encoder equivale a ~80 ms) |
| Tipos de cuantizacion | FP32 (NeMo y ONNX), FP16 (ONNX), INT8 dinamico (ONNX) |
| Idiomas soportados | Griego (el) e ingles (en); no se evaluaron otros idiomas |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo `.nemo` (FP32) y ONNX (encoder + decoder-joint en FP32, FP16 e INT8 dinamico) |

## Arquitectura y entrenamiento

El modelo es un transductor token-and-duration (TDT): en cada trama del encoder la red emite simultaneamente un token y una duracion, y la duracion avanza el puntero de trama, lo que permite saltar audio en silencio en lugar de predecir un token por cada trama. El encoder es un Conformer de 24 capas con d_model 1024, 8 cabezas de atencion, atencion de posicion relativa, kernel de convolucion 9 y BatchNorm en los modulos convolucionales; la red de prediccion es una LSTM de 2 capas con 640 unidades y la red conjunta tiene 640 unidades con activacion ReLU. La entrada es audio mono a 16 kHz con espectrograma log-mel de 128 bins (ventana Hann de 25 ms, stride de 10 ms, n_fft 512) y normalizacion por caracteristica, sin fichero global de media/varianza. El encoder aplica un subsampling de 8x mediante striding depthwise.

El entrenamiento parte del checkpoint de Myned AI, que a su vez fine-tuneo el Parakeet TDT 0.6B v3 de NVIDIA sobre aproximadamente 2.087 horas de habla griega (mayoritariamente pódcast con transcripciones generadas automaticamente). Esta version continua desde ese checkpoint utilizando una cantidad pequena de habla griega transcrita con precision, un pool mayor de hablantes griegos y entrenamiento de replay sobre ingles. El vocabulario es el mismo del fine-tune original: 8.192 piezas SentencePiece base mas 33 piezas griegas (8.225 tokens), con una fila de blank (id 8.225) y cinco salidas de duracion adicionales en la cabeza conjunta (ids 8.226-8.230), es decir, 8.231 filas de salida. La decodificacion es TDT greedy con hasta 10 simbolos por paso, sin modelo de lenguaje externo ni beam search; la puntuacion y las mayusculas las emite el propio modelo.

## Capacidades

- Transcripcion de voz a texto en griego e ingles de forma bilingue con un unico modelo.
- Generacion de puntuacion y mayusculas de forma nativa, sin postprocesado externo.
- Manejo de audio de cualquier duracion a 16 kHz mono (requiere remuestreo para otras frecuencias).
- Decodificacion greedy TDT con hasta 10 simbolos por paso, sin beam search ni modelo de lenguaje externo.
- Exportacion a ONNX con cuantizacion FP16 e INT8 dinamico para despliegue en produccion.
- Compatibilidad directa con pipelines existentes de NeMo y ONNX Runtime (`onnx-asr`), sin adaptadores ni operadores personalizados.
- No se ha evaluado el cambio de codigo (code-switching) ni idiomas distintos del griego y el ingles.

## Casos de uso

- Transcripcion de pódcast y contenido audiovisual en griego: el modelo esta entrenado sobre todo con pódcast griegos y ofrece un WER del 8,11 % en Common Voice 17 griego, adecuado para generar transcripciones de archivos largos sin modelo de lenguaje externo.
- Subtitulado bilingüe griego-inglés: al emitir puntuacion y mayusculas de forma nativa y soportar ambos idiomas, puede generar subtitulos listos para publicacion en plataformas que requieran ambos idiomas.
- Atencion al cliente por voz en griego: con un encoder Conformer que procesa audio de cualquier duracion y decodificacion greedy de baja latencia, es apto para transcripcion en tiempo casi real de llamadas y su volcado a texto para analitica.
- Integracion en pipelines ONNX existentes: las exportaciones FP16 e INT8 dinamico permiten desplegar el modelo en infraestructura con ONNX Runtime sin reentrenar ni modificar el codigo de inferencia.
- Investigacion en ASR de bajo recurso: sirve como punto de partida reproducible para fine-tunes sobre otras lenguas, ya que mantiene la arquitectura y el vocabulario originales y documenta el procedimiento de replay training.
- Evaluacion comparativa de modelos ASR: sus resultados declarados en VoxForge, Common Voice, FLEURS y LibriSpeech permiten usarlo como referencia bilingüe en estudios comparativos de WER.
- Dictado y asistencia por voz en entornos profesionales griegos: la transcripcion con puntuacion nativa y sin dependencia de LM externo simplifica el despliegue en entornos con recursos limitados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (WER a nivel de corpus, menor es mejor, sobre conjuntos de test no vistos por ningun checkpoint publicado). El autor indica que las metricas no estan verificadas de forma independiente.

| Benchmark | WER (%) | Enunciados |
|---|---|---|
| VoxForge Greek (22 hablantes no vistos) | 12,25 | 674 |
| Common Voice 17 Greek | 8,11 | 1.701 |
| FLEURS Greek | 12,11 | 650 |
| LibriSpeech test-clean | 9,05 | 2.620 |
| LibriSpeech test-other | 12,11 | 2.939 |

El autor reporta ademas que el fine-tune griego original de Myned AI obtenia un 75,75 % de WER en LibriSpeech test-clean, con transcripciones vacias en el 36 % de los enunciados, y que esta version recupera el ingles hasta el 9,05 % sin transcripciones vacias. No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 627,1 M de parametros, la huella en FP32 ronda los 2,5 GB de pesos y en FP16/INT8 se reduce aproximadamente a la mitad o menos, aunque el consumo real depende del runtime y de la duracion del audio.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta validado con NeMo 3.0.0 y ONNX Runtime, sin requisitos de GPU especificados por el autor.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano de parametros es plausible en GPUs de consumo con suficiente VRAM, pero no se dispone de dato verificado.
- Opciones de despliegue: NeMo (`nemo_toolkit[asr]`, probado con 3.0.0) y ONNX Runtime mediante `onnx-asr`, con exportaciones FP32, FP16 e INT8 dinamico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 — Greek (balanced, este modelo) | 627,1 M | el, en | 9,05 % | CC-BY-4.0 | Hugging Face |
| Myned AI parakeet-tdt-0.6b-v3-greek | No disponible | el (ingles degradado) | 75,75 % (declarado por el autor de este modelo) | No disponible | Hugging Face |
| NVIDIA Parakeet TDT 0.6B v3 | No disponible | multilingue (incluye en) | No disponible en la informacion proporcionada | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada mas alla de los citados; no se inventan cifras adicionales.

## Limitaciones y advertencias

- Solo se ha evaluado en griego e ingles; no hay benchmark de cambio de codigo ni de otros idiomas.
- Las metricas de benchmarks son declaradas por el autor y estan marcadas como no verificadas (`verified: false`); conviene validarlas de forma independiente antes de usarlas como referencia en produccion.
- El modelo base de Myned AI degradaba gravemente el ingles; aunque esta version lo recupera, el comportamiento en dominios alejados de los datos de entrenamiento (pódcast griegos) no esta documentado.
- No usa modelo de lenguaje externo ni beam search, lo que limita la correccion de errores en audio ruidoso o con acentos no vistos.
- Requiere audio mono a 16 kHz; otras frecuencias necesitan remuestreo previo.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y respetar los terminos de la licencia.
- Riesgo de alucinacion en ASR: no documentado por el autor, pero inherente a los modelos generativos de transcripcion, especialmente en segmentos de silencio o ruido.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Petrouil/parakeet-tdt-0.6b-v3-greek
- Modelo base (Myned AI): https://huggingface.co/myned-ai/parakeet-tdt-0.6b-v3-greek
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Dataset Common Voice 17: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
