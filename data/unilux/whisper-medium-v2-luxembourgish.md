# unilux/whisper-medium-v2-luxembourgish

## Resumen

Whisper medium v2 luxembourgish es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el proyecto LuxASR de la Universidad de Luxemburgo, publicado bajo el identificador `unilux/whisper-medium-v2-luxembourgish`. Se trata de un ajuste fino del modelo `openai/whisper-medium` (769M parametros) especializado en la transcripcion del luxemburgues, una lengua germánica occidental de bajos recursos computacionales y con escasa cobertura en los sistemas ASR multilingues genericos.

El modelo es la segunda version de la familia, sucesor de `unilux/whisper-medium-v1-luxembourgish`, y se ha entrenado sobre la version depurada del corpus LuxASR (clean_v2). Su relevancia radica en que cubre una lengua con muy pocos recursos publicos de reconocimiento de voz, y lo hace partiendo de una arquitectura encoder-decoder transformer ampliamente validada y con un WER del 15,47 % sobre el conjunto de validacion de LuxASR.

La ficha se basa en la model card publicada y en los metadatos de Hugging Face. No se han publicado resultados de benchmarks estandar (MLU, Common Voice, FLEURS) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.857.920 (~769M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper medium procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la model card (formato safetensors) |
| Idiomas soportados | Luxemburgues (lb) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder con 769M parametros disenado originalmente por OpenAI para ASR multilingue y traduccion de voz. El ajuste fino conserva la arquitectura completa y adapta los pesos al luxemburgues mediante entrenamiento supervisado sobre el corpus LuxASR.

Segun la model card, el entrenamiento se realizo durante 10 epocas con un tamano de batch efectivo de 640, sin SpecAugment y sin context prompts, seleccionando el mejor checkpoint en funcion del WER de validacion. El conjunto de datos utilizado es la version depurada del corpus LuxASR (clean_v2). La model card no detalla el numero total de horas del corpus de entrenamiento ni la composicion exacta del dataset, aunque si indica que el conjunto de validacion consta de 1.865 clips (9,1 horas). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

Una innovacion destacable respecto a la version anterior es la convencion de salida: el modelo fue entrenado separando el apostrofo de la palabra siguiente (`d' Leit`, `D' Kanner`), por lo que la model card recomienda unir el apostrofo tras la decodificacion mediante una expresion regular para obtener la ortografia habitual (`d'Leit`).

## Capacidades

- Transcripcion de voz a texto en luxemburgues.
- Reconocimiento automatico del habla sobre ventanas de audio de hasta 30 segundos (limitacion heredada de Whisper medium).
- Decodificacion greedy (la evaluacion publicada usa greedy decoding).
- Soporte de la tarea `transcribe` mediante el pipeline `automatic-speech-recognition` de Transformers.
- Capacidad multilingue limitada: el ajuste fino esta orientado exclusivamente al luxemburgues.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla del ASR.
- No se documenta modo thinking ni capacidades de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y actas en luxemburgues: el modelo puede convertir grabaciones de audio de hasta 30 segundos por segmento en texto, adecuado para documentar sesiones administrativas o institucionales en Luxemburgo.
- Subtitulado automatico de contenido audiovisual en luxemburgues: integrable en pipelines de postproduccion para generar subtitulos en una lengua con escasa cobertura comercial.
- Atencion al cliente en luxemburgues: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento, aprovechando que el modelo esta especializado en la lengua local.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones para anotacion y estudio del luxemburgues hablado, dado el bajo numero de sistemas ASR disponibles para esta lengua.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos donde el luxemburgues es la lengua vehicular.
- Digitalizacion de archivos orales: transcripcion de entrevistas, testimonios o archivos historicos en luxemburgues para su indexacion y busqueda.
- Prototipado de asistentes de voz locales: al ser un modelo de 769M parametros, puede desplegarse en infraestructura moderada para experimentacion con ASR en luxemburgues.

## Benchmarks y rendimiento

| Conjunto de prueba | WER % (greedy, normalizado, menor es mejor) |
|---|---|
| LuxASR validation set (1.865 clips, 9,1 h) | 15,47 |

No se han publicado resultados de benchmarks estandar (Common Voice, FLEURS, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3 GB solo para pesos, mas memoria para activaciones y buffers de audio.
- En fp16/bf16: aproximadamente 1,6 GB para pesos, con overhead adicional.
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y superiores, con margen amplio.
- GPU recomendadas para produccion: A100, H100, L4 o T4 para despliegues por lotes; tambien valido en GPUs de consumo para uso individual.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers, vLLM (soporte ASR limitado), TGI, llama.cpp (soporte Whisper limitado) y Ollama (soporte Whisper limitado). La via mas directa es Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | WER luxemburgues |
|---|---|---|---|---|---|
| unilux/whisper-medium-v2-luxembourgish | ~769M | ventanas de 30 s | lb | openmdw-1.1 | 15,47 % (LuxASR val) |
| unilux/whisper-medium-v1-luxembourgish | ~769M | ventanas de 30 s | lb | no disponible | no disponible |
| openai/whisper-medium | ~769M | ventanas de 30 s | multilingue (99 idiomas) | MIT (modelo original) | no disponible para lb |
| openai/whisper-large-v3 | ~1.550M | ventanas de 30 s | multilingue | MIT (modelo original) | no disponible para lb |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de WER para luxemburgues en los modelos base de OpenAI ni en alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en luxemburgues: no debe esperarse un rendimiento aceptable en otras lenguas sin un nuevo ajuste fino.
- Ventana de audio limitada a 30 segundos por segmento, limitacion heredada de Whisper medium; requiere segmentacion previa para audios largos.
- Convencion de salida con apostrofo separado: es necesario aplicar la funcion `glue_dprime` para obtener la ortografia habitual, de lo contrario el texto decodificado presentara espacios no deseados.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios o habla solapada, comportamiento tipico de los modelos Whisper.
- Sesgos desconocidos: la model card no documenta analisis de sesgos por genero, edad, acento o procedencia de los hablantes.
- Licencia openmdw-1.1: debe revisarse su compatibilidad con el uso comercial previsto antes de desplegar en produccion.
- El modelo se entreno sin SpecAugment ni context prompts, lo que puede reducir su robustez ante variaciones acusticas no representadas en el corpus LuxASR.
- El numero de descargas (28) y likes (0) sugiere una adopcion muy limitada; no hay evidencia de validacion independiente fuera del conjunto de validacion del autor.
- No se dispone de informacion sobre el rendimiento en dominios distintos al corpus de validacion (llamadas telefonicas, audio con ruido ambiental, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unilux/whisper-medium-v2-luxembourgish
- Version anterior (v1): https://huggingface.co/unilux/whisper-medium-v1-luxembourgish
- Modelo base: https://huggingface.co/openai/whisper-medium
- Proyecto LuxASR, Universidad de Luxemburgo: https://luxasr.uni.lu/
