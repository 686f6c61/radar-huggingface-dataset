# Scrya/parakeet-tdt_ctc-110m-singlish-v1-nemo-speech-cpp-q8_0

## Resumen

Parakeet-TDT-CTC-110M Singlish v1 (GGUF q8_0) es una version cuantizada del modelo de reconocimiento automatico del habla (ASR) que Scrya ha afinado sobre el modelo base de NVIDIA Parakeet-TDT-CTC-110M. El ajuste se realizo sobre 1.562 horas de ingles de Singapur (Singlish) procedentes de seis partes del National Speech Corpus (NSC) de IMDA, con datos y configuracion orientados especificamente a audio de salas de reunion. El resultado es un transductor TDT compacto (119,8 millones de parametros) especializado en un dominio y una variedad linguistica muy concretos.

Este repositorio concreto no contiene el modelo original en formato `.nemo`, sino una conversion a GGUF con cuantizacion q8_0 (146 MB) para ejecutarse con NeMo-Speech.cpp 0.3.0, el runtime en C++ de NVIDIA para modelos de voz NeMo. La motivacion practica es el despliegue ligero: el modelo cabe en cualquier GPU consumer e incluso puede correr en CPU, y segun el autor mantiene practicamente el mismo WER que la version fp32 original (diferencia normalizada de -0,01 puntos porcentuales, con intervalo que incluye cero), a 223 veces tiempo real en una RTX 5090.

Es relevante para equipos que necesitan transcripcion de reuniones en Singlish con un modelo pequeno, con licencia permisiva (CC-BY-4.0) y un servidor compatible con la API de OpenAI, sin depender de servicios en la nube. No es un modelo multilingue: esta entrenado y evaluado unicamente para ingles de Singapur.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (Token-and-Duration Transducer) con cabeza CTC, tipo Parakeet de NVIDIA |
| Parametros totales | 119.782.103 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por frames de audio, no de texto) |
| Tipos de cuantizacion | q8_0 (este repo); existe variante f16 en repo hermano |
| Idiomas soportados | en (ingles de Singapur / Singlish) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (q8_0); el modelo base tambien se distribuye en `.nemo` |

## Arquitectura y entrenamiento

El modelo es un transductor TDT (Token-and-Duration Transducer) con una cabeza CTC adicional, la arquitectura Parakeet de NVIDIA, con 119,8 millones de parametros. El decodificado TDT predice conjuntamente el token y su duracion, lo que permite emitir varios tokens por frame de audio y reduce la latencia frente a un transductor clasico. La variante CTC permite decodificacion no autorregresiva cuando se necesita maxima velocidad.

El ajuste fino se realizo sobre 1.562 horas de audio de Singlish provenientes de seis partes del corpus NSC de IMDA, con datos y ajustes de entrenamiento seleccionados para el dominio de salas de reunion. No se detalla en la informacion disponible el numero exacto de pasos, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). El modelo produce texto con puntuacion y mayusculas, y escribe los numeros con palabras ("twenty five" en lugar de "25"); el runtime permite desactivar esa reescritura con la opcion `--verbatim`.

## Capacidades

- Transcripcion de voz a texto en ingles de Singapur (Singlish) con puntuacion y mayusculas automaticas.
- Reconocimiento orientado a audio de salas de reunion, con ruido y solapamientos propios de ese entorno.
- Decodificacion TDT (token-and-duration) y cabeza CTC alternativa.
- Servidor HTTP compatible con la API de transcripciones de OpenAI (`/v1/audio/transcriptions`), incluido `verbose_json` con timestamps por palabra.
- Procesamiento por lotes en GPU mediante `--concurrency` para transcribir carpetas enteras.
- Ejecucion en GPU o CPU (`gpu: -1` en la configuracion del servidor).
- No soporta tool calling, agentes, vision ni audio multimodal: es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones corporativas en Singapur: el modelo fue afinado especificamente con audio de salas de reunion del corpus NSC, por lo que maneja el vocabulario y la prosodia de ese escenario mejor que un ASR generico en ingles.
- Generacion de actas y resumenes posteriores: la salida con puntuacion, mayusculas y numeros escritos con palabras facilita el postprocesado con LLM o herramientas de resumen sin necesidad de normalizacion adicional.
- Subtitulado y busqueda de reuniones archivadas: el endpoint `verbose_json` devuelve timestamps por palabra, utiles para alinear subtitulos o indexar fragmentos buscables.
- Despliegue en local o en el borde: con 146 MB en q8_0 y ejecucion posible en CPU, se puede incrustar en portatiles o servidores pequenos sin GPU dedicada, algo inviable con modelos ASR de miles de millones de parametros.
- Servicio interno compatible con OpenAI: al exponer la misma API que Whisper en la nube, se puede sustituir el proveedor externo cambiando solo `base_url`, sin tocar el codigo cliente.
- Procesamiento por lotes de grabaciones de call center: con `--concurrency 16` y 223x tiempo real en una RTX 5090, se pueden transcribir horas de audio en minutos para analitica posterior.
- Prototipado rapido de pipelines ASR: el tamano reducido y la licencia CC-BY-4.0 permiten experimentar y desplegar sin negociar licencias comerciales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una muestra de 6.000 clips (8,33 horas) de las seis partes del NSC, con pesos iguales por parte. WER normalizado ignora mayusculas y puntuacion; WER formateado los tiene en cuenta.

