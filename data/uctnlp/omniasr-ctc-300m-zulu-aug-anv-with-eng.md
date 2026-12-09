# uctnlp/omniASR-CTC-300m-Zulu-AUG-ANV-with-ENG

## Resumen

omniASR-CTC-300m-Zulu-AUG-ANV-with-ENG es un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura Wav2Vec2 con cabecera CTC, publicado por el grupo de investigacion uctnlp en Hugging Face. Se trata de una conversion del checkpoint original `omniASR_CTC_300M_v2` del proyecto OmniLingual de Meta (facebookresearch/omnilingual-asr), originalmente entrenado en fairseq2 y portado al ecosistema transformers manteniendo paridad numerica con el original.

El modelo emplea un encoder de 24 capas con tamano oculto de 1024, 16 cabezas de atencion y una capa feed-forward de 4096, sumando aproximadamente 326 millones de parametros. Emite logits CTC sobre un vocabulario SentencePiece de 10 288 tokens y esta orientado a la transcripcion de voz en multiples idiomas, con enfasis en zulu segun indica el nombre del repositorio.

Su relevancia practica es limitada por el momento: el repositorio no declara licencia, no especifica idiomas soportados de forma explicita y no cuenta con descargas ni validacion de la comunidad. Resulta util como referencia tecnica para quienes trabajen con la familia OmniLingual y quieran usar el modelo dentro del ecosistema transformers en lugar de fairseq2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabecera CTC (Wav2Vec2ForCTC) |
| Parametros totales | 325.983.920 (~326 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la duracion del audio a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion generica via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | no disponible de forma oficial; el nombre sugiere zulu con datos aumentados y presencia de ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Capas del encoder | 24 |
| Tamano oculto | 1024 |
| Cabezas de atencion | 16 |
| FFN intermedio | 4096 |
| Vocabulario | 10 288 (SentencePiece) |
| Framework de origen | fairseq2 (checkpoint `omniASR_CTC_300M_v2`) |
| Frecuencia de muestreo | 16 000 Hz |
| Tamano del repo | 1,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2, un transformer encoder que opera directamente sobre la forma de onda de audio. La entrada se procesa a 16 kHz y se transforma en representaciones latentes que el encoder de 24 capas refina mediante atencion multi-cabeza (16 cabezas, dimension oculta 1024, FFN de 4096). Sobre la salida del encoder se aplica una cabecera lineal CTC que proyecta a un vocabulario SentencePiece de 10 288 tokens, lo que permite decodificacion greedy o con beam search sin necesidad de un decodificador autoregresivo.

El checkpoint procede del proyecto OmniLingual ASR de Meta, que entrena modelos multilingues masivos sobre datos de habla de cientos de idiomas. La conversion a transformers ha sido verificada numericamente: las salidas coinciden con el checkpoint original de fairseq2 con una tolerancia de `atol=1e-4` sobre una muestra de audio reservada. No se detalla en la model card el volumen de tokens de audio, la composicion exacta del dataset ni si hubo etapas de ajuste fino supervisado adicionales mas alla del entrenamiento CTC estandar. El sufijo "AUG-ANV" del nombre sugiere aumento de datos (augmentation) y posiblemente variantes anotadas, pero no se documenta su significado.

## Capacidades

- Transcripcion de voz a texto en multiples idiomas mediante decodificacion CTC.
- Salida de logits CTC por frame, lo que permite integrar decodificadores externos (greedy, beam search, lexicon-constrained).
- Procesamiento de audio a 16 kHz con resampleo previo documentado en la model card.
- Vocabulario SentencePiece de 10 288 tokens que cubre caracteres y subpalabras de los idiomas de entrenamiento.
- Compatibilidad con el pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y notas de voz en zulu: el modelo puede convertir grabaciones de reuniones en texto plano para actas o busqueda posterior, aprovechando su entrenamiento especifico en zulu con datos aumentados.
- Subtitulado automatizado de contenido audiovisual: integrado en un pipeline que extrae audio, resamplea a 16 kHz y aplica decodificacion CTC para generar subtitulos con marcas temporales por frame.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible para comparar tecnicas de aumento de datos y adaptacion en idiomas africanos dentro del ecosistema transformers.
- Preprocesado de corpus de voz para NLP: transcripcion masiva de audios para construir datasets de texto etiquetado en zulu o multilingue.
- Sistemas de dictado offline: al ser un modelo de 326 M de parametros, puede ejecutarse en CPU o GPU modesta para aplicaciones de dictado en local sin conexion.
- Analisis de llamadas de atencion al cliente: transcripcion de conversaciones telefonicas para extraer metricas de calidad y deteccion de temas, siempre que el idioma este cubierto por el vocabulario.
- Verificacion de pipelines ASR en produccion: util como componente de referencia para validar conversiones de fairseq2 a transformers y comprobar paridad numerica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la verificacion de paridad numerica con el checkpoint original de fairseq2 (`atol=1e-4` sobre una muestra de audio reservada), sin metricas de WER, CER ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos mas activaciones; en la practica, entre 2 y 4 GB dependiendo de la duracion del audio.
- En fp16/bf16: alrededor de 0,7 GB de pesos, con margen para lotes pequenos en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4). Para procesamiento por lotes de audio largo, se recomienda A10, L4 o superiores.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060 o superiores, e incluso en CPU para audios cortos.
- Opciones de despliegue: transformers (PyTorch), pipeline `automatic-speech-recognition`, TGI no aplica de forma nativa para CTC, ONNX Runtime y torchaudio para preprocesado. vLLM no soporta arquitecturas CTC de ASR.
- Latencia y throughput: no disponibles; dependen del hardware y de la duracion del audio. Para un audio de 10 segundos en una T4, se espera un orden de magnitud de decenas de milisegundos, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniASR-CTC-300m-Zulu-AUG-ANV-with-ENG | ~326 M | audio a 16 kHz | no disponible (zulu/ingles por nombre) | no disponible | Hugging Face, 0 descargas |
| facebook/omniASR_CTC_300M_v2 (original) | ~300 M | audio a 16 kHz | multilingue (segun proyecto OmniLingual) | no disponible en esta ficha | fairseq2 / GitHub Meta |
| facebook/wav2vec2-large-960h | ~317 M | audio a 16 kHz | ingles | Apache 2.0 | Hugging Face, ampliamente usado |
| facebook/mms-300m | ~300 M | audio a 16 kHz | 1000+ idiomas | CC-BY-NC 4.0 | Hugging Face |

