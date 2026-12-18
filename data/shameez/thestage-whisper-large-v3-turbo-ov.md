# shameez/thestage-whisper-large-v3-turbo-ov

## Resumen

`shameez/thestage-whisper-large-v3-turbo-ov` es una conversión no oficial a OpenVINO IR en precisión FP16 del modelo de reconocimiento automático del habla `TheStageAI/thewhisper-large-v3-turbo`, un ajuste fino de Whisper large-v3-turbo de OpenAI realizado por TheStage AI. El repositorio lo mantiene el usuario `shameez` y está pensado como artefacto de inferencia local para la aplicación de escritorio Scrybe (Windows), que ejecuta el modelo en GPU o CPU mediante OpenVINO sin enviar audio a servidores externos.

El interés práctico del paquete es que ofrece un formato listo para producción en hardware Intel y CPU de escritorio: encoder y decoder separados en OpenVINO IR, decoder con estado (stateful), tokenizador y detokenizador también convertidos a OpenVINO, y configuración compatible con `WhisperPipeline` de OpenVINO GenAI. El repositorio ocupa 1,6 GB y declara soporte para 39 idiomas, con licencia CC BY 4.0.

Conviene subrayar que no es una versión oficial de TheStage AI ni de OpenAI: los archivos han sido modificados respecto al checkpoint original (conversión de formato y edición de `suppress_tokens`), y el autor lo advierte explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), decoder con estado en la conversion OpenVINO |
| Parametros totales | No disponible en la informacion proporcionada (el repo pesa 1,6 GB en FP16; el encoder en FP16 ocupa 1.273.938.026 bytes y el decoder 343.818.396 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper, segun la arquitectura base) |
| Tipos de cuantizacion | FP16 (pesos en OpenVINO IR); no se aplico cuantizacion, poda ni reentrenamiento |
| Idiomas soportados | 39: en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh |
| Licencia | CC BY 4.0 (checkpoint base de OpenAI Whisper large-v3-turbo: MIT) |
| Formato de pesos | OpenVINO IR (`openvino_encoder_model.xml/.bin`, `openvino_decoder_model.xml/.bin`) mas tokenizador/detokenizador OpenVINO y ficheros de configuracion de Hugging Face |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo, la variante reducida de Whisper large-v3 de OpenAI: un transformer encoder-decoder para reconocimiento automático del habla que procesa espectrogramas Mel de 30 segundos y genera transcripciones token a token. La variante turbo recorta el numero de capas del decoder respecto a large-v3, lo que reduce el coste de inferencia manteniendo el encoder completo. El ajuste fino lo realizo TheStage AI sobre el checkpoint de OpenAI; la model card del repositorio no detalla el dataset, el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, por lo que esos datos no estan disponibles.

