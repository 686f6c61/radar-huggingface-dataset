# rakshya34/whisper-small-nl-aug27

## Resumen

Whisper Small NL Aug27 es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-small, publicado por el usuario rakshya34 en Hugging Face. El modelo parte de la arquitectura encoder-decoder transformer de Whisper y se ha entrenado especificamente para transcribir audio en neerlandes (nl), usando un dataset combinado de Common Voice, STC Aug 27 y datos sinteticos de Speechgen.

El modelo cuenta con 241.734.912 parametros (aproximadamente 242 millones), lo que lo situa en la gama pequena de la familia Whisper. Su repo ocupa 1.0 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Esta pensado para tareas de transcripcion de voz a texto en neerlandes, no para generacion de texto general ni para razonamiento.

La relevancia de este modelo es limitada pero concreta: ofrece una alternativa ligera y de bajo coste computacional para ASR en neerlandes, con un WER declarado de 1.3962 sobre el conjunto de evaluacion. No obstante, el modelo tiene solo 18 descargas y 0 likes en el momento de la consulta, y la model card esta generada automaticamente por el Trainer sin documentacion adicional sobre usos previstos o limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (estandar Whisper) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de openai/whisper-small, que emplea una arquitectura transformer encoder-decoder disenada para ASR. El encoder procesa espectrogramas mel de audio y el decoder genera tokens de texto de forma autoregresiva. Whisper-small tiene aproximadamente 242 millones de parametros y trabaja con ventanas de audio de 30 segundos.

El entrenamiento se realizo con los siguientes hiperparametros: learning rate de 3e-05, batch size de entrenamiento de 8 con acumulacion de gradientes de 4 pasos (batch efectivo de 32), optimizador Adam (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal con 150 pasos de warmup, 3000 pasos totales y precision mixta nativa (Native AMP). Se uso semilla 42. El dataset de entrenamiento es procit006/STT_TTS_MozillaAndSTC_VoiceTextData_August27 (config nld), que combina Common Voice, STC Aug 27 y datos sinteticos de Speechgen. No se especifica el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO (no aplicable en ASR). Framework: Transformers 4.42.3, PyTorch 2.3.1+cu121, Datasets 2.20.0, Tokenizers 0.19.1.

## Capacidades

- Transcripcion de voz a texto (ASR) en neerlandes.
- Procesamiento de audio en ventanas de hasta 30 segundos (limitacion estandar de Whisper).
- Generacion de transcripciones con puntuacion y mayusculas segun el formato aprendido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio generativo ni otras modalidades mas alla de ASR.
- Capacidad multilingue limitada al neerlandes (el fine-tuning puede degradar el rendimiento en otros idiomas respecto al modelo base).
- No dispone de modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Transcripcion de reuniones en neerlandes: el modelo puede convertir grabaciones de audio de hasta 30 segundos por segmento en texto, adecuado para actas y notas de reunion en entornos neerlandofonos.
- Subtitulado automatico de videos: integracion en pipelines de generacion de subtitulos para contenido en neerlandes, con bajo coste computacional gracias a sus 242 millones de parametros.
- Atencion al cliente basada en voz: transcripcion de llamadas o mensajes de voz en neerlandes para su posterior analisis o enrutamiento, usando el modelo como componente ASR dentro de un pipeline mayor.
- Analisis de encuestas y entrevistas: conversion de grabaciones de investigacion cualitativa en neerlandes a texto para analisis posterior, con la ventaja de que el modelo cabe en hardware modesto.
- Accesibilidad: generacion de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en contenido en neerlandes.
- Procesamiento por lotes de archivos de audio: al ser un modelo pequeno, permite transcribir grandes volumenes de audio en neerlandes con coste reducido en GPU consumer o incluso CPU con las herramientas adecuadas.
- Preprocesamiento para pipelines de NLP: transcripcion de audio neerlandes como paso previo a tareas de analisis de sentimiento, extraccion de entidades o resumen.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| WER | Common Voice + STC Aug 27 + Speechgen (config nld) | 1.3962 |
| Loss (evaluacion) | Conjunto de evaluacion del autor | 0.0202 |

Evolucion del entrenamiento (segun la model card):

| Step | Validation loss | WER |
|---|---|---|
| 500 | 0.0897 | 6.6898 |
| 1000 | 0.0480 | 3.4328 |
| 1500 | 0.0339 | 2.2033 |
| 2000 | 0.0269 | 2.2453 |
| 2500 | 0.0216 | 1.4842 |
| 3000 | 0.0202 | 1.3962 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El valor de WER de 1.3962 es inusualmente bajo para ASR en neerlandes (los modelos Whisper small suelen tener WER en el rango de dos digitos en Common Voice), lo que sugiere que puede estar calculado sobre un conjunto de evaluacion muy especifico o con una metrica distinta a la convencional; conviene tratarlo con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0.5-1 GB, dado que el modelo tiene 242 millones de parametros.
- VRAM estimada en fp32: aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en GPU de gama baja e incluso en CPU para uso no interactivo.
- Cabe holgadamente en GPU consumer, incluidas las de 4 GB o menos.
- Opciones de despliegue: Transformers (pipeline de automatic-speech-recognition), vLLM no aplica directamente a ASR, llama.cpp no soporta Whisper de forma nativa, faster-whisper (compatible con pesos Whisper), WhisperX, TGI no soporta ASR de forma estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en tiempo real o mas rapida en GPU consumer, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rakshya34/whisper-small-nl-aug27 | 242 M | 30 s audio | nl | Apache 2.0 | Hugging Face (18 descargas) |
| openai/whisper-small | 242 M | 30 s audio | multilingue (99 idiomas) | Apache 2.0 | Hugging Face (muy popular) |
| openai/whisper-base | 74 M | 30 s audio | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s audio | multilingue | Apache 2.0 | Hugging Face |

El modelo se compara con el base del que parte (whisper-small), que es multilingue y esta ampliamente validado, y con variantes de mayor y menor tamano de la misma familia. El fine-tuning especializa el modelo en neerlandes a costa de posible degradacion en otros idiomas. No hay datos de benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- La model card esta generada automaticamente y carece de secciones de usos previstos, limitaciones y descripcion del dataset; la documentacion es practicamente inexistente.
- El WER declarado (1.3962) no esta verificado y es sospechosamente bajo para ASR en neerlandes; puede reflejar un conjunto de evaluacion no representativo o un calculo distinto al estandar. No debe tomarse como garantia de calidad en produccion.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto que no corresponde al audio, especialmente en segmentos con ruido, silencios o audio no neerlandes.
- Limitacion de contexto: ventanas de 30 segundos; audios mas largos requieren segmentacion y pueden perder coherencia entre segmentos.
- El fine-tuning en un solo idioma puede degradar el rendimiento en otros idiomas respecto al modelo base multilingue.
- Sesgos: no documentados; al entrenar con Common Voice y datos sinteticos, puede heredar sesgos de esos corpus (acentos, demografia, calidad de transcripcion).
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales conocidas.
- Para produccion, se recomienda validar el WER en un conjunto propio representativo del dominio antes de desplegar, dado el escaso historial de uso (18 descargas, 0 likes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rakshya34/whisper-small-nl-aug27
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/procit006/STT_TTS_MozillaAndSTC_VoiceTextData_August27
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- faster-whisper (implementacion optimizada): https://github.com/SYSTRAN/faster-whisper
