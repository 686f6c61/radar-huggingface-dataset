# RaccedAI/kitten-qwen3.8-27b-s2s

## Resumen

Kitten + Qwen3.8-27B speech-to-speech es un pipeline de voz a voz en local publicado por RaccedAI bajo el identificador `RaccedAI/kitten-qwen3.8-27b-s2s`. No es un modelo unico de extremo a extremo, sino una cascada de modelos existentes encadenados por codigo propio: Kitten ASR Small Enhanced transcribe y etiqueta emocionalmente el habla, Qwen3.8-27B (en cuantizacion Q3_K_M GGUF de bartowski, servido con llama.cpp) genera la respuesta textual y KittenTTS 2 la sintetiza con emocion. Se completa con un aislador de voz de Inworld, deteccion de actividad de voz Silero y Smart Turn para decidir cuando termina el turno del usuario.

El conjunto pesa unos 17,4 GB en el repositorio y agrupa pesos en safetensors, GGUF y ONNX. El modelo de lenguaje aporta 27.320.697.856 parametros totales y es el componente dominante en requisitos de memoria. El proyecto esta pensado para ejecutarse en un Mac con Apple Silicon y 32 GB de memoria unificada o en una maquina Linux con GPU NVIDIA de 24 GB o mas, con un consumo de disco cercano a 20 GB.

