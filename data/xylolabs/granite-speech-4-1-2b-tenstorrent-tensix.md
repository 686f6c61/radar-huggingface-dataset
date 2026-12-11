# Xylolabs/granite-speech-4.1-2b-Tenstorrent-Tensix

## Resumen

Granite-speech-4.1-2b-Tenstorrent-Tensix es una version cuantizada del modelo de reconocimiento automatico del habla ibm-granite/granite-speech-4.1-2b, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo mantiene la arquitectura original del modelo base, compuesta por un encoder Conformer, un proyector Q-Former y el modelo de lenguaje Granite, pero almacena las matrices de las tres partes como tiles empaquetados en formato bfloat8_b, con el resto de tensores en bf16.

La relevancia de esta publicacion radica en que traslada un modelo de ASR multilingue de 2.000 millones de parametros al ecosistema de hardware de Tenstorrent, un fabricante de aceleradores alternativos a NVIDIA. El repositorio ocupa 2,7 GB y describe un consumo de memoria de aproximadamente 2,8 GB para una locucion de 30 segundos a batch 1, incluyendo cache KV y memoria de trabajo.

El modelo conserva la licencia Apache 2.0 del modelo base y soporta seis idiomas (ingles, frances, aleman, espanol, portugues y japones). Es importante senalar que la ejecucion en hardware Tensix real esta pendiente de soporte en tensix-runner, por lo que a dia de hoy se trata de un artefacto de pesos preparado para ese hardware mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + Q-Former (proyector) + Granite (modelo de lenguaje) |
| Parametros totales | aproximadamente 2.000 millones (modelo base granite-speech-4.1-2b) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | bfloat8_b (matrices empaquetadas en tiles), bf16 (resto de tensores) |
| Idiomas soportados | en, fr, de, es, pt, ja (multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles empaquetados en formato tensix-bfp-tiles |
| Tamano del repositorio | 2,7 GB |
| Memoria a 30 s (batch 1) | 2.797.648.184 bytes (aproximadamente 2,8 GB) |
| Cache KV a contexto completo | 335.544.320 bytes (aproximadamente 335 MB) |
| Matrices empaquetadas | 449 tensores en bfloat8_b |
| Tensores sin cambios | 505 tensores identicos al modelo base en bf16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base granite-speech-4.1-2b: un encoder Conformer que procesa el audio, un proyector Q-Former que alinea las representaciones acusticas con el espacio del modelo de lenguaje y un LM Granite que genera la transcripcion. Esta version no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento de las matrices del encoder, el proyector y el LM (incluida la LM head) a bfloat8_b mediante redondeo al mas cercano, mientras que la tabla de posiciones relativas, los taps depthwise, las normas, los sesgos, el embedding de tokens y las queries del Q-Former se mantienen en bf16.

La innovacion tecnica principal es el empaquetado en tiles compatible con la NPU Tensix: las matrices se almacenan como tiles bfloat8_b con padding a cero en tres matrices y con las convoluciones 1x1 representadas como matrices 2-D. El repositorio incluye tensix_pack.json y export.json para describir cada tensor, ademas de EXPORT-FORMAT.md con el layout. La validacion indica que las 449 matrices decodificadas coinciden con el redondeo bfloat8_b del modelo base y que los 505 tensores restantes son identicos bit a bit. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en ingles, frances, aleman, espanol, portugues y japones.
- Transcripcion de audio con prompt de instruccion, usando la plantilla "can you transcribe the speech into a written format?".
- Procesamiento de locuciones de al menos 30 segundos en una sola pasada a batch 1.
- Generacion de hasta 256 tokens nuevos por decodificacion greedy en la configuracion de validacion.
- Soporte de contexto de hasta 4.096 tokens, con 300 tokens de audio en el ejemplo de 30 segundos.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede convertir audio de reuniones en texto en varios idiomas europeos, aprovechando su ventana de contexto de 4.096 tokens para locuciones de hasta 30 segundos por pasada.
- Subtitulado multilingue: adecuado para generar subtitulos en ingles, frances, aleman, espanol, portugues y japones, con un WER de 1,51 por ciento en LibriSpeech test-clean que lo hace competitivo para contenido limpio.
- Despliegue en hardware Tenstorrent: pensado para entornos que ya operan aceleradores Tensix y buscan cargas de ASR sin depender de GPU NVIDIA, con un consumo de memoria de aproximadamente 2,8 GB por locucion de 30 segundos.
- Atencion al cliente con voz: puede transcribir llamadas o mensajes de voz en varios idiomas antes de pasarlos a un sistema de analisis, aunque la integracion en tiempo real depende de la latencia del runner.
- Investigacion en cuantizacion para NPU: sirve como referencia para estudiar el impacto de bfloat8_b en tareas de ASR, dado que el autor publica comparativas frente a float32 y bf16.
- Archivado y busqueda de audio: permite indexar grabaciones historicas transcribiendolas por lotes en CPU o GPU y almacenar el texto para busqueda posterior.
- Evaluacion de hardware alternativo: util para equipos que quieran medir el rendimiento de ASR en Blackhole o en el simulador ttsim frente a referencias en GPU.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el modelo cuantizado con el base en float32 y bf16. La metrica es WER con palabras en minusculas, sin puntuacion, apostrofes conservados y sin normalizacion de numeros ni ortografia, con decodificacion greedy de hasta 256 tokens nuevos.

| Pesos | LibriSpeech test-clean (2.620 locuciones) | FLEURS fr test (676 locuciones) |
|---|---:|---:|
| Xylolabs bfp8 | 1,51 % (793/52.576) | 9,93 % (1.703/17.151) |
| Base, float32 | 1,59 % (835/52.576) | 10,08 % (1.728/17.151) |
| Base, bf16 | 1,52 % (798/52.576) | 9,89 % (1.697/17.151) |

El modelo cuantizado iguala o mejora ligeramente al base en float32 y queda practicamente empatado con bf16. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con un modelo especializado en ASR.

## Requisitos de hardware

- Memoria estimada: aproximadamente 2,8 GB para una locucion de 30 segundos a batch 1, incluyendo cache KV y memoria de trabajo pico.
- Cache KV a contexto completo de 4.096 tokens: aproximadamente 335 MB.
- Hardware objetivo: NPU Tensix de Tenstorrent, con validacion en Blackhole mediante el simulador ttsim.
- Las ejecuciones de precision se realizaron en GPU NVIDIA y en CPU x86_64 para exportacion, empaquetado y comprobacion de tensores.
- No se especifica que GPU NVIDIA concreta se uso ni se dan cifras de latencia o throughput.
- Al tratarse de pesos empaquetados en formato tensix-bfp-tiles, no son cargables directamente en vLLM, llama.cpp, Ollama o TGI sin conversion previa a bf16 mediante la herramienta tensix_bfp.packed unpack.
- La ejecucion en hardware Tensix real esta pendiente de soporte en tensix-runner.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs granite-speech-4.1-2b-Tenstorrent-Tensix | aproximadamente 2.000 M | 4.096 | en, fr, de, es, pt, ja | Apache 2.0 | NPU Tensix (Tenstorrent) |
| ibm-granite/granite-speech-4.1-2b (base) | aproximadamente 2.000 M | 4.096 | en, fr, de, es, pt, ja | Apache 2.0 | GPU, CPU |
| Whisper large-v3 | no disponible en la informacion | no disponible | multilingue | MIT | GPU, CPU |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con Whisper u otros modelos ASR no puede completarse con datos verificados en la informacion proporcionada; los unicos datos solidos son los del propio modelo base y su version cuantizada.

## Limitaciones y advertencias

- La ejecucion en hardware Tensix real no esta disponible todavia: el autor indica que el soporte en tensix-runner esta pendiente, por lo que solo se ha validado en simulacion (ttsim).
- Los pesos estan empaquetados en un formato propietario (tensix-bfp-tiles) y no son directamente utilizables en frameworks estandar sin desempaquetar a bf16.
- El WER en FLEURS frances es de aproximadamente el 10 por ciento, notablemente peor que en LibriSpeech test-clean, lo que sugiere un rendimiento desigual entre idiomas y dominios.
- No hay datos publicados sobre sesgos, alucinacion en transcripcion ni comportamiento con audio ruidoso o con acentos no representados.
- El modelo esta especializado en ASR; no se documentan capacidades de razonamiento general, codigo, matematicas ni vision.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios respecto al modelo base.
- El prompt de transcripcion empleado en la validacion es especifico y los resultados pueden variar con otras instrucciones.
- El contexto maximo es de 4.096 tokens, lo que limita la duracion del audio procesable en una sola pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-speech-4.1-2b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-4.1-2b
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/3dfacd6ea5c92272f0d329561a41baac87204b26
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/granite-speech-4.1-2b-Tenstorrent-Tensix/blob/main/LICENSE
