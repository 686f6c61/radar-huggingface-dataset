# Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 es un modelo de reconocimiento automático del habla (ASR) para cantonés, desarrollado por el usuario Yvthyvq mediante un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-ASR-1.7B. Su particularidad es que transcribe audio en cantonés directamente a romanización cantonesa (liujgoj / cantopinyin) en lugar de a caracteres chinos, lo que cubre un hueco poco atendido en las herramientas ASR existentes.

El modelo se entrenó con aproximadamente 55.231 pares de audio y romanización, unas 52 horas de voz, durante 3 epochs. Tiene 2.038.052.480 parámetros almacenados en pesos safetensors y se distribuye con licencia Apache 2.0, igual que el modelo base, lo que facilita su uso comercial y su integración en pipelines de investigación.

Es relevante ahora porque el cantonés tiene escasez de modelos ASR especializados y, sobre todo, de modelos que generen romanización normalizada para tareas de lingüística computacional, subtitulado, aprendizaje de idiomas y análisis de corpus audiovisuales. Aunque el modelo es un experimento con descargas limitadas (126 en el momento de la consulta), publica cifras de WER sobre corpus reales, lo que permite una evaluación objetiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_asr (arquitectura ASR de Qwen3), no disponible el detalle interno |
| Parámetros totales | 2.038.052.480 (metadatos del Hub; etiquetado como 1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan GGUF u otras cuantizaciones) |
| Idiomas soportados | cantonés (yue) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 4,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-1.7B y se sometió a full fine-tuning (no se especifica LoRA ni adaptadores parciales). El pipeline es `automatic-speech-recognition` y el tag de arquitectura es `qwen3_asr`. La model card no detalla la arquitectura interna (encoder de audio, capas del decoder, atención, etc.).

Los datos de entrenamiento se describen como un corpus personalizado de aproximadamente 55.231 pares audio-romanización, unas 52 horas de voz, procedente de varios volúmenes publicados por el autor (ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj, ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj, ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj y ZoengjYvthgaaij-Lukhdingrgei-Liujgoj), excluyendo de los conjuntos de entrenamiento los fragmentos usados para test. El entrenamiento se realizó durante 3 epochs con el script `qwen3_asr_sft.py`. No se documenta RLHF, DPO ni datos sintéticos adicionales.

Una innovación práctica es la salida en romanización `liujgoj`, una ortografía propia del autor para el cantonés, lo que implica que el modelo no es directamente intercambiable con otros sistemas que usan Jyutping o Yale sin un mapeo de ortografía. La model card advierte de que parte del WER medido se debe a errores de segmentación en palabras, no a errores de reconocimiento acústico.

## Capacidades

- Reconocimiento automático del habla en cantonés, con salida directa en romanización liujgoj.
- Transcripción de turnos de diálogo con múltiples hablantes en audio ficcional y conversacional.
- Soporte de idiomas `yue` y `zh` según los metadatos; la orientación principal es cantonés.
- Generación de transcripciones normalizadas con segmentación por palabras, útil para corpus anotados.
- Capacidad de procesar audio de larga duración mediante segmentación; no se documenta una ventana máxima de audio.
- Alineación con el pipeline estándar `automatic-speech-recognition` de Hugging Face, por lo que se puede usar con `pipeline` y frameworks habituales.
- No se documentan capacidades de traducción, comprensión de audio no verbal, diarización de hablantes ni detección de emociones.

## Casos de uso

- Transcripción de series y películas cantonesas: el modelo se entrenó con diálogo audiovisual, por lo que puede generar guiones romanizados a partir de pistas de audio de ficción para subtitulado o estudios de guion.
- Corpus lingüísticos anotados: investigadores del cantonés podem usar la salida liujgoj para construir corpus con transcripción fonética sistemánica, facilitando estudios de fonología o variación dialectal.
- Aprendizaje de idiomas: los estudiantes pueden obtener romanización automática de material audiovisual en cantonés, que es más accesible que los caracteres chinos para principiantes.
- Búsqueda sobre archivos de audio: indexar grabaciones en cantonés en un buscador de texto usando la transcripción romanizada como cadena de búsqueda.
- Análisis de contenido para medios: generar transcripciones lentas y de bajo coste en emisoras locales, podcasts o entrevistas en cantonés, con revisión humana posterior.
- Subtitulado automático de contenido accesible: generar subtítulos en romanización para personas con discapacidad auditiva en contextos donde la romanización es el formato de lectura preferido.
- Investigación de ASR para lenguas subrepresentadas: servir como punto de partida para fine-tuning con otras variantes o para comparar el rendimiento de salida en romanización frente a caracteres.

## Benchmarks y rendimiento

La model card publica resultados de WER sobre dos conjuntos de prueba, con el modelo comparado contra su propia transcripción de referencia:

