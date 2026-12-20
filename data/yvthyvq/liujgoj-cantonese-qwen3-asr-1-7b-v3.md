# Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 es un modelo de reconocimiento automático de voz (ASR) para cantonés desarrollado por el usuario Yvthyvq, obtenido mediante ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-ASR-1.7B. Su particularidad es que transcribe audio en cantonés a una ortografía romanizada denominada "Liujgoj" (una variante de romanización del cantonés), en lugar de a caracteres chinos tradicionales. El modelo cuenta con 2.038.052.480 parámetros según los metadatos del Hub y un tamaño de repositorio de 4,1 GB en formato safetensors.

El modelo se entrenó con aproximadamente 55.231 pares de audio-transcripción en cantonés, equivalentes a unas 52 horas de voz, durante 3 épocas. Está orientado a un nicho muy concreto: la transcripción fonética romanizada del cantonés, lo que lo hace relevante para proyectos de documentación lingüística, aprendizaje de la pronunciación y corpus de dialectos con ortografía estandarizada. Su licencia Apache 2.0, heredada del modelo base, permite uso comercial sin restricciones adicionales.

La ficha se basa únicamente en la información pública disponible en el Hub y en la model card; muchos datos técnicos del modelo base no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3-ASR-1.7B; familia Qwen3 ASR) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) y cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de Qwen/Qwen3-ASR-1.7B, un modelo de la familia Qwen3 especializado en reconocimiento automático de voz. La información proporcionada no detalla la arquitectura interna del modelo base (tipo de encoder de audio, decoder de texto, mecanismo de atención, etc.), por lo que este apartado queda limitado a lo que la model card describe.

El entrenamiento se realizó con unos 55.231 pares de audio y transcripción romanizada en cantonés, aproximadamente 52 horas de audio, durante 3 épocas, mediante un script de ajuste fino supervisado (`qwen3_asr_sft.py`). Los datos provienen de corpus propios publicados por el autor (ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj, ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj, ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj y ZoengjYvthgaaij-Lukhdingrgei-Liujgoj), además de un corpus de diálogo cantonés extraído de varias películas, limpiado y transliterado a la ortografía Liujgoj. No se especifica si se empleó RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Reconocimiento automático de voz (ASR) en cantonés con salida en ortografía romanizada Liujgoj.
- Transcripción de audio en chino y cantonés (idiomas declarados: zh, yue).
- Evaluación mediante Word Error Rate (WER) y precisión corregida.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio más allá de la transcripción ASR.

## Casos de uso

- Documentación lingüística del cantonés: el modelo transcribe grabaciones de habla cantonesa a una ortografía romanizada estandarizada (Liujgoj), útil para investigadores que construyen corpus fonéticos o estudios dialectales con una representación consistente.
- Aprendizaje de pronunciación: estudiantes de cantonés pueden grabar su voz y obtener una transcripción romanizada que les permita comparar su pronunciación con la esperada, gracias a la salida en romanización.
- Subtitulado y transcripción de material audiovisual cantonés: el modelo puede procesar audio de películas o series (como los corpus de 鹿鼎記 o 三國演義 usados en la evaluación) para generar transcripciones romanizadas.
- Archivado de patrimonio oral: digitalización de entrevistas, historias orales o grabaciones comunitarias en cantonés con salida en una ortografía legible y estandarizada.
- Preprocesado para pipelines de NLP en cantonés: la salida romanizada puede servir como entrada a modelos de texto o sistemas de búsqueda fonética.
- Evaluación comparativa de ASR en variedades del chino: sirve como referencia para medir el rendimiento de ASR en cantonés frente a modelos entrenados solo en mandarín.
- Integración en aplicaciones de dictado para hablantes de cantonés que prefieran una representación romanizada frente a caracteres chinos.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card se obtuvieron sobre dos conjuntos de audio de prueba:

| Conjunto de prueba | N (palabras de referencia) | C (correctas) | S (sustituciones) | D (omisiones) | I (inserciones) | WER | Precisión |
|---|---|---|---|---|---|---|---|
| 鹿鼎記 (primeros 1013 audios, CanCLID/zoengjyutgaai) | 16842 | 14769 | 1728 | 345 | 406 | 14,72 % | 85,28 % |
| 三國演義 (audio 1, CanCLID/zoengjyutgaai) | 4238 | 3942 | 246 | 50 | 35 | 7,81 % | 92,19 % |

El autor señala que parte del WER se debe a diferencias de segmentación (分词). No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 2.038 millones de parámetros y pesos safetensors de 4,1 GB, una inferencia en fp16 requeriría aproximadamente 4-5 GB de VRAM, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (el tamaño de pesos sugiere que podría caber en GPUs de consumo de gama alta, pero no hay confirmación).
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. El modelo base Qwen/Qwen3-ASR-1.7B es el referente directo, pero no se ofrecen métricas comparativas entre ambos en la model card. Otros modelos ASR para chino/cantonés no se mencionan en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en cantonés con salida en ortografía romanizada Liujgoj; no se documenta su rendimiento en mandarín ni en otras variedades.
- La evaluación se realizó sobre un conjunto limitado (1013 audios de 鹿鼎記 y 1 audio de 三國演義), por lo que la generalización a otros dominios o acentos no está verificada.
- El WER reportado (7,81 %-14,72 %) incluye errores atribuidos a diferencias de segmentación, lo que puede afectar la comparabilidad con otras métricas.
- No se documentan sesgos conocidos, pero al tratarse de un ajuste fino sobre corpus de películas y material propio, puede presentar sesgo de dominio.
- Riesgo de alucinación no evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar el modelo base Qwen3-ASR según indica el autor.
- No se documentan restricciones de contexto ni límites de duración de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Corpus de entrenamiento (ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj): https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Corpus de entrenamiento (ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj): https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj
- Corpus de entrenamiento (ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj): https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj
- Corpus de entrenamiento (ZoengjYvthgaaij-Lukhdingrgei-Liujgoj): https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj
- Conjunto de evaluación CanCLID/zoengjyutgaai: https://huggingface.co/datasets/CanCLID/zoengjyutgaai
