# Scrya/cohere-transcribe-2.0-singlish-v1-audio-cpp-bf16

## Resumen

Cohere Transcribe 2.0 Singlish v1 es un modelo de reconocimiento automatico del habla (ASR) especializado en ingles de Singapur (singlish), desarrollado por el usuario Scrya a partir del modelo Cohere Transcribe 2 de Cohere Labs (2.000 millones de parametros). El modelo base se ha ajustado fino sobre 1.482 horas de audio del National Speech Corpus (NSC) del IMDA, con datos y configuracion orientados especificamente a conversaciones en salas de reunion. Esta ficha describe la version cuantizada en bf16 y empaquetada en formato GGUF para el runtime audio.cpp, una implementacion en C++ sobre ggml.

El problema que resuelve es la transcripcion precisa de singlish, una variante del ingles con particulas propias ("lah", "lor"), muletillas frecuentes y convenciones de escritura particulares. El modelo base, sin ajuste, obtiene un WER normalizado del 16,41% en los conjuntos de prueba del NSC; tras el ajuste fino, este modelo alcanza el 8,27%, una mejora de mas de 8 puntos porcentuales. La version aqui descrita reproduce practicamente el mismo resultado que el modelo original en formato transformers (fp32), con una diferencia de apenas +0,07 puntos.

La relevancia de este repositorio concreto es la eficiencia de despliegue: un unico fichero GGUF de 4,34 GB que corre en audio.cpp con aceleracion CUDA, alcanzando unas 50 veces el tiempo real en una RTX 5090. El modelo conserva la puntuacion, las mayusculas y las muletillas del habla original, y escribe los numeros con palabras. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere Transcribe 2 (transformer encoder-decoder para ASR), con cabezas de marcas temporales a nivel de palabra |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limite de decodificacion de 512 tokens por clip en audio.cpp) |
| Tipos de cuantizacion | bf16 (esta version); q8_0 disponible en repositorio separado |
| Idiomas soportados | en (ingles; especializado en singlish) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (bf16); el modelo base tambien en formato transformers |
| Tamano del fichero | 4,34 GB |
| Runtime | audio.cpp 0.9.8, familia `cohere_asr2` |
| Modelo base | Scrya/cohere-transcribe-2.0-singlish-v1 |
| Fecha de publicacion | 13 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2, un sistema ASR de 2.000 millones de parametros con arquitectura transformer encoder-decoder. Incluye cabezas de prediccion de marcas temporales a nivel de palabra, lo que permite obtener alineaciones temporales junto con la transcripcion. El ajuste fino se realizo sobre 1.482 horas de audio en ingles de Singapur extraidas de seis partes del National Speech Corpus del IMDA, con seleccion de datos y configuracion de entrenamiento orientadas a habla en salas de reunion (posible solapamiento de hablantes, ruido de fondo, turnos de palabra).

El entrenamiento y los resultados completos se documentan en el repositorio principal del modelo. Esta version concreta no introduce cambios de pesos: es una conversion directa del modelo ajustado a formato GGUF en bf16, incluyendo las cabezas de marcas temporales, para su ejecucion en audio.cpp. La decodificacion en audio.cpp es voraz (greedy), un clip cada vez, con un limite de 512 tokens por clip. La comparacion con el modelo original se hizo con decodificacion greedy en transformers fp32, con parada tras 8 tokens mas 15 tokens por segundo de audio, o cuando una secuencia de 1 a 4 tokens se repetia 10 veces seguidas.

## Capacidades

- Transcripcion de voz a texto en ingles de Singapur (singlish) con puntuacion y mayusculas automaticas.
- Conservacion de muletillas ("uh", "um") y particulas locales ("lah", "lor") en la salida.
- Escritura de numeros con palabras ("twenty five" en lugar de "25").
- Generacion de marcas temporales a nivel de palabra gracias a las cabezas incluidas en el fichero GGUF.
- Deteccion automatica de idioma si no se fuerza el prompt de idioma (aunque el modelo solo se entreno y evaluo con el prompt en ingles).
- Ejecucion en CPU y GPU mediante audio.cpp (backend CUDA disponible; paquetes CUDA listos para Windows, compilacion desde fuente en Linux).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio de entrada mas alla del propio ASR.

