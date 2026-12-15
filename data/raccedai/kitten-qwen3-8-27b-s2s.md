# RaccedAI/kitten-qwen3.8-27b-s2s

## Resumen

Kitten + Qwen3.8-27B speech-to-speech es un pipeline de asistente de voz local publicado por RaccedAI. No es un modelo extremo a extremo de audio a audio, sino una cadena de modelos existentes: Kitten ASR Small Enhanced (780M parametros) transcribe el habla y anota su prosodia, Qwen3.8-27B (en cuantizacion Q3_K_M GGUF de bartowski, servido con llama.cpp) genera la respuesta textual, y KittenTTS 2 (1,7B, con decodificador de audio de Chatterbox Turbo) la sintetiza con emocion. Se incluye KittenTTS 2 nano como voz rapida de respaldo.

El pipeline incorpora ademas Inworld Voice Isolator para limpiar ruido de fondo del microfono, y Smart Turn v3 junto con Silero VAD para detectar el fin del turno de habla. El repositorio contiene todos los pesos (unos 17,4 GB) y el codigo que los encadena, con soporte para Apple Silicon (32 GB de memoria) y Linux con GPU NVIDIA (24 GB o mas).

El proyecto es relevante porque demuestra un caso de uso completo de voz conversacional en local, con deteccion emocional en la entrada y salida expresiva, gestion de conversaciones largas mediante resumen de turnos antiguos y ejecucion offline. Es un proyecto comunitario no oficial, no afiliado a KittenML, Stellon Labs, Alibaba/Qwen, bartowski, Inworld, Resemble AI ni Daily.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en cascada (ASR + LLM + TTS), no un modelo unico |
| Parametros totales | 27.320.697.856 (metadatos del Hub, pesos completos del LLM) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M (GGUF del LLM); imatrix; ONNX y safetensors en el repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | Mixta: Apache-2.0 y Stellon Labs Community (mixed-apache-2.0-and-stellon-labs-community) |
| Formato de pesos | GGUF, ONNX, safetensors |

## Arquitectura y entrenamiento

El sistema es una cascada de cuatro etapas. La entrada de audio pasa primero por Inworld Voice Isolator para eliminar ruido de fondo, y Silero VAD mas Smart Turn v3 determinan cuando el usuario ha terminado de hablar. A continuacion, Kitten ASR Small Enhanced (780M parametros, Apache-2.0) transcribe el habla y marca como se ha dicho (emocion y prosodia). El texto enriquecido se envia a Qwen3.8-27B, cuantizado en Q3_K_M GGUF y servido mediante llama.cpp, que produce la respuesta. Finalmente, KittenTTS 2 (1,7B, con decodificador de audio de Chatterbox Turbo) sintetiza la respuesta con voz expresiva; KittenTTS 2 nano actua como alternativa rapida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en los modelos componentes. La innovacion tecnica del proyecto reside en la orquestacion: anotacion emocional en la transcripcion, resumen incremental de turnos antiguos (`compact()`) para conversaciones largas, interrupcion de la respuesta cuando el usuario habla encima (modo `--headphones`), y soporte de inferencia en vLLM para la voz expresiva en GPUs con compute capability 7.5 o superior.

## Capacidades

- Reconocimiento automatico del habla en ingles con marcado de emocion y prosodia (Kitten ASR Small Enhanced).
- Generacion de texto conversacional y razonamiento mediante Qwen3.8-27B.
- Sintesis de voz expresiva con emociones (feliz, tierna, severa) mediante KittenTTS 2, y voz rapida con KittenTTS 2 nano.
- Aislamiento de voz: eliminacion de ruido de fondo del microfono con Inworld Voice Isolator.
- Deteccion de fin de turno con Smart Turn v3 y Silero VAD.
- Interrupcion de la respuesta por voz del usuario (modo manos libres con auriculares).
- Gestion de conversaciones largas mediante resumen de turnos antiguos (`compact()`).
- Entrada por texto ademas de por voz (`bot.reply("texto")`).
- Ejecucion completamente local y offline tras la primera instalacion (`HF_HUB_OFFLINE=1`).
- Soporte de API de Python (`S2S`) y de linea de comandos (`run.sh`).

## Casos de uso

