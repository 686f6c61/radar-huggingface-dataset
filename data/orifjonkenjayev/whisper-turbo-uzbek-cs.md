# OrifjonKenjayev/whisper-turbo-uzbek-cs

## Resumen

whisper-turbo-uzbek-cs es un ajuste fino completo de openai/whisper-large-v3-turbo orientado al reconocimiento automático del habla (ASR) en uzbeko conversacional, con especial atención al cambio de código uzbeko-ruso (code-switching), que es la forma real de hablar de buena parte de la población de Uzbekistán. Lo desarrolla OrifjonKenjayev como parte del proyecto UzEval-CS, un benchmark y conjunto de evaluación para el uzbeko tal y como se habla realmente.

El modelo parte de la arquitectura encoder-decoder de Whisper (transformer, ~809 millones de parámetros) y se ha entrenado durante una época completa con 361 horas de audio (50.490 clips de 1 a 30 segundos) procedentes de tres datasets de islomov con licencia Apache-2.0: pódcasts en dialecto de Taskent (90 h), charlas de IT (137 h) y noticias/entrevistas (135 h). Su principal innovación práctica es que conserva las palabras rusas en escritura latina en lugar de convertirlas en transcripciones uzbeko-sonantes sin sentido, lo que reduce drásticamente la tasa de error en habla espontánea y en mensajes de voz.

