# yeshh008/yulabs-telugu-stt-v1

## Resumen

YuLabs Telugu STT v1 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo openai/whisper-large-v3-turbo para reconocimiento automático del habla (ASR) en telugu (código de idioma `te`). Lo publica el usuario yeshh008 bajo el paraguas del proyecto YuLabs, con licencia MIT y un total de 808.878.080 parámetros según los metadatos del Hub.

El modelo parte de la arquitectura Whisper large-v3-turbo de OpenAI (transformer encoder-decoder con decodificación autoregresiva) y se ha entrenado durante 5.000 pasos sobre una mezcla de IndicVoices y FLEURS en telugu. El autor indica explícitamente que este checkpoint es intermedio y que existe una versión principal (`yeshh008/yulabs-telugu-stt`) con mejores métricas (WER 21,62 en FLEURS y 27,91 en IndicVoices).

Es relevante porque cubre un hueco habitual en ASR de código abierto: el telugu, con más de 80 millones de hablantes, tiene pocos modelos ajustados específicamente y con pesos abiertos. No obstante, al tratarse de un checkpoint de entrenamiento con 34 descargas y métricas peores que su versión final, su uso en producción debería limitarse a evaluación o a pipelines que requieran una versión concreta del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (límite estándar de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (`te`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper large-v3-turbo: un encoder de audio que convierte espectrogramas log-Mel en representaciones latentes y un decoder transformer que genera tokens de texto de forma autoregresiva, con tokens especiales de idioma y de tarea. Los metadatos del Hub confirman 808.878.080 parámetros, coherentes con la variante turbo de Whisper large-v3.

El ajuste fino se realizó durante 5.000 pasos sobre una mezcla de IndicVoices (corpus de habla india multilingüe) y FLEURS (Few-shot Learning Evaluation of Universal Representations of Speech) en telugu. La model card no detalla hiperparámetros como tasa de aprendizaje, tamaño de batch, precisión de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables habitualmente a ASR). El autor remite a la model card del modelo principal para los detalles completos del entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en telugu, con salida de texto transcrito.
- Transcripción de audio de hasta 30 segundos por ventana (límite arquitectónico de Whisper); audios más largos requieren segmentación previa.
- Detección de idioma y transcripción multilingüe heredada del modelo base, aunque el ajuste se ha especializado en telugu.
- No incluye tool calling, function calling ni capacidades de agente: es un modelo puramente ASR.
- No soporta visión, audio de entrada más allá de la transcripción ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada en la práctica: el ajuste fino sobre telugu puede degradar el rendimiento en otros idiomas respecto al modelo base.

## Casos de uso

- Transcripción de llamadas de atención al cliente en telugu: el modelo convierte grabaciones de hasta 30 segundos en texto para su posterior análisis de sentimiento o clasificación, aprovechando el ajuste específico al idioma.
- Subtitulado de contenido audiovisual en telugu: integrado en un pipeline de segmentación de audio (por ejemplo, con VAD) y transcripción por ventanas, permite generar subtítulos para vídeos educativos o informativos.
- Evaluación comparativa de ASR en telugu: al ser un checkpoint intermedio con métricas publicadas (WER 26,84 en FLEURS y 30,39 en IndicVoices), sirve como referencia para estudiar la evolución del entrenamiento frente al modelo final.
- Investigación sobre ajuste fino de Whisper: el repositorio documenta el proceso (5.000 pasos, mezcla IndicVoices + FLEURS) y resulta útil como punto de partida reproducible para experimentos con otros idiomas de la India.
- Accesibilidad para personas con discapacidad auditiva: transcripción de reuniones o clases en telugu para generar actas o resúmenes textuales, siempre que se combine con segmentación de audio.
- Procesamiento de encuestas de voz o feedback telefónico: conversión de respuestas grabadas en telugu a texto estructurado para análisis posterior en bases de datos o sistemas de BI.
- Archivado y búsqueda de contenido oral: indexación de grabaciones en telugu mediante transcripción previa, habilitando búsqueda por palabras clave sobre el texto generado.

## Benchmarks y rendimiento

| Conjunto de prueba | WER % |
|---|---|
| FLEURS te test (471 clips) | 26,84 |
| IndicVoices te valid (500 clips) | 30,39 |

El autor indica que el modelo principal (`yeshh008/yulabs-telugu-stt`) obtiene WER 21,62 en FLEURS y 27,91 en IndicVoices, por lo que este checkpoint intermedio rinde entre 4 y 5 puntos porcentuales peor en ambos conjuntos. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB en precisión fp32 (coherente con el tamaño del repo de 3,2 GB y 808 millones de parámetros); en fp16 rondaría 1,6 GB y en int8 cerca de 0,8 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas consumer de gama media desde 4 GB de VRAM en fp32 o desde 2 GB en fp16.
- Opciones de despliegue: al ser un modelo Whisper con pesos safetensors, es compatible con la librería `transformers` de Hugging Face, con `faster-whisper` (tras conversión a CTranslate2), con `whisper.cpp` (tras conversión a GGML) y con servidores de inferencia como TGI o vLLM si se adapta el pipeline ASR. No se documentan integraciones específicas en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yeshh008/yulabs-telugu-stt-v1 | 808,9 M | 30 s por ventana | telugu (ajuste) | MIT | Hugging Face |
| yeshh008/yulabs-telugu-stt (principal) | no disponible | 30 s por ventana | telugu (ajuste) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 809 M aprox. | 30 s por ventana | multilingüe (99 idiomas) | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M aprox. | 30 s por ventana | multilingüe (99 idiomas) | MIT | Hugging Face |

Frente al modelo base `openai/whisper-large-v3-turbo`, este checkpoint sacrifica cobertura multilingüe a cambio de especialización en telugu, con métricas publicadas en FLEURS e IndicVoices. Frente a `whisper-large-v3` completo, tiene aproximadamente la mitad de parámetros, lo que reduce coste de inferencia a cambio de algo de precisión general. La versión principal del proyecto YuLabs es la alternativa directa recomendada por el propio autor.

## Limitaciones y advertencias

- Es un checkpoint intermedio de entrenamiento, no la versión final: el autor recomienda usar `yeshh008/yulabs-telugu-stt` para producción.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla no telugu, comportamiento conocido en modelos Whisper.
- Ventana de audio limitada a 30 segundos por inferencia: audios más largos exigen segmentación y pueden acumular errores en las fronteras.
- El ajuste fino en un solo idioma puede degradar el rendimiento en otros idiomas respecto al modelo base, aunque no se publican métricas que lo cuantifiquen.
- Sesgos demográficos y dialectales no evaluados en la model card: el rendimiento puede variar según acento, género o registro del hablante telugu.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base (Whisper, también MIT) y de los datasets de entrenamiento (IndicVoices y FLEURS tienen sus propias licencias).
- Métricas de evaluación basadas en 471 y 500 clips: muestras pequeñas que pueden no reflejar el rendimiento en dominios distintos (por ejemplo, audio telefónico o médico).
- No se documentan cuantizaciones oficiales ni recetas de despliegue, por lo que el usuario debe validar el pipeline de inferencia por su cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v1
- Modelo principal recomendado por el autor: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Dataset IndicVoices: no disponible en la información proporcionada
- Dataset FLEURS: no disponible en la información proporcionada
