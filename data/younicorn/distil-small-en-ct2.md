# Younicorn/distil-small.en-CT2

## Resumen

Younicorn/distil-small.en-CT2 es una conversión a CTranslate2 del modelo de reconocimiento automático del habla distil-whisper/distil-small.en, publicado por el usuario Younicorn. Se trata de un modelo de transcripción de audio a texto en inglés, destilado del Whisper small de OpenAI, empaquetado en dos carpetas con precisiones distintas (float16 e int8_float16) para su uso con la librería CTranslate2.

El repositorio resuelve un problema práctico de despliegue: ofrecer versiones preconvertidas y optimizadas del modelo base para inferencia rápida en GPU y CPU, evitando al usuario tener que ejecutar la conversión manualmente. El modelo ocupa 0,5 GB en el repositorio y está pensado para transcripción de audio en inglés con alto rendimiento (más de 60 veces tiempo real en una RTX 4070 Ti).

Es relevante porque CTranslate2 es un formato de inferencia muy eficiente para modelos de transcripción, y disponer de conversiones listas para usar simplifica pipelines de ASR en producción. No obstante, el modelo tiene un uso muy limitado (22 descargas, 0 likes) y no cuenta con documentación adicional más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado, distil-small.en) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio a texto; ventana de audio de Whisper small, 30 s por segmento) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | inglés (modelo .en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo es una conversión a CTranslate2 del checkpoint distil-whisper/distil-small.en, que a su vez es una versión destilada del Whisper small de OpenAI. La arquitectura subyacente es la de Whisper: un transformer encoder-decoder entrenado para transcripción de audio a texto. Al ser un modelo destilado, reduce el número de capas del Whisper small original manteniendo gran parte de la calidad, lo que permite inferencia más rápida con menor huella de memoria.

No se dispone de información sobre el proceso de destilación, el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO. La model card únicamente documenta la conversión a CTranslate2 y las métricas de precisión y velocidad medidas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. Se ofrecen dos carpetas: float16/ (337 MB, 8,33 % WER en fleurs-en, 73,4x tiempo real en GPU, 637 MB de memoria) e int8_float16/ (174 MB, 8,28 % WER, 63,2x tiempo real, 541 MB de memoria).

## Capacidades

- Transcripción de audio a texto en inglés (ASR).
- Detección de idioma limitada al inglés (modelo .en).
- Ejecución en GPU (CUDA) y CPU, según el tipo de cómputo seleccionado al cargar.
- Carga flexible: la carpeta float16/ admite float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (Intel CPUs); la carpeta int8_float16/ admite los tipos int8.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones y entrevistas en inglés: el modelo procesa audio a más de 60 veces tiempo real en GPU, lo que permite transcribir horas de grabación en minutos con una GPU de gama media como la RTX 4070 Ti.
- Subtitulado automático de vídeo en inglés: la velocidad de 63-73x tiempo real y la huella de memoria de 541-637 MB lo hacen adecuado para generar subtítulos en pipelines de procesamiento por lotes.
- Servicio de transcripción en producción con CTranslate2: al estar preconvertido, se integra directamente en servidores de inferencia basados en CTranslate2 sin pasos de conversión adicionales.
- Procesamiento en CPU para entornos sin GPU: la carpeta float16/ admite carga en int16 para CPUs Intel y en int8, permitiendo transcripción en servidores sin acelerador gráfico.
- Transcripción de notas de voz y mensajes de audio en aplicaciones en inglés: el bajo consumo de memoria (541 MB en int8_float16) permite desplegarlo en instancias modestas.
- Pipelines de análisis de contenido en inglés: transcripción de podcasts, llamadas o grabaciones para alimentar sistemas de búsqueda o resumen posteriores.
- Prototipado rápido de aplicaciones ASR: el tamaño reducido del repositorio (0,5 GB) y la licencia MIT facilitan pruebas y experimentación sin restricciones comerciales.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (WER, fleurs-en, %) | Velocidad | Memoria |
|---|---|---|---|---|
| float16/ | 337 MB | 8,33 | 73,4x tiempo real (GPU) | 637 MB |
| int8_float16/ | 174 MB | 8,28 | 63,2x tiempo real (GPU) | 541 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es de transcripción de audio y no de generación de texto o razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 541 MB (int8_float16) a 637 MB (float16) en carga ligera, según mediciones del autor en una RTX 4070 Ti; un batch mayor incrementa el consumo.
- GPU recomendadas: el autor midió en NVIDIA RTX 4070 Ti (12 GB); por el bajo consumo de memoria, cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre (GTX 1660, RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, con amplio margen, incluso en GPUs de gama baja.
- Opciones de despliegue: CTranslate2 (librería nativa del formato), con soporte CUDA y CPU; también puede cargarse en int16 en CPUs Intel.
- Latencia y throughput estimados: 73,4x tiempo real en GPU con float16 y 63,2x tiempo real con int8_float16, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distil-small.en-CT2 | no disponible (destilado de Whisper small) | no disponible | WER 8,28-8,33 % en fleurs-en; 63-73x tiempo real | MIT | Hugging Face (CTranslate2) |
| distil-whisper/distil-small.en | no disponible | no disponible | no disponible en la información | MIT | Hugging Face (modelo base) |
| Whisper small (OpenAI) | no disponible | no disponible | no disponible en la información | MIT | Hugging Face / OpenAI |

La comparativa se limita al modelo base y al Whisper small original, ya que no se dispone de datos de benchmarks de alternativas en la información proporcionada. La ventaja diferencial de esta conversión es el formato CTranslate2 preoptimizado y las precisiones documentadas con métricas de velocidad y memoria.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés (.en): no soporta otros idiomas.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico, como es habitual en modelos ASR destilados.
- No se dispone de información sobre sesgos del modelo ni sobre evaluación en dominios específicos.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene verificar las condiciones del modelo base distil-whisper/distil-small.en.
- El repositorio tiene muy poca tracción (22 descargas, 0 likes) y no hay documentación más allá de la model card; no hay garantías de mantenimiento.
- La ventana de audio está limitada a segmentos de 30 segundos por inferencia, como en Whisper small; audios más largos requieren segmentación previa.
- El consumo de memoria aumenta con el tamaño del batch; las cifras publicadas corresponden a carga ligera.
- No se documentan limitaciones específicas de la conversión a CTranslate2 ni diferencias de calidad frente al modelo base más allá del WER reportado.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distil-small.en-CT2
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
- CTranslate2 (librería): no se proporciona enlace en la información disponible.
