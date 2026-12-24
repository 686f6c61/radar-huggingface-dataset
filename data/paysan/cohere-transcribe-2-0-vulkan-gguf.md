# paysan/cohere-transcribe-2.0-vulkan-gguf

## Resumen

`paysan/cohere-transcribe-2.0-vulkan-gguf` es una conversión a GGUF del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 (2.147 millones de parámetros, aproximadamente 2B), publicada por el usuario paysan para su uso con `cohere-vulkan`, un fork de `transcribe.cpp` orientado a GPUs Vulkan. El paquete incluye el modelo principal cuantizado en Q3_K_M (1.05 GB, encoder en 3 bits y decoder en 4 bits) y dos cabezas draft opcionales de 23 MB para decodificación especulativa en inglés, una para el modelo 2B y otra para la variante Nano.

El problema que resuelve es doble: por un lado, reduce el peso del modelo (de los 1.40 GB de la build Q4_K_M anterior a 1.05 GB) y el consumo de memoria en GPUs Vulkan; por otro, incorpora decodificación especulativa mediante una cabeza CTC draft que propone texto que el modelo verifica, reduciendo el número de pasadas de decodificación. La precisión en LibriSpeech se mantiene prácticamente idéntica entre Q4_K_M y Q3_K_M (1.389 % frente a 1.397 % de WER en test-clean), lo que hace de esta cuantización una opción viable para despliegues con restricciones de VRAM.

