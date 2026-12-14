# RaccedAI/kitten-qwen4-35b-s2s

## Resumen

Kitten Qwen4-35B-A3B speech-to-speech es un asistente de voz local publicado por RaccedAI, un proyecto comunitario no oficial. No es un modelo end-to-end, sino un pipeline encadenado de modelos existentes que convierte voz en voz: Kitten ASR Small Enhanced transcribe el audio y anota la prosodia, Qwen4-35B-A3B (GGUF Q3_K_M de bartowski servido con llama.cpp) genera la respuesta, y KittenTTS 2 (1,7B, con decodificador de audio de Chatterbox Turbo) la sintetiza con etiquetas de emocion. Se completa con Inworld Voice Isolator para limpiar ruido de microfono, Smart Turn y Silero VAD para la deteccion de turno, y el cancelador de eco de WebRTC.

El modelo resuelve el caso de un asistente conversacional que escucha, responde en voz alta, permite interrupciones por voz (barge-in) con altavoces normales, marca las fases de la conversacion con sonidos breves y resume turnos antiguos en lugar de olvidarlos. Esta dimensionado para un Apple Silicon Mac con 32 GB de memoria ejecutando solo este pipeline, y tambien funciona en Linux con GPU NVIDIA de 24 GB o mas.

Es el sucesor de kitten-qwen3.8-27b-s2s. Las novedades son el cambio de modelo de lenguaje, la interrupcion por voz como comportamiento por defecto, los sonidos de fase y una huella de memoria menor para los modelos de voz. El repositorio ocupa 33,7 GB e incluye todos los pesos y el codigo que los encadena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline encadenado (ASR + LLM transformer MoE + TTS), no end-to-end |
| Parametros totales | 56.376.690.560 (suma de todos los pesos del repo) |
| Parametros activos | No disponible (el LLM Qwen4-35B-A3B es MoE, pero no se detalla el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q3_K_M para el LLM; ONNX y safetensors para los modelos de voz |
| Idiomas soportados | Ingles (en) |
| Licencia | Mixta: Apache 2.0 y Stellon Labs Community (mixed-apache-2.0-and-stellon-labs-community) |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El sistema es una cascada de componentes especializados, no un unico modelo entrenado de extremo a extremo. La cadena es: Inworld Voice Isolator (eliminacion de ruido de fondo del microfono) -> Silero VAD + Smart Turn (deteccion de fin de turno) -> Kitten ASR Small Enhanced (transcripcion con marcas de emocion y prosodia entre corchetes, como [excitement] o [Pause_medium]) -> Qwen4-35B-A3B en GGUF Q3_K_M servido por llama.cpp (generacion de la respuesta) -> KittenTTS 2 de 1,7B con decodificador de audio de Chatterbox Turbo (sintesis con etiquetas de emocion como [excited] o [mundane]). KittenTTS 2 nano se incluye como alternativa rapida de menor latencia.

El cancelador de eco de WebRTC permite que el asistente no se escuche a si mismo y que el usuario pueda interrumpir por voz usando altavoces normales. El sistema resume turnos antiguos en lugar de descartarlos, y el historial conserva solo la parte de la respuesta que efectivamente se emitio antes de una interrupcion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en ninguno de los componentes. El LLM base (Qwen4-35B-A3B) es un transformer con mezcla de expertos, pero la model card no detalla su configuracion interna.

## Capacidades

- Conversion voz a voz completa: transcribe la entrada de audio, genera una respuesta textual y la sintetiza en voz.
- Reconocimiento de emocion y prosodia en la entrada: el ASR anota como se dijo algo (emocion, pausas) y el LLM puede condicionar la respuesta a esa informacion.
- Sintesis con emocion controlable: la salida TTS acepta etiquetas como [excited], [mundane] o [laugh] para modular el tono.
- Interrupcion por voz (barge-in): el usuario puede hablar encima de la respuesta y el sistema la corta.
- Cancelacion de eco con WebRTC: permite usar altavoces normales sin que el asistente se realimente.
- Aislamiento de voz: elimina ruido de fondo del microfono antes del ASR.
- Deteccion de turno con Silero VAD y Smart Turn.
- Sonidos de fase breves que marcan los estados de la conversacion (ready, heard, stop, over).
- Resumen de turnos antiguos para mantener el contexto sin desbordar la ventana.
- Entrada tambien por texto, ademas de por voz.
- Despliegue en local con llama.cpp, con soporte de endpoints compatibles.

## Casos de uso

- Asistente de voz domestico en local: el pipeline completo se ejecuta en un Mac con 32 GB, sin enviar audio a la nube, lo que resulta adecuado para conversaciones privadas en el hogar.
- Atencion al cliente con voz en entornos ruidosos: el aislamiento de voz de Inworld y el VAD de Silero permiten operar con microfonos de calidad mediocre y ruido de fondo, manteniendo la transcripcion fiable.
- Interaccion manos libres en coche o cocina: la interrupcion por voz y la cancelacion de eco permiten hablar encima de la respuesta sin pulsar nada, con altavoces normales.
- Prototipado de asistentes conversacionales con emocion: las etiquetas de emocion en entrada y salida permiten construir experiencias donde el tono importa (compania, bienestar, entretenimiento).
- Evaluacion de pipelines de voz encadenados: al incluir todos los pesos y el codigo, sirve como referencia reproducible para medir latencias y calidad de cada etapa (ASR, LLM, TTS) por separado.
- Despliegue en estaciones de trabajo Linux con GPU: con una NVIDIA de 24 GB o mas se puede servir el LLM con llama.cpp y ejecutar los modelos de voz en el mismo equipo, util para demos internas o investigacion.
- Integracion en aplicaciones de escritorio con endpoints compatibles: el LLM puede exponerse mediante una API compatible y el resto del pipeline consumirse como servicio local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye medidas de latencia del propio pipeline en un M1 Pro: primera respuesta de audio 4,98 s y 4,57 s tras el fin del turno del usuario, y tiempos de ASR de 0,96 s y 0,92 s en los ejemplos mostrados. No hay datos de MMLU, HumanEval, GSM8K ni de calidad de ASR o TTS.

## Requisitos de hardware

- Memoria: dimensionado para un Apple Silicon Mac con 32 GB de RAM ejecutando solo este pipeline; en Linux, GPU NVIDIA con 24 GB o mas.
- Disco: aproximadamente 36 GB libres (el repositorio ocupa 33,7 GB).
- Software: uv y llama.cpp 1.1.1 o superior (primera version que lee Qwen4).
- GPU de consumo: no se indica soporte para GPUs de consumo de gama media; el requisito de 24 GB de VRAM en NVIDIA excluye la mayoria de tarjetas consumer salvo modelos de gama alta con 24 GB.
- Opciones de despliegue: llama.cpp para el LLM, con los modelos de voz en ONNX y safetensors; el repositorio incluye run.sh para el arranque.
- Latencia: en un M1 Pro, primera respuesta de audio en torno a 4,6-5,0 s tras el fin del turno, con ASR por debajo de 1 s en los ejemplos de la model card. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Kitten Qwen4-35B-A3B s2s | Pipeline encadenado voz-voz | 56,4B en total (repo) | No disponible | en | Mixta Apache 2.0 + Stellon Labs | Local, con barge-in y aislamiento de voz |
| kitten-qwen3.8-27b-s2s | Pipeline encadenado voz-voz | No disponible | No disponible | en | No disponible | Predecesor directo del modelo analizado |
| Modelos end-to-end de voz (p. ej. variantes speech-to-speech) | End-to-end | No disponible | No disponible | No disponible | No disponible | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas end-to-end concretas en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un proyecto comunitario no oficial, no afiliado ni respaldado por KittenML, Stellon Labs, Alibaba/Qwen, bartowski, Inworld, Resemble AI, Daily ni Suno.
- La licencia es mixta (Apache 2.0 y Stellon Labs Community); es necesario revisar el archivo NOTICE antes de cualquier uso comercial, ya que las condiciones de la parte Stellon Labs pueden restringirlo.
- Al ser un pipeline encadenado, los errores se acumulan: un fallo del ASR condiciona la respuesta del LLM y la sintesis final.
- El LLM se sirve en cuantizacion Q3_K_M, lo que implica perdida de calidad respecto a los pesos completos.
- Riesgo de alucinacion inherente al LLM generativo; no se documentan mecanismos de mitigacion especificos.
- El resumen de turnos antiguos puede perder matices de la conversacion a largo plazo.
- Los requisitos de memoria (32 GB en Mac, 24 GB de VRAM en NVIDIA) limitan su despliegue en equipos de gama media.
- No hay datos publicados de benchmarks que permitan validar la calidad del sistema frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaccedAI/kitten-qwen4-35b-s2s
- Aviso de licencia: https://huggingface.co/RaccedAI/kitten-qwen4-35b-s2s/blob/main/NOTICE
- Predecesor: https://huggingface.co/RaccedAI/kitten-qwen3.8-27b-s2s
- Kitten ASR Small Enhanced: https://huggingface.co/KittenML/kitten-asr-small-enhanced
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q3_K_M de bartowski: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- KittenTTS 2: https://huggingface.co/KittenML/kitten-tts-2
- KittenTTS 2 nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Chatterbox Turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Inworld Voice Isolator: https://huggingface.co/inworld/voice-isolator
- Smart Turn v3: https://huggingface.co/pipecat-ai/smart-turn-v3
