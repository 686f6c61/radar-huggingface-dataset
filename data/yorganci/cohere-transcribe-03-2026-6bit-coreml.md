# yorganci/cohere-transcribe-03-2026-6bit-coreml

## Resumen

`cohere-transcribe-03-2026-6bit-coreml` es una conversión a Core ML del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-03-2026`, publicada por el usuario yorganci. No se trata de un modelo nuevo entrenado desde cero, sino de un paquete de modelos compilados para Apple Silicon que ejecuta la mayor parte del cómputo en el Neural Engine, con pesos comprimidos mediante paletas k-means de 6 bits por tensor. El paquete ocupa 1.550 MiB repartidos en 33 ficheros y requiere macOS 15.0 o superior sobre hardware Apple Silicon.

La relevancia de esta ficha es práctica: permite ejecutar un sistema ASR multilingüe de Cohere Labs de forma local en Macs, sin depender de servicios en la nube ni de GPUs dedicadas. La arquitectura interna declarada es `cohere-asr`, dividida en un frontend de audio, cuatro bloques de encoder, un módulo de prompt y un decoder, todos ellos con función `audio_560000` salvo el decoder, que expone una única función. El modelo cubre 14 idiomas y se distribuye bajo licencia Apache-2.0.

Conviene subrayar que esta publicación es una cuantización y portabilidad, no una evaluación independiente del modelo base. Los datos de arquitectura, número de parámetros y composición del corpus de entrenamiento del modelo original no figuran en la información disponible; solo se documentan los detalles de la conversión y una evaluación reducida realizada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `cohere-asr` (frontend de audio, 4 bloques de encoder, módulo de prompt y decoder); formato de paquete 3 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; la función de audio se denomina `audio_560000` y se evalúa con un clip largo de 62 s |
| Tipos de cuantización | 6 bits con paletas k-means por tensor en encoder_0 a encoder_3, prompt y decoder; frontend sin comprimir; cómputo en float16 (constantes del frontend en float32) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`/paquete con `manifest.json` y ficheros verificables por tamaño y SHA-256); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete reproduce el modelo base `CohereLabs/cohere-transcribe-03-2026` mediante una división en módulos: un `frontend` que procesa el audio de entrada en CPU, cuatro etapas de encoder (`encoder_0` a `encoder_3`) y un `prompt` que se ejecutan en CPU y Neural Engine, y un `decoder` que también usa CPU y Neural Engine. La conversión la realizó el proyecto `transcribe-models` 0.0.1 (commit `ff6f17639ee4d20f3724f9dfa6d99c34755dc77b`) con coremltools 9.0, portando previamente los pesos a PyTorch. La compresión aplicada es una cuantización de 6 bits con paletas k-means calculadas por tensor, aplicada a todos los módulos salvo el frontend.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de decodificación del modelo original. La model card de esta conversión solo documenta el proceso de portabilidad y compresión, no el entrenamiento. La primera carga en una máquina compila los modelos para el Neural Engine, lo que puede tardar desde segundos hasta un par de minutos; las cargas posteriores son rápidas.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) con pipeline `automatic-speech-recognition`.
- Soporte multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción de audio largo con marcas de tiempo, según la evaluación incluida con un clip de 62 s.
- Entrada de audio a 16 kHz mediante la API `Audio::new(&samples, 16_000)` del crate `transcribe-model-darwin`.
- Ejecución local en Apple Silicon con uso intensivo del Neural Engine.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Transcripción local de reuniones en Mac: el paquete permite procesar audio de 16 kHz en el propio equipo, sin enviar grabaciones a servicios externos, lo que simplifica el cumplimiento de privacidad en entornos corporativos.
- Subtitulado de vídeo con marcas de tiempo: la evaluación con un clip de 62 s en modo long-form con timestamps sugiere que el decoder puede alinearse con segmentos temporales, útil para generar subtítulos en postproducción.
- Dictado multilingüe en aplicaciones de escritorio: con 14 idiomas cubiertos, se puede integrar en editores de texto o herramientas de notas para usuarios que alternan entre español, inglés, francés o alemán.
- Archivado y búsqueda de grabaciones: transcribir llamadas o entrevistas en lote en un Mac para indexar el texto resultante y habilitar búsqueda semántica sobre el contenido hablado.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en eventos presenciales o videollamadas, ejecutando el modelo en el portátil del organizador.
- Investigación en lingüística de campo: transcripción de corpus orales en griego, polaco, vietnamita o coreano sin depender de infraestructura cloud, con verificación de integridad de los ficheros mediante SHA-256 del manifiesto.
- Prototipado de asistentes de voz: integración en el crate Rust `transcribe-model-darwin` para construir pipelines de voz a texto dentro de aplicaciones nativas de macOS.

