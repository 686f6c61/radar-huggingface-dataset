# quickasr/Qwen3-ASR-0.6B-q8

## Resumen

Qwen3-ASR-0.6B-q8 es una version cuantizada a int8 del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba. La cuantizacion la ha realizado el proyecto quickasr (autor quickasr), un runtime de transcripcion de voz en streaming de baja latencia orientado a CPU, con una ruta opcional para GPU. El modelo resuelve el problema de transcribir audio a texto en tiempo real con un consumo de recursos reducido, y su relevancia radica en que permite ejecutar un ASR de calidad en hardware modesto manteniendo una precision practicamente identica a la version en bf16.

El modelo base emplea una arquitectura de tipo encoder-decoder para ASR con aproximadamente 796 millones de parametros totales (segun los pesos safetensors del repositorio). Esta version int8 conserva el encoder de audio y los embeddings en su precision original, y solo cuantiza las siete matrices lineales de cada capa del decoder (q/k/v/o, gate, up, down) con una escala f32 por cada 32 pesos. El resultado es un fichero safetensors de 1,2 GB con un formato propio de quickasr (`q8-1`), que no es cargable por transformers, vLLM ni el paquete `qwen_asr`, y que tampoco es GGUF.

La ficha describe una pieza muy especializada: no es un modelo de proposito general, sino un artefacto de despliegue optimizado para un runtime concreto. Su interes practico esta en escenarios de subtitulado en directo, transcripcion de llamadas y pipelines de ASR en CPU donde la latencia y el uso de memoria importan mas que la portabilidad entre frameworks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (modelo base Qwen3-ASR-0.6B) |
| Parametros totales | 796.188.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (formato propio `q8-1` de quickasr, una escala f32 por cada 32 pesos) |
| Idiomas soportados | No disponible de forma explicita; los benchmarks publicados cubren chino y ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con metadatos `"quickasr_format":"q8-1"` (no GGUF, no cargable por transformers/vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B es un sistema de reconocimiento automatico del habla con arquitectura encoder-decoder: un encoder de audio que procesa la senal y un decoder que genera la transcripcion. Esta version cuantizada mantiene intactos el encoder de audio y los embeddings de tokens (que ademas actuan como capa de salida en bf16, ya que una capa de salida en int8 provocaria el intercambio de tokens casi empatados). Solo se cuantizan las siete matrices lineales de cada capa del decoder, con cuantizacion simetrica por bloques de 32 pesos: `d = max|v| / 127` y `q = round(v / d)`.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card del artefacto cuantizado no detalla el proceso de entrenamiento del modelo original; solo documenta el proceso de cuantizacion, reproducible con el comando `./quickasr quantize qwen3-asr-0.6b qwen3-asr-0.6b-q8`. La innovacion tecnica destacable no esta en el entrenamiento sino en el formato de despliegue: un layout int8 propio disenado para streaming de baja latencia en CPU, con deteccion automatica del formato a partir de los pesos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en modo fichero y en modo streaming.
- Streaming de baja latencia con fragmentos de 2 segundos, pensado para subtitulado en directo.
- Transcripcion en chino e ingles verificada en benchmarks; otros idiomas no documentados.
- Deteccion automatica del formato int8 sin necesidad de opciones adicionales en el runtime.
- Ejecucion en CPU con ruta opcional para GPU.
- Integracion con livesub para subtitulos bilingues en tiempo real en livestreams, videos y llamadas.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de ASR.
- No dispone de capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Subtitulado en directo de livestreams: el modelo procesa audio en fragmentos de 2 segundos y genera subtitulos con una latencia mediana de aproximadamente 1,3-1,6 segundos, adecuada para emisiones en tiempo real.
- Transcripcion de llamadas y reuniones en CPU: con un consumo de pico de 2,3 GB de RSS y 0,64-0,80 segundos de CPU por segundo de audio, permite transcribir conversaciones en servidores sin GPU.
- Generacion de subtitulos bilingues con livesub: el proyecto asociado usa este modelo para producir subtitulos en dos idiomas simultaneamente en videos y retransmisiones.
- Pipelines de accesibilidad: transcripcion en tiempo real de contenido audiovisual para personas con discapacidad auditiva en entornos con hardware limitado.
- Procesamiento por lotes de archivos de audio en servidores modestos: el bajo uso de memoria (2,3 GB) permite ejecutar varias instancias en una sola maquina.
- Prototipado de aplicaciones de voz en portatiles: el modelo corre en CPU en un Apple M1 Pro con rendimiento en tiempo real, lo que facilita el desarrollo sin infraestructura GPU.
- Archivado y indexacion de audio: transcripcion de grabaciones para busqueda posterior en sistemas de gestion documental o atencion al cliente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Apple M1 Pro, CPU, streaming en tiempo real con fragmentos de 2 segundos, 180 segundos de audio en chino (AISHELL-1 test) e ingles (LibriSpeech test-clean). El error es CER para chino y WER para ingles; la latencia es la mediana desde el final de una palabra hasta su primera aparicion.

| Formato | Error zh / en | CPU s por s de audio (zh / en) | Latencia p50 zh / en | RSS pico |
|---|---|---|---|---|
| bf16 | 2,68% / 2,48% | 0,73 / 0,92 | 1,33 / 1,57 s | 3,0 GB |
| int8 | 2,46% / 2,48% | 0,64 / 0,80 | 1,33 / 1,55 s | 2,3 GB |

La cuantizacion int8 mejora ligeramente el error en chino, mantiene el de ingles, reduce el consumo de CPU entre un 12% y un 13% y baja el pico de memoria de 3,0 a 2,3 GB. No se han publicado resultados de benchmarks comparativos con otros modelos de ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la ruta CPU; el pico de RSS medido es de 2,3 GB en int8 (3,0 GB en bf16).
- GPU recomendadas: no especificadas; la model card menciona una ruta GPU opcional documentada en `docs/performance.md`, sin detallar modelos concretos.
- Cabe en cualquier CPU moderna con al menos 2,3 GB de RAM disponible; verificado en Apple M1 Pro.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.) ni con A100/H100.
- Opciones de despliegue: exclusivamente el runtime quickasr 0.4.0 o superior, compilado con `make blas`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: 0,64-0,80 segundos de CPU por segundo de audio en int8, con latencia mediana de 1,33-1,55 segundos en streaming de 2 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-q8 (este) | 796 M | No disponible | CER 2,46% zh / WER 2,48% en | Apache-2.0 | Solo runtime quickasr |
| Qwen3-ASR-0.6B (base) | 796 M | No disponible | CER 2,68% zh / WER 2,48% en | Apache-2.0 | transformers, vLLM, qwen_asr |
| Otros modelos ASR de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de otros modelos de ASR comparables (Whisper, Parakeet u otros), por lo que la comparativa se limita a la version base del mismo modelo. La diferencia principal entre ambas es el formato: el modelo base es portable entre frameworks, mientras que esta version solo funciona en quickasr a cambio de menor uso de memoria y CPU.

