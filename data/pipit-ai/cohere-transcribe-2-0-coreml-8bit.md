# pipit-ai/cohere-transcribe-2.0-coreml-8bit

## Resumen

Cohere Transcribe 2.0 Core ML 8-bit es una compilación cuantizada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere y Cohere Labs, y convertido a Core ML en 8 bits por FluidVoice para su ejecución en la GPU de Macs con Apple Silicon. Pipit distribuye esta copia sin modificaciones para garantizar la reproducibilidad de las medidas realizadas con el modelo. El modelo original es un ASR de 2.000 millones de parámetros que cubre 14 idiomas y añade marcas de tiempo a nivel de palabra, detección automática del idioma hablado y la posibilidad de generar transcripciones literales o limpias.

La relevancia de esta versión concreta radica en que reduce el peso de 4,1 GB (fp16) a 2,1 GB manteniendo una precisión prácticamente idéntica: una tasa media de error de palabra (WER) de 3,839 frente a 3,825 del original en ocho conjuntos de prueba en inglés, y errores iguales o menores en las 11 grabaciones largas evaluadas. Esto permite desplegar un ASR de calidad producción directamente en el dispositivo, sin depender de servicios en la nube.

El modelo es también un alineador forzado y su hermano menor, Cohere Transcribe 2.0 Nano, cuenta con 450 millones de parámetros y las mismas funciones. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (encoder con ventanas de audio de 35 s, atención cruzada y decoder autorregresivo con caché de clave/valor; cabezas de temporización en fp32 sobre CPU) |
| Parametros totales | 2.000 millones (modelo original); el build Core ML 8-bit ocupa 2,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 35 segundos por el encoder; procesamiento de grabaciones largas mediante segmentación (probado con archivos de 1 a 15 minutos) |
| Tipos de cuantizacion | 8 bits con tablas de búsqueda (lookup tables) por cada 16 filas en encoder, atención cruzada y decoder; cabezas de temporización en fp32 |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`: CohereEncoder, CohereTimingHeads, CohereCrossKV, CohereDecoderStep) junto con `cohere_v2.json`, `mel_filters.bin` y tokenizador |

## Arquitectura y entrenamiento

El modelo original es un sistema ASR encoder-decoder de tipo transformer. El encoder procesa ventanas de audio de 35 segundos y genera representaciones que alimentan las claves y valores de atención cruzada (`CohereCrossKV`). El decoder opera paso a paso con caché de clave/valor (`CohereDecoderStep`) y las cabezas de temporización (`CohereTimingHeads`) producen marcas de tiempo a nivel de palabra. La cuantización de FluidVoice aplica tablas de búsqueda de 8 bits por cada 16 filas en el encoder, la atención cruzada y el decoder, mientras que las cabezas de temporización permanecen en fp32 sobre la CPU para preservar la precisión temporal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo es la sucesión de `cohere-transcribe-03-2026` e incorpora detección de idioma, transcripción literal o limpia y alineación forzada como capacidades diferenciales.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas con detección automática del idioma hablado.
- Generación de marcas de tiempo a nivel de palabra (word timestamps).
- Transcripción en dos modos: literal (tal como se habla) y limpia.
- Alineación forzada (forced alignment) de transcripciones con audio.
- Procesamiento de grabaciones largas mediante segmentación en ventanas.
- Ejecución en el dispositivo sobre la GPU de Apple Silicon, sin conexión a red.
- No se documenta soporte de tool calling, agentes ni otras capacidades multimodales en la información disponible.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa grabaciones de varios minutos con marcas de tiempo por palabra, lo que permite generar actas sincronizadas y buscar fragmentos por instante exacto.
- Subtitulado automático: las marcas de tiempo a nivel de palabra y el modo de transcripción limpia facilitan la generación de subtítulos alineados para vídeo en 14 idiomas.
- Dictado por voz en aplicaciones de escritorio para macOS: al ejecutarse en la GPU de Apple Silicon y ocupar 2,1 GB, puede integrarse en apps nativas sin depender de servicios externos ni comprometer la privacidad del audio.
- Análisis de llamadas de atención al cliente: la detección automática de idioma y la transcripción literal permiten auditar conversaciones multilingües y extraer métricas de calidad.
- Alineación forzada en investigación lingüística: el modelo puede alinear transcripciones existentes con audio para estudiar fenómenos fonéticos o medir tiempos de habla.
- Generación de corpus para entrenamiento de otros modelos: la transcripción de archivos de audio largos (probada con grabaciones de 1 a 15 minutos) permite construir datasets etiquetados con marcas temporales.
- Accesibilidad: conversión de audio a texto en tiempo casi real en el dispositivo para personas con discapacidad auditiva, sin enviar datos a la nube.

## Benchmarks y rendimiento

Los datos disponibles comparan el build 8-bit con el original en fp32 (menor es mejor). No se han publicado resultados de benchmarks estándar como MMLU o HumanEval, ya que se trata de un modelo ASR.

**Inglés, 990 clips de 8 conjuntos públicos (WER, %)**

| Conjunto | Original | 8-bit | Diferencia |
|---|---:|---:|---:|
| AMI | 7,40 | 7,40 | 0,00 |
| GigaSpeech | 8,46 | 8,54 | +0,08 |
| LibriSpeech clean | 0,98 | 0,98 | 0,00 |
| LibriSpeech other | 1,50 | 1,50 | 0,00 |
| Monsoon (inglés indio) | 2,08 | 2,08 | 0,00 |
| SPGISpeech | 2,90 | 2,90 | 0,00 |
| URGENT 2024 (ruidoso) | 5,85 | 5,85 | 0,00 |
| VoxPopuli | 1,43 | 1,46 | +0,03 |
| **Media** | **3,825** | **3,839** | **+0,014** |

**Otros idiomas, 250 clips**

| Conjunto | Original | 8-bit |
|---|---:|---:|
| FLEURS alemán | 3,383 | 3,383 |
| FLEURS inglés | 4,074 | 4,074 |
| FLEURS francés | 6,452 | 6,592 |
| FLEURS japonés (CER) | 2,597 | 2,597 |
| FLEURS chino (CER) | 7,013 | 7,013 |
| Clips de paridad de Cohere | 10,061 | 10,061 |

En las 11 grabaciones largas (1-15 minutos) el build 8-bit obtiene un error igual o menor que el original; por ejemplo, en una llamada de resultados en inglés pasa de 12,53 a 12,50 y en una grabación en japonés de 3,05 a 2,87. El 99,5 % de las marcas de tiempo por palabra quedan dentro de 40 ms del original, y 982 de 990 clips en inglés producen exactamente los mismos tokens.

## Requisitos de hardware

- VRAM/espacio: 2,1 GB de pesos en disco; la inferencia se ejecuta en la GPU unificada de Apple Silicon, por lo que la memoria compartida debe alojar el modelo y el estado de inferencia.
- GPU recomendadas: Macs con Apple Silicon (serie M1 en adelante); el modelo está compilado específicamente para Core ML y la GPU de estos chips.
- No está pensado para GPU NVIDIA ni para ejecución en CPU x86; el build es exclusivo de Core ML.
- Despliegue: integración nativa mediante Core ML en aplicaciones Swift/macOS; el modelo original puede ejecutarse con 🤗 Transformers y vLLM, pero esos runners no utilizan estos archivos Core ML.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que el pipeline completo en Swift sobre la GPU de un Mac mantiene la precisión del original, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Marcas de tiempo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML 8-bit (este) | 2.000 M | 14 | Sí, por palabra | Apache 2.0 | Core ML para Apple Silicon |
| Cohere Transcribe 2.0 (original) | 2.000 M | 14 | Sí, por palabra | Apache 2.0 | 🤗 Transformers, vLLM |
| Cohere Transcribe 2.0 Nano | 450 M | 14 (mismas funciones) | Sí, por palabra | Apache 2.0 | Disponible en Hugging Face |
| Cohere Transcribe 03-2026 (predecesor) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos ASR de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para Core ML y la GPU de Apple Silicon; no puede desplegarse en GPUs NVIDIA ni en servidores x86 sin recurrir al modelo original.
- La cuantización a 8 bits introduce diferencias mínimas pero no nulas: 8 de 990 clips en inglés difieren en una palabra o una coma, y el WER medio sube 0,014 puntos.
- El encoder procesa ventanas de 35 segundos; las grabaciones largas requieren segmentación, lo que puede afectar a la coherencia en los límites entre segmentos.
- Riesgo de alucinación y errores en audio ruidoso: el WER en URGENT 2024 es del 5,85 % y en AMI del 7,40 %, por lo que en entornos muy ruidosos o con solapamiento de hablantes la precisión cae.
- No se documentan sesgos específicos por idioma o acento; el rendimiento en inglés indio (Monsoon, 2,08 %) es bueno, pero no hay datos de otros acentos o dialectos.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar los archivos `LICENSE` y `NOTICE` junto con los pesos.
- Si se redistribuye el modelo, debe acreditarse como "Built by Cohere, quantized by FluidVoice".
- No se dispone de información sobre el dataset de entrenamiento, lo que limita la evaluación de sesgos y de cobertura lingüística real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pipit-ai/cohere-transcribe-2.0-coreml-8bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Build original de FluidVoice: https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-coreml-8bit
- Modelo Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Repositorio de Pipit: https://github.com/Neeeser/Pipit
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- FluidVoice: https://fluidvoice.com