- Asistente de voz de escritorio en local: un desarrollador puede ejecutar `bash run.sh` en un Mac con Apple Silicon (32 GB) o en un Linux con GPU NVIDIA (24 GB) para mantener conversaciones habladas sin enviar audio a la nube, gracias a que todos los pesos residen en el repositorio y la ejecucion es offline.
- Atencion al cliente con tono adaptativo: el ASR anota la emocion del usuario y el TTS responde con voz expresiva (tierna o severa), lo que permite ajustar el registro de la respuesta en funcion de como se ha dicho la pregunta, no solo de su contenido.
- Transcripcion y respuesta en entornos ruidosos: Inworld Voice Isolator elimina musica y ruido de fondo antes del ASR, de modo que el pipeline funciona con microfonos de calidad mediocre o en espacios con ruido ambiental.
- Conversaciones multi-turno largas: la funcion `compact()` resume los turnos antiguos entre interacciones, lo que permite mantener el contexto de una sesion extensa sin desbordar la ventana del LLM.
- Prototipado de agentes de voz para investigacion: al estar compuesto por modelos independientes y con API de Python (`S2S`), se pueden sustituir componentes (por ejemplo, cambiar el LLM o la voz) para experimentar con arquitecturas de asistente conversacional.
- Evaluacion de TTS expresivo: el pipeline permite comparar KittenTTS 2 (1,7B) con KittenTTS 2 nano en latencia y calidad, y probar etiquetas emocionales como `[excited]` en la sintesis.
- Modo manos libres con interrupcion: con `bash run.sh --headphones`, el usuario puede hablar encima de la respuesta y cortarla, un requisito habitual en asistentes de voz naturales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el LLM Qwen3.8-27B en Q3_K_M GGUF requiere aproximadamente 12-14 GB de memoria, y el pipeline completo necesita unos 20 GB de disco.
- GPU recomendadas: NVIDIA con 24 GB o mas (por ejemplo RTX 3090, RTX 4090, A5000, A100, H100). La voz expresiva en vLLM requiere compute capability 7.5 o superior (RTX 20 series y posteriores; no V100) y 8,5 GB adicionales de disco, ademas de `gcc`.
- Apple Silicon: Mac con 32 GB de memoria y otras aplicaciones pesadas cerradas; llama.cpp se instala con `brew install llama.cpp`.
- Linux con NVIDIA: build `ubuntu-cuda` de llama.cpp (probado con `llama-b12110-bin-ubuntu-cuda-12.8-x64.tar.gz`), runtime CUDA 12.8 y `libgomp1`; los paquetes Python (torch 2.15 con wheels CUDA 13) requieren un driver compatible con CUDA 13.
- Opciones de despliegue: llama.cpp (llama-server) para el LLM, vLLM para la voz expresiva en GPU, y ejecucion nativa en macOS o Linux mediante `run.sh` y la API Python `S2S`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitten + Qwen3.8-27B speech-to-speech | Pipeline en cascada (ASR + LLM + TTS) | 27,3B (LLM) + 780M (ASR) + 1,7B (TTS) | No disponible | Mixta Apache-2.0 y Stellon Labs Community | Hugging Face, 205 descargas |
| Modelos speech-to-speech extremo a extremo | No disponible | No disponible | No disponible | No disponible | No disponible |
| Asistentes de voz en la nube | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay capacidades multilingues documentadas.
- Es un pipeline en cascada, no un modelo extremo a extremo: los errores del ASR se propagan al LLM y al TTS, y la latencia total es la suma de las etapas.
- Licencia mixta (Apache-2.0 y Stellon Labs Community) con enlace a NOTICE: es necesario revisar las condiciones de uso comercial de cada componente antes de desplegar en produccion.
- Proyecto comunitario no oficial, no afiliado ni respaldado por KittenML, Stellon Labs, Alibaba/Qwen, bartowski, Inworld, Resemble AI ni Daily.
- Riesgo de alucinacion propio de Qwen3.8-27B en cuantizacion Q3_K_M, que degrada la precision respecto a los pesos originales.
- No se han publicado benchmarks que permitan evaluar la calidad del pipeline de forma objetiva.
- Requisitos de hardware elevados: 32 GB en Apple Silicon o 24 GB de VRAM en NVIDIA, mas 20 GB de disco (y 8,5 GB adicionales si se usa vLLM).
- La cuantizacion Q3_K_M del LLM puede afectar a la calidad de las respuestas en tareas complejas de razonamiento.
- Dependencia de versiones concretas de llama.cpp y de drivers CUDA 13 en Linux, lo que puede complicar el despliegue en entornos gestionados.

## Enlaces

- Hugging Face: https://huggingface.co/RaccedAI/kitten-qwen3.8-27b-s2s
- Kitten ASR Small Enhanced: https://huggingface.co/KittenML/kitten-asr-small-enhanced
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Qwen3.8-27B GGUF (bartowski): https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- KittenTTS 2: https://huggingface.co/KittenML/kitten-tts-2
- KittenTTS 2 nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Chatterbox Turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Inworld Voice Isolator: https://huggingface.co/inworld/voice-isolator
- Smart Turn v3: https://huggingface.co/pipecat-ai/smart-turn-v3
- llama.cpp releases: https://github.com/ggml-org/llama.cpp/releases
- uv: https://docs.astral.sh/uv/
- NOTICE de licencia: https://huggingface.co/RaccedAI/kitten-qwen3.8-27b-s2s/blob/main/NOTICE
