# Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 es un modelo de reconocimiento automatico del habla (ASR) especializado en cantonés, desarrollado por el usuario Yvthyvq mediante un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-ASR-1.7B. Su particularidad principal es que transcribe audio en cantonés a una ortografía romanizada concreta denominada Liujgoj (una convención de romanización/粵拼 de seis tonos), en lugar de a caracteres chinos tradicionales.

El modelo parte de aproximadamente 2.038 millones de parámetros totales (1.7B nominales) y fue entrenado con unas 55.231 parejas de audio-texto en cantonés que suman alrededor de 52 horas de voz, durante 3 épocas. El problema que resuelve es la falta de sistemas ASR abiertos con salida en romanización cantonesa consistente, un requisito habitual en proyectos de transcripción lingüística, corpus dialectales y herramientas de aprendizaje de cantonés.

Es relevante ahora porque la comunidad cantonesa ha ido consolidando corpus abiertos (CanCLID/zoengjyutgaai) y convenciones ortográficas propias, y este modelo ofrece un punto de partida reproducible (licencia Apache 2.0) para pipelines de ASR cantonés con salida romanizada. El autor publica métricas de WER detalladas sobre tres conjuntos de audio de dominio público (capítulos de series), lo que facilita su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-ASR; arquitectura detallada no disponible en la información proporcionada) |
| Parametros totales | 2.038.052.480 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | Chino (zh) y cantonés (yue); salida en romanización Liujgoj |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | automatic-speech-recognition |
| Modelo base | Qwen/Qwen3-ASR-1.7B |
| Tamano del repositorio | 4.1 GB |
| Dataset de ajuste | custom; ~55.231 pares, ~52 h de audio |
| Epocas de entrenamiento | 3 |
| Metrica reportada | WER (word error rate) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de Qwen3-ASR-1.7B, con arquitectura de tipo transformer y pipeline de reconocimiento automático del habla. No se documenta en la model card información sobre la composición interna del transformer ni sobre el mecanismo de encodificación acústica más allá de lo que hereda del modelo base. El entrenamiento se realizó con el script `qwen3_asr_sft.py` sobre aproximadamente 55.231 pares audio-romanización, lo que equivale a unas 52 horas de voz en cantonés, durante 3 épocas.

Las fuentes de datos declaradas son varios corpus propios publicados por el autor (`Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj`, `...Seoirwurzvnr-Liujgoj`, `...SaamjgwokYinryih-Liujgoj`, `...Lukhdingrgei-Liujgoj`) más un "Multi-film Cantonese dialogue corpus" limpiado y transliterado a la ortografía Liujgoj. No se menciona en la información disponible si hubo RLHF o DPO. Como innovación relevante, el modelo produce directamente la salida romanizada (p. ej. `Gor go dukh svjyanx gin dour gamr...`) en lugar de caracteres chinos, lo que simplifica la evaluación con métricas WER sobre secuencias romanizadas.

## Capacidades

- Reconocimiento automático del habla (ASR) en cantonés con salida en romanización Liujgoj.
- Transcripción de audio en cantonés a texto romanizado con marcas tonales (por ejemplo, sufijos `x`, `q`, `h` que representan tonos).
- Compatible con el ecosistema transformers/pipeline `automatic-speech-recognition` y con el esquema qwen3_asr.
- Hereda del modelo base las capacidades de ASR de Qwen3-ASR-1.7B, aunque la model card se centra en la tarea cantonesa-romanizada.
- No se documentan capacidades de traducción, generación, tool calling ni agentes en la información proporcionada.
- No se documentan capacidades multimodales distintas del audio de entrada.

## Casos de uso

- Transcripción lingüística de corpus cantonés: el modelo convierte audio en romanización Liujgoj, lo que encaja en proyectos que catalogan dialectos y necesitan una ortografía estandarizada y fácilmente comparable por texto. Es útil porque la salida ya viene romanizada y no requiere post-procesado de conversión.
- Herramientas de aprendizaje de cantonés: estudiantes y docentes pueden obtener transcripciones con romanización que refleje la pronunciación y los tonos, lo que facilita la práctica de lectura pinyin/romanización. El modelo es adecuado porque entrega una convención ortográfica consistente.
- Análisis de conversaciones de cine y televisión: el autor evaluó el modelo sobre episodios de series (`鹿鼎記`, `三國演義`), por lo que se puede usar para generar subtítulos romanizados de material audiovisual cantón con WER en el rango del 9-15%.
- Pipeline de ASR abierto para la comunidad cantonesa: al licenciarse bajo Apache 2.0 y distribuirse en safetensors, puede integrarse en servicios de transcripción self-hosted mediante el pipeline de transformers.
- Investigación en ASR de bajo recurso: con solo ~52 h de audio y 3 épocas se obtiene un WER inferior al 15%, lo que lo convierte en un punto de comparación útil para experimentos de transferencia y ajuste fino en lenguas regionales.
- Generación de subtítulos de archivo: aplicable a archivos audiovisuales donde se requiera una primera pasada de transcripción romanizada que luego revisa un hablante nativo, dado que el modelo solo cubre cantonés y su WER no es despreciable.
- Normalización y evaluación de metodologías: el autor publica hojas de cálculo de verificación y conteos (N, C, S, D, I), lo que permite reutilizar el modelo y las métricas para validar pipelines de corrección de transcripciones.

