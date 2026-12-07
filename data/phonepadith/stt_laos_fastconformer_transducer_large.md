# Phonepadith/stt_laos_fastconformer_transducer_large

## Resumen

`stt_laos_fastconformer_transducer_large` es un modelo de reconocimiento automático del habla (ASR) especializado en lao (ພາສາລາວ), desarrollado por Phonepadith. Se trata de un ajuste fino del checkpoint `typhoon-ai/typhoon-asr-realtime`, una arquitectura NeMo FastConformer con cabecera Transducer (RNNT). El modelo resuelve el problema de la transcripción de voz en lao, un idioma de bajos recursos para el que existen pocos sistemas ASR de calidad y donde los modelos multilingües genéricos rinden de forma deficiente.

Con 114M de parámetros, el modelo alcanza un CER del 8,44 % sobre un conjunto de test retenido de 1.583 clips, quedándose a menos de medio punto del mejor modelo comparado (325M de parámetros) siendo un tercio de su tamaño y el más rápido de los cinco medidos (0,091 s por clip). Su relevancia radica en demostrar que el preentrenamiento acústico en tailandés puede transferirse eficazmente al lao pese a que los sistemas de escritura no se solapan, sustituyendo el vocabulario completo y reentrenando el decodificador.

El modelo está pensado para inferencia offline por lotes, no para streaming, y su licencia es propietaria (`aidctech`), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer + Transducer (RNNT) |
| Parámetros totales | 114M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | atención de contexto completo (`att_context_size = [-1, -1]`, estilo `regular`); clips de hasta 30 s |
| Tipos de cuantización | no disponible |
| Idiomas soportados | lao (lo); emite segmentos en inglés en script latino |
| Licencia | `aidctech` (other, propietaria) |
| Formato de pesos | `.nemo` (checkpoint NeMo) |
| Vocabulario | BPE de 1.024 piezas en lao, 2,27 caracteres por pieza |
| Frecuencia de muestreo | 16 kHz mono |
| Modelo base | `typhoon-ai/typhoon-asr-realtime` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer-Transducer de NVIDIA NeMo: un encoder convolucional-aumentado con atención completa que alimenta una red conjunta y un decodificador RNNT. El checkpoint base es tailandés y su vocabulario SentencePiece de 2.048 piezas no contiene ninguna pieza en lao (1.985 son tailandesas), por lo que un round-trip en lao falla en 200 de 200 frases. El autor sustituyó el vocabulario por completo mediante `change_vocabulary`, descartando la red conjunta y el decodificador y reentrenándolos desde cero, mientras el encoder conserva el preentrenamiento acústico tailandés. Esa transferencia acústica entre tailandés y lao es lo que permite que un modelo de 114M sea competitivo.

El tokenizador lao se entrenó con `normalization_rule_name="identity"`, ajuste imprescindible porque la normalización NFKC por defecto descompone ligaduras lao (ໜ → ຫນ, ຳ → ໍ + າ) de forma irreversible; el round-trip pasa de 87/200 con el valor por defecto a 199/200 con `identity`. El ajuste fino se realizó durante 6 épocas, con batch efectivo de 32 (8 × 4 de acumulación de gradiente), learning rate 1e-3 con 500 pasos de warmup, precisión bf16-mixed, sobre una única NVIDIA GB10 (aarch64, sm_121), con un tiempo de aproximadamente 19 minutos por época y un pico de 15,53 GB de VRAM. La selección de checkpoint se hizo por mejor WER en validación; el error de validación cayó de forma monótona en las seis épocas sin aplanarse, por lo que un entrenamiento más largo probablemente mejoraría el resultado.

## Capacidades

- Transcripción de voz en lao a texto, con CER del 8,44 % en test y 8,52 % en validación.
- Reconocimiento de segmentos code-switched en inglés, emitidos en script latino real en lugar de transliterarse al lao.
- Emisión de números como dígitos (`6.0`) en lugar de deletreados.
- Inferencia rápida: 0,091 s por clip, la más rápida de los seis modelos lao medidos con el mismo scorer.
- Procesamiento por lotes (`batch_size` configurable en `transcribe`).
- No soporta streaming nativo: el checkpoint usa atención de contexto completo, no `chunked_limited`.
- No incluye restauración de puntuación ni capitalización más allá de lo que infiere el modelo acústico.
- Solo transcripción de un único hablante; la diarización requiere un modelo aparte.

## Casos de uso