## Casos de uso

- Transcripcion de reuniones en Singapur: el modelo se entreno especificamente con audio de salas de reunion, por lo que maneja solapamiento de hablantes y ruido ambiente mejor que un ASR generico; las marcas temporales permiten generar actas con marcas de tiempo por palabra.
- Subtitulado automatico de contenido audiovisual local: la salida con puntuacion y mayusculas reduce el postprocesado necesario antes de publicar subtitulos, y las marcas temporales facilitan la sincronizacion.
- Generacion de actas y resumenes a partir de audio: al conservar muletillas y particulas, el texto resultante es fiel al habla original, lo que ayuda a distinguir intervenciones y a auditar decisiones.
- Atencion al cliente en centros de llamadas singapurenses: el modelo transcribe conversaciones multi-turno con vocabulario local y numeros escritos con palabras, lo que simplifica la revision humana y el analisis posterior.
- Investigacion linguistica y sociolinguistica: la preservacion de particulas como "lah" y "lor" permite estudiar su frecuencia y distribucion en corpus de habla real sin normalizacion previa.
- Despliegue en entornos con recursos limitados: un unico fichero GGUF de 4,34 GB ejecutable en audio.cpp con CUDA permite montar un servicio de transcripcion en una estacion de trabajo con RTX 5090 a unas 50 veces el tiempo real, sin depender de Python ni de transformers.
- Procesamiento por lotes de archivos WAV en pipelines de C++: la CLI de audio.cpp (`audiocpp_cli --task asr --family cohere_asr2`) se integra en scripts y flujos de trabajo existentes sin capa de Python.

## Benchmarks y rendimiento

Resultados sobre los 85.545 clips de los conjuntos de prueba del NSC (91,3 horas). El WER normalizado aplica minusculas, elimina puntuacion y sigue las reglas ortograficas del NSC; el WER formateado compara el texto tal cual se escribe, por lo que cuenta errores de mayusculas y puntuacion. La diferencia se expresa en puntos porcentuales; un valor positivo indica mas errores que el modelo original.

| Modelo | WER normalizado (Partes 3-6) | WER formateado (Partes 3-6) | Diferencia normalizada | Velocidad en RTX 5090 |
|---|---:|---:|---|---:|
| Modelo original (fp32) | 8,27% | 14,25% | — | — |
| Este fichero (bf16, audio.cpp) | 8,33% | 14,32% | +0,07 [-0,00, +0,17] | ~50x tiempo real |

Desglose por partes del NSC (WER normalizado):

| Parte | Modelo original | Este fichero |
|---|---:|---:|
| Part 2 | 3,83% | 3,83% |
| Part 3 SDM | 8,80% | 9,02% |
| Part 3 Same Room | 8,93% | 8,93% |
| Part 4 | 11,74% | 11,74% |
| Part 5 | 5,91% | 5,90% |
| Part 6.3 | 5,83% | 5,83% |

Comparacion con otros modelos en WER normalizado sobre las Partes 3-6 del NSC:

| Modelo | WER normalizado |
|---|---:|
| Cohere Transcribe 2.0 Singlish v1 (este modelo) | 8,27% |
| Parakeet-Singlish-v2 (0,6B) | 8,96% |
| MERaLiON-3-3B-ASR | 9,81% |
| Cohere Transcribe 2 base (sin ajuste) | 16,41% |

