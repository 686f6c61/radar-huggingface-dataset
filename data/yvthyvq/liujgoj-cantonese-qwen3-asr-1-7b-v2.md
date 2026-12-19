# Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V2

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V2 es un modelo de reconocimiento automático del habla (ASR) especializado en cantonés, desarrollado por el usuario Yvthyvq mediante un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-ASR-1.7B. Su particularidad es que no transcribe el cantonés a caracteres chinos, sino a romanización cantonesa (jyutping, denominada "Liujgoj" en la denominación del autor), lo que facilita el procesamiento posterior del texto y su uso en aplicaciones donde la escritura china estándar no es el objetivo.

El modelo cuenta con aproximadamente 2.038 millones de parámetros (2,038,052,480 según los metadatos del Hub) y fue entrenado con unas 48.466 parejas de audio y romanización cantonesa, equivalentes a unas 40 horas de audio, durante 3 épocas sobre una NVIDIA A800 de 80 GB. Se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte para los idiomas chino (zh) y cantonés (yue).

Su relevancia radica en cubrir un nicho poco atendido: la transcripción fonética del cantonés hablado a un sistema de escritura latino estandarizado, útil para corpus lingüísticos, subtitulado fonético, investigación dialectal y pipelines de datos donde se necesita romanización en lugar de caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-ASR, modelo de reconocimiento automático del habla) |
| Parametros totales | 2.038.052.480 (aproximadamente 2,04 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | Chino (zh) y cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-ASR-1.7B, un modelo de reconocimiento automático del habla basado en transformer con encoder de audio y decoder de texto. Sobre esta base, el autor realizó un ajuste fino completo de todos los parámetros (full fine-tuning), no una adaptación con LoRA ni similares, lo que implica que el modelo resultante contiene pesos modificados en su totalidad.

El entrenamiento empleó aproximadamente 48.466 pares de audio y romanización cantonesa (unas 40 horas de voz), durante 3 épocas, con un tamaño de lote de 8 y acumulación de gradientes de 4 (lote efectivo de 32), tasa de aprendizaje de 2e-5, optimizador AdamW, precisión bfloat16 y una duración total de unas 2 horas y 30 minutos sobre una NVIDIA A800 de 80 GB. Los datos provienen de corpus propios del autor, incluyendo diálogos extraídos de películas y series cantonesas (referenciados como ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj y ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj), limpiados y transliterados a la ortografía Liujgoj.

El formato de salida entrenado incluye el prefijo `language Chinese<asr_text>` seguido de la romanización, lo que debe tenerse en cuenta al integrar el modelo en producción, ya que puede requerir un paso de postprocesado para recortar dicho prefijo.

## Capacidades

- Transcripción automática de voz en cantonés a romanización cantonesa (jyutping/Liujgoj).
- Reconocimiento de habla en chino estándar (zh) y cantonés (yue), heredado del modelo base.
- Generación de texto romanizado con el formato de salida entrenado (`language Chinese<asr_text>...`).
- Procesamiento de audio de duración moderada (el autor recomienda segmentar audios de más de 30 segundos).
- Integración en pipelines de ASR mediante la librería Transformers y la arquitectura `qwen3_asr`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento (thinking) en la información disponible.
- Capacidades multilingües limitadas a zh y yue; no se garantiza buen rendimiento en otros idiomas.

## Casos de uso

- **Romanización de corpus cantoneses para investigación lingüística**: el modelo convierte grabaciones de habla cantonesa directamente a jyutping, lo que permite construir corpus fonéticos anotados sin pasar por la transcripción a caracteres chinos y su posterior conversión.
- **Subtitulado fonético de contenido audiovisual cantón**: para películas, series o podcasts en cantonés donde se desea una pista de romanización (por ejemplo, para aprendizaje de idioma o para audiencias que no leen caracteres chinos).
- **Pipelines de datos para entrenamiento de modelos de voz**: transcripción masiva de audio cantón a romanización como paso previo a la construcción de datasets de TTS o de modelos de ASR adicionales.
- **Aplicaciones de aprendizaje de cantonés**: generación automática de transcripciones romanizadas de material didáctico o de audio de práctica, facilitando la lectura a estudiantes que aún no dominan los caracteres.
- **Análisis de diálogos de cine y televisión**: el autor entrenó con diálogos de películas y series cantonesas, por lo que el modelo es adecuado para procesar material audiovisual de ficción con vocabulario coloquial.
- **Sistemas de búsqueda y recuperación sobre audio cantón**: convertir el audio a texto romanizado para indexar y buscar contenido por pronunciación, sin depender de la escritura china.
- **Prototipado de asistentes de voz en cantonés**: como componente ASR en un pipeline de voz a texto donde la salida romanizada se procesa posteriormente con reglas o modelos específicos.

## Benchmarks y rendimiento

El autor publica resultados de evaluación sobre cuatro conjuntos de audio cantón, con métricas de WER (tasa de error de palabras) y precisión tras descuento:

| Conjunto de prueba | N (palabras de referencia) | C (correctas) | S (sustituciones) | D (omisiones) | I (inserciones) | WER | Precisión |
|---|---|---|---|---|---|---|---|
| 《鹿鼎記》 primeros 1013 audios | 16.842 | 14.785 | 1.713 | 344 | 349 | 14,29 % | 85,71 % |
| 《鹿鼎記》 audios 222-231 | 34.049 | 29.230 | 4.152 | 667 | 986 | 17,05 % | 82,95 % |
| 《三國演義》 audios 148-57 | 35.363 | 30.440 | 3.973 | 950 | 707 | 15,92 % | 84,08 % |
| 《水滸傳》 audios 83-92 | 45.499 | 37.419 | 6.478 | 1.602 | 983 | 19,92 % | 80,08 % |

No se han publicado comparativas con otros modelos ASR en la información disponible, ni resultados en benchmarks estándar como MMLU o HumanEval (no aplicables a un modelo ASR).

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en bfloat16 (aproximadamente 4 GB para 2.038 millones de parámetros) más el overhead del encoder de audio y el runtime, se estima un consumo de entre 6 y 10 GB de VRAM según la longitud del audio y el tamaño de lote. No se dispone de cifras oficiales del autor.
- **GPU recomendadas**: NVIDIA A800 de 80 GB fue la empleada en entrenamiento; para inferencia son suficientes GPUs de gama media-alta como RTX 3090, RTX 4090 o A10G. También puede ejecutarse en GPUs con 8-12 GB si se usa cuantización, aunque no se publican versiones cuantizadas.
- **Compatibilidad con GPU de consumo**: sí, previsiblemente cabe en RTX 3090/4090 (24 GB) y en GPUs de 12 GB o superiores con margen; en GPUs de 8 GB podría requerir cuantización no publicada.
- **Opciones de despliegue**: Transformers (arquitectura `qwen3_asr`), con posibilidad de servidores de inferencia compatibles con Transformers como TGI o vLLM si soportan la arquitectura. No se documentan versiones GGUF ni soporte en llama.cpp u Ollama.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V2 | ~2,04 mil millones | zh, yue | Apache 2.0 | safetensors | Salida en romanización cantonesa (jyutping) |
| Qwen/Qwen3-ASR-1.7B (base) | ~2,04 mil millones | zh, yue (según modelo base) | Apache 2.0 | safetensors | Transcripción a caracteres, no romanización |
| Otros modelos ASR para cantonés | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La diferencia principal frente al modelo base es el formato de salida: mientras Qwen3-ASR-1.7B transcribe a texto en caracteres, esta versión produce romanización cantonesa. No se dispone de comparativas de rendimiento con otros modelos ASR específicos para cantonés.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en cantonés romanizado; su rendimiento en otros idiomas o en transcripción a caracteres chinos puede ser deficiente.
- La salida incluye el prefijo `language Chinese<asr_text>`, que debe recortarse en producción si no se desea.
- Audios de más de 30 segundos pueden sufrir truncamiento u omisiones; se recomienda segmentar.
- La precisión depende de la calidad del audio, el ruido de fondo y la velocidad del habla; los WER publicados (14,29 % a 19,92 %) reflejan condiciones de audio de ficción, no necesariamente conversacionales reales.
- Riesgo de alucinación y errores en nombres propios o vocabulario fuera del dominio de entrenamiento (diálogos de películas y series).
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales, pero conviene revisar las obligaciones de la licencia del modelo base.
- No se han publicado versiones cuantizadas ni soporte en formatos de despliegue ligero (GGUF, Ollama), lo que limita su uso en entornos sin GPU.
- El modelo tiene un número muy bajo de descargas (86) y ningún "like", lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V2
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset de referencia (diálogos cantoneses): Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Dataset de referencia (diálogos cantoneses): Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj
- Corpus de audio de evaluación: CanCLID/zoengjyutgaai
