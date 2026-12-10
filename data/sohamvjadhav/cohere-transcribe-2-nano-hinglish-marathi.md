# sohamvjadhav/cohere-transcribe-2-nano-hinglish-marathi

## Resumen

Cohere Transcribe 2 Nano, fine-tuned para Hinglish romanizado y marathi es un ajuste fino no oficial del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado por el usuario sohamvjadhav. El objetivo es transcribir voz con cambio de código hindi-inglés (Hinglish) y voz en marathi, generando la transcripción en escritura latina con romanización casual y sin puntuación, en lugar de en devanagari. El modelo base es un modelo de la familia Cohere Transcribe 2.0, con arquitectura encoder-decoder para ASR y aproximadamente 456 millones de parámetros.

La relevancia de este ajuste reside en que el modelo base no dispone de tokens de prompt para `hi` ni `mr`, por lo que el fine-tune se entrena a través del slot de idioma `en`, lo que permite obtener transcripciones romanizadas de forma directa. Se entrenó con 30 horas de audio procedentes de MUCS-Hinglish, FLEURS y IndicVoices, y se distribuye bajo licencia Apache-2.0, la misma que el modelo base.

El modelo está pensado para un nicho concreto: transcripción de audio conversacional y de lecture técnica en Hinglish y marathi con salida en alfabeto latino. No es un modelo multilingüe general, y el propio autor advierte de que el comportamiento del modelo base en sus 14 idiomas originales se ha degradado tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (familia Cohere Transcribe 2.0, `cohere_asr_v2`) |
| Parametros totales | 455.985.527 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base trocea audio largo internamente) |
| Tipos de cuantizacion | GGUF Q8_0 disponible en el repo (`gguf/hex-nano-Q8_0.gguf`); el modelo base se carga en float32 para entrenamiento |
| Idiomas soportados | Hindi (romanizado), marathi (romanizado) e inglés; el slot de prompt debe ser `en` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0-nano, un encoder-decoder para reconocimiento automático del habla. En el ajuste fino se congeló el encoder excepto las dos últimas capas, mientras que el decoder se entrenó por completo. Los objetivos de entrenamiento consistieron en el prompt `en` seguido del texto romanizado a nivel de byte, con un 3% de los datos reservado como conjunto de test. Se realizaron 4 épocas con batch de 4 y acumulación de gradiente de 8 pasos, optimizador AdamW con tasa de aprendizaje 3e-5 y decaimiento coseno, autocast en fp16, sobre una única GPU de Kaggle.

Los datos de entrenamiento suman 30 horas de audio, todas romanizadas antes del entrenamiento: 10 horas de MUCS-Hinglish (5.411 clips), 3 horas de FLEURS `mr_in` (825 clips), 12 horas de IndicVoices marathi (5.398 clips) y 5 horas de IndicVoices hindi (2.651 clips). No se redistribuye audio ni transcripción alguna, solo los pesos ajustados. La innovación principal es el uso del slot de idioma `en` como vía para producir romanización en dos idiomas sin token de prompt nativo, junto con la publicación de un GGUF Q8_0 compatible con transcribe.cpp, CrispASR y Hex.

## Capacidades

- Transcripción de voz con cambio de código hindi-inglés (Hinglish) y voz en marathi.
- Salida en escritura latina romanizada, en minúsculas, sin puntuación y con números escritos como palabras.
- Entrada de audio de 16 kHz mono, de cualquier duración (el modelo base trocea internamente).
- Modo de transcripción `verbatim` por defecto, que coincide con el entrenamiento.
- No traduce: las palabras en inglés intercaladas se mantienen tal como se pronuncian.
- No genera devanagari ni añade puntuación o mayúsculas.
- No dispone de diarización de hablantes.
- No es un modelo multilingüe general tras el ajuste; el comportamiento en los 14 idiomas del modelo base se ha degradado.
- Soporte de tool calling, agentes, visión o audio más allá del ASR: no disponible.

## Casos de uso

