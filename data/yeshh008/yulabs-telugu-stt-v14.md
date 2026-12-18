# yeshh008/yulabs-telugu-stt-v14

## Resumen

YuLabs Telugu STT v14 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla Whisper large-v3-turbo de OpenAI, especializado en transcripcion de audio en telugu (codigo ISO `te`). Lo desarrolla el usuario yeshh008 bajo la marca YuLabs y se publica en Hugging Face con licencia MIT. El modelo esta pensado para tareas de speech-to-text en telugu, un idioma con recursos limitados en el ecosistema ASR.

Se trata de un checkpoint de entrenamiento, no de la version final: el propio autor indica que la version recomendada es `yeshh008/yulabs-telugu-stt`, con mejores resultados (FLEURS WER 21,62 y IndicVoices WER 27,91). Este v14 reporta FLEURS WER 24,42 y IndicVoices WER 28,21, por lo que debe considerarse una instantanea intermedia del proceso de entrenamiento.

El modelo parte de Whisper large-v3-turbo, una variante optimizada del codificador-decodificador Transformer de Whisper con unos 809 millones de parametros, lo que reduce el coste de inferencia respecto a large-v3 completo manteniendo buena calidad en transcripcion multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (Whisper large-v3-turbo usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (`te`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3-turbo: un Transformer de tipo encoder-decoder disenado para transcripcion de audio, con un codificador que procesa espectrogramas mel y un decodificador autorregresivo que genera tokens de texto. La variante "turbo" reduce el numero de capas del decodificador respecto a large-v3 para acelerar la inferencia, quedando en unos 809 millones de parametros.

El ajuste fino se realizo sobre el checkpoint base `openai/whisper-large-v3-turbo`, partiendo de la iteracion v13, segun indica el autor. Los datos de entrenamiento mencionados son IndicVoices, Vaani y RESPIN, tres conjuntos orientados a idiomas de la India. No se detallan el numero de horas de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de regularizacion o aumento de datos; esa informacion remite a la model card del modelo principal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en telugu.
- Transcripcion de audio de hasta ventanas de 30 segundos por segmento, con encadenamiento para audios mas largos (comportamiento estandar de Whisper).
- Generacion de transcripciones en texto Unicode telugu.
- No se documentan capacidades de traduccion, diarizacion, timestamps por palabra ni tool calling en la informacion disponible.
- No se documenta soporte multilingue mas alla del telugu en este checkpoint.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en telugu: el modelo convierte grabaciones de audio en texto para su posterior analisis de calidad o indexacion, aprovechando el ajuste especifico al idioma frente al Whisper generico.
- Subtitulado de contenido audiovisual en telugu: generacion de subtitulos para videos, podcasts o material educativo en telugu, con la ventaja de un modelo de tamano moderado (809 M de parametros) que puede desplegarse en infraestructura propia.
- Analisis de encuestas de voz en telugu: conversion de respuestas habladas a texto para procesamiento posterior en pipelines de analitica, usando los conjuntos IndicVoices y Vaani como referencia de dominio.
- Investigacion en ASR de bajos recursos: como checkpoint intermedio, sirve para estudiar la evolucion del entrenamiento y comparar estrategias de ajuste fino sobre Whisper en telugu.
- Prototipado de asistentes de voz en telugu: integracion en aplicaciones de dictado o comandos de voz donde se requiera transcripcion local sin depender de APIs externas.
- Evaluacion comparativa de modelos ASR: uso como linea base para medir WER en FLEURS e IndicVoices frente a otros modelos ajustados al telugu.

## Benchmarks y rendimiento

| Conjunto de evaluacion | WER (%) |
|---|---|
| FLEURS te test (471 clips) | 24,42 |
| IndicVoices te valid (500 clips) | 28,21 |

El autor indica que el modelo final `yeshh008/yulabs-telugu-stt` obtiene FLEURS WER 21,62 e IndicVoices WER 27,91, mejores que este checkpoint v14. No se han publicado en la informacion disponible resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) ni comparaciones directas con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,2 GB de pesos, mas memoria de activaciones; en fp16/bf16 alrededor de 1,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM en fp16, como RTX 3060, RTX 4060 o superiores; A100, H100 o L4 para despliegue en servidor con mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en fp16; con cuantizacion int8 podria ejecutarse en GPUs de 4 GB.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), faster-whisper, whisper.cpp, vLLM no aplica directamente (es un modelo ASR), y servidores de inferencia basados en transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS te | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuLabs Telugu STT v14 (este) | 808,9 M | no disponible | 24,42 | MIT | Hugging Face |
| YuLabs Telugu STT (final) | no disponible | no disponible | 21,62 | MIT | Hugging Face |
| openai/whisper-large-v3-turbo (base) | ~809 M | no disponible | no disponible | MIT | Hugging Face |
| openai/whisper-large-v3 | ~1,55 B | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de WER en telugu para los modelos base de OpenAI ni de otros modelos ajustados al telugu.

## Limitaciones y advertencias

- Es un checkpoint intermedio de entrenamiento: el autor recomienda explicitamente usar `yeshh008/yulabs-telugu-stt` para produccion.
- El modelo esta especializado unicamente en telugu; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o habla no telugu.
- No se documentan sesgos especificos, pero el ajuste se realizo sobre datasets de la India (IndicVoices, Vaani, RESPIN), lo que puede introducir sesgos de dominio y acento.
- La licencia MIT permite uso comercial, pero se recomienda verificar los terminos de los datasets de entrenamiento subyacentes.
- No se proporcionan detalles sobre cuantizacion, latencia ni requisitos exactos de despliegue, lo que limita la planificacion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v14
- Modelo final recomendado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
