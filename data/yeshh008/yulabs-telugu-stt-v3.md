# yeshh008/yulabs-telugu-stt-v3

## Resumen

YuLabs Telugu STT v3 es un checkpoint intermedio de un ajuste fino (fine-tuning) del modelo Whisper large-v3-turbo de OpenAI para reconocimiento automático del habla (ASR) en telugu (código de idioma `te`). Lo publica el usuario yeshh008 bajo el paraguas del proyecto YuLabs, con licencia MIT. El modelo cuenta con 808.878.080 parámetros y un repositorio de 3,2 GB en formato safetensors.

El modelo resuelve la transcripción de audio en telugu, un idioma con recursos limitados en comparación con el inglés, y es relevante porque el propio autor indica que este checkpoint no es la versión final: recomienda usar `yeshh008/yulabs-telugu-stt` para producción (FLEURS WER 21,62; IndicVoices WER 27,91). Este v3 reporta WER de 25,04 en FLEURS te test y 29,06 en IndicVoices te valid, por lo que sirve como referencia de una etapa intermedia del entrenamiento.

Al estar basado en Whisper large-v3-turbo, hereda la arquitectura encoder-decoder transformer de Whisper, con una ventana de audio de 30 segundos por segmento y soporte nativo para tareas de transcripción y traducción, aunque el ajuste se ha orientado específicamente al telugu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, heredada de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `openai/whisper-large-v3-turbo`, un modelo de reconocimiento automático del habla de tipo encoder-decoder transformer. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel, que el encoder transforma en representaciones y el decoder convierte en tokens de texto. La variante "turbo" de large-v3 reduce el número de capas del decoder respecto a large-v3, lo que disminuye la latencia de inferencia a costa de algo de capacidad.

Según la model card, este checkpoint v3 procede de un entrenamiento con datos de varios corpus: IndicVoices (700), Kathbath (140), RESPIN (120) y FLEURS (60). No se especifican el número total de tokens de audio, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). Tampoco se detallan innovaciones técnicas adicionales más allá del ajuste fino supervisado sobre el modelo base.

## Capacidades

- Transcripción de voz a texto en telugu (pipeline `automatic-speech-recognition`).
- Procesamiento de audio en segmentos de hasta 30 segundos por ventana, con posibilidad de encadenar segmentos para audios más largos mediante pipelines estándar de Whisper.
- Hereda del modelo base la capacidad de manejar audio con ruido moderado y distintos acentos, aunque el ajuste específico puede haber estrechado el dominio.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta soporte multilingüe más allá del telugu; el ajuste está orientado a `te`.
- No se documentan modos especiales (thinking, visión, audio adicional) distintos de la transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas en telugu: el modelo convierte grabaciones de audio en texto para actas o búsqueda posterior, aprovechando la ventana de 30 segundos por segmento de Whisper y el ajuste específico al idioma.
- Subtitulado automático de vídeo en telugu: se puede integrar en pipelines de generación de subtítulos (SRT/VTT) segmentando el audio y pasando cada segmento al modelo.
- Atención al cliente en telugu: transcripción de llamadas o mensajes de voz para su clasificación y enrutamiento, con la ventaja de que el modelo está especializado en el idioma frente a Whisper genérico.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido en telugu, usando el modelo como componente de un sistema de subtitulado en tiempo casi real.
- Análisis de contenido audiovisual: indexación y búsqueda de archivos de audio o vídeo en telugu mediante transcripción previa, útil en medios de comunicación o archivos.
- Evaluación comparativa de ASR: al ser un checkpoint intermedio con métricas publicadas (FLEURS 25,04; IndicVoices 29,06), sirve como referencia para medir la mejora de versiones posteriores del mismo proyecto.
- Investigación en ASR de bajos recursos: punto de partida para experimentos de fine-tuning adicional o adaptación de dominio en telugu.

## Benchmarks y rendimiento

| Test set | WER % |
|---|---|
| FLEURS te test (471 clips) | 25,04 |
| IndicVoices te valid (500 clips) | 29,06 |

El autor indica que la versión recomendada (`yeshh008/yulabs-telugu-stt`) obtiene FLEURS WER 21,62 e IndicVoices WER 27,91, es decir, este checkpoint v3 es peor en ambas métricas. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 808 millones de parámetros, en fp16 el modelo ocupa aproximadamente 1,6 GB de pesos, más overhead de activaciones y buffers de audio.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; también en A100, H100 o L4 para despliegue en servidor.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, aunque no hay confirmación oficial en la model card.
- Opciones de despliegue: al ser un modelo Whisper en safetensors, es compatible con las herramientas habituales de Whisper (transformers, faster-whisper, WhisperX) y con servidores de inferencia como TGI o vLLM si se adapta; no se documentan opciones específicas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yeshh008/yulabs-telugu-stt-v3 (este) | 808.878.080 | 30 s de audio por segmento | FLEURS te WER 25,04; IndicVoices te WER 29,06 | MIT | Hugging Face |
| yeshh008/yulabs-telugu-stt | no disponible | no disponible | FLEURS te WER 21,62; IndicVoices te WER 27,91 | MIT (según repo principal, no confirmado en esta ficha) | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 808.878.080 (aprox., mismo tamaño) | 30 s de audio por segmento | no disponible en esta información para telugu | MIT (según el modelo base de OpenAI) | Hugging Face |

No se dispone de datos de benchmarks de otros modelos ASR en telugu en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo proyecto y al modelo base.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el propio autor recomienda no usarlo como modelo final y emplear `yeshh008/yulabs-telugu-stt` para producción.
- Rendimiento inferior a la versión principal del proyecto (WER 25,04 frente a 21,62 en FLEURS; 29,06 frente a 27,91 en IndicVoices).
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado con corpus específicos (IndicVoices, Kathbath, RESPIN, FLEURS), puede tener sesgo hacia los dominios y acentos presentes en esos datasets.
- Riesgo de alucinación: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso, con música o con silencios largos.
- Limitaciones de contexto o idioma: solo telugu (`te`); no se documenta soporte para otros idiomas ni para traducción.
- Restricciones de licencia: MIT, lo que permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar las licencias de los datasets de entrenamiento (IndicVoices, Kathbath, RESPIN, FLEURS) antes de un uso comercial.
- Caveat para producción: el repositorio tiene solo 12 descargas y 0 likes, sin validación comunitaria amplia; se recomienda evaluar con datos propios antes de desplegar.
- No se documentan requisitos de hardware ni latencias, por lo que el dimensionamiento debe hacerse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v3
- Versión recomendada por el autor: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
