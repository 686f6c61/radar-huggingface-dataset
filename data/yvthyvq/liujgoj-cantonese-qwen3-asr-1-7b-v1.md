# Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V1

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V1 es un modelo de reconocimiento automatico del habla (ASR) especializado en transcribir audio en cantonés a romanizacion Liujgoj, un sistema de romanizacion del cantonés. Lo desarrolla el usuario Yvthyvq mediante un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-ASR-1.7B, y resuelve un problema muy concreto: la mayoria de modelos ASR genericos transcriben cantonés a caracteres chinos o fallan al producir una representacion romanizada consistente.

El modelo cuenta con 2.038.052.480 parametros (aproximadamente 2,04 mil millones) y se distribuye en formato safetensors con licencia Apache 2.0. Esta entrenado sobre unas 39.774 parejas de audio y texto romanizado, con un total inferior a 26 horas de voz extraidas de dialogos de peliculas, durante 3 epocas sobre una GPU NVIDIA A800 de 80 GB.

Su relevancia actual reside en que ofrece una alternativa especializada frente a modelos multimodales genericos: en la evaluacion del autor sobre 1.014 audios, alcanza un WER del 23,00 % (77,00 % de exactitud), frente al 44,26 % y 38,20 % de las variantes Qwen2.5-Omni-7B-ASR. Es un modelo de nicho, con solo 57 descargas, orientado a investigacion y aplicaciones linguisticas del cantonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento de voz), ajuste fino completo |
| Parametros totales | 2.038.052.480 (aprox. 2,04 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio recomendado en segmentos inferiores a 30 segundos) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | chino (zh) y cantonés (yue); salida en romanizacion Liujgoj |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 12,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un sistema ASR basado en transformer que procesa audio y genera texto. Sobre esa base se aplico un ajuste fino completo de todos los parametros (no LoRA ni adaptadores), lo que implica que los 2,04 mil millones de parametros fueron actualizados durante el entrenamiento. La tarea objetivo es la transcripcion de audio en cantonés a romanizacion Liujgoj, un formato de romanizacion distinto del jyutping convencional.

El conjunto de entrenamiento consta de aproximadamente 39.774 pares audio-romanizacion, extraidos de dialogos de varias peliculas y publicados en el dataset Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj, con un total inferior a 26 horas de audio. El entrenamiento se realizo durante 3 epocas con batch size 8, acumulacion de gradientes 4 (batch efectivo 32), tasa de aprendizaje 2e-5, optimizador AdamW y precision bfloat16, sobre una NVIDIA A800 de 80 GB, con una duracion total de aproximadamente 1 hora y 50 minutos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripcion de voz en cantonés a romanizacion Liujgoj.
- Reconocimiento de audio en chino y cantonés (idiomas declarados en la model card).
- Generacion de texto romanizado con formato consistente segun el ejemplo de salida del autor.
- Procesamiento de audio de corta duracion (segmentos inferiores a 30 segundos recomendados).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio de entrada mas alla del ASR ni modo thinking.
- Capacidad multilingue limitada: el autor advierte que el rendimiento en otros idiomas o formatos de transcripcion puede ser deficiente.

## Casos de uso

- Transcripcion de dialogos de peliculas y series en cantonés: el modelo se entreno precisamente con dialogos cinematograficos, por lo que es adecuado para subtitulado y archivo de material audiovisual en romanizacion Liujgoj.
- Investigacion linguistica del cantonés: permite generar corpus romanizados de forma automatica para estudios foneticos y lexicos, con una exactitud del 77 % documentada.
- Creacion de subtitulos en romanizacion para contenido en cantonés: util para plataformas que necesiten una representacion latina del cantonés en lugar de caracteres chinos.
- Aplicaciones de aprendizaje de idiomas: transcripcion de audio de estudiantes o hablantes para comparar con la romanizacion de referencia.
- Procesamiento por lotes de archivos de audio cortos: al recomendar segmentos inferiores a 30 segundos, encaja en pipelines que dividen el audio antes de transcribir.
- Prototipos de busqueda y recuperacion sobre audio en cantonés: la salida romanizada facilita indexacion y busqueda textual de contenido hablado.
- Evaluacion comparativa de sistemas ASR para cantonés: sirve como referencia especializada frente a modelos multimodales genericos.

## Benchmarks y rendimiento

Evaluacion del autor sobre 1.014 audios de prueba (primeros mil audios del dataset CanCLID/zoengjyutgaai):

| Metrica | Valor |
|---|---|
| Total de palabras de referencia (N) | 17.889 |
| Palabras correctas (C) | 14.235 |
| Sustituciones (S) | 2.976 |
| Eliminaciones (D) | 678 |
| Inserciones (I) | 461 |
| WER | 23,00 % |
| Exactitud | 77,00 % |

Comparativa publicada por el autor:

| Modelo | WER | Exactitud |
|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V1 | 23,00 % | 77,00 % |
| Qwen2.5-Omni-7B-ASR | 44,26 % | 55,74 % |
| Qwen2.5-Omni-7B-ASR-V2 | 38,20 % | 61,80 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,04 mil millones de parametros en bfloat16 se requieren aproximadamente 4-5 GB de VRAM para los pesos, mas memoria para el procesamiento de audio y el contexto.
- GPU recomendadas: el autor entreno en NVIDIA A800 de 80 GB; para inferencia bastan GPUs con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: la model card documenta la libreria `qwen-asr` con `Qwen3ASRModel.from_pretrained`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (cantonés, romanizacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V1 | 2,04 mil millones | no disponible | 23,00 % | Apache 2.0 | Hugging Face |
| Qwen2.5-Omni-7B-ASR | 7 mil millones (aprox.) | no disponible | 44,26 % | no disponible en la informacion | Hugging Face |
| Qwen2.5-Omni-7B-ASR-V2 | 7 mil millones (aprox.) | no disponible | 38,20 % | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos especializados en romanizacion Liujgoj para una comparacion adicional.

## Limitaciones y advertencias

- Modelo de nicho: solo transcribe cantonés a romanizacion Liujgoj; su rendimiento en otros idiomas o formatos de transcripcion puede ser deficiente, segun el propio autor.
- Audio largo: para audios superiores a 30 segundos pueden producirse truncamientos o palabras omitidas; se recomienda segmentar el audio.
- Sensibilidad a la calidad del audio: la exactitud varia con el ruido de fondo, la calidad de grabacion y la velocidad del habla.
- Exactitud del 77 %: implica un 23 % de WER, insuficiente para transcripcion de precision sin revision humana en la mayoria de aplicaciones productivas.
- Riesgo de alucinacion y errores de sustitucion: 2.976 sustituciones sobre 17.889 palabras de referencia en la evaluacion.
- Dataset de entrenamiento limitado: menos de 26 horas de audio procedente de dialogos de peliculas, lo que puede reducir la generalizacion a otros dominios (conversacion telefonica, discursos, etc.).
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la atribucion al modelo base Qwen3-ASR y citar el trabajo de Qwen Team.
- Advertencia de procedencia: el modelo es un ajuste fino de un tercero (Yvthyvq) con 57 descargas y 0 likes; conviene validar su calidad en el caso de uso concreto antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Dataset de evaluacion: https://huggingface.co/datasets/CanCLID/zoengjyutgaai