## Benchmarks y rendimiento

El autor informa de resultados de WER sobre tres conjuntos de audio de CanCLID/zoengjyutgaai. No se dispone de comparativas con otros modelos en la información proporcionada.

| Conjunto de prueba | N (palabras estándar) | C (correctas) | S (sustituciones) | D (omisiones) | I (inserciones) | WER | Accuracy |
|---|---|---|---|---|---|---|---|
| 鹿鼎記, 1013 primeros clips | 16842 | 14769 | 1728 | 345 | 406 | 14.72% | 85.28% |
| 三國演義, clips 1-5 | 20987 | 19334 | 1357 | 296 | 251 | 9.07% | 90.93% |
| 鹿鼎記, clips 6-10 | 19469 | 17792 | 1339 | 338 | 294 | 10.12% | 89.88% |

Detalle adicional reportado por el autor sobre líneas concretas (ejemplo de sensibilidad a la segmentación): en la línea 12, WER 23,53% y Accuracy 76,47% (N=17, C=15, S=2, D=0, I=2); en la línea 20, WER 46,15% y Accuracy 53,85% (N=13, C=11, S=2, D=0, I=4). El autor señala que parte del WER proviene de la tokenización (segmentación de palabras).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene ~2.038 millones de parámetros en safetensors; en fp16/bf16 los pesos ocupan aproximadamente 4 GDPR, por lo que se recomienda al menos ~5-6 GB de VRAM contando overhead de activaciones y buffers; en cuantización a 8 bits sería ~2-2,5 GB y en 4 bits ~1,2-1,5 GB (estimaciones, el autor no publica cifras).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de consumo tipo RTX 3060 (12 GB), RTX 4070/4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta con 6 GB o más en fp16 y en tarjetas más modestas con cuantización.
- Opciones de despliegue: pipeline de `transformers` (`automatic-speech-recognition`), scripts del autor (`test_inference.py`, `qwen3_asr_sft.py`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 | 2.038.052.480 | No disponible | WER 9,07-14,72% en los conjuntos reportados | Apache 2.0 | Hugging Face (149 descargas, 0 likes) |
| Qwen/Qwen3-ASR-1.7B | ~1.7B nominales | No disponible | No disponible | No disponible en la información | Hugging Face |
| Alternativas de ASR cantonés | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos suficientes para comparar con modelos ASR de cantón alternativos; la única referencia disponible es el modelo base Qwen3-ASR-1.7B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo se entrenó con corpus de cine y series, lo que puede sesgar el vocabulario hacia registros de ficción y diálogo.
- Riesgo de alucinación: no hay evaluación específica; el WER reportado (hasta ~14,7% en uno de los conjuntos) implica errores de sustitución, omisión e inserción que pueden alterar el contenido.
- Limitación de idioma: solo cubre chino y cantonés; la salida es romanización Liujgoj y no caracteres chinos estándar, por lo que no es directamente intercambiable con modelos que devuelven texto en chino.
- WER sensible a la tokenización: el propio autor señala que parte del error se debe a la segmentación de palabras, de modo que la métrica depende de la convención de tokenización elegida.
- Contexto y tamaño: no se documenta la longitud de contexto de audio admitida ni la duración máxima de las grabaciones procesables.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero no se documenta si los datasets subyacentes (corpus Multi-film Cantonese dialogue corpus) tienen licencia compatible para redistribución; conviene revisar esa fuente por separado.
- Caveats de producción: es un modelo experimental del usuario Yvthyvq, con 0 likes y 149 descargas; no dispone de soporte comunitario ni benchmarks comparativos, por lo que en producción se recomienda validación adicional y revisión humana de las transcripciones.
- No se documenta el formato de salida en tokens ni la integración con frameworks de despliegue como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset asociado: https://huggingface.co/Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Dataset asociado: https://huggingface.co/Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj
- Dataset asociado: https://huggingface.co/Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj
- Dataset asociado: https://huggingface.co/Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj
- Corpus de referencia: CanCLID/zoengjyutgaai (no se ha proporcionado URL directa)
- Scripts mencionados: `qwen3_asr_sft.py`, `test_inference.py` (referenciados en la model card sin enlace directo)
