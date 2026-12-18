# yeshh008/yulabs-telugu-stt-v5

## Resumen

YuLabs Telugu STT v5 es un checkpoint intermedio de un modelo de reconocimiento automático del habla (ASR) para telugu, desarrollado por el usuario yeshh008 dentro del proyecto YuLabs. Se trata de un ajuste fino (fine-tuning) del modelo openai/whisper-large-v3-turbo de OpenAI, especializado en la transcripción de audio en telugu (código de idioma `te`). El modelo se publica bajo licencia MIT y con formato safetensors, con un total de 808.878.080 parámetros.

El modelo resuelve el problema de la transcripción de voz en telugu, un idioma con recursos limitados en comparación con el inglés, mejorando el rendimiento base de Whisper large-v3-turbo mediante entrenamiento adicional sobre conjuntos de datos como IndicVoices. Su relevancia radica en que ofrece una alternativa ligera y de licencia permisiva para aplicaciones de ASR en telugu, con métricas de WER publicadas sobre FLEURS e IndicVoices.

Es importante señalar que v5 es un checkpoint intermedio: el propio autor recomienda utilizar la versión final `yeshh008/yulabs-telugu-stt` para producción, que reporta un WER de 21,62 en FLEURS y 27,91 en IndicVoices.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), variante large-v3-turbo |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en openai/whisper-large-v3-turbo, una arquitectura transformer encoder-decoder diseñada para reconocimiento automático del habla. Whisper procesa audio en ventanas de 30 segundos y genera transcripciones mediante decodificación autorregresiva. La variante turbo reduce el número de capas del decodificador respecto a large-v3, lo que disminuye el coste computacional manteniendo una calidad cercana.

El entrenamiento de esta versión v5 parte de v4 y utiliza todos los clips limpios de IndicVoices, con texto normalizado. No se dispone de información sobre el número total de tokens de audio, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a ASR). Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en telugu: transcripción de audio a texto.
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana, con capacidad de encadenamiento para audios más largos.
- Especialización en telugu mediante ajuste fino sobre datos de IndicVoices.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales adicionales (visión, audio más allá de ASR).
- No se dispone de información sobre modo de razonamiento (thinking) ni otras capacidades especiales.

## Casos de uso

- Transcripción de reuniones y llamadas en telugu: el modelo convierte grabaciones de audio en texto para actas o subtítulos, aprovechando su especialización en el idioma.
- Subtitulado automático de vídeo en telugu: generación de subtítulos para contenido audiovisual en plataformas locales, con la ventaja de una licencia MIT que permite uso comercial.
- Atención al cliente por voz en telugu: integración en sistemas IVR o chatbots de voz para transcribir las consultas del usuario antes de procesarlas con un LLM.
- Archivado y búsqueda de contenido oral: transcripción de grabaciones históricas o entrevistas en telugu para hacerlas indexables y buscables.
- Accesibilidad: generación de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en contenidos en telugu.
- Análisis de datos de encuestas o entrevistas cualitativas: conversión de audio a texto para posterior análisis con herramientas de NLP.
- Evaluación comparativa de ASR: uso como referencia para medir la calidad de otros sistemas de transcripción en telugu gracias a sus métricas WER publicadas.

## Benchmarks y rendimiento

| Conjunto de prueba | WER % |
|---|---|
| FLEURS te test (471 clips) | 24,7 |
| IndicVoices te valid (500 clips) | 28,12 |

El autor indica que la versión final `yeshh008/yulabs-telugu-stt` obtiene un WER de 21,62 en FLEURS y 27,91 en IndicVoices, por lo que este checkpoint v5 presenta un rendimiento ligeramente inferior. No se han publicado resultados de otros benchmarks (como MMLU, HumanEval o GSM8K, no aplicables a ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 808,9 millones de parámetros en precisión float32 se requieren aproximadamente 3,2 GB de VRAM, y en float16 aproximadamente 1,6 GB (estimación basada en el tamaño de parámetros, no en datos del autor).
- GPU recomendadas: no disponible. Por tamaño, el modelo puede ejecutarse en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues de mayor escala.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM según la precisión utilizada.
- Opciones de despliegue: no disponible en la información proporcionada; al ser un modelo Whisper en safetensors, es compatible con frameworks habituales de ASR como transformers, pero no se confirma en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuLabs Telugu STT v5 | 808,9 M | no disponible | WER 24,7 (FLEURS te), 28,12 (IndicVoices te) | MIT | Hugging Face |
| YuLabs Telugu STT (final) | no disponible | no disponible | WER 21,62 (FLEURS te), 27,91 (IndicVoices te) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | no disponible | no disponible en la información | MIT | Hugging Face |

No se dispone de datos comparativos de otros modelos ASR específicos para telugu en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el autor recomienda explícitamente usar la versión final `yeshh008/yulabs-telugu-stt` para producción, ya que v5 tiene un WER peor.
- Especialización exclusiva en telugu: no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación: como todo modelo ASR basado en Whisper, puede generar transcripciones incorrectas o inventar texto en segmentos de audio ambiguos o con ruido.
- Sesgos conocidos: no se dispone de información sobre sesgos demográficos o dialectales; el entrenamiento con IndicVoices puede no cubrir todos los dialectos del telugu.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero se recomienda revisar las condiciones del modelo base Whisper y de los datasets utilizados.
- Caveat para producción: al ser un checkpoint de entrenamiento con solo 8 descargas y 0 likes, no ha sido ampliamente validado por la comunidad.
- No se dispone de información sobre cuantizaciones disponibles ni sobre el contexto máximo de audio procesable más allá de las ventanas estándar de Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v5
- Modelo final recomendado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
