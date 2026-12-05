# pakutoma/hiragana-parakeet-reazonspeech-v2

## Resumen

hiragana-parakeet-reazonspeech-v2 es un modelo de reconocimiento automático del habla (ASR) para japones que transcribe audio directamente a hiragana (lectura fonetica), en lugar de a la escritura mixta kanji-kana convencional. Lo desarrolla el usuario independiente pakutoma y parte de kizuna-intelligence/hiragana-parakeet-tdt-ctc-0.6b-ja-beta, que a su vez deriva de nvidia/parakeet-tdt_ctc-0.6b-ja. El modelo resuelve un problema concreto: la conversion de audio a lectura en hiragana, util para sistemas de furigana, sintesis de voz, ensenanza de japones y pipelines de procesamiento fonologico.

La arquitectura es un modelo Parakeet de NVIDIA con cabezas hibridas TDT (Token-and-Duration Transducer) y CTC, con aproximadamente 0,6 mil millones de parametros. Se ha ajustado con supervisacion (SFT) sobre 791.247 enunciados de ReazonSpeech v2, con etiquetas de lectura en hiragana generadas a partir de las salidas de un modelo Whisper pequeno y normalizadas con Sudachi.

Es relevante porque demuestra que un ajuste fino bien dirigido sobre un modelo base de 0,6B puede reducir el error de caracteres (CER) de forma drastica en una tarea especializada, pasando de un 13,43% a un 5,43% en su conjunto de evaluacion interna, y hasta un 0,978% combinado con una capa de postprocesado basada en diccionario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet hibrido TDT + CTC (encoder-decoder transformer con transducer) |
| Parametros totales | aproximadamente 0,6 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | .nemo (NeMo toolkit); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Parakeet de NVIDIA, un sistema ASR hibrido que combina una cabeza TDT (Token-and-Duration Transducer, que predice tanto tokens como duraciones) con una cabeza CTC. Esta doble cabeza permite elegir estrategia de decodificacion en inferencia; el ejemplo de la model card configura explicitamente la decodificacion RNNT/TDT. El modelo base japones de NVIDIA es el punto de partida, y la version de kizuna-intelligence introduce la salida en hiragana.

El ajuste fino se realizo sobre 791.247 enunciados de ReazonSpeech v2. Antes del entrenamiento, los segmentos de audio se recortaron usando los timestamps de caracteres de nvidia/parakeet-tdt_ctc-0.6b-ja para eliminar desbordamientos fuera de los subtitulos. Las etiquetas de referencia se generaron a partir de Parakeet-Inc/furigana_whisper_small_jsut, con correccion de los tramos correspondientes a numerales y normalizacion de las particulas "ha", "he" y "wo" a la forma escrita mediante Sudachi. El entrenamiento duro 197.808 pasos. El objetivo declarado era reducir errores de lectura en numerales, la variabilidad ortografica de particulas y los desbordamientos en los limites de audio.

## Capacidades

- Transcripcion de voz en japones directamente a hiragana (lectura fonetica), sin pasar por kanji.
- Decodificacion hibrida: soporta estrategia TDT/RNNT y CTC segun la configuracion de NeMo.
- Generacion de lecturas normalizadas para particulas y numerales, con menor variabilidad ortografica que el modelo base.
- Procesamiento por lotes de ficheros de audio a 16 kHz mediante la API `transcribe` de NeMo.
- Postprocesado opcional con Sudachi para seleccionar la lectura mas probable entre candidatos del diccionario, con mejora sustancial del CER.
- No soporta tool calling, agentes, vision ni audio multimodal; es un modelo puramente ASR.

## Casos de uso

- Generacion de furigana automatica: dado un audio o una transcripcion, el modelo produce la lectura en hiragana necesaria para anadir furigana sobre texto japones en materiales educativos o interfaces de lectura.
- Subtitulado fonetico para aprendizaje de japones: se puede transcribir audio de clases o podcasts a hiragana para estudiantes que aun no dominan los kanji, aprovechando la salida directa en lectura.
- Preprocesado para sintesis de voz (TTS): la salida en hiragana sirve como entrada fonetica limpia para motores TTS japoneses que esperan lecturas y no grafias con kanji.
- Normalizacion de corpus de audio: transcripcion masiva de ReazonSpeech u otras fuentes a lectura hiragana para construir datasets foneticos o alinear audio y texto.
- Busqueda fonetica sobre archivos de audio: indexar transcripciones en hiragana permite busquedas por como suena una palabra, util en archivos de medios o atención al cliente telefónica.
- Evaluacion de pronunciacion: comparar la lectura hiragana generada con la esperada permite detectar errores de pronunciacion o de lectura de numerales en sistemas de aprendizaje de idiomas.
- Pipeline de accesibilidad: transcripcion de audio a lectura simple para usuarios con dificultades de lectura de kanji, con postprocesado Sudachi para maximizar la precision.