La innovacion tecnica de este repositorio no esta en el entrenamiento, sino en el empaquetado: la conversion se hizo con `optimum-cli export openvino --task automatic-speech-recognition-with-past --weight-format fp16` usando optimum-intel 1.27.0, optimum 2.1.0, transformers 4.55.4, torch 2.8.0+cpu, OpenVINO 2026.0.0 y openvino-tokenizers 2026.0.0.0 sobre Python 3.12, cargando el checkpoint sin codigo remoto. El decoder resultante es stateful, lo que evita recalcular el historial de atencion en cada paso de decodificacion. Ademas, se edito `generation_config.json` para sustituir la lista vacia de `suppress_tokens` por la lista de 88 entradas de OpenAI Whisper large-v3-turbo, mapeada por texto de token (no por indice) porque TheStage AI reasigno 582 piezas del vocabulario; se verifico que ninguno de los 88 tokens coincide con piezas reasignadas. No se incluyeron los ficheros del SDK de pago de TheStage AI (`free/`, `subscription/`, `models/`) ni el `model.safetensors` original.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 39 idiomas, incluidos espanol, ingles, aleman, frances, italiano, portugues, ruso, chino, japones, coreano, arabe, hindi y turco.
- Transcripcion de audio de hasta 30 segundos por ventana, con encadenamiento de ventanas para audio mas largo mediante la pipeline estandar de Whisper.
- Deteccion de idioma y transcripcion multilingue dentro de la misma arquitectura Whisper.
- Inferencia local en GPU o CPU mediante OpenVINO, sin dependencia de servicios en la nube.
- Compatibilidad con `WhisperPipeline` de OpenVINO GenAI (verificado con OpenVINO GenAI 2026.5.1) y con el motor propio de Scrybe (OpenVINO 2026.4.1 antes de la edicion de `suppress_tokens`).
- No se declaran capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en escritorio: la aplicacion Scrybe descarga el repositorio a un commit fijo, verifica tamano y SHA-256 de cada fichero y ejecuta el modelo en local, de modo que el audio no sale del equipo. Es el caso de uso para el que se creo el paquete.
- Subtitulado y transcripcion de contenido audiovisual en multiples idiomas: con 39 idiomas soportados y deteccion de idioma integrada, se puede procesar material en espanol, ingles, frances o aleman con el mismo binario.
- Dictado por voz en aplicaciones ofimaticas: el modelo se integra como backend de ASR en un cliente de escritorio y transcribe en tiempo casi real en GPU Intel o CPU moderna.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones archivadas para generar texto buscable, aprovechando la ejecucion local y la ausencia de coste por minuto.
- Accesibilidad: generacion de subtitulos en directo o diferidos para personas con discapacidad auditiva en entornos sin conexion a internet.
- Cumplimiento y privacidad en sectores regulados: transcripcion de llamadas o consultas en sanidad, legal o banca donde no se permite enviar audio a terceros; el procesamiento local con OpenVINO encaja con requisitos de residencia de datos.
- Prototipado rapido de pipelines ASR con OpenVINO GenAI: al seguir el layout estandar de Optimum Intel, se carga directamente con `WhisperPipeline` sin reescribir el codigo de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, comparativas con Whisper large-v3-turbo original ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: los pesos en FP16 suman aproximadamente 1,62 GB (encoder 1.274 MB + decoder 344 MB); con buffers de activacion y el tokenizador, el pico de memoria en GPU ronda los 2-3 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: GPU integradas o dedicadas de Intel con soporte OpenVINO (iGPU Iris Xe, Arc A-series, Arc B-series) y GPUs NVIDIA mediante el plugin CUDA de OpenVINO; el modelo tambien corre en CPU.
- Cabe en GPU de consumo: si, por el tamano del checkpoint en FP16 es viable en GPUs de consumo con 4 GB o mas de VRAM; no se especifican modelos concretos en la documentacion.
- Opciones de despliegue: OpenVINO GenAI (`WhisperPipeline`), motor propio de Scrybe, y cualquier runtime que cargue OpenVINO IR; no se distribuye en GGUF ni safetensors, por lo que llama.cpp u Ollama no son aplicables directamente a estos ficheros.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| shameez/thestage-whisper-large-v3-turbo-ov | No disponible (1,6 GB en FP16) | Ventanas de 30 s | 39 | CC BY 4.0 | OpenVINO IR |
| TheStageAI/thewhisper-large-v3-turbo (base) | No disponible | Ventanas de 30 s | 39 | CC BY 4.0 | safetensors (Transformers) |
| openai/whisper-large-v3-turbo | 809 M (dato de la arquitectura original) | Ventanas de 30 s | ~99 | MIT | safetensors |
| openai/whisper-large-v3 | 1.550 M (dato de la arquitectura original) | Ventanas de 30 s | ~99 | MIT | safetensors |

La comparativa se limita a los datos disponibles: el paquete de `shameez` es funcionalmente equivalente al checkpoint de TheStage AI, pero en formato OpenVINO FP16 y con la lista de `suppress_tokens` restaurada desde OpenAI. Frente a `openai/whisper-large-v3-turbo`, el ajuste fino de TheStage AI puede alterar el comportamiento en determinados idiomas o dominios, pero no se han publicado metricas que permitan cuantificar la diferencia.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por TheStage AI ni por OpenAI, y ninguno de los dos ha revisado los ficheros.
- Los archivos han sido modificados respecto al checkpoint original: conversion a OpenVINO IR FP16 y edicion de `generation_config.json` (`suppress_tokens`). Cualquier diferencia de comportamiento frente al modelo base debe atribuirse a estos cambios o al ajuste fino de TheStage AI.
- No se han publicado benchmarks; no hay evidencia cuantitativa de calidad (WER) frente a Whisper large-v3-turbo original.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios largos o musica, mitigado parcialmente por la lista de `suppress_tokens` restaurada, pero no eliminado.
- Sesgos de idioma y dominio heredados del checkpoint base y del ajuste fino de TheStage AI; no se documenta la composicion del dataset de ajuste.
- Licencia CC BY 4.0: permite uso comercial con atribucion; el componente base de OpenAI es MIT, por lo que deben conservarse ambas atribuciones.
- El paquete no incluye los ficheros del SDK de pago de TheStage AI; funciones asociadas a ese SDK no estan disponibles aqui.
- Dependencia de versiones concretas de OpenVINO y OpenVINO GenAI para el correcto funcionamiento del decoder stateful y del tokenizador convertido.
- No es un modelo de proposito general: no genera texto libre, no hace tool calling ni razonamiento; solo transcribe audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shameez/thestage-whisper-large-v3-turbo-ov
- Checkpoint base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Perfil del autor del checkpoint base: https://huggingface.co/TheStageAI
- Whisper large-v3-turbo de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