## Benchmarks y rendimiento

Evaluación publicada por el autor con `transcribe-eval` en un Apple M4. Las tasas de error se expresan en caracteres para japonés y en palabras para el resto.

| Conjunto | Tasa de error | Sustituciones | Deleciones | Inserciones | Unidades de referencia |
|---|---|---|---|---|---|
| LibriSpeech test-clean, 20 enunciados | 0,80 % | 2 | 0 | 2 | 500 |
| LibriSpeech test-clean, clip de 62 s, long-form con timestamps | 0,70 % | 1 | 0 | 0 | 142 |
| FLEURS de, 10 enunciados | 3,79 % | 6 | 1 | 1 | 211 |
| FLEURS fr, 10 enunciados | 11,11 % | 5 | 5 | 18 | 252 |
| FLEURS es, 10 enunciados | 2,73 % | 2 | 2 | 3 | 256 |
| FLEURS ja, 10 enunciados | 2,81 % | 11 | 0 | 2 | 462 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con otros sistemas ASR. Las muestras evaluadas son pequeñas (10 o 20 enunciados), por lo que las cifras deben tomarse como indicativas y no como una caracterización robusta del rendimiento.

## Requisitos de hardware

- Plataforma obligatoria: macOS 15.0 o superior sobre Apple Silicon (M1 o posterior); no funciona en Intel ni en otros sistemas operativos.
- Tamaño en disco: 1.550 MiB en 33 ficheros, más el espacio temporal de compilación para el Neural Engine en la primera carga.
- Memoria: no se documenta un requisito de RAM o VRAM unificado; al ejecutarse en Neural Engine y CPU, no depende de una GPU discreta.
- GPU recomendadas: no aplica; el paquete está diseñado para Neural Engine y CPU de Apple Silicon.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada, aunque no se especifica el consumo exacto.
- Despliegue: crate Rust `transcribe-model-darwin` (`AnyModel::load`), con descarga y verificación de `manifest.json` y de cada fichero por tamaño y SHA-256. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que la primera carga compila los modelos (de segundos a un par de minutos) y que las cargas posteriores son rápidas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `yorganci/cohere-transcribe-03-2026-6bit-coreml` | ASR, conversión Core ML 6 bits | 14 | Apache-2.0 | Core ML | Hugging Face, 11 descargas |
| `CohereLabs/cohere-transcribe-03-2026` | ASR original | 14 | Apache-2.0 | no disponible en esta ficha | Hugging Face (modelo base) |
| Whisper (variantes de OpenAI) | ASR | multilingüe | licencia variable según variante | safetensors, GGUF, Core ML en conversiones de terceros | amplia disponibilidad |

No se dispone de datos de parámetros, contexto ni benchmarks comparables entre estas opciones en la información proporcionada, por lo que la comparación cuantitativa queda como no disponible. La diferencia principal frente al modelo base es el formato: esta versión está empaquetada para Neural Engine con compresión de 6 bits, mientras que el original se distribuye en su formato nativo.

## Limitaciones y advertencias

- La evaluación se basa en muestras muy pequeñas (10 o 20 enunciados) y en un único equipo (Apple M4); no hay validación independiente.
- La tasa de error en FLEURS fr es notablemente superior (11,11 %) que en otros idiomas, con 18 inserciones; el rendimiento no es homogéneo entre lenguas.
- La cuantización de 6 bits con paletas k-means puede degradar la precisión respecto al modelo original; no se publica una comparación directa entre ambas versiones.
- Dependencia exclusiva de macOS 15.0 y Apple Silicon; no es portable a Linux, Windows, GPUs NVIDIA ni entornos de servidor convencionales.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones de contexto más allá de la función `audio_560000`.
- La licencia Apache-2.0 permite uso comercial, pero el aviso NOTICE exige conservar la atribución a Cohere Labs y documentar los cambios aplicados.
- El autor de la conversión no es Cohere Labs; la responsabilidad sobre el rendimiento del paquete recae en el publicador de la cuantización.
- La primera carga implica compilación para el Neural Engine, lo que puede afectar a despliegues con arranques frecuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yorganci/cohere-transcribe-03-2026-6bit-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Repositorio del proyecto transcribe: https://github.com/atahanyorganci/transcribe
- Resultado de búsqueda web sin relación con el modelo (descartado): https://blog.mylifenote.ai/journaling-ideas/
