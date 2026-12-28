# rootonchair/cohere-transcribe-2.0-nano

## Resumen

`rootonchair/cohere-transcribe-2.0-nano` es una conversión a GGUF del checkpoint `CohereLabs/cohere-transcribe-2.0-nano`, un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs. El modelo transcribe audio en modalidad offline, es decir, procesa la locución completa de una vez en lugar de hacer streaming, y devuelve texto con puntuación en 14 idiomas. Con 442,5 millones de parámetros, está pensado para despliegues ligeros donde el coste de inferencia y el tamaño en disco importan más que la latencia en tiempo real.

La arquitectura combina un encoder conformer de 24 capas y 768 unidades de anchura con un decoder Transformer de 4 capas y 1024 unidades, alimentado por 128 bins log-mel a 16 kHz y con un límite de 35 segundos por locución. La relevancia de esta ficha concreta reside en que el autor ha empaquetado los pesos en dos variantes GGUF (bf16 sin cambios y Q8_0 con cuantización selectiva) junto con el tokenizador y los hiperparámetros, lo que permite ejecutar el modelo fuera de Python mediante el runtime `vwedjat`.

Conviene señalar que esta conversión no es compatible con llama.cpp: la arquitectura declarada es `cohere-transcribe-2`, con claves propias, y encoder y decoder conviven en un mismo archivo. El soporte en `vwedjat` está en una rama de pull request, no en una release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder conformer (24 capas, 768 de anchura) + decoder Transformer (4 capas, 1024 de anchura) |
| Parametros totales | 442,5 M (442.536.960 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la entrada de audio admite hasta 35 s a 16 kHz |
| Tipos de cuantizacion | Bfloat16 (sin cambios) y Q8_0 selectivo (334 de 880 tensores en Q8_0) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos: `cohere-transcribe-2.0-nano.bf16.gguf` de 885 MB y `cohere-transcribe-2.0-nano.q8_0.gguf` de 474 MB); el checkpoint original se distribuye en `model.safetensors` |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder clásico de ASR. El encoder es un conformer de 24 capas con anchura 768, que consume entradas de 128 bins log-mel muestreadas a 16 kHz y extrae representaciones acústicas. El decoder es un Transformer de 4 capas y 1024 unidades que genera 16384 tokens BPE con puntuación. La decodificación es offline: se codifica la locución completa y se decodifica de una sola pasada, sin alineamiento incremental ni streaming.

Los datos de entrenamiento (número de horas de audio, composición del corpus y uso de técnicas como RLHF o DPO) no están disponibles en la información proporcionada; la model card solo describe la arquitectura y el formato de entrada y salida. Una innovación menor pero relevante en esta conversión es la cuantización selectiva Q8_0: se cuantizan los pesos de los productos matriciales y el embedding de tokens (334 de 880 tensores), dejando el resto en su precisión original, lo que reduce el tamaño de 885 MB a 474 MB prácticamente sin pérdida medible. También se han eliminado las cabezas de alineamiento temporal (`aux_ctc.*`), el filterbank y la ventana (que se calculan en tiempo de ejecución) y los contadores de entrenamiento.

## Capacidades

- Transcripción de voz a texto en modalidad offline por locución completa, con puntuación automática en la salida.
- Reconocimiento multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Detección automática del idioma: el modelo identifica el idioma de la entrada sin necesidad de indicarlo.
- Salida en tokens BPE con un vocabulario de 16384 entradas.
- Procesamiento de audio de hasta 35 segundos por petición, con rechazo explícito de frecuencias de muestreo distintas de 16 kHz.
- Servicio HTTP compatible con el endpoint `/v1/audio/transcriptions`, expuesto por el runtime `vwedjat`.
- No dispone de marcas de tiempo a nivel de palabra, al haberse eliminado las cabezas `aux_ctc.*`.
- No ofrece tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo especializado en ASR.

## Casos de uso

- Transcripción de notas de voz y mensajes de audio en aplicaciones de mensajería: con un límite de 35 s por locución y detección automática de idioma, encaja en la mayoría de audios cortos de usuario sin requerir configuración de idioma por parte del cliente.
- Subtitulado por lotes de grabaciones cortas: el modelo decodifica la locución completa de una pasada y produce puntuación, lo que simplifica el posprocesado de subtítulos en pipelines offline.
- Actas y resúmenes de reuniones segmentadas: dividiendo una reunión en fragmentos de menos de 35 s, se obtiene una transcripción en 14 idiomas que puede alimentar después un modelo de resumen o un índice de búsqueda.
- Archivado y búsqueda de audio corporativo: transcripción masiva de voicemails, llamadas grabadas o material educativo para construir un índice de búsqueda textual o un archivo conforme a políticas de retención.
- Preprocesado de datasets de investigación: generación de transcripciones base en inglés y otros 13 idiomas sobre corpus propios antes de un etiquetado manual o de un ajuste fino, dado el WER de 1,37 % reportado en LibriSpeech.
- Despliegue en entornos sin GPU y con recursos limitados: la variante Q8_0 de 474 MB puede ejecutarse en CPU con el preset `cpu-release` de `vwedjat`, lo que la hace apta para dispositivos de borde, intranets y contenedores pequeños.
- Integración en aplicaciones de escritorio o backends en C++: al ser un único archivo GGUF con tokenizador e hiperparámetros embebidos, se evita toda dependencia de Python y de la pila de PyTorch.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| WER en LibriSpeech (200 archivos, inglés) | 1,37 % | Mismo valor para bf16 y Q8_0 segun la model card |
| Transcripción de reunión de 25 s | bf16: tokens idénticos al modelo original; Q8_0: transcripción ligeramente distinta | Prueba cualitativa del autor, sin metrica numerica |

