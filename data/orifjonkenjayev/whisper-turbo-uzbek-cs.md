# OrifjonKenjayev/whisper-turbo-uzbek-cs

## Resumen

`whisper-turbo-uzbek-cs` es un ajuste fino completo de `openai/whisper-large-v3-turbo` especializado en reconocimiento automático del habla (ASR) para uzbeko conversacional, incluyendo el cambio de código (code-switching) uzbeko-ruso que se da en el habla cotidiana de Uzbekistán. Lo desarrolla Orifjon Kenjayev como parte del proyecto UzEval-CS, un conjunto de evaluación y benchmark para ASR con cambio de código en uzbeko.

El modelo aborda un problema concreto: los Whisper genéricos transcriben mal el uzbeko espontáneo y, sobre todo, convierten las palabras rusas intercaladas en texto uzbeko sin sentido o las descartan. Este ajuste conserva aproximadamente el 81 % de las palabras rusas tal como aparecen en las transcripciones de referencia, frente al 33 % del modelo base y al 3-13 % de otras alternativas evaluadas.

Con 808,9 millones de parámetros y 3,2 GB de pesos en safetensors, se distribuye bajo licencia Apache-2.0 y se integra directamente en el pipeline `automatic-speech-recognition` de Transformers. Su relevancia actual radica en que cubre un nicho poco atendido (ASR para uzbeko real, con préstamos rusos) y publica una evaluación reproducible con datos independientes de Telegram y FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 808.878.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Uzbeko (uz), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR con 808,9 millones de parámetros, y se somete a un ajuste fino completo durante una época. Los datos de entrenamiento suman 361 horas (50.490 clips de entre 1 y 30 segundos) procedentes de tres conjuntos Apache-2.0 de islomov: podcasts en dialecto de Taskent (90 h), charlas técnicas de IT (137 h) y noticias/entrevistas (135 h).

El entrenamiento usó tamaño de lote 32, tasa de aprendizaje 1e-5 con decaimiento lineal y precisión bf16, con una duración aproximada de 40 minutos en una RTX PRO 6000 de 96 GB. La pérdida de entrenamiento descendió de 5,54 a 0,53. Como control de fuga de datos, se excluyeron del entrenamiento todos los clips de test de UzEval-CS y sus dos vecinos a cada lado, ya que los clips adyacentes suelen provenir de la misma grabación. El código de entrenamiento está disponible en el repositorio del proyecto.

## Capacidades

- Transcripción de voz a texto en uzbeko conversacional y espontáneo.
- Manejo de cambio de código uzbeko-ruso: mantiene las palabras rusas en alfabeto latino en lugar de convertirlas en uzbeko fonético.
- Reconocimiento de mensajes de voz de Telegram y audio de podcasts, entrevistas y charlas técnicas.
- Salida en formato texto plano mediante el pipeline de Transformers, con selección de idioma (`uzbek`) y tarea (`transcribe`).
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No incluye capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de mensajes de voz de Telegram: el modelo obtiene un WER de 29,0 en la muestra independiente de Telegram, frente a 37,6 del whisper-small-uz de Ovozify y 156,4 del Whisper base, lo que lo hace adecuado para bots que convierten notas de voz en texto en aplicaciones de mensajería.
- Subtitulado de podcasts y entrevistas en uzbeko: entrenado con 90 h de podcasts en dialecto de Taskent, puede generar transcripciones de contenido hablado informal donde aparecen préstamos rusos constantemente.
- Actas y resúmenes de charlas técnicas: con 137 h de charlas de IT en el entrenamiento, cubre terminología técnica y discurso semi-formal en uzbeko con inserción de términos rusos e ingleses.
- Indexación y búsqueda de archivos de noticias: las 135 h de noticias y entrevistas permiten transcribir archivos de medios para construir índices de búsqueda textual en uzbeko.
- Análisis de conversaciones de atención al cliente en uzbeko: el modelo mantiene el cambio de código, lo que facilita el análisis posterior de conversaciones reales donde el cliente mezcla uzbeko y ruso.
- Evaluación comparativa de sistemas ASR para uzbeko: sirve como referencia dentro de UzEval-CS para medir la brecha de cambio de código (CER limpio frente a CER mixto) de otros modelos.

## Benchmarks y rendimiento

Evaluación sobre 1.200 clips de YouTube excluidos del entrenamiento (600 con cambio de código uzbeko-ruso y 600 sin él), más dos conjuntos públicos independientes. Tasas de error en porcentaje; menor es mejor.