## Limitaciones y advertencias

- Portabilidad nula: los pesos solo cargan en quickasr 0.4.0 o superior; no funcionan en transformers, vLLM, el paquete `qwen_asr` ni llama.cpp, y no son GGUF.
- El formato `q8-1` es propio de quickasr y no guarda relacion con el tipo `Q8_1` de ggml; no debe confundirse.
- El texto generado puede diferir ligeramente del modelo original, segun advierte la propia model card.
- Idiomas no documentados de forma oficial: solo hay evidencia de rendimiento en chino e ingles; el comportamiento en otros idiomas es desconocido.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos marcados o vocabulario especializado; no se han publicado evaluaciones en estos escenarios.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-ASR-0.6B puede tener condiciones adicionales que conviene revisar en su propia model card.
- Proyecto con muy poca traccion (128 descargas, 0 likes en el momento de la consulta), lo que implica un riesgo de mantenimiento y soporte limitado.
- La ruta GPU esta mencionada pero no detallada; en produccion conviene validar el rendimiento en el hardware objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quickasr/Qwen3-ASR-0.6B-q8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio quickasr: https://github.com/nexustar/quickasr
- Documentacion del formato int8: https://github.com/nexustar/quickasr/blob/v0.4.0/MODEL.md#int8-models-quickasr-quantize
- Documentacion de rendimiento: https://github.com/nexustar/quickasr/blob/v0.4.0/docs/performance.md
- Proyecto livesub: https://github.com/nexustar/livesub