| Conjunto de prueba | Total palabras (N) | Correctas (C) | Sustituciones (S) | Deleciones (D) | Inserciones (I) | WER | Precisión |
|---|---:|---:|---:|---:|---:|---:|---:|
| 《鹿鼎記》 primeros 1013 audios (CanCLID/zoengjyutgaai) | 16.842 | 14.769 | 1.728 | 345 | 406 | 14,72 % | 85,28 % |
| 《三國演義》 source 1-5 (CanCLID/zoengjyutgaai) | 20.987 | 19.334 | 1.357 | 296 | 251 | 9,07 % | 90,93 % |

La model card señala que parte del WER proviene de la tokenización de la referencia y no de errores acústicos. No se han publicado comparativas de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no son aplicables a un modelo ASR, ni hay datos frente a otros modelos ASR en la información disponible. No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 8-10 GB para el modelo de 2.038 millones de parámetros más buffers de atención y audio.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB (no se ofrece GGUF oficial, pero se puede convertir).
- GPU recomendadas para uso cómodo: NVIDIA A100 40 GB o H100 para procesamiento en lote; RTX 4090 o RTX 3090 para uso individual.
- Cabe en GPU de consumo: con cuantización, cabe en RTX 4060 Ti 8 GB, RTX 3060 12 GB o RTX 4070 12 GB; en fp16 completo requiere al menos 8 GB reales y margen para el preprocesado de audio.
- Opciones de despliegue: no se documentan explícitamente; los pesos safetensors son compatibles con vLLM si la arquitectura Qwen3-ASR lo soporta, con Hugging Face Transformers mediante `pipeline("automatic-speech-recognition")`, y con llama.cpp solo si se convierte a GGUF, lo que no está verificado.
- Latencia y throughput: no disponibles. No se reportan tiempos de inferencia ni RTF en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 | 2.038 M (etiquetado 1.7B) | no disponible | Apache 2.0 | ASR cantonés a romanización | Hugging Face, 126 descargas |
| Qwen/Qwen3-ASR-1.7B (base) | no disponible | no disponible | Apache 2.0 | ASR multilingüe (no disponible idioma detalle) | Hugging Face |
| CanCLID/zoengjyutgaai (corpus de referencia) | no aplica (corpus) | no aplica | no disponible | Corpus para evaluación | Huntable en Hugging Face |
| Otros modelos ASR en cantonés | no disponible | no disponible | no disponible | ASR en caracteres chinos | no disponible |

La información disponible no permite una comparativa cuantitativa frente a modelos ASR específicos en cantonés. La principal diferencia frente a Qwen3-ASR-1.7B es el ajuste fino y la salida en romanización liujgoj, que el modelo base no ofrece.

## Limitaciones y advertencias

- Sesgos: el modelo se entrenó con diálogo ficcional cantonés, por lo que el rendimiento puede bajar en otros registros (formal, académico, discursos, entrevistas) o en acentos regionales.
- Alucinación y transcripciones plausibles: como cualquier ASR, puede inventar palabras en pasajes con ruido, música o solapamiento de hablantes; no consta con claridad un mecanismo de abstención.
- Limitaciones de idioma: el modelo solo cubre cantonés (yue) y chino (zh) según los metadatos; no debe usarse con otros dialectos del chino ni con otros idiomas sin volver a ajustar.
- Ortografía propia: la salida usa liujgoj, una ortografía no estándar del autor; hay que aplicar mapeos a Jyutping o Yale si se integra con sistemas existentes.
- WER dependiente de la segmentación: la model card admite que parte del error medido proviene de la tokenización de la referencia; en aplicaciones con requisitos duros de concordancia, hay que validar con una tokenización común.
- Licencia: Apache 2.0 permite uso comercial, aunque el modelo base y los corpus de origen pueden tener condiciones adicionales (no se detallan en la información disponible).
- Modelo experimental: 126 descargas y 0 likes a la fecha; no hay evidencia de uso en producción ni de auditorías de robustez.
- Dependencias de inferencia: no se documentan scripts de cuantización ni de despliegue en servidor, lo que implica trabajo de integración manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Corpus de reconocimiento (ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj): https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Corpus de reconocimiento (ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj): https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj
- Corpus de reconocimiento (ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj): https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj
- Corpus de reconocimiento (ZoengjYvthgaaij-Lukhdingrgei-Liujgoj): https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj
- Corpus de evaluación CanCLID/zoengjyutgaai: https://huggingface.co/datasets/CanCLID/zoengjyutgaai
- Cita del modelo base: @misc{qwen3asr, title = {Qwen3-ASR}, author = {Qwen Team}, year = {2026}, url = {https://huggingface.co/Qwen/Qwen3-ASR-1.7B}}
