# Scrya/parakeet-tdt-0.6b-v3-nsc5-nemo-speech-cpp-f16

## Resumen

Este repositorio contiene una conversión a GGUF en precisión f16 del modelo de reconocimiento automático del habla (ASR) Scrya/parakeet-tdt-0.6b-singlish-v1, publicada por el usuario Scrya para su uso con NeMo-Speech.cpp, el runtime en C++ de NVIDIA para modelos de voz de NeMo. El modelo subyacente es un ajuste fino de NVIDIA Parakeet-TDT-0.6B-v3 sobre 1.386 horas de inglés de Singapur conversacional procedentes de cinco partes del National Speech Corpus (NSC) de IMDA, con datos y ajustes orientados a audio de salas de reuniones.

La arquitectura es un transductor TDT (Token-and-Duration Transducer) con 637.329.158 parámetros, una variante de los modelos CTC/transducer clásicos que predice de forma conjunta tokens y duraciones, lo que permite decodificación no autorregresiva por bloques y un rendimiento alto. El modelo está especializado en inglés de Singapur (singlish) y produce texto con puntuación, mayúsculas y números escritos con palabras (por ejemplo, "twenty five" en lugar de "25").

La relevancia de esta ficha reside en que empaqueta un modelo ASR de 0,6B parámetros en un único archivo GGUF de 1,30 GB que se ejecuta en NeMo-Speech.cpp 0.3.0, con soporte de CLI, servidor HTTP compatible con la API de OpenAI y procesamiento por lotes en GPU. El autor indica que la versión 2 del modelo (en otro repositorio) comete menos errores en todos los conjuntos de prueba de NSC, por lo que esta versión 1 se mantiene por compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (Token-and-Duration Transducer), familia Parakeet de NVIDIA |
| Parametros totales | 637.329.158 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana depende del audio de entrada y del runtime) |
| Tipos de cuantizacion | f16 (este repositorio); q8_0 disponible en otro repositorio del mismo autor |
| Idiomas soportados | en (inglés, con especialización en inglés de Singapur) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (f16); el modelo base también se distribuye en safetensors y `.nemo` |

## Arquitectura y entrenamiento

El modelo es un transductor TDT de la familia Parakeet, una evolución del transducer RNN-T en la que el predictor emite simultáneamente el token y su duración, lo que reduce el número de pasos de decodificación y acelera la inferencia sin sacrificar precisión. El modelo base es NVIDIA Parakeet-TDT-0.6B-v3, ajustado por Scrya sobre 1.386 horas de inglés de Singapur conversacional de cinco partes del NSC de IMDA, con datos y ajustes escogidos específicamente para habla en salas de reuniones.

El autor no detalla en la información disponible la composición exacta del dataset de ajuste fino, el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). Sí se documenta que el proceso de conversión a GGUF f16 preserva el comportamiento del modelo original: sobre una muestra de 5.000 clips (7,15 horas, ponderación equitativa por parte del NSC), la diferencia de WER normalizado frente al original en transformers fp32 es de -0,02 puntos porcentuales con intervalo de confianza del 95% de [-0,05, +0,01], es decir, estadísticamente indistinguible. El archivo genera exactamente el mismo texto que el original en 4.872 de los 5.000 clips.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con especialización en inglés de Singapur conversacional.
- Transcripción con puntuación y mayúsculas, y números escritos con palabras ("twenty five" en lugar de "25").
- Decodificación por transductor TDT con límite de 3 tokens por fotograma de audio, lo que permite procesamiento por lotes y alta velocidad.
- Procesamiento de archivos individuales o directorios completos mediante la CLI de NeMo-Speech.cpp.
- Servicio HTTP compatible con la API de transcripciones de OpenAI (`/v1/audio/transcriptions`), con `GET /ready`, `GET /v1/models` y `response_format=verbose_json` para marcas de tiempo por palabra.
- Procesamiento por lotes en GPU con `--concurrency` para agrupar peticiones que llegan juntas.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas del audio.

## Casos de uso

- Transcripción de reuniones y salas de reuniones: el ajuste fino se realizó específicamente sobre audio de salas de reuniones del NSC, por lo que es el escenario para el que se optimizó el modelo; se usaría con `nemo-speech transcribe` sobre las grabaciones y `--verbatim` para preservar los números tal cual.
- Subtitulado y actas automáticas de conversaciones en inglés de Singapur: el modelo maneja el registro coloquial y la pronunciación local mejor que un ASR genérico en inglés, lo que reduce la tasa de error en entornos singapurenses.
- Servicio interno de transcripción como API: desplegando `nemo-speech serve` con batching habilitado, se expone un endpoint compatible con OpenAI que cualquier cliente con el paquete `openai` puede consumir apuntando a `base_url="http://127.0.0.1:8080/v1"`.
- Procesamiento por lotes de archivos de audio: con `--concurrency 16` y `--format json --output-dir out` se pueden transcribir carpetas enteras de clips en una sola pasada sobre GPU, adecuado para pipelines de ingestión de audio.
- Generación de transcripciones con marcas de tiempo por palabra: usando `response_format=verbose_json` se obtienen timestamps por palabra, útiles para alineación, búsqueda o edición de vídeo (aunque la confianza por palabra es siempre 1 en la versión 0.3.0 del runtime).
- Investigación en ASR de variedades del inglés: al estar bajo CC-BY-4.0 y publicarse en GGUF junto con safetensors y `.nemo`, sirve como punto de partida reproducible para comparativas de WER entre formatos y cuantizaciones.
- Evaluación comparativa de cuantizaciones: el autor publica también un q8_0 del mismo modelo, lo que permite medir el compromiso entre tamaño (aproximadamente la mitad) y fidelidad de salida en un mismo conjunto de prueba.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una muestra de 5.000 clips aleatorios (1.000 por parte del NSC, 7,15 horas, ponderación equitativa por parte), comparando este archivo GGUF f16 con el modelo original en transformers fp32 con decodificación greedy y límite de 3 tokens por fotograma:

| Modelo | WER normalizado | WER con formato | Diferencia normalizada | Velocidad en RTX 5090 |
|---|---:|---:|---|---:|
| Original (transformers, fp32) | 8,54% | 15,79% | — | — |
| Este archivo, un clip a la vez | 8,52% | 15,75% | -0,02 [-0,05, +0,01] | 181x tiempo real |

Desglose por parte del NSC:

| Parte | Original normalizado | Este archivo normalizado | Original con formato | Este archivo con formato |
|---|---:|---:|---:|---:|
| Part 3 SDM | 9,90% | 9,89% | 16,63% | 16,56% |
| Part 3 Same Room | 10,91% | 10,78% | 16,27% | 16,11% |
| Part 4 | 14,70% | 14,70% | 23,26% | 23,22% |
| Part 5 | 6,40% | 6,38% | 12,98% | 12,94% |
| Part 6.3 | 6,07% | 6,08% | 13,98% | 14,01% |

El autor advierte que el WER de la muestra es inferior al de los conjuntos de prueba completos, que están mayoritariamente compuestos por la Parte 3. Las velocidades indicadas incluyen el arranque del runtime y la carga del modelo para la ejecución completa de los 5.000 clips.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF f16 ocupa 1,30 GB en disco; en GPU la huella es del orden de esa cifra más los buffers del runtime, aunque el autor no publica una cifra exacta de VRAM.
- GPU recomendadas: RTX 5090 es la empleada en las mediciones del autor (181x tiempo real); cualquier GPU NVIDIA con al menos unos pocos GB libres debería poder ejecutar el modelo. No se publican cifras para A100 o H100.
- Cabe en GPU de consumo: sí, por el tamaño del archivo (1,30 GB en f16) es apto para GPUs de consumo; el autor no detalla modelos concretos más allá de la RTX 5090.
- Ejecución en CPU: el runtime admite `gpu: -1` en la configuración del servidor para usar CPU, aunque no se publican métricas de rendimiento en ese modo.
- Opciones de despliegue: NeMo-Speech.cpp 0.3.0 (CLI `nemo-speech transcribe` y servidor `nemo-speech serve`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 181x tiempo real en una RTX 5090 para la ejecución completa de 5.000 clips (incluyendo arranque y carga); con `--concurrency 16` el runtime agrupa clips en lotes de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER normalizado (muestra NSC) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este archivo (Parakeet-TDT-0.6B-v3 NSC5 f16 GGUF) | 637 M | No disponible | 8,52% | cc-by-4.0 | GGUF f16 en este repo |
| Scrya/parakeet-tdt-0.6b-singlish-v1 (original, fp32) | 637 M | No disponible | 8,54% | cc-by-4.0 | safetensors y `.nemo` en el repo principal |
| Scrya/parakeet-tdt-0.6b-singlish-v1-nemo-speech-cpp-q8_0 | 637 M | No disponible | Igual o ligeramente mejor en la misma muestra (según el autor) | cc-by-4.0 | GGUF q8_0, aproximadamente la mitad de tamaño |
| Scrya/parakeet-tdt-0.6b-singlish-v2-nemo-speech-cpp-f16 | 637 M | No disponible | Menos errores que v1 en todos los conjuntos de prueba NSC (según el autor) | cc-by-4.0 | GGUF f16 en otro repositorio |

No se dispone de datos de benchmarks frente a modelos ASR de otros autores (por ejemplo, Whisper) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en inglés de Singapur y en audio de salas de reuniones; su rendimiento fuera de ese dominio (otros acentos, otros idiomas, audio ruidoso) no está documentado y probablemente sea peor.
- Solo soporta inglés (`en`); no es multilingüe.
- Riesgo de alucinación y errores de transcripción inherentes a todo ASR; el WER normalizado en las partes más difíciles del NSC (Parte 4) llega al 14,70%.
- El autor indica que la versión 2 del modelo comete menos errores en todos los conjuntos de prueba de NSC; esta versión 1 se mantiene sin cambios por compatibilidad, pero no es la recomendada para nuevos despliegues.
- El servidor HTTP no tiene API key por defecto; hay que definir `NEMO_SPEECH_HTTP_API_KEY` antes de exponerlo en red.
- En `verbose_json`, la confianza por palabra es siempre 1 porque NeMo-Speech.cpp 0.3.0 no calcula confianza por palabra para modelos transductor; no debe usarse como señal de calidad.
- El modelo escribe números con palabras ("twenty five" en lugar de "25"); para conservar ese comportamiento hay que usar `--verbatim`, ya que el runtime puede reescribir números en caso contrario.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos y la atribución requerida al modelo base de NVIDIA.
- El repositorio tiene muy poca tracción (243 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de uso en producción a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scrya/parakeet-tdt-0.6b-v3-nsc5-nemo-speech-cpp-f16
- Modelo base (ajuste fino singlish v1): https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v1
- Versión 2 del modelo en GGUF f16: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2-nemo-speech-cpp-f16
- Versión q8_0 del mismo modelo: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v1-nemo-speech-cpp-q8_0
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Documentación de la API de NeMo-Speech.cpp v0.3.0: https://github.com/NVIDIA/NeMo-Speech.cpp/blob/v0.3.0/