Su relevancia radica en ofrecer una alternativa completamente local y auditable a los asistentes de voz en la nube, incluyendo aislamiento de ruido, respuestas emocionales y compactacion de contexto mediante resumen de turnos antiguos. Es un proyecto comunitario no oficial, sin afiliacion con KittenML, Stellon Labs, Alibaba/Qwen, bartowski, Inworld, Resemble AI ni Daily.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en cascada: ASR (Kitten ASR Small Enhanced) + LLM transformer denso (Qwen3.8-27B, GGUF Q3_K_M) + TTS (KittenTTS 2, 1,7B, decoder de Chatterbox Turbo) + aislador de voz (Inworld) + VAD Silero + Smart Turn |
| Parametros totales | 27.320.697.856 (componente LLM Qwen3.8-27B); ASR 780M; TTS 1,7B |
| Parametros activos | No aplica (el LLM es denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M (GGUF) para el LLM; pesos en safetensors y ONNX para el resto de componentes; imatrix mencionado en tags |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mixta: Apache-2.0 y Stellon Labs Community (`mixed-apache-2.0-and-stellon-labs-community`), con NOTICE adicional |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El sistema es una cascada clasica de reconocimiento, razonamiento y sintesis, orquestada por codigo Python incluido en el repositorio. La entrada de audio pasa primero por Inworld Voice Isolator para eliminar ruido de fondo, despues por Silero VAD y Smart Turn para segmentar el turno, y finalmente por Kitten ASR Small Enhanced, que produce texto junto con etiquetas de como se ha dicho (emocion, prosodia). Ese texto enriquecido se envia a Qwen3.8-27B servido por llama.cpp, que genera la respuesta; el texto resultante se sintetiza con KittenTTS 2, que admite etiquetas emocionales como `[excited]` para modular la voz. Existe un modelo TTS alternativo, KittenTTS 2 nano, como respaldo rapido.

No se dispone de informacion sobre el volumen ni la composicion de los datos de entrenamiento de ninguno de los componentes, ni sobre si se aplicaron tecnicas de RLHF o DPO. El LLM se distribuye en cuantizacion Q3_K_M generada por bartowski, lo que reduce precision pero permite ejecucion en memoria de 24-32 GB. Las innovaciones destacables del pipeline son la compactacion de contexto (`bot.compact()`, que resume turnos antiguos para no perder informacion en conversaciones largas), el aislamiento de voz previo al ASR y la sintesis con control emocional. En GPUs con compute capability 7.5 o superior (RTX 20 series y posteriores, excluyendo V100) la voz expresiva puede servirse con vLLM, lo que requiere `gcc` y 8,5 GB adicionales de disco.

## Capacidades

- Reconocimiento de voz a texto con marcado de emocion y forma de hablar, no solo contenido.
- Generacion de texto y razonamiento conversacional mediante Qwen3.8-27B.
- Sintesis de voz expresiva con etiquetas emocionales (alegre, tierno, severo) en KittenTTS 2.
- Aislamiento de voz de fondo ruidoso incluso cuando el ruido supera en volumen a la voz del usuario.
- Deteccion de fin de turno con Silero VAD y Smart Turn, incluyendo interrupcion de la respuesta al hablar encima (modo `--headphones`).
- Compactacion de contexto: resumen de turnos antiguos para mantener coherencia en conversaciones largas.
- Entrada alternativa por texto tecleado, ademas de voz.
- Ejecucion totalmente local y offline tras la primera instalacion (`HF_HUB_OFFLINE=1`).
- Soporte de entrada desde fichero WAV para pruebas sin microfono.
- API Python (`s2s.S2S`) para integracion en aplicaciones propias.

## Casos de uso

- Asistente de voz personal en local: el usuario conversa por microfono y recibe respuestas habladas con entonacion emocional, sin enviar audio a la nube; adecuado para quienes priorizan privacidad y tienen un Mac con 32 GB o una GPU de 24 GB.
- Atencion al cliente en entornos con ruido: el aislador de voz de Inworld permite usar el pipeline en oficinas, call centers o espacios publicos donde el ruido de fondo degradaria un ASR convencional.
- Pruebas de concepto de interfaces conversacionales: el script `run.sh` y la API Python permiten generar turnos completos desde un WAV o desde texto, lo que facilita evaluar la latencia y calidad antes de integrar en producto.
- Investigacion en interaccion emocional: las etiquetas de emocion del ASR y del TTS permiten estudiar como la prosodia afecta a la percepcion de la respuesta, con todos los componentes inspeccionables.
- Prototipado de asistentes para personas con movilidad reducida: la entrada por voz y la interrupcion por habla encima ofrecen una interaccion natural sin teclado, siempre que el idioma sea ingles.
- Demostraciones offline en ferias o entornos aislados: al no requerir red tras la instalacion, el pipeline funciona en maquinas sin conectividad, util para demos y formacion.
- Evaluacion comparativa de TTS: la posibilidad de alternar entre KittenTTS 2 y KittenTTS 2 nano con `S2S_TTS` permite medir el compromiso entre calidad expresiva y velocidad en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: Apple Silicon con 32 GB de memoria unificada (cerrando otras aplicaciones pesadas) o GPU NVIDIA con 24 GB o mas de VRAM.
- Disco: aproximadamente 20 GB (17,4 GB de pesos mas entorno virtual y dependencias); 8,5 GB adicionales si se usa vLLM para la voz expresiva.
- GPU probadas: el autor menciona builds `ubuntu-cuda` de llama.cpp (archivo probado `llama-b12110-bin-ubuntu-cuda-12.8-x64.tar.gz`, runtime CUDA 12.8 y `libgomp1`) y vLLM en GPUs de compute capability 7.5 o superior (RTX 20 series y posteriores, no V100).
- Requisitos de software: `uv`, llama.cpp (`brew install llama.cpp` en macOS), driver compatible con CUDA 13 para los paquetes Python de Linux (torch 2.15 con wheels CUDA 13).
- Despliegue: llama.cpp como servidor del LLM (`LLAMA_SERVER` o `S2S_LLM`), vLLM opcional para el TTS expresivo; el resto de componentes se ejecutan en el entorno Python creado por `run.sh`.
- No se dispone de datos de latencia ni throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Kitten + Qwen3.8-27B s2s (este) | Cascada ASR + LLM + TTS | 27,3B (LLM) + 780M (ASR) + 1,7B (TTS) | No disponible | Ingles | Mixta Apache-2.0 / Stellon Labs Community | Local, con aislamiento de voz y emocion |
| Modelos speech-to-speech end-to-end | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de comparaciones publicadas en la informacion |
| Qwen3.8-27B (base) | LLM transformer denso | 27,3B | No disponible | No disponible | No disponible | Componente de razonamiento del pipeline |
| KittenTTS 2 | TTS | 1,7B | No aplica | Ingles | No disponible | Componente de sintesis expresiva |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- Es un proyecto comunitario no oficial, sin afiliacion ni respaldo de KittenML, Stellon Labs, Alibaba/Qwen, bartowski, Inworld, Resemble AI ni Daily.
- La licencia es mixta (Apache-2.0 y Stellon Labs Community) con un fichero NOTICE adicional; es necesario revisarlo antes de cualquier uso comercial, ya que las condiciones pueden variar por componente.
- El LLM se sirve en cuantizacion Q3_K_M, lo que implica perdida de precision frente al modelo original y mayor riesgo de errores en razonamiento complejo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de alucinacion inherente al LLM generativo, agravado por la cuantizacion agresiva.
- El ASR puede confundir contenido y emocion en audio muy degradado; el aislador de voz mitiga pero no elimina este riesgo.
- Requiere hardware relativamente exigente (32 GB en Mac o 24 GB de VRAM en NVIDIA) y unos 20 GB de disco.
- La primera ejecucion descarga e instala dependencias; despues el pipeline opera offline, lo que limita actualizaciones automaticas.
- No se dispone de informacion sobre sesgos demograficos o linguisticos de los componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaccedAI/kitten-qwen3.8-27b-s2s
- Aviso de licencia: https://huggingface.co/RaccedAI/kitten-qwen3.8-27b-s2s/blob/main/NOTICE
- Kitten ASR Small Enhanced: https://huggingface.co/KittenML/kitten-asr-small-enhanced
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Qwen3.8-27B GGUF (bartowski): https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- KittenTTS 2: https://huggingface.co/KittenML/kitten-tts-2
- KittenTTS 2 nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Chatterbox Turbo (decoder de audio): https://huggingface.co/ResembleAI/chatterbox-turbo
- Inworld Voice Isolator: https://huggingface.co/inworld/voice-isolator
- Smart Turn v3: https://huggingface.co/pipecat-ai/smart-turn-v3
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Documentacion de uv: https://docs.astral.sh/uv/
