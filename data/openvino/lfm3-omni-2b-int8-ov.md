# OpenVINO/LFM3-Omni-2B-int8-ov

## Resumen

LFM3-Omni-2B-int8-ov es la version cuantizada a INT8 y convertida al formato OpenVINO IR del modelo LFM3-Omni-2B desarrollado por LiquidAI. Se trata de un modelo any-to-any que acepta entradas de texto, imagen, video y audio, y produce salidas de texto, habla o texto y habla entrelazados. Esta version ha sido producida por el equipo de OpenVINO utilizando NNCF y Optimum Intel para comprimir los pesos del modelo de lenguaje a INT8 asimetrico, con el objetivo de facilitar su despliegue en hardware Intel (CPU, iGPU, NPU) mediante OpenVINO GenAI.

El modelo original LFM3-Omni-2B pertenece a la familia LFM3 (Liquid Foundation Models 3) de LiquidAI y es un modelo no razonador (non-reasoning), lo que significa que no emplea cadenas de pensamiento extendidas antes de responder. Con 2 mil millones de parametros, esta disenado para tareas multimodales en entornos con recursos limitados, manteniendo capacidades de reconocimiento automatico de habla (ASR), sintesis de voz (TTS) y comprension visual.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo multimodal completo (vision, audio y texto) en infraestructura Intel sin GPU dedicada, gracias a la compresion INT8 y al runtime OpenVINO. El repositorio ocupa 2,6 GB y la licencia es lfm1.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM3-Omni de LiquidAI; transformer multimodal con submodelos de vision y audio) |
| Parametros totales | 2 mil millones (2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 asimetrico (INT8_ASYM) con group_size -1; compresion solo de pesos (weight-only), no cuantizacion de activaciones |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | OpenVINO IR (safetensors como formato de almacenamiento en el repo) |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B es un modelo multimodal any-to-any de LiquidAI que integra submodelos especializados para texto, vision y audio dentro de un unico pipeline. Acepta texto, imagenes, video y audio como entrada, y genera texto, habla o una combinacion entrelazada de ambos. La model card no detalla la arquitectura interna del transformer ni la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO.

Esta version concreta ha sido convertida a OpenVINO IR mediante `optimum-cli export openvino` con la tarea `image-text-to-text` y compresion de pesos INT8 mediante `nncf.compress_weights`. La compresion se aplico al modelo de lenguaje con modo INT8_ASYM, ratio 1.0 y group_size -1; los embeddings de texto y los submodelos de vision y audio usan la compresion INT8 por defecto del exportador. Se trata de compresion solo de pesos, no de cuantizacion completa de activaciones. La configuracion de generacion conserva decodificacion greedy para texto y los ajustes originales de audio; los valores de muestreo inactivos (temperature=0, top_k=1) fueron eliminados para que Transformers pudiera guardar una configuracion valida.

## Capacidades

- Generacion de texto multimodal: acepta entradas de texto, imagen, video y audio y produce respuestas de texto.
- Reconocimiento automatico de habla (ASR): transcribe audio de entrada en formato mono float32 a 16 kHz.
- Sintesis de voz (TTS): genera audio de salida a 24 kHz, con opcion de salida solo habla o texto y habla entrelazados.
- Comprension visual: procesa imagenes y video como entrada (tarea image-text-to-text).
- Modelo no razonador: no emplea cadenas de pensamiento extendidas; responde directamente.
- Salida de habla configurable: parametros de temperatura (cp_temperature), penalizacion de repeticion (cp_repetition_penalty), maximo de tokens de habla (max_new_tokens) y semilla (rng_seed).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de audio en local: el modelo puede realizar ASR sobre audio mono a 16 kHz, lo que permite transcribir reuniones o notas de voz en hardware Intel sin GPU dedicada, gracias a la compresion INT8 y al runtime OpenVINO.
- Sintesis de voz para asistentes: con salida a 24 kHz y modo SPEECH_ONLY, se puede integrar en asistentes conversacionales que necesiten responder por voz, ajustando temperatura y semilla para controlar la variabilidad.
- Descripcion de imagenes y video: al aceptar entradas visuales, puede generar descripciones textuales de contenido visual para accesibilidad o indexacion automatica de medios.
- Interaccion multimodal en tiempo real: el pipeline OmniPipeline permite combinar audio, imagen y texto en una misma peticion, util para aplicaciones de asistencia donde el usuario habla y muestra una imagen.
- Despliegue en equipos de sobremesa y portatiles Intel: al ejecutarse en CPU con OpenVINO, es adecuado para aplicaciones de escritorio que requieran capacidades multimodales sin conexion a la nube.
- Prototipado de pipelines any-to-any: sirve como base para experimentar con conversaciones texto-habla entrelazadas en entornos de investigacion con recursos limitados.
- Procesamiento de video con narracion: la combinacion de entrada de video y salida de habla permite generar narraciones automaticas de clips.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,6 GB en INT8; la inferencia se puede ejecutar en CPU, por lo que no requiere VRAM dedicada si se usa el backend de CPU.
- GPU recomendadas: no se especifican en la model card; el ejemplo probado usa el dispositivo "CPU" de OpenVINO.
- Cabe en GPU de consumo: si, previsiblemente en GPUs Intel integradas y en GPUs dedicadas con al menos 3-4 GB de memoria, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: OpenVINO GenAI (OmniPipeline) con OpenVINO 2027.0.0.dev20261119, OpenVINO Tokenizers y OpenVINO GenAI de la misma version nightly; requiere Python 3.12.
- Latencia y throughput estimados: no disponible.
- Nota importante: la generacion de habla requiere `ATTENTION_BACKEND="SDPA"` con esta build de GenAI; paged attention no esta soportado para los ejemplos de habla de LFM3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni-2B-int8-ov (este) | 2B | No disponible | Any-to-any (texto, imagen, video, audio) | lfm1.0 | OpenVINO IR INT8 |
| LiquidAI/LFM3-Omni-2B | 2B | No disponible | Any-to-any (texto, imagen, video, audio) | lfm1.0 | Safetensors (original) |
| Otros modelos any-to-any de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con el modelo original sin cuantizar de LiquidAI, del que esta version deriva. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia lfm1.0: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en produccion.
- Modelo no razonador: no emplea cadenas de pensamiento, por lo que puede ser menos adecuado para tareas que requieran razonamiento complejo multi-paso.
- Cuantizacion solo de pesos: la compresion INT8 no cuantiza activaciones, por lo que la ganancia de velocidad puede ser menor que con cuantizacion completa; ademas, los pesos de respaldo y las constantes en coma flotante pueden permanecer en el modelo de lenguaje.
- Requisitos de version: los ejemplos han sido probados con builds nightly especificas de OpenVINO (2027.0.0.dev20261119); otras versiones pueden no ser compatibles.
- Restriccion de atencion: la generacion de habla requiere ATTENTION_BACKEND="SDPA" y no soporta paged attention en esta build.
- Formato de audio de entrada fijo: el audio debe ser mono float32 a 16 kHz; no se aceptan otras frecuencias o canales sin remuestreo previo.
- Idiomas soportados no documentados: no se especifica que idiomas cubre el modelo, lo que limita su evaluacion para despliegues multilingues.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos generativos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Repositorio con pocas descargas (73) y sin likes: senal de adopcion limitada, lo que puede implicar menor soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/LFM3-Omni-2B-int8-ov
- Modelo original: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia: https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/21d75123f86c1f7ffb4bef1ea202710c4e7ebe67/LICENSE
- Creador LiquidAI: https://huggingface.co/LiquidAI
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de compresion de pesos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Repositorio NNCF: https://github.com/openvinotoolkit/nncf
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Revision de Optimum Intel usada: https://github.com/huggingface/optimum-intel/commit/7995031fbf29285441ec7c222ef9afa80aaedbb2
- Revision de NNCF usada: https://github.com/openvinotoolkit/nncf/commit/0d605e5da7eb735aff96a14a3a771d84d90f88f8
