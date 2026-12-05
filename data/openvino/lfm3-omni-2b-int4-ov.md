# OpenVINO/LFM3-Omni-2B-int4-ov

## Resumen

LFM3-Omni-2B-int4-ov es la conversion al formato OpenVINO IR del modelo multimodal LiquidAI/LFM3-Omni-2B, realizada por el equipo de OpenVINO. Se trata de un modelo any-to-any que acepta texto, imagenes, video y audio como entrada, y produce texto, habla o una mezcla intercalada de ambos. La cuantizacion INT4 del backbone de lenguaje reduce el peso del repositorio a unos 2 GB, lo que facilita su despliegue en hardware de consumo e infraestructura x86 sin GPU dedicada.

El modelo original lo desarrolla LiquidAI y pertenece a la familia LFM3. No es un modelo de razonamiento: prioriza la generacion directa y la multimodalidad sobre cadenas de pensamiento explicitas. Esta version concreta esta pensada para inferencia con OpenVINO GenAI en CPU, con pesos del modelo de lenguaje comprimidos a INT4 asimetrico mediante NNCF.

Su relevancia actual radica en que permite ejecutar un modelo omni (texto, vision, audio y sintesis de voz) en equipos sin acelerador grafico, manteniendo el pipeline completo de un modelo any-to-any. Es una opcion practica para prototipado local, asistentes de voz y procesamiento de audio en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (familia LFM3); pesos convertidos a OpenVINO IR |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico (INT4_ASYM, ratio 1.0, group_size 64) para el modelo de lenguaje; INT8 por defecto para embeddings de texto, vision y audio/habla. Compresion solo de pesos, no de activaciones |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | OpenVINO IR (repo con safetensors y custom_code; libreria openvino) |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B es un modelo multimodal de tipo any-to-any que integra submodelos de texto, vision y audio/habla, y un modulo de sintesis de voz (talker). Esta version no reentrena ni modifica la arquitectura: aplica compresion de pesos sobre el modelo de lenguaje con `nncf.compress_weights` a traves de Optimum Intel, en modo INT4 asimetrico con grupo de 64 y ratio 1.0. Los submodelos de vision y audio, asi como los embeddings de texto, quedan en INT8 por defecto.

La conversion se realizo desde la revision fijada `21d75123f86c1f7ffb4bef1ea202710c4e7ebe67` del modelo original, con Optimum Intel revision `7995031`, NNCF revision `0d605e5` y Transformers 5.20.0. Se conservan los assets `audio_tokenizer/` del modelo original por compatibilidad con el processor de Hugging Face, aunque la inferencia GenAI usa los componentes OpenVINO IR. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto a partir de prompts e historial de conversacion multi-turno.
- Comprension de imagenes (pipeline image-text-to-text segun la tarea de exportacion).
- Comprension de video, conservando la configuracion de video del modelo original.
- Reconocimiento automatico del habla (ASR) sobre audio de entrada mono float32 a 16 kHz.
- Sintesis de voz (TTS) con salida de audio a 24 kHz, incluyendo seleccion de voz por prompt.
- Salida intercalada de texto y habla, o solo habla, mediante `SpeechOutputMode`.
- Entrada any-to-any: combinacion de texto, imagenes, video y audio en una misma peticion.
- Modelo no orientado a razonamiento: no expone modo thinking ni etiquetas think.

## Casos de uso

