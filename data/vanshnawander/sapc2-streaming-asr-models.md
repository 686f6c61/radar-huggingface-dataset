# vanshnawander/sapc2-streaming-asr-models

## Resumen

SAPC2 streaming FastConformer es un conjunto de checkpoints de entrenamiento para reconocimiento automático del habla (ASR) en streaming, desarrollado por el usuario vanshnawander en el marco de la pista Track 2 de la competición SAPC2 (Speech Accessibility Project Challenge). El modelo está afinado a partir de `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` y se orienta específicamente al reconocimiento de habla disártrica, un caso de uso especialmente difícil para los sistemas ASR convencionales.

Técnicamente se trata de un FastConformer híbrido RNN-T/CTC de 114 millones de parámetros con capacidad de streaming cache-aware, lo que permite transcripción con baja latencia en tiempo real. El repositorio aloja los checkpoints finales (`results/<run>/model.nemo`) de distintas ejecuciones de entrenamiento realizadas en el clúster IIIT Ada; el autor indica que, para uso práctico, conviene partir de los tres puntos operativos publicados (accurate, balanced y low latency) en la colección SAPC2 Track 2, que incluyen model cards completas con resultados del conjunto de desarrollo por etiología y latencia.

El interés actual del modelo reside en su especialización en habla con trastornos motores del habla, un área con escasa cobertura en los modelos ASR genéricos. El repositorio tiene 40.868 descargas y un tamaño de 301,4 GB, coherente con el almacenamiento de múltiples ejecuciones de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido RNN-T/CTC con streaming cache-aware |
| Parametros totales | 114M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.nemo` (formato nativo de NeMo) |
| Modelo base | nvidia/stt_en_fastconformer_hybrid_large_streaming_multi |
| Libreria | NeMo |
| Tamano del repositorio | 301,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un FastConformer híbrido que combina cabeceras RNN-T y CTC sobre un encoder Conformer optimizado para eficiencia computacional, con mecanismos de streaming cache-aware que mantienen un estado de caché durante la inferencia continua. El modelo deriva del checkpoint `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` de NVIDIA y se ha afinado específicamente sobre datos de habla disártrica.

Los checkpoints almacenados corresponden a ejecuciones concretas de entrenamiento identificadas por el identificador de job del clúster IIIT Ada; el autor no detalla el número de tokens, la composición del dataset, ni si se empleó RLHF o DPO. Tampoco se describen innovaciones técnicas propias más allá del afinado sobre el backbone preentrenado.

## Capacidades

- Reconocimiento automático del habla en inglés con modo streaming de baja latencia.
- Transcripción de habla disártrica, el objetivo principal del afinado.
- Salidas híbridas RNN-T y CTC, lo que facilita la integración con distintos decodificadores.
- Streaming cache-aware: mantiene estado entre fragmentos de audio para transcripción continua.
- No se documentan capacidades de traducción, diálogo, tool calling ni procesamiento de texto: el modelo es exclusivamente ASR.
- No se documentan capacidades multimodales (visión, audio como entrada distinta de la transcripción).

## Casos de uso

- Sistemas de comunicación aumentativa y alternativa (AAC): el modelo transcribe en tiempo real el habla de personas con disartria, permitiendo que sus emisiones se conviertan en texto para su uso en interfaces de comunicación.
- Subtitulado en directo de eventos y aulas: el modo streaming con bajo consumo de parámetros (114M) permite transcripción continua en entornos con restricciones de cómputo.
- Dictado clínico o asistencial: transcripción de notas habladas por profesionales o pacientes con alteraciones motoras del habla, con la ventaja de que el modelo está afinado para ese tipo de voz.
- Integración en aplicaciones de accesibilidad para dispositivos de consumo: los 114M de parámetros y la arquitectura híbrida facilitan el despliegue en GPU de gama media.
- Investigación sobre ASR inclusivo: los checkpoints permiten reproducir experimentos de la pista SAPC2 Track 2 y comparar puntos operativos (accurate, balanced, low latency).
- Análisis de grabaciones en semi-streaming para estudios clínicos: se puede procesar audio por fragmentos manteniendo el estado de caché, reduciendo el pico de memoria frente a la decodificación offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 114M de parámetros en FP16 se requerirían del orden de unos pocos cientos de MB de pesos, además del estado de caché por sesión de streaming.
- GPU recomendadas: no disponibles. El autor no especifica GPUs objetivo; el entrenamiento se realizó en el clúster IIIT Ada.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 114M de parámetros, aunque el autor no lo confirma.
- Opciones de despliegue: NeMo (formato nativo `.nemo`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en esta ficha; el autor remite a la colección SAPC2 Track 2 para los puntos operativos con latencias y resultados del conjunto de desarrollo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Tarea |
|---|---|---|---|---|
| SAPC2 streaming FastConformer (este) | 114M | Streaming cache-aware, longitud no disponible | CC-BY-4.0 | ASR inglés, afinado a habla disártrica |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi | no disponible en la informacion | Streaming cache-aware | no disponible en la informacion | ASR inglés general (modelo base) |
| Modelos ASR disártricos alternativos | no disponibles | no disponibles | no disponibles | no disponible |

La única comparación documentada es con su propio modelo base, del que hereda arquitectura y licencia y sobre el que se ha afinado. No se dispone de datos sobre otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgo y cobertura: el modelo está entrenado solo en inglés; el autor no documenta sesgos específicos por edad, etiología o género.
- Riesgo de alucinación: existe, como en cualquier modelo RNN-T/CTC de ASR, en audio ruidoso o fuera de dominio; no se cuantifica.
- Limitaciones de contexto: no se ha documentado la longitud máxima de audio o la ventana de streaming más allá de la descripción de modo «cache-aware».
- Licencia: CC-BY-4.0 permite uso comercial con atribución; conviene verificar las condiciones de los datos de habla disártrica subyacentes.
- Uso recomendado: el autor indica explícitamente que estos son checkpoints de entrenamiento y que, para uso real, debe accederse a los tres puntos operativos publicados en la colección SAPC2 Track 2, que incluyen model cards completas.
- Repositorio muy grande (301,4 GB): descargar el conjunto completo para una única inferencia no es práctico; conviene seleccionar un único `model.nemo`.
- No se proporcionan instrucciones detalladas de despliegue en esta ficha; el código está en el repositorio de GitHub indicado.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/sapc2-streaming-asr-models
- Colección SAPC2 Track 2 (puntos operativos con model cards completas): https://huggingface.co/collections/vanshnawander/sapc2-track-2-streaming-asr-for-dysarthric-speech-6ae0b65a2044dff45b0fbcb2
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Código: https://github.com/vanshnawander/speech-accessibility