- Transcripción de clases y ponencias técnicas en Hinglish: el modelo está entrenado sobre Hinglish de lecture técnica y produce transcripciones romanizadas listas para buscar y editar, sin necesidad de conversión de escritura posterior.
- Subtitulado de contenido de creadores indios que mezclan hindi e inglés: la salida romanizada en minúsculas encaja con formatos de subtítulos informales y evita el paso de transliteración.
- Actas de reuniones en marathi para equipos que trabajan en alfabeto latino: permite obtener texto directamente en romanización casual, útil cuando el equipo no lee devanagari con fluidez.
- Preprocesado para pipelines de NLP sobre marathi: al entregar texto romanizado, se puede alimentar directamente a modelos o herramientas que operan en alfabeto latino sin un módulo de transliteración intermedio.
- Búsqueda y recuperación de audio en archivos Hinglish: las transcripciones romanizadas permiten indexar y buscar por palabras clave en grabaciones de clases o charlas.
- Prototipado rápido en entornos con recursos limitados: con unos 456 millones de parámetros y un GGUF Q8_0 de aproximadamente 528 MB, se puede desplegar en hardware modesto para validar flujos de ASR antes de invertir en modelos mayores.
- Investigación sobre romanización y ASR code-switched: sirve como punto de partida reproducible para experimentos de ajuste fino en pares de idiomas sin token de prompt nativo.

## Benchmarks y rendimiento

Evaluación sobre el 3% reservado del mismo mix de entrenamiento, decodificación greedy y sin LM externo. WER y CER calculados sobre las cadenas romanizadas en bruto.

| Test set | n | WER base | WER fine-tuned | CER fine-tuned |
|---|---|---|---|---|
| MUCS-Hinglish | 85 | 65,5% | 23,5% | 15,0% |
| IndicVoices Marathi | 78 | 101,6% | 43,7% | 14,5% |
| IndicVoices Hindi | 28 | 94,7% | 56,5% | 42,0% |

El propio autor advierte de que las muestras son pequeñas (entre 28 y 85 clips) y provienen de los mismos corpus que el entrenamiento, por lo que deben interpretarse como una comprobación de sanidad y no como un benchmark. El WER conversacional en marathi y hindi sigue siendo alto.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, el modelo de unos 456 millones de parámetros ocupa aproximadamente 1,8 GB de pesos; en fp16, alrededor de 0,9 GB; el GGUF Q8_0 pesa unos 528 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 y margen para activaciones; una RTX 3060, RTX 4060 o superior es suficiente. Para fp32 se recomienda al menos 6-8 GB.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más, y también en CPU mediante GGUF.
- Opciones de despliegue: transformers (`AutoModelForSpeechSeq2Seq` y `AutoProcessor`), GGUF mediante transcribe.cpp (`transcribe-cli`), CrispASR y Hex. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fine-tune (cohere-transcribe-2-nano-hinglish-marathi) | 455.985.527 | No disponible | hi (romanizado), mr (romanizado), en | Apache-2.0 | Hugging Face, GGUF |
| CohereLabs/cohere-transcribe-2.0-nano (base) | No disponible | No disponible | 14 idiomas (incluye hi, mr, en) | Apache-2.0 | Hugging Face |
| Whisper (variantes pequeñas/medianas) | No disponible en la información proporcionada | No disponible | Multilingüe | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Otros fine-tunes ASR para Hinglish | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre Hinglish de lecture técnica y marathi leído; otros registros y acentos no se han probado.
- La romanización no está estandarizada: sigue los objetivos de entrenamiento, con `v` por `w`, vocales simples y sin distinciones de aspiración en algunos casos.
- Muestras de evaluación pequeñas (28 a 85 clips), una sola semilla y sin ablación frente al modelo base más allá de la tabla mostrada.
- Hereda los modos de fallo del modelo base, incluidos música, ruido intenso y habla solapada.
- El WER en hindi y marathi conversacional sigue siendo alto (56,5% y 43,7% respectivamente en la evaluación del autor).
- No produce devanagari, no añade puntuación ni mayúsculas, no traduce y no hace diarización.
- Tras el ajuste, el comportamiento multilingüe del modelo base en sus 14 idiomas se ha degradado; no debe usarse como modelo general.
- Licencia Apache-2.0: se debe conservar el texto de la licencia y los avisos de atribución de Cohere y Cohere Labs, indicar que los pesos han sido modificados por ajuste fino y no implicar respaldo de Cohere.
- El modelo es no oficial y no está afiliado, respaldado ni soportado por Cohere ni Cohere Labs.
- Riesgo de alucinación en transcripciones: al ser un modelo ASR, puede generar texto plausible no presente en el audio, especialmente en segmentos ruidosos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sohamvjadhav/cohere-transcribe-2-nano-hinglish-marathi
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset MUCS-Hinglish: https://huggingface.co/datasets/dianavdavidson/MUCS-Hinglish
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Paper FLEURS (arXiv:2205.12446): https://arxiv.org/abs/2205.12446
- Paper IndicVoices (arXiv:2403.01926): https://arxiv.org/abs/2403.01926
- MUCS 2021 (OpenSLR SLR104): https://www.openslr.org/104/
- Repositorio GitHub con script de entrenamiento y herramientas de conversión: no disponible en la información proporcionada.