| Modelo | CER limpio | CER mixto | Brecha de cambio de código | Palabras rusas conservadas | WER Telegram | WER FLEURS |
|---|---|---|---|---|---|---|
| Este modelo | 5,3 | 7,9 | +2,6 | 81 % | 29,0 | 25,3 |
| Ovozify whisper-small-uz | 7,3 | 15,4 | +8,1 | 73 % | 37,6 | 16,9 |
| BuzzASR (whisper-large-v3) | 17,6 | 28,9 | +11,3 | 13 % | 50,8 | 18,6 |
| navai whisper-medium-uzbek | 29,1 | 40,0 | +11,0 | 3 % | 45,6 | 17,3 |
| Whisper-large-v3-turbo (base) | 94,0 | 101,9 | +7,9 | 33 % | 156,4 | 112,3 |

Las muestras de Telegram y FLEURS son 300 clips de `meetkai/uzbek-asr-eval`, independientes de los datos de entrenamiento. Los modelos que se entrenaron (o muy probablemente se entrenaron) con los clips de test quedan excluidos de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5-4 GB en fp16/bf16 para los 808,9 millones de parámetros, más el búfer de activaciones del encoder-decoder; en cuantización de 8 bits bajaría a unos 1,5-2 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 6-8 GB o más de VRAM; el entrenamiento se realizó en una RTX PRO 6000 de 96 GB, pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con al menos 6 GB de VRAM.
- Opciones de despliegue: pipeline de Transformers (`automatic-speech-recognition`), endpoints de inferencia del Hub; no se documentan instrucciones para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | CER mixto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-turbo-uzbek-cs | 808,9 M | 30 s (Whisper) | 7,9 | Apache-2.0 | Hugging Face |
| Ovozify whisper-small-uz | No disponible | 30 s (Whisper) | 15,4 | No disponible | Hugging Face |
| BuzzASR (whisper-large-v3) | No disponible (base large-v3) | 30 s (Whisper) | 28,9 | No disponible | Hugging Face |
| navai whisper-medium-uzbek | No disponible (base medium) | 30 s (Whisper) | 40,0 | No disponible | Hugging Face |

Frente a las alternativas, el modelo destaca en CER limpio (5,3) y mixto (7,9) y en conservación de palabras rusas (81 %). Su punto débil relativo es FLEURS (WER 25,3), donde Ovozify whisper-small-uz (16,9) y navai whisper-medium-uzbek (17,3) obtienen mejores resultados, probablemente porque se entrenaron con datos de FLEURS.

## Limitaciones y advertencias

- Los clips de test y de entrenamiento provienen de los mismos canales, por lo que parte del resultado en dominio puede deberse a hablantes familiares; la evaluación independiente de Telegram es la evidencia más sólida.
- Las transcripciones de referencia de los conjuntos de datos originales no fueron verificadas a oído.
- No se ha probado con audio telefónico de 8 kHz de centros de llamadas.
- Las palabras rusas se escriben tal como aparecen en las transcripciones de entrenamiento (por ejemplo, *uje*, *prosta*), no con la ortografía estándar del ruso.
- Rendimiento inferior en habla leída o formal: FLEURS WER de 25,3, peor que modelos entrenados con FLEURS.
- Licencia Apache-2.0 para el modelo (el modelo base es MIT y los datos de entrenamiento son Apache-2.0), por lo que el uso comercial está permitido con las obligaciones de atribución correspondientes.
- Riesgo de alucinación propio de Whisper en segmentos de silencio, ruido o audio muy corto; conviene aplicar detección de voz y filtros de duración en producción.
- Sesgos derivados de la composición del dataset (dialecto de Taskent, charlas de IT, noticias): puede degradarse con otros dialectos uzbekos o registros muy formales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrifjonKenjayev/whisper-turbo-uzbek-cs
- Repositorio UzEval-CS: https://github.com/OrifjonKenjayev/uzeval-cs
- Dataset de benchmark UzEval-CS: https://huggingface.co/datasets/OrifjonKenjayev/uzeval-cs
- Informe completo de ASR: https://github.com/OrifjonKenjayev/uzeval-cs/blob/main/results/asr_report.md
- Script de entrenamiento: https://github.com/OrifjonKenjayev/uzeval-cs/blob/main/asr/train_stt.py
- Dataset de podcasts en dialecto de Taskent: https://huggingface.co/datasets/islomov/podcasts_tashkent_dialect_youtube_uzbek_speech_dataset
- Dataset de charlas de IT: https://huggingface.co/datasets/islomov/it_youtube_uzbek_speech_dataset
- Dataset de noticias y entrevistas: https://huggingface.co/datasets/islomov/news_youtube_uzbek_speech_dataset
- Conjunto de evaluación independiente: https://huggingface.co/datasets/meetkai/uzbek-asr-eval
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
