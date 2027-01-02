# Saystroke/parakeet-rnnt-0.6b-gguf

## Resumen

Parakeet RNN-T 0.6B en formato GGUF es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-rnnt-0.6b`, publicada por el usuario Saystroke para su uso con el runtime transcribe.cpp dentro de la aplicación Saystroke. El modelo resuelve transcripción de voz a texto en inglés con marcas de tiempo, ejecutándose de forma local en el ordenador del usuario sin depender de servicios en la nube.

Se trata de una arquitectura RNN-T (Recurrent Neural Network Transducer) con 616.736.257 parámetros (aproximadamente 617 millones), distribuida en un único fichero GGUF cuantizado en Q8_0 de 729,7 MB (el repositorio completo ocupa 0,7 GB). La conversión es idéntica a la publicada por handy-computer, redistribuida sin cambios.

Su relevancia radica en que permite desplegar un modelo ASR de tamaño medio en hardware de consumo con un formato y un runtime orientados a inferencia local, con una tasa de error de palabras (WER) de 1,62 % en LibriSpeech test-clean según las mediciones del upstream. El modelo está limitado al idioma inglés y su licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Recurrent Neural Network Transducer) |
| Parametros totales | 616.736.257 (aproximadamente 617 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-rnnt-0.6b`, un modelo de reconocimiento automático del habla basado en RNN-T, una arquitectura transducer compuesta por encoder acústico, predictor y red de unión que emite secuencias de tokens de forma autoregresiva sin necesidad de alineamientos externos. Esta familia de modelos produce transcripciones con marcas de tiempo, capacidad que la model card de esta conversión confirma como característica disponible ("timestamps").

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas del modelo original. La única información de entrenamiento indirecta es la métrica de evaluación reportada por el upstream (WER de 1,62 % en LibriSpeech test-clean). La conversión a GGUF Q8_0 no modifica los pesos semánticamente, sino que los serializa en el formato de transcribe.cpp.

## Capacidades

- Reconocimiento automático del habla en inglés (speech-to-text) con salida de transcripción.
- Generación de marcas de tiempo (timestamps) asociadas a la transcripción.
- Inferencia local en el equipo del usuario mediante el runtime transcribe.cpp.
- Integración con la aplicación Saystroke (descarga, selección y uso desde la interfaz de modelos).
- Procesamiento de audio grabado ("transcription after recording"), no streaming en tiempo real según la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales (modo thinking, visión, audio generativo): no disponibles.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte grabaciones en inglés en texto con marcas de tiempo, lo que permite localizar pasajes concretos en la transcripción; al ejecutarse localmente con transcribe.cpp, evita enviar audio confidencial a servicios externos.
- Subtitulado y edición de vídeo: las marcas de tiempo generadas por el modelo sirven como base para alinear subtítulos en inglés con el audio, con un WER de referencia de 1,62 % en LibriSpeech test-clean.
- Dictado por voz en aplicaciones de escritorio: la integración con Saystroke permite transcribir dictados tras detener la grabación, sin conexión a internet y con un fichero GGUF de 729,7 MB en disco.
- Archivado y búsqueda de audio corporativo: transcripción por lotes de grabaciones en inglés para indexar contenido y hacerlo buscable, aprovechando la inferencia local y el formato GGUF ligero.
- Evaluación de pipelines ASR: el modelo sirve como referencia cuantizada para comparar WER frente al modelo original en fp32/fp16 y medir el impacto de la cuantización Q8_0 en un runtime concreto.
- Prototipado de asistentes de voz en inglés: como componente de reconocimiento en un pipeline mayor (por ejemplo, captura de voz seguida de procesamiento de texto con un LLM), al ser un modelo de 617 M parámetros desplegable en hardware de consumo.
- Transcripción de entrevistas y podcasts en inglés: el modelo procesa grabaciones completas ("transcription after recording") y devuelve texto con timestamps para revisión posterior.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de las mediciones del upstream citadas en la model card (no reproducidas independientemente por Saystroke):

| Evaluacion | WER |
|---|---:|
| LibriSpeech test-clean | 1,62 % |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, LibriSpeech test-other, Common Voice, MLS) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 729,7 MB en disco; la memoria en ejecución debe añadir el espacio del motor transcribe.cpp y los búferes de audio (la model card indica explícitamente que se reserve memoria adicional). Con 617 M parámetros en Q8_0, un presupuesto de aproximadamente 1 GB de memoria es una estimación razonable, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponible; la model card no especifica GPU concretas ni requisitos de aceleración.
- Cabe en GPU de consumo: sí, por tamaño (729,7 MB de pesos) es compatible con cualquier GPU de consumo moderna con al menos 1-2 GB de VRAM libre; no se detallan modelos concretos ni si el runtime soporta aceleración por GPU.
- Opciones de despliegue: transcribe.cpp (runtime referenciado en la model card) y la aplicación Saystroke; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/parakeet-rnnt-0.6b-gguf (este) | 617 M | no disponible | WER 1,62 % en LibriSpeech test-clean (medicion upstream) | CC-BY-4.0 | GGUF Q8_0, runtime transcribe.cpp |
| nvidia/parakeet-rnnt-0.6b | 617 M | no disponible | modelo original sin cuantizar; mediciones propias del upstream | no disponible en la informacion | formato original de NVIDIA |
| handy-computer/parakeet-rnnt-0.6b-gguf | 617 M | no disponible | mismas mediciones citadas (WER 1,62 % en test-clean) | no disponible en la informacion | GGUF; origen de esta conversión (redistribuida sin cambios) |

No se dispone de datos en la información proporcionada para comparar con modelos ASR de otros autores (por ejemplo, variantes de Whisper); esta comparativa se limita a las tres entradas relacionadas con Parakeet RNN-T 0.6B disponibles.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para castellano u otros idiomas.
- La model card indica que la transcripción se realiza tras finalizar la grabación, no en streaming en tiempo real.
- Los resultados de WER citados no han sido reproducidos de forma independiente por el autor de esta conversión y corresponden al upstream; deben verificarse en el conjunto de datos y condiciones reales de uso.
- No hay información sobre sesgos del modelo, comportamiento en audio ruidoso, acentos no nativos u otras variedades del inglés.
- Riesgo de alucinación en ASR: no se documenta en la información disponible el comportamiento del modelo con silencios, ruido o audio fuera de dominio.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; la model card aclara que la licencia del modelo es independiente de la licencia MIT de la aplicación Saystroke.
- La conversión no modifica los pesos, pero cualquier pérdida de precisión respecto al modelo original en otro formato no está cuantificada más allá del WER reportado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin verificación de terceros.
- Integridad: la model card publica un SHA-256 del fichero GGUF (`06da5ba773736984e0513037b27ff9300e95c55eaa2b79dbc688efc34b25df51`) que conviene comprobar tras la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/parakeet-rnnt-0.6b-gguf
- Fichero GGUF Q8_0: https://huggingface.co/Saystroke/parakeet-rnnt-0.6b-gguf/resolve/main/parakeet-rnnt-0.6b-Q8_0.gguf
- Licencia: https://huggingface.co/Saystroke/parakeet-rnnt-0.6b-gguf/blob/main/LICENSE
- Créditos (NOTICE): https://huggingface.co/Saystroke/parakeet-rnnt-0.6b-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/nvidia/parakeet-rnnt-0.6b
- Conversión GGUF de Handy (upstream): https://huggingface.co/handy-computer/parakeet-rnnt-0.6b-gguf
- Perfil del autor: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