| Modelo | WER normalizado (Partes 3-6) | WER formateado (Partes 3-6) | Diferencia normalizada | Velocidad (RTX 5090) |
|---|---:|---:|---|---:|
| Original fp32 | 8,66% | 16,54% | referencia | no disponible |
| Este GGUF q8_0, un clip a la vez | 8,65% | 16,50% | -0,01 [-0,06, +0,04] | 223x tiempo real |

Desglose por parte (WER normalizado, original vs. q8_0):

| Parte | Original | q8_0 |
|---|---:|---:|
| Part 2 | 9,99% | 9,86% |
| Part 3 SDM | 10,67% | 10,52% |
| Part 3 Same Room | 10,93% | 11,02% |
| Part 4 | 15,15% | 15,08% |
| Part 5 | 6,66% | 6,69% |
| Part 6.3 | 5,88% | 5,88% |

Comparativa con otros modelos en los test sets completos de conversacion del NSC (65.519 clips), WER normalizado Partes 3-6:

| Modelo | WER normalizado |
|---|---:|
| Este modelo (110M) | 9,96% |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | 8,96% |
| MERaLiON-3-3B-ASR | 9,81% |

El GGUF q8_0 de singlish-v2 ocupa aproximadamente cinco veces mas que este archivo.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para el archivo q8_0 (146 MB de pesos) mas el overhead del runtime y los buffers de audio; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: RTX 5090 (223x tiempo real medido por el autor), cualquier RTX 30/40/50, A100, H100; el modelo es tan pequeno que el cuello de botella suele ser el I/O de audio, no la GPU.
- GPU consumer: si, cabe en practicamente cualquier GPU consumer, e incluso en CPU (configuracion `gpu: -1`).
- Opciones de despliegue: NeMo-Speech.cpp 0.3.0 (CLI `nemo-speech transcribe` y servidor `nemo-speech serve`), con API compatible con OpenAI. No se mencionan otros runtimes (llama.cpp, vLLM, TGI) en la informacion disponible.
- Latencia y throughput: 223x tiempo real en una RTX 5090 procesando un clip a la vez, incluyendo la carga del modelo; el batching en GPU con `--concurrency 16` permite aumentar el throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER normalizado (NSC 3-6) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Este modelo (q8_0) | 119,8M | no disponible | 9,96% | CC-BY-4.0 | GGUF |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | ~600M | no disponible | 8,96% | no disponible en esta ficha | GGUF (q8_0, ~5x tamano) |
| MERaLiON-3-3B-ASR | ~3B | no disponible | 9,81% | no disponible en esta ficha | no disponible |

El modelo de 110M es el mas ligero de los tres y queda a menos de un punto porcentual de WER del de 0,6B, con una diferencia de tamano de cinco veces. Para despliegues con restricciones de memoria o CPU, es la opcion mas eficiente del conjunto.

## Limitaciones y advertencias

- Solo soporta ingles de Singapur: no esta entrenado ni evaluado para otros idiomas o acentos, y su rendimiento fuera de ese dominio no esta documentado.
- El WER absoluto es alto en terminos generales (8,65% normalizado en la muestra ponderada; 15% en la Part 4), por lo que no es adecuado para transcripcion de precision sin revision humana.
- Riesgo de alucinacion y errores en audio ruidoso o con solapamiento de hablantes; el autor no publica analisis especifico de fallos.
- La salida reescribe numeros con palabras; es necesario usar `--verbatim` para evitar reescrituras adicionales del runtime.
- El servidor HTTP no tiene API key por defecto: debe configurarse `NEMO_SPEECH_HTTP_API_KEY` antes de exponerlo en red.
- En `verbose_json`, la confianza por palabra es siempre 1,0 porque NeMo-Speech.cpp 0.3.0 no calcula confianza para modelos transductores; no debe usarse como senal de calidad.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos del corpus NSC de IMDA para el modelo base.
- Depende de NeMo-Speech.cpp 0.3.0; no hay soporte documentado en otros runtimes.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1-nemo-speech-cpp-q8_0
- Modelo base (Scrya): https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1
- Variante f16: https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1-nemo-speech-cpp-f16
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo comparable singlish-v2: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2
- Runtime NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