## Benchmarks y rendimiento

Evaluacion interna sobre 100 audios extraidos aleatoriamente de ReazonSpeech v2, con referencias de lectura asignadas provisionalmente por un LLM a partir de audio y texto original:

| Modelo / configuracion | CER | Coincidencia exacta |
|---|---:|---:|
| Base: kizuna-intelligence/hiragana-parakeet-tdt-ctc-0.6b-ja-beta | 13,43% | 10 / 100 |
| Este modelo (hiragana-parakeet-strict-final.nemo) solo | 5,43% | 42 / 100 |
| Este modelo + seleccion por vecino mas cercano con candidatos de Sudachi | 0,978% | 85 / 100 |

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K, no aplicables a ASR) ni comparaciones con otros sistemas ASR en la informacion disponible. Los datos anteriores son la unica evaluacion publicada y proceden del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,6B de parametros en precision FP16 el peso ronda 1,2 GB, por lo que en la practica cabe en GPUs de consumo con 4-8 GB de VRAM, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor; el ejemplo de la model card usa `model.cuda()`, por lo que se asume una GPU NVIDIA. Una RTX 3060 o superior deberia ser suficiente por tamano del modelo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,6B, aunque no hay confirmacion oficial.
- Opciones de despliegue: NVIDIA NeMo (`nemo_toolkit[asr]`) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hiragana-parakeet-reazonspeech-v2 (este) | ~0,6B | hiragana | no disponible | CC-BY-4.0 | Hugging Face |
| kizuna-intelligence/hiragana-parakeet-tdt-ctc-0.6b-ja-beta | ~0,6B | hiragana | no disponible | Apache-2.0 | Hugging Face |
| nvidia/parakeet-tdt_ctc-0.6b-ja | ~0,6B | texto japones (kanji-kana) | no disponible | CC-BY-4.0 | Hugging Face |
| Parakeet-Inc/furigana_whisper_small_jsut | no disponible (Whisper small) | furigana/hiragana | no disponible | Apache-2.0 | Hugging Face |

Los tres primeros comparten la misma familia Parakeet y tamano; las diferencias principales son la salida (hiragana frente a texto mixto) y el ajuste fino. No hay datos de benchmarks comparativos entre ellos mas alla de la evaluacion interna del autor frente a su modelo base directo.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- La evaluacion publicada se basa en 100 audios con referencias generadas por un LLM, no en un conjunto de test estandar, por lo que las cifras de CER deben tomarse con cautela.
- El modelo esta especializado en lectura hiragana; no produce texto con kanji ni puntuacion compleja, lo que limita su uso como transcriptor general.
- Riesgo de alucinacion y de errores en numerales o nombres propios, aunque el ajuste busca reducirlos; el postprocesado con Sudachi mitiga parte del problema pero anade dependencia.
- La licencia es CC-BY-4.0 y requiere atribucion; ademas, el modelo deriva de un intermedio Apache-2.0 y de un modelo NVIDIA CC-BY-4.0, por lo que deben respetarse las condiciones de ambos.
- La model card advierte que el modelo generador de etiquetas (furigana_whisper_small_jsut) se entreno con el corpus JSUT, cuyo audio tiene restricciones de uso academico, no comercial y personal; el autor lo menciona como referencia de cumplimiento para uso comercial.
- El dataset ReazonSpeech v2 se usa bajo CDLA-Sharing-1.0 y el articulo 30-4 de la ley de derechos de autor japonesa; conviene revisar implicaciones para despliegues comerciales.
- No hay informacion sobre cuantizacion, latencia ni soporte en runtimes distintos de NeMo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pakutoma/hiragana-parakeet-reazonspeech-v2
- Modelo base directo: https://huggingface.co/kizuna-intelligence/hiragana-parakeet-tdt-ctc-0.6b-ja-beta
- Modelo base upstream NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Modelo generador de etiquetas: https://huggingface.co/Parakeet-Inc/furigana_whisper_small_jsut
- Dataset ReazonSpeech: https://huggingface.co/datasets/reazon-research/reazonspeech
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CDLA-Sharing-1.0: https://cdla.dev/sharing-1-0/
- SudachiPy: https://github.com/WorksApplications/SudachiPy
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- Corpus JSUT: https://sites.google.com/site/shinnosuketakamichi/publication/jsut