Este fichero genera exactamente el mismo texto que el modelo original en 85.271 de los 85.545 clips. La unica diferencia por parte se concentra en Part 3 SDM, donde 3 de los 25.630 clips provocan repeticiones ("no, no, no") hasta alcanzar el limite de 512 tokens de audio.cpp, anadiendo unas 480 palabras extra. Sin esos 3 clips, el WER es identico en todas las partes (8,26% en Partes 3-6). La velocidad se midio sobre 42 clips de prueba (3 minutos de audio), un clip cada vez, sin contar el tiempo de carga del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en bf16 para los pesos, mas memoria para el estado de decodificacion y buffers de audio. La version q8_0 ocupa un 45% menos.
- GPU recomendadas: RTX 5090 (medida de referencia, ~50x tiempo real), asi como cualquier GPU NVIDIA con al menos 6-8 GB de VRAM y soporte CUDA. No se han publicado medidas para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; la version q8_0 amplia el margen.
- Opciones de despliegue: audio.cpp 0.9.8 con backend CUDA (paquetes listos para Windows; compilacion desde fuente en Linux con `-DENGINE_ENABLE_CUDA=ON`). Incluye CLI (`audiocpp_cli`) y servidor (`audiocpp_server`). No se distribuye para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 50 veces el tiempo real en una RTX 5090 con decodificacion greedy, un clip cada vez, sin contar la carga del modelo.
- Nota de despliegue: los binarios deben ejecutarse desde la carpeta de audio.cpp, ya que leen la descripcion del modelo en `model_specs/`. Es obligatorio pasar `--language en`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER normalizado (NSC P3-6) | Licencia | Formato / runtime |
|---|---|---:|---:|---|---|
| Cohere Transcribe 2.0 Singlish v1 (bf16 GGUF) | 2B | no disponible | 8,27% | Apache 2.0 | GGUF / audio.cpp |
| Parakeet-Singlish-v2 | 0,6B | no disponible | 8,96% | no disponible | no disponible |
| MERaLiON-3-3B-ASR | 3B | no disponible | 9,81% | no disponible | no disponible |
| Cohere Transcribe 2 base | 2B | no disponible | 16,41% | no disponible | transformers |

El modelo supera a Parakeet-Singlish-v2 (0,6B) y a MERaLiON-3-3B-ASR en WER normalizado sobre las Partes 3-6 del NSC, y mejora en mas de 8 puntos al Cohere Transcribe 2 base. Frente a Parakeet, ofrece mayor precision a costa de un tamano tres veces superior; frente a MERaLiON, gana en precision con un parametraje menor. La ventaja diferencial de esta version es el empaquetado GGUF para audio.cpp, que evita la pila de Python.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente con el prompt en ingles; sin `--language en` el modelo intenta detectar el idioma por si mismo, con comportamiento no verificado.
- Especializado en ingles de Singapur y habla de salas de reunion; su rendimiento en otros acentos o dominios no se ha medido.
- audio.cpp 0.9.8 no aplica limite de repeticiones: en 3 de 25.630 clips de Part 3 SDM el modelo repite palabras hasta el limite de 512 tokens, anadiendo unas 480 palabras. La model card indica que se puede bajar el limite para mitigarlo.
- La salida conserva muletillas y particulas y escribe numeros con palabras; no es adecuada tal cual para pipelines que esperen texto normalizado o cifras.
- Riesgo de alucinacion inherente a los modelos ASR en audio ruidoso o con solapamiento de hablantes; no se han publicado tasas de error especificas para esos escenarios.
- No se han publicado datos sobre sesgos por acento, genero o edad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Cohere Transcribe 2 y del corpus NSC del IMDA, cuyos terminos de uso no se detallan en la informacion disponible.
- Dependencia de audio.cpp 0.9.8: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, y los paquetes CUDA listos para usar solo estan disponibles para Windows.
- La version q8_0, un 45% mas pequena, obtiene los mismos resultados; el autor la recomienda salvo que se necesite un texto mas cercano al del modelo original.

## Enlaces

- Repositorio Hugging Face (esta version): https://huggingface.co/Scrya/cohere-transcribe-2.0-singlish-v1-audio-cpp-bf16
- Repositorio del modelo base ajustado: https://huggingface.co/Scrya/cohere-transcribe-2.0-singlish-v1
- Version q8_0 para audio.cpp: https://huggingface.co/Scrya/cohere-transcribe-2.0-singlish-v1-audio-cpp-q8_0
- Modelo Cohere Transcribe 2 original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Guia de compilacion en Linux de audio.cpp v0.9.8: https://github.com/0xShug0/audio.cpp/blob/v0.9.8/docs/build/linux.md
- Modelo comparativo Parakeet-Singlish-v2: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2