- Asistente de voz local: el modelo acepta audio a 16 kHz y devuelve habla a 24 kHz, por lo que puede construir un bucle conversacional completo por voz en un solo modelo, sin necesidad de GPU dedicada gracias a la cuantizacion INT4.
- Transcripcion de audio (ASR): se le pasa un tensor de audio mono a 16 kHz con el marcador de audio en el prompt y un system prompt de tipo "Perform ASR in English", devolviendo la transcripcion como texto.
- Generacion de locuciones (TTS): con `speak=True` y `speech_only=True` produce una forma de onda de 24 kHz adecuada para narracion, avisos o interfaces de voz; los parametros de temperatura y penalizacion de repeticion del talker permiten controlar la naturalidad.
- Descripcion de imagenes y video: al soportar entrada visual, puede emplearse para alt-text automatico, moderacion de contenido o resumen de fotogramas en pipelines de accesibilidad.
- Procesamiento en el borde y en CPU: al pesar unos 2 GB y ejecutarse con OpenVINO GenAI en CPU, encaja en equipos de escritorio, portatiles y servidores sin GPU para tareas de clasificacion, resumen o interaccion multimodal.
- Prototipado rapido de aplicaciones any-to-any: el pipeline `OmniPipeline` permite experimentar con entradas y salidas combinadas de texto, imagen y audio en entornos Python 3.12 sin infraestructura especializada.
- Atencion al cliente multimodal: puede recibir mensajes de texto y notas de voz, y responder en texto o en habla, manteniendo historial de conversacion mediante `ChatHistory`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2.0 GB; al ser inferencia en CPU con OpenVINO, no requiere VRAM dedicada. En GPU, el espacio necesario seria del orden del peso del modelo mas overhead de runtime (no disponible con precision).
- GPU recomendadas: no disponible en la informacion proporcionada; el ejemplo oficial se ejecuta en `"CPU"` con `OmniPipeline`.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de memoria, aunque no se documenta un caso GPU verificado.
- Opciones de despliegue: OpenVINO GenAI (`genai.OmniPipeline`), OpenVINO runtime, OpenVINO Tokenizers. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Stack probado: Python 3.12, OpenVINO 2027.0.0.dev20261119, OpenVINO Tokenizers 2027.0.0.0.dev20261119, OpenVINO GenAI 2027.0.0.0.dev20261119, huggingface-hub 1.33.0, numpy 2.5.4.
- Requisito especifico: la generacion de habla exige `ATTENTION_BACKEND="SDPA"`; no se soporta paged attention en los ejemplos de voz de LFM3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni-2B-int4-ov | 2B | no disponible | Texto, imagen, video, audio, habla | lfm1.0 | OpenVINO IR INT4/INT8 |
| LiquidAI/LFM3-Omni-2B | 2B | no disponible | Texto, imagen, video, audio, habla | lfm1.0 | safetensors (original) |
| Alternativas omni de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no orientado a razonamiento: no incluye modo thinking ni cadenas de razonamiento explicitas; para tareas que requieran razonamiento complejo puede ser insuficiente.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de conocimiento factual o transcripcion con ruido.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; se recomienda evaluar el modelo base antes de uso en produccion.
- Idiomas: no se especifica la lista de idiomas soportados; los ejemplos de la model card usan ingles ("Perform ASR in English", "American English"), por lo que el soporte multilingue no esta garantizado.
- Restricciones de licencia: licencia lfm1.0 (other); es necesario revisar los terminos antes de uso comercial. La licencia del modelo original se incluye en el repositorio.
- Requisitos de audio: la entrada debe ser mono float32 a 16 kHz; cualquier otro formato debe remuestrearse y convertirse previamente.
- Dependencia de versiones nightly: el stack probado usa builds de desarrollo de OpenVINO 2027.0.0; la compatibilidad con versiones estables puede variar.
- Generacion de habla limitada: requiere `ATTENTION_BACKEND="SDPA"` y no soporta paged attention en los ejemplos de voz.
- Historial de conversacion: es necesario crear un `ChatHistory` nuevo por peticion independiente para evitar contaminacion de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/LFM3-Omni-2B-int4-ov
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Revision del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B/tree/21d75123f86c1f7ffb4bef1ea202710c4e7ebe67
- Licencia: https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/21d75123f86c1f7ffb4bef1ea202710c4e7ebe67/LICENSE
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de compresion de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- NNCF: https://github.com/openvinotoolkit/nncf
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Optimum Intel (commit): https://github.com/huggingface/optimum-intel/commit/7995031fbf29285441ec7c222ef9afa80aaedbb2
- NNCF (commit): https://github.com/openvinotoolkit/nncf/commit/0d605e5da7eb735aff96a14a3a771d84d90f88f8