La comparacion con wav2vec2-large-960h y mms-300m es orientativa por tamano y tarea; no se dispone de metricas comparativas de WER en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de usarlo en produccion.
- Idiomas no documentados oficialmente: el nombre sugiere zulu e ingles, pero no hay lista formal de idiomas cubiertos ni evaluacion de cobertura.
- Riesgo de alucinacion en CTC: la decodificacion greedy puede producir repeticiones o saltos en audio ruidoso o con acentos no vistos; se recomienda beam search con lexicon.
- Sin datos de WER ni evaluacion independiente: no hay evidencia publica de calidad mas alla de la paridad numerica con el checkpoint original.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por la comunidad.
- Dependencia de SentencePiece: el vocabulario de 10 288 tokens puede no cubrir caracteres de idiomas no vistos durante el entrenamiento.
- Audio de entrada limitado a 16 kHz: es necesario resamplear, lo que puede introducir artefactos si la fuente original es de mayor calidad.
- No soporta tareas generativas ni instrucciones: es exclusivamente un modelo ASR CTC, sin capacidades de razonamiento, codigo o agentes.
- Fecha de creacion futura (2026-12-09): conviene verificar la integridad del repositorio y la autoria antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/uctnlp/omniASR-CTC-300m-Zulu-AUG-ANV-with-ENG
- Proyecto OmniLingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
- Checkpoint de origen: `omniASR_CTC_300M_v2` (fairseq2, referenciado en la model card)
- Documentacion de Wav2Vec2ForCTC en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Paper de Wav2Vec2 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