- Transcripción de archivos de audio y vídeo en lao: el modelo procesa clips de hasta 30 segundos con un coste de 0,091 s por clip, adecuado para digitalizar archivos de entrevistas, programas de radio o material formativo.
- Subtitulado automático de contenido audiovisual lao: dado su bajo coste computacional (114M de parámetros) y su velocidad, puede ejecutarse en pipelines de generación de subtítulos por lotes sin GPU de gama alta.
- Investigación lingüística y corpus orales: permite transcribir grabaciones de campo en lao para construir corpus anotados, con la ventaja de que el modelo emite inglés code-switched en latín, útil para preservar la forma original de los préstamos.
- Archivado y búsqueda de audio institucional: transcripción de reuniones o registros administrativos en lao para indexación y búsqueda textual, segmentando previamente el audio en fragmentos de 30 s.
- Evaluación comparativa de ASR de bajos recursos: sirve como referencia ligera (114M) frente a modelos CTC de 300M+ en experimentos de investigación sobre idiomas de bajos recursos.
- Integración en aplicaciones de accesibilidad: transcripción de voz a texto para usuarios laoparlantes en entornos donde no hay conectividad o se requiere procesamiento local, dado el reducido tamaño del modelo.
- Prototipado de asistentes de voz en lao: aunque no es streaming, la relectura completa de un búfer rodante con un factor de tiempo real en torno a 0,01 resulta viable para transcripción casi en vivo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el mismo conjunto de 1.583 clips retenidos y el mismo scorer:

| Modelo | Parámetros | CER |
|---|---|---|
| omniASR CTC v2 | 325M | 7,94 % |
| **este modelo** | **114M** | **8,44 %** |
| XLSR-53 | 317M | 8,82 % |
| Qwen3-ASR | 0,78B | 11,47 % |
| Whistle | 29MB | 12,31 % |

En validación (1.619 clips) el CER es del 8,52 %. La latencia de inferencia es de 0,091 s por clip, la más rápida de los seis modelos lao medidos. Por transcripciones completamente correctas, el modelo obtiene 98 coincidencias exactas frente a 69 y 60 de dos modelos CTC más grandes, pese a quedar por detrás en CER. El autor advierte que debe leerse CER y no WER, ya que el lao se escribe sin espacios entre palabras y el WER mide principalmente dónde decide segmentar el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento usó un pico de 15,53 GB, por lo que la inferencia en bf16 requiere bastante menos.
- GPU recomendadas: cualquier GPU con soporte bf16; el entrenamiento se validó en una NVIDIA GB10 (aarch64, sm_121). Para inferencia basta una GPU de gama media.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (114M de parámetros, repo de 0,5 GB); se requiere soporte de NeMo y bf16.
- Opciones de despliegue: NeMo (`nemo.collections.asr.models.ASRModel.restore_from`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,091 s por clip; factor de tiempo real en torno a 0,01 según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | CER | Licencia | Disponibilidad |
|---|---|---|---|---|
| **este modelo** | 114M | 8,44 % | `aidctech` (propietaria) | Hugging Face (NeMo) |
| omniASR CTC v2 | 325M | 7,94 % | no disponible | no disponible |
| XLSR-53 | 317M | 8,82 % | no disponible | no disponible |
| Qwen3-ASR | 0,78B | 11,47 % | no disponible | no disponible |
| Whistle | 29MB | 12,31 % | no disponible | no disponible |

Este modelo ofrece el mejor equilibrio tamaño/precisión/velocidad de la comparativa: queda a 0,5 puntos del mejor CER con un tercio de sus parámetros y es el más rápido. Los datos de licencia y disponibilidad de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con clips de hasta 30 segundos; el audio más largo debe segmentarse antes de la inferencia.
- El inglés code-switched se emite en script latino, no transliterado al lao; esto discrepa de referencias transliteradas y penaliza el CER aunque la salida sea correcta.
- Los números se emiten como dígitos, no deletreados.
- Sin restauración de puntuación ni capitalización más allá de la inferida por el modelo acústico.
- Solo un hablante por transcripción; la diarización requiere un modelo separado.
- No es un checkpoint de streaming: usa atención de contexto completo y forzar atención limitada degradaría la precisión; para transcripción en vivo hay que releer el búfer completo.
- Licencia propietaria `aidctech`: revisar el archivo LICENSE antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos no documentados en la información disponible.
- El CER del 8,44 % está medido contra referencias que transliteran el inglés al lao, lo que infravalora la calidad real de la salida en esos casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phonepadith/stt_laos_fastconformer_transducer_large
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-asr-realtime
- Licencia: LICENSE (incluida en el repositorio del modelo)
- Repositorio de reproducción (pipeline, tokenizador lao, fine-tune, evaluación y scorer): no disponible como enlace directo en la información proporcionada
- Paper o blog del autor: no disponible
