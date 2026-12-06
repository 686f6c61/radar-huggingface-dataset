# Scrya/parakeet-tdt_ctc-110m-singlish-v1-nemo-speech-cpp-f16

## Resumen

Parakeet-TDT-CTC-110M Singlish v1 es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario Scrya a partir del modelo base de NVIDIA Parakeet-TDT-CTC-110M. Se trata de un ajuste fino sobre 1.562 horas de inglés de Singapur (Singlish) procedentes de seis partes del National Speech Corpus (NSC) de IMDA, con datos y configuraciones orientados a conversaciones en salas de reuniones. El repositorio que nos ocupa contiene exclusivamente el fichero de pesos en formato GGUF con cuantización f16, empaquetado para el runtime C++ NeMo-Speech.cpp de NVIDIA.

El modelo emplea una arquitectura transducer TDT (Token-and-Duration Transducer) con cabeza CTC, con aproximadamente 119,8 millones de parámetros totales. Su relevancia radica en que ofrece una alternativa ligera (252 MB en f16) para transcripción de audio en entornos de producción con requisitos de latencia y recursos modestos, manteniendo una precisión equivalente a la del modelo original en fp32 según las pruebas del autor.

Este repositorio concreto es una conversión de formato, no un nuevo entrenamiento: el modelo base se distribuye como fichero `.nemo` y aquí se ofrece como GGUF f16 para su uso con NeMo-Speech.cpp 0.3.0. Existe además una variante q8_0 en un repositorio hermano, más pequeña y rápida, que el autor recomienda por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer transducer TDT con cabeza CTC (Parakeet-TDT-CTC) |
| Parametros totales | 119.782.103 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa audio por fragmentos) |
| Tipos de cuantizacion | f16 (este repositorio); q8_0 en repositorio hermano |
| Idiomas soportados | en (inglés de Singapur, Singlish) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (fichero `parakeet-tdt_ctc-110m-singlish-v1.f16.gguf`, 252 MB) |

## Arquitectura y entrenamiento

El modelo es un transducer TDT (Token-and-Duration Transducer) con una cabeza CTC adicional, la arquitectura Parakeet de NVIDIA para reconocimiento del habla. El ajuste fino se realizó sobre 1.562 horas de inglés de Singapur procedentes de seis partes del National Speech Corpus de IMDA, con datos y ajustes de entrenamiento seleccionados específicamente para audio de salas de reuniones. El modelo base original es `nvidia/parakeet-tdt_ctc-110m`, y el autor publica los detalles completos de entrenamiento y resultados en el repositorio principal (`Scrya/parakeet-tdt_ctc-110m-singlish-v1`).

Este repositorio en concreto no introduce cambios en los pesos: es una conversión del modelo original en fp32 a GGUF f16 para el runtime NeMo-Speech.cpp. Según las pruebas del autor, el fichero f16 produce exactamente el mismo texto que el modelo original en 5.815 de 6.000 clips evaluados, con una diferencia de WER normalizado de -0,01 puntos porcentuales (intervalo de confianza del 95%: -0,04 a +0,01), lo que indica equivalencia estadística con el modelo original. La decodificación es greedy, con un límite de 3 tokens por fotograma de audio.

## Capacidades

- Transcripción de voz a texto en inglés de Singapur (Singlish) con puntuación y mayúsculas automáticas.
- Escritura de números como palabras (por ejemplo, "twenty five" en lugar de "25"); el runtime permite el modo `--verbatim` para evitar reescrituras.
- Reconocimiento optimizado para audio de salas de reuniones y conversaciones multi-hablante.
- API HTTP compatible con la de OpenAI (`/v1/audio/transcriptions`), lo que permite usar el paquete `openai` de Python apuntando a `base_url`.
- Soporte de marcas de tiempo por palabra mediante `response_format=verbose_json` (sin confianza por palabra en la versión 0.3.0 del runtime).
- Procesamiento por lotes en GPU (`--concurrency`) y servicio HTTP con batching de peticiones.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones: el modelo está ajustado específicamente con audio de salas de reuniones del NSC, por lo que maneja acentos y condiciones acústicas de ese entorno con un WER normalizado de en torno al 9-10% en las partes 3 a 6 del corpus.
- Subtitulado y actas automáticas: la salida incluye puntuación y mayúsculas, lo que reduce el post-procesado necesario para generar actas o subtítulos legibles.
- Servicio de transcripción por HTTP: el runtime NeMo-Speech.cpp expone un endpoint compatible con la API de OpenAI, lo que permite integrarlo en aplicaciones existentes que ya usan ese formato sin cambiar el cliente.
- Procesamiento por lotes de archivos de audio: el CLI permite transcribir carpetas enteras con `--concurrency 16` para batchear clips en GPU, adecuado para volcar archivos históricos de reuniones.
- Aplicaciones en tiempo casi real: con 168x tiempo real en una RTX 5090 (incluyendo carga del modelo), es viable para transcripción en vivo de conversaciones.
- Despliegue en hardware modesto: con 252 MB en f16 y ~120M de parámetros, cabe en GPUs de consumo e incluso en CPU, lo que facilita prototipos y despliegues edge.
- Investigación sobre ASR de variedades del inglés: sirve como punto de partida para experimentos con Singlish y otras variedades no estándar, dado que el modelo base y el ajuste están documentados públicamente.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una muestra de 6.000 clips (8,33 horas) de seis partes del NSC, con pesos iguales por parte:

| Modelo | WER normalizado (partes 3-6) | WER formateado (partes 3-6) | Diferencia normalizada | Velocidad (RTX 5090) |
|---|---:|---:|---|---:|
| Original (fp32) | 8,66% | 16,54% | — | — |
| Este fichero f16 | 8,65% | 16,52% | -0,01 [-0,04, +0,01] | 168x tiempo real |

Desglose por parte del corpus (WER normalizado):

| Parte | Original | Este fichero |
|---|---:|---:|
| Part 2 | 9,99% | 9,94% |
| Part 3 SDM | 10,67% | 10,62% |
| Part 3 Same Room | 10,93% | 10,95% |
| Part 4 | 15,15% | 15,12% |
| Part 5 | 6,66% | 6,70% |
| Part 6.3 | 5,88% | 5,84% |

Comparación con otros modelos en los conjuntos de test completos de conversación del NSC (65.519 clips), WER normalizado sobre partes 3-6:

| Modelo | WER normalizado |
|---|---:|
| Este modelo (110M) | 9,96% |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | 8,96% |
| MERaLiON-3-3B-ASR | 9,81% |

## Requisitos de hardware

- VRAM estimada: muy baja; el fichero f16 ocupa 252 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1 GB libre.
- GPU recomendadas: cualquier GPU NVIDIA moderna; el autor reporta 168x tiempo real en una RTX 5090. Funciona también en CPU (`gpu: -1` en la configuración del servidor).
- GPU de consumo: sí, cabe en cualquier GPU de consumo actual e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: NeMo-Speech.cpp 0.3.0 (CLI `nemo-speech transcribe` y servidor `nemo-speech serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: 168x tiempo real en RTX 5090 con procesamiento clip a clip, incluyendo la carga del modelo. El batching con `--concurrency 16` permite aumentar el throughput en GPU.
- La variante q8_0 es aproximadamente un 40% más pequeña y más rápida en RTX 5090, con la misma puntuación, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | WER normalizado (partes 3-6) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (f16 GGUF) | 119,8M | GGUF f16 | 9,96% | cc-by-4.0 | Hugging Face |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | ~600M | GGUF (5x tamaño) | 8,96% | no disponible | Hugging Face |
| MERaLiON-3-3B-ASR | ~3B | no disponible | 9,81% | no disponible | no disponible |

El modelo de 0,6B obtiene mejor WER (8,96% frente a 9,96%) a costa de un fichero aproximadamente cinco veces mayor. MERaLiON-3-3B-ASR, con 3B parámetros, queda ligeramente por encima en error (9,81%) pese a ser mucho mayor, lo que hace de este modelo de 110M una opción muy competitiva en relación precisión/tamaño.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para inglés de Singapur; su rendimiento en otras variedades del inglés o en otros idiomas no está documentado y probablemente sea peor.
- El WER en la parte 4 del corpus (15,12%) es notablemente superior al de otras partes, lo que indica sensibilidad a condiciones acústicas o de habla concretas.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio ruidoso o con solapamiento de hablantes.
- La salida escribe los números como palabras; es necesario usar `--verbatim` si se requiere el formato numérico original.
- En `verbose_json`, todas las palabras tienen confianza 1, porque NeMo-Speech.cpp 0.3.0 no calcula confianza por palabra para modelos transducer.
- El servidor HTTP no tiene API key por defecto; hay que definir `NEMO_SPEECH_HTTP_API_KEY` antes de exponerlo en red.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del corpus NSC de IMDA para usos derivados.
- Este repositorio solo contiene el fichero GGUF f16; el modelo en formato `.nemo` y los detalles completos de entrenamiento están en el repositorio principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1-nemo-speech-cpp-f16
- Modelo base (ajuste fino): https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1
- Variante q8_0: https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1-nemo-speech-cpp-q8_0
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Runtime NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Modelo comparativo singlish-v2: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2