Es relevante ahora porque el ASR para uzbeko con code-switching era un punto débil claro: el Whisper base obtiene CER del 94,0 % en clips limpios y del 101,9 % en mixtos, mientras que este ajuste baja a 5,3 % y 7,9 % respectivamente, con una brecha de code-switching de solo +2,6 puntos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parámetros totales | 808.878.080 (~809 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, típica de Whisper) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | uz, ru (uzbeko y ruso, con code-switching entre ambos) |
| Licencia | Apache-2.0 (modelo base MIT; datos de entrenamiento Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de openai/whisper-large-v3-turbo, un transformer encoder-decoder con aproximadamente 809 millones de parámetros. Se entrenó durante una sola época con 361 horas de audio repartidas en 50.490 clips de entre 1 y 30 segundos, procedentes de tres datasets de islomov: pódcasts en dialecto de Taskent (90 h), charlas técnicas de IT (137 h) y noticias/entrevistas (135 h), todos con licencia Apache-2.0.

La configuración de entrenamiento fue batch 32, tasa de aprendizaje 1e-5 con decaimiento lineal, precisión bf16 y aproximadamente 40 minutos en una única RTX PRO 6000 (96 GB). La pérdida de entrenamiento bajó de 5,54 a 0,53. Un detalle metodológico importante: se excluyeron de entrenamiento todos los clips de test de UzEval-CS y sus dos vecinos a cada lado, ya que clips adyacentes suelen proceder de la misma grabación. El código de entrenamiento está disponible en `asr/train_stt.py` del repositorio UzEval-CS.

## Capacidades

- Reconocimiento automático del habla en uzbeko conversacional y espontáneo.
- Manejo de code-switching uzbeko-ruso: mantiene las palabras rusas en escritura latina (por ejemplo, *uje*, *prosta*) en lugar de adaptarlas fonéticamente al uzbeko.
- Transcripción de mensajes de voz de Telegram y audio de pódcasts, charlas técnicas y noticias.
- Segmentación de audio en ventanas de hasta 30 segundos, con la API estándar de `transformers` (`pipeline("automatic-speech-recognition")`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de mensajes de voz de Telegram: el modelo está específicamente afinado para este registro informal y obtiene un WER de 29,0 % en el conjunto independiente de Telegram, frente a 156,4 % del Whisper base y 37,6 % del mejor competidor (Ovozify whisper-small-uz). Es adecuado para bots que convierten notas de voz en texto antes de procesarlas con un LLM.
- Subtitulado de pódcasts en dialecto de Taskent: los datos de entrenamiento incluyen 90 horas de pódcasts en ese dialecto, por lo que la transcripción de conversaciones coloquiales entre varios hablantes es uno de sus puntos fuertes (CER 5,3 % en clips limpios).
- Actas de charlas técnicas de IT: 137 horas de entrenamiento provienen de charlas de IT en YouTube, lo que cubre terminología técnica y mezcla de inglés/ruso/uzbeko habitual en ese contexto.
- Archivado y búsqueda de noticias y entrevistas: 135 horas de noticias e entrevistas permiten transcribir contenido informativo para indexación posterior; conviene validar con habla leída formal, donde el modelo es más débil (WER 25,3 % en FLEURS).
- Análisis de conversaciones bilingües en atención al ciudadano: al conservar las palabras rusas en latín, facilita la revisión humana de transcripciones mixtas sin perder el idioma original de cada término.
- Generación de datasets de ASR para uzbeko: el modelo puede usarse como pseudo-etiquetador para audio no anotado, dado su bajo CER en habla espontánea, siempre con revisión posterior.
- Evaluación comparativa de sistemas ASR en uzbeko: sirve como referencia dentro del benchmark UzEval-CS para medir la brecha de code-switching de otros modelos.

## Benchmarks y rendimiento

Evaluación sobre 1.200 clips de YouTube excluidos del entrenamiento (600 con code-switching uzbeko-ruso y 600 sin él), más dos conjuntos públicos independientes de 300 clips cada uno (Telegram y FLEURS). Tasas de error en %, menor es mejor.

| Modelo | CER limpio | CER mixto | Brecha code-switching | Palabras rusas conservadas | WER Telegram | WER FLEURS |
|---|---|---|---|---|---|---|
| Este modelo | 5,3 | 7,9 | +2,6 | 81 % | 29,0 | 25,3 |
| Ovozify whisper-small-uz | 7,3 | 15,4 | +8,1 | 73 % | 37,6 | 16,9 |
| BuzzASR (whisper-large-v3) | 17,6 | 28,9 | +11,3 | 13 % | 50,8 | 18,6 |
| navai whisper-medium-uzbek | 29,1 | 40,0 | +11,0 | 3 % | 45,6 | 17,3 |
| Whisper-large-v3-turbo (base) | 94,0 | 101,9 | +7,9 | 33 % | 156,4 | 112,3 |

Fortalezas declaradas por el autor: habla espontánea y con code-switching, mensajes de voz, conservación de palabras rusas. Debilidades: habla leída o formal (FLEURS WER 25,3, peor que modelos entrenados con FLEURS) y las palabras rusas se escriben tal como aparecen en las transcripciones de entrenamiento, no con ortografía rusa estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, alrededor de 1,6-2 GB de pesos más el overhead de activaciones y buffers de audio; en la práctica, entre 2 y 4 GB según el tamaño de lote y la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una RTX PRO 6000 (96 GB), pero la inferencia cabe sobradamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU con latencia mayor.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")`, endpoints de Hugging Face (marcado como `endpoints_compatible`), y servidores compatibles con Whisper como vLLM o TGI si se exporta el modelo; el autor no publica pesos GGUF ni ONNX.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER limpio | CER mixto | WER Telegram | Licencia |
|---|---|---|---|---|---|---|
| whisper-turbo-uzbek-cs | ~809 M | uz, ru | 5,3 | 7,9 | 29,0 | Apache-2.0 |
| Ovozify whisper-small-uz | ~244 M (whisper-small) | uz | 7,3 | 15,4 | 37,6 | no disponible |
| BuzzASR (whisper-large-v3) | ~1,55 B (whisper-large-v3) | multilingüe | 17,6 | 28,9 | 50,8 | no disponible |
| navai whisper-medium-uzbek | ~769 M (whisper-medium) | uz | 29,1 | 40,0 | 45,6 | no disponible |
| Whisper-large-v3-turbo (base) | ~809 M | multilingüe | 94,0 | 101,9 | 156,4 | MIT |

Frente a los competidores, este modelo gana claramente en habla espontánea y code-switching (CER mixto 7,9 % frente a 15,4 % del siguiente mejor) y en conservación de palabras rusas (81 % frente a 73 %), pero pierde en habla leída formal (FLEURS WER 25,3 frente a 16,9 de Ovozify whisper-small-uz). La licencia Apache-2.0 es más permisiva que la de los modelos comparados cuando esta no está especificada.

## Limitaciones y advertencias

- Los clips de test y entrenamiento provienen de los mismos canales de YouTube, por lo que parte del resultado in-domain puede deberse a hablantes familiares; el resultado independiente de Telegram (WER 29,0 %) es la evidencia más sólida.
- Las transcripciones de referencia de los datasets de origen no fueron verificadas a oído, lo que introduce ruido en las etiquetas de entrenamiento.
- No se ha probado en audio telefónico de centro de llamadas (8 kHz), por lo que su uso en ese escenario requiere validación previa.
- Las palabras rusas se escriben según las transcripciones de entrenamiento (por ejemplo, *uje*, *prosta*), no con ortografía rusa estándar; si se necesita texto ruso normativo, hará falta un postprocesado.
- Rendimiento inferior en habla leída o formal (FLEURS WER 25,3 %), peor que modelos entrenados específicamente con FLEURS.
- Riesgo de alucinación típico de Whisper en segmentos de silencio o ruido; conviene aplicar detección de voz (VAD) antes de la transcripción.
- Licencia Apache-2.0 para el modelo, MIT para el base y Apache-2.0 para los datos: uso comercial permitido, pero conviene conservar las atribuciones correspondientes.
- Solo cubre uzbeko y ruso; no está orientado a otros idiomas ni a traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrifjonKenjayev/whisper-turbo-uzbek-cs
- Repositorio UzEval-CS: https://github.com/OrifjonKenjayev/uzeval-cs
- Paper UzEval-CS (preprint): https://github.com/OrifjonKenjayev/uzeval-cs/blob/main/paper/uzeval_cs_paper.pdf
- DOI del paper: https://doi.org/10.5281/zenodo.25422255
- Dataset de benchmark UzEval-CS: https://huggingface.co/datasets/OrifjonKenjayev/uzeval-cs
- Informe completo de resultados ASR: https://github.com/OrifjonKenjayev/uzeval-cs/blob/main/results/asr_report.md
- Código de entrenamiento ASR: https://github.com/OrifjonKenjayev/uzeval-cs/blob/main/asr/train_stt.py
- Dataset de evaluación independiente: https://huggingface.co/datasets/meetkai/uzbek-asr-eval
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Datasets de entrenamiento: https://huggingface.co/datasets/islomov/podcasts_tashkent_dialect_youtube_uzbek_speech_dataset, https://huggingface.co/datasets/islomov/it_youtube_uzbek_speech_dataset, https://huggingface.co/datasets/islomov/news_youtube_uzbek_speech_dataset