Es relevante ahora porque demuestra que es posible ejecutar un modelo ASR de 2B con cuantización agresiva y aceleración Vulkan en hardware de consumo, manteniendo una tasa de error por debajo del 2.6 % en test-other, con licencia Apache-2.0 y un ecosistema de herramientas abierto (`transcribe.cpp`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR encoder-decoder (según el modelo base Cohere Transcribe 2.0; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 2.147.302.279 (aproximadamente 2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (encoder 3 bits, decoder 4 bits), Q4_K_M (build anterior, 1.40 GB), Q8_0 (cabezas draft) |
| Idiomas soportados | Inglés confirmado en pruebas; multilingüe no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Archivos incluidos en el repositorio:

| Archivo | Tamano | Descripcion |
|---|---|---|
| `cohere-transcribe-2.0-Q3_K_M.gguf` | 1.05 GB | Modelo 2B, encoder 3 bits y decoder 4 bits |
| `cohere-transcribe-2.0-draft-en-Q8_0.gguf` | 23 MB | Cabeza draft opcional para el 2B, solo inglés |
| `cohere-transcribe-2.0-nano-draft-en-Q8_0.gguf` | 23 MB | Cabeza draft opcional para Nano, solo inglés |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0 (tipo de transformer, número de capas, atención, etc.); se sabe que es un modelo de pipeline `automatic-speech-recognition` con 2.147 millones de parámetros y que existe una variante Nano más pequeña. La conversión a GGUF parte de una conversión F16 realizada por handy-computer, y la cuantización Q3_K_M se generó desde ese F16.

La innovación técnica destacable de este paquete es la decodificación especulativa mediante una cabeza draft: una cabeza CTC (para el 2B, tomada de `d-s-b/cohere-transcribe-ctc-spec` y convertida a GGUF con capas lineales en Q8_0; para Nano, entrenada sobre LibriSpeech train-clean-100, CC BY 4.0) propone texto que el modelo principal verifica, de modo que la decodificación requiere menos pasadas. Según la model card, la cabeza draft necesita Vulkan, inglés y estilo verbatim, sin timestamps por palabra; el modelo principal funciona sin ella. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés, con estilos verbatim y sin timestamps por palabra cuando se usa la cabeza draft.
- Decodificación especulativa opcional con cabeza draft CTC para acelerar la inferencia en GPUs Vulkan.
- Ejecución con `transcribe.cpp` y su fork `cohere-vulkan`, con menor memoria y mayor velocidad en GPUs Vulkan.
- Cuantización Q3_K_M que reduce el tamaño a 1.05 GB manteniendo el WER prácticamente igual al de Q4_K_M.
- Funciona con o sin la cabeza draft (la cabeza es opcional).
- Capacidades multilingües: no disponible en la información proporcionada (solo se ha probado inglés).
- Tool calling, agentes, visión, audio de salida o modo thinking: no disponibles; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en tiempo casi real en equipos con GPU de consumo: el modelo Q3_K_M de 1.05 GB cabe en VRAM modesta y, con la cabeza draft en inglés, reduce las pasadas de decodificación para bajar la latencia.
- Subtitulado de vídeo en inglés: la precisión de 1.397 % de WER en LibriSpeech test-clean lo hace adecuado para generar subtítulos de calidad en contenido con habla clara.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse vía Vulkan con `transcribe.cpp`, puede integrarse en apps locales sin depender de la nube, con licencia Apache-2.0 para uso comercial.
- Procesamiento por lotes de archivos de audio en servidores con GPUs Vulkan: el tamaño reducido permite cargar el modelo junto a otros procesos y procesar colas de grabaciones.
- Transcripción de grabaciones de atención al cliente: el modelo puede convertir llamadas en texto para análisis posterior, con la ventaja de que el paquete es ligero y desplegable en infraestructura propia.
- Evaluación de pipelines ASR en investigación: la disponibilidad de Q3_K_M, Q4_K_M y cabezas draft permite comparar precisión y velocidad bajo distintas configuraciones de cuantización.
- Integración en pipelines de accesibilidad (transcripción de audio a texto para personas con discapacidad auditiva) en inglés, con control total sobre los datos al ejecutarse localmente.

## Benchmarks y rendimiento

Word error rate en LibriSpeech (inglés), según la model card:

| Modelo / archivo | test-clean | test-other |
|---|---|---|
| 2B `Q4_K_M` (1.40 GB, build anterior) | 1.389 % | 2.590 % |
| 2B `Q3_K_M` (1.05 GB) | 1.397 % | 2.595 % |
| 2B `Q3_K_M` con cabeza draft | 1.397 % | 2.595 % |
| Nano `Q4_K_M` sin cabeza draft | 1.599 % | 3.298 % |
| Nano `Q4_K_M` con cabeza draft | 1.599 % | 3.296 % |

La model card indica que el archivo de 3 bits se creó desde la conversión F16 y que solo se probó en inglés. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q3_K_M ocupa 1.05 GB en disco; la VRAM necesaria será algo superior por los buffers de inferencia, pero no se proporciona una cifra concreta en la información disponible.
- GPU recomendadas: tarjetas con soporte Vulkan; el fork `cohere-vulkan` está orientado a GPUs Vulkan. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo: sí, por el tamaño del archivo (1.05 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: `transcribe.cpp` y el fork `cohere-vulkan` (CLI `transcribe-cli`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a `COHERE_VULKAN.md` del repositorio del fork para datos de velocidad y memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech (test-clean / test-other) | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (este paquete, Q3_K_M) | 2.147 M (aprox. 2B) | no disponible | 1.397 % / 2.595 % | Apache-2.0 | GGUF |
| Cohere Transcribe 2.0 Nano (Q4_K_M) | no disponible (variante Nano) | no disponible | 1.599 % / 3.298 % | Apache-2.0 | GGUF |
| Cohere Transcribe 2.0 original (F16) | 2.147 M (aprox. 2B) | no disponible | no disponible en la información proporcionada | Apache-2.0 | no disponible |

No se dispone de datos de otros modelos ASR comparables (Whisper, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en inglés; el rendimiento en otros idiomas no está documentado.
- La cabeza draft requiere Vulkan, inglés y estilo verbatim, y no admite timestamps por palabra; sin ella, el modelo funciona pero sin la aceleración especulativa.
- La cuantización Q3_K_M se generó desde la conversión F16 y no se han publicado evaluaciones en otros idiomas ni en dominios distintos de LibriSpeech.
- Riesgo de alucinación en transcripciones de audio con ruido o habla solapada: no se documentan tasas de error fuera de LibriSpeech.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución del modelo base y de los créditos (Cohere, handy-computer, Deepesh Bansal, LibriSpeech CC BY 4.0 para la cabeza draft de Nano).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una conversión reciente (creada en diciembre de 2026) y de un autor individual, por lo que la madurez del soporte es limitada.
- Para producción, verificar la compatibilidad de Vulkan en el hardware objetivo y consultar `COHERE_VULKAN.md` para datos de memoria y velocidad antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/paysan/cohere-transcribe-2.0-vulkan-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión F16 de handy-computer: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- Modelo Nano GGUF: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Cabeza draft CTC: https://huggingface.co/d-s-b/cohere-transcribe-ctc-spec
- Fork cohere-vulkan: https://github.com/PaysanCorrezien/cohere-vulkan
- Datos de velocidad y memoria: https://github.com/PaysanCorrezien/cohere-vulkan/blob/cohere-vulkan/COHERE_VULKAN.md
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- LibriSpeech: https://www.openslr.org/12
