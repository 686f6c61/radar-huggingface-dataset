# Sporer/sherpa-onnx-stt-hr-fastconformer-hybrid-large-pc-int8

## Resumen

Este repositorio contiene una exportación a ONNX con cuantización int8 dinámica del modelo `nvidia/stt_hr_fastconformer_hybrid_large_pc`, un sistema de reconocimiento automático del habla (ASR) específico para croata desarrollado originalmente por NVIDIA. La exportación la firma el usuario Sporer y está pensada para su uso con el runtime sherpa-onnx, lo que permite ejecutar inferencia en CPU sin depender del stack completo de NeMo. El modelo base es un FastConformer híbrido de tipo transducer (encoder, decoder y joiner) entrenado sobre ParlaSpeech-HR.

La relevancia de esta ficha es doble: por un lado, cubre un idioma de bajos recursos como el croata, donde los modelos multilingües genéricos rinden mal (el propio autor señala que el modelo multilingüe `nemo-fc-20k` obtiene solo 5.9 de puntuación en croata); por otro, empaqueta el modelo en un formato desplegable y ligero (0.1 GB de repositorio) que cabe en entornos de producción modestos. No hay datos publicados sobre el número exacto de parámetros ni sobre la longitud de contexto en la información disponible.

El modelo no introduce innovaciones arquitectónicas propias: es una conversión de pesos, sin reentrenamiento, con cuantización int8 dinámica aplicada a los tres componentes del transducer mediante onnxruntime. Su valor está en la portabilidad y en el rendimiento medido en FLEURS, no en capacidades nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido con cabeza transducer (encoder + decoder + joiner), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (encoder, decoder y joiner) |
| Idiomas soportados | croata (hr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de NVIDIA con topología híbrida y cabeza transducer. FastConformer es una variante de Conformer con downsampleado de la secuencia de entrada, lo que reduce el coste computacional del encoder manteniendo la modelización local y global mediante atención y convoluciones. La cabeza transducer (RNN-T) predice tokens de forma autorregresiva condicionada por el estado del encoder, lo que permite decodificación en streaming o por bloques.

El entrenamiento original se realizó sobre ParlaSpeech-HR, un corpus de habla croata derivado de grabaciones parlamentarias. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni sobre si se aplicaron etapas de RLHF o ajuste fino supervisado adicional, más allá de lo indicado en la model card del modelo base. La exportación de este repositorio no reentrena: aplica `restore_from` sobre los pesos NeMo y exporta a ONNX con cuantización int8 dinámica vía onnxruntime. El autor advierte que los datos de entrenamiento upstream podrían solaparse con FLEURS, por lo que las métricas deben verificarse sobre audio fuera de dominio.

## Capacidades

- Reconocimiento de voz en croata (transcripción de audio a texto).
- Decodificación transducer con salida sin puntuación (el autor lo indica explícitamente).
- Inferencia en CPU mediante sherpa-onnx, con control del número de hilos (`num_threads`).
- Ejecución offline y local, sin dependencia de servicios en la nube.
- Compatible con el pipeline `OfflineRecognizer.from_transducer` de sherpa-onnx 1.13.8.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento extendido: es un modelo puramente ASR.

## Casos de uso

- Transcripción de actas parlamentarias y sesiones institucionales: el modelo base se entrenó sobre ParlaSpeech-HR, derivado de grabaciones parlamentarias croatas, por lo que el dominio de uso principal está alineado con este escenario.
- Subtitulado automático de vídeo en croata: la inferencia en CPU con RTF de 0.114 permite procesar audio más rápido que en tiempo real en un solo hilo de CPU, lo que facilita pipelines de generación de subtítulos por lotes.
- Búsqueda por voz en aplicaciones locales: al ejecutarse con sherpa-onnx en el dispositivo, se puede integrar en apps de escritorio o móvil sin enviar audio a servidores externos.
- Archivado y indexación de audio histórico: transcripción masiva de grabaciones en croata para construir índices de texto searchable, aprovechando el bajo coste de la cuantización int8.
- Asistentes de voz para atención al ciudadano en croata: reconocimiento de consultas habladas en entornos administrativos, con la salvedad de que la salida no incluye puntuación y requeriría postprocesado.
- Evaluación y benchmarking de ASR para idiomas de bajos recursos: sirve como referencia reproducible en sherpa-onnx para comparar con modelos multilingües genéricos, dado que el autor documenta la metodología de evaluación sobre FLEURS.

## Benchmarks y rendimiento

El autor publica una evaluación sobre un subconjunto de test de FLEURS (120 utterances, 93 puntuadas tras filtrar), con normalización NFKC, minúsculas, conversión de tradicional a simplificado y eliminación de puntuación. Ejecutado en sherpa-onnx 1.13.8, CPU, 4 hilos. La puntuación es 100 × (1 − WER).

| Modelo | Score | WER | CER | RTF |
|---|---:|---:|---:|---:|
| Este modelo (int8) | 81.7 | 18.3% | 7.9% | 0.114 |
| Omnilingual 1B (baseline) | 68.9 | 31.1% | no disponible | no disponible |

El autor advierte de que los datos de entrenamiento upstream podrían incluir FLEURS, por lo que estos resultados deben confirmarse sobre audio fuera de dominio. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el repositorio ocupa 0.1 GB, por lo que el modelo cuantizado cabe holgadamente en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no disponibles; el formato sherpa-onnx está orientado a CPU. Para GPU habría que usar el modelo NeMo original o exportaciones ONNX con providers CUDA.
- GPU de consumo: no se documenta soporte GPU en esta exportación; el uso previsto es CPU.
- Opciones de despliegue: sherpa-onnx (versión probada 1.13.8), con los ficheros `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx` y `tokens.txt`.
- Latencia y throughput: RTF de 0.114 en CPU con 4 hilos, es decir, aproximadamente 8.8 veces más rápido que tiempo real en las condiciones de la evaluación.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Contexto | WER (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| Este modelo (int8) | Croata | FastConformer transducer | no disponible | 18.3% | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| Omnilingual 1B (baseline) | Multilingüe | no disponible | no disponible | 31.1% | no disponible | no disponible |
| nvidia/stt_hr_fastconformer_hybrid_large_pc | Croata | FastConformer transducer | no disponible | no disponible | CC-BY-4.0 | Hugging Face (NeMo) |
| nemo-fc-20k (multilingüe) | 20 idiomas | FastConformer | no disponible | 5.9 de score en croata | no disponible | no disponible |

La comparativa se limita a los datos aportados por el autor. El modelo base sin cuantizar y el multilingüe de 20 idiomas se citan porque aparecen en la model card, pero no se dispone de sus métricas completas en esta información.

## Limitaciones y advertencias

- Solo reconoce croata; no es multilingüe.
- La salida no incluye puntuación, lo que obliga a postprocesado para textos legibles.
- Riesgo de alucinación y de errores en audio ruidoso o con acentos no representados en ParlaSpeech-HR.
- Posible contaminación de la evaluación: el autor reconoce que los datos de entrenamiento upstream podrían incluir FLEURS, por lo que el WER de 18.3% podría estar optimista.
- Licencia CC-BY-4.0: permite uso comercial con atribución al autor original (NVIDIA) y enlace al repositorio; hay que respetar esas condiciones.
- La cuantización int8 dinámica puede degradar ligeramente la precisión frente al modelo NeMo original; no se publica una comparación directa int8 vs. fp32.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.
- No se documentan sesgos específicos más allá de los inherentes al corpus parlamentario de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-stt-hr-fastconformer-hybrid-large-pc-int8
- Modelo base: https://huggingface.co/nvidia/stt_hr_fastconformer_hybrid_large_pc
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