No se han publicado resultados de benchmarks adicionales (por ejemplo, FLEURS, Common Voice o MMLU) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada como cifra de pico; por tamaño de archivo, la variante Q8_0 ocupa 474 MB y la bf16 885 MB en memoria o en disco.
- GPU recomendadas: no disponible; el runtime `vwedjat` contempla presets de compilación `cuda-release`, `metal-release` y `cpu-release`, lo que cubre GPUs NVIDIA con CUDA toolkit, Apple Silicon con Metal y CPU.
- GPU de consumo: el tamaño del archivo (474 MB en Q8_0) sugiere que cabría en GPUs de consumo con 2 GB o más de VRAM, aunque no se publican cifras oficiales de memoria OOM ni de ocupación pico.
- Opciones de despliegue: únicamente `vwedjat` (rama `cohere-asr-offline` del fork del autor, correspondiente al PR #39, no publicado aún en release). El modelo no carga en llama.cpp.
- Requisitos de compilación: CMake 3.24 o superior, compilador C++17, OpenSSL 3 con cabeceras (`libssl-dev` en Ubuntu); sin OpenSSL, `--model` solo acepta archivos locales.
- Latencia y throughput: no disponible; no se publican mediciones de tiempo real ni de factor de tiempo real (RTF).
- Advertencia operativa: el servicio rechaza archivos que no estén a 16 kHz; la conversión puede hacerse con `ffmpeg -i input.mp3 -ar 16000 -ac 1 speech.wav`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| rootonchair/cohere-transcribe-2.0-nano (esta ficha) | 442,5 M | Locución de hasta 35 s a 16 kHz | Conformer + Transformer, GGUF | Apache-2.0 | Disponible (633 descargas) |
| CohereLabs/cohere-transcribe-2.0-nano | 442,5 M | Locución de hasta 35 s a 16 kHz | Conformer + Transformer, checkpoint original | Apache-2.0 | Checkpoint de referencia |
| Whisper (OpenAI) | No disponible en la información proporcionada | No disponible | Transformer encoder-decoder con ventana de 30 s | No disponible | No disponible |
| Otros modelos ASR en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks homogéneos ni de especificaciones verificadas de los modelos alternativos en la información proporcionada, por lo que la comparativa se limita a los puntos anteriores.

## Limitaciones y advertencias

- Ámbito temporal estricto: la entrada debe ser un WAV a 16 kHz; cualquier otra frecuencia de muestreo se rechaza.
- Duración máxima de 35 segundos por locución: no es un modelo de streaming ni soporta conversaciones de audio largas sin segmentar previamente.
- El campo `language` de la petición no se aplica todavía; se confía en la detección automática, lo que puede degradar la precisión en audios muy cortos o con mezcla de idiomas.
- Sin marcas de tiempo por palabra: las cabezas `aux_ctc.*` se han excluido de la conversión.
- Incompatible con llama.cpp: la arquitectura `cohere-transcribe-2` requiere el runtime `vwedjat`, y su soporte vive en una rama de pull request (PR #39) sin release.
- La cuantización Q8_0 produce transcripciones ligeramente distintas de la bf16 en pruebas cualitativas; para máxima fidelidad al checkpoint original debe usarse la variante `bf16`.
- Riesgo de alucinación en ASR offline: en fragmentos con música, ruido o silencios, los modelos de este tipo pueden generar texto no presente en el audio.
- Los idiomas con menor presencia de datos de entrenamiento (griego, polaco, vietnamita) pueden presentar un WER notablemente mayor; la model card solo reporta el 1,37 % de LibriSpeech para inglés.
- Licencia Apache-2.0 en el modelo base y en la conversión, por lo que el uso comercial está permitido siempre que se respeten los términos de atribución y copyleft moderado de la licencia.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/rootonchair/cohere-transcribe-2.0-nano)
- [Checkpoint original CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [Repositorio vwedjat](https://github.com/dotieuthien/vwedjat)
- [Pull request #39 de vwedjat](https://github.com/dotieuthien/vwedjat/pull/39)
- [Fork de rootonchair de vwedjat](https://github.com/rootonchair/vwedjat)
