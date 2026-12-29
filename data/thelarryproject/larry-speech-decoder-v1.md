# thelarryproject/larry-speech-decoder-v1

## Resumen

larry-speech-decoder v1 es un decodificador condicional de flow matching que transforma unidades discretas (unit IDs) generadas por larry-speech-encoder v1 en log-mels, condicionado a un clip de referencia del hablante objetivo y, opcionalmente, a la curva de F0. Forma parte de una cadena completa de sintesis de voz del proyecto thelarryproject junto con larry-speech-encoder v1 y larry-vocoder v1, que convierte los mels resultantes en audio.

El modelo cuenta con 237 millones de parametros (237.071.715 segun la model card) distribuidos entre un encoder de unidades de 4 capas, un speaker encoder convolucional que produce un vector de 192 dimensiones y una red de velocidad de 8 capas transformer con ancho 1024. Se ha entrenado sobre aproximadamente 37.231 horas de audio en ingles procedente de Libriheavy, SCOTUS, HiFi-TTS, Common Voice 27, VCTK y LJSpeech, todos ellos con licencias de dominio publico, CC0 o CC-BY.

Su relevancia radica en que publica esta fase de forma abierta (licencia CC-BY-4.0) e incluye evaluaciones de inteligibilidad (WER) y de fidelidad espectral (Mel L1) frente a la salida real del vocoder, algo poco habitual en decodificadores de unidades similares. Aun asi, es una publicacion de fase 1 con un numero muy bajo de descargas y sin resultados de benchmarks estandar como MMLU o HumanEval, ya que su tarea es acotada: conversion unit-to-mel condicionada a hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching condicional con transformers (encoder de unidades + red de velocidad) y speaker encoder convolucional |
| Parametros totales | 237.098.419 (metadatos del Hub) / 237.071.715 (model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (entrada en unit IDs a 12,5 Hz, upsampleada x4 a 50 fps de mel) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (tamano del repo: 0,9 GB) |

## Arquitectura y entrenamiento

El pipeline es una cascada en dos etapas: larry-speech-encoder v1 produce unit IDs a 12,5 Hz; el decodificador las re-muestrea x4 hasta la tasa de 50 frames/s de mel y las pasa por un encoder de 4 capas transformer (ancho 1024), un speaker encoder de 4 bloques convolucionales (256 canales) con pooling atencional de media y desviacion tipica que emite un vector de hablante de 192 dimensiones, y una red de velocidad de 8 capas transformer (ancho 1024) condicionada en el tiempo de flujo, el hablante y la prosodia. La prosodia viene de F0 y aperiodicidad de 8 bandas calculada con WORLD (dio, hop de 320 muestras), que se codifican como features de peine armonico. Ademas admite infill: se le pueden pasar frames de mel reales como contexto para continuar un clip de prompt.

El entrenamiento se realizo sobre 37.231,2 horas de audio (183,9 horas de validacion) con pesos de mezcla dominados por Libriheavy-large (0,63), seguido de SCOTUS (0,15), HiFi-TTS clean (0,07), Common Voice 27.0 (0,05), HiFi-TTS other (0,04), VCTK (0,03) y LJSpeech (0,03). Todos los datos tienen licencia PD, CC0 o CC-BY. El filtro `ctc_mismatch` del indice de Libriheavy se puntuo con facebook/wav2vec2-large-960h-lv60-self. No se documenta en la informacion disponible el uso de RLHF, DPO ni un limite de tokens de entrenamiento medido como tal: el computo se expresa en horas de audio. Los mels de salida coinciden con el frontend de larry-vocoder v1: 16 kHz, 80 bandas y hop de 320 muestras.

## Capacidades

- Sintesis de voz condicionada a un clip de referencia del hablante (efectivamente clonacion de voz a partir de un speaker vector de 192 dimensiones).
- Conversion unit-to-mel: convierte secuencias de unit IDs a 12,5 Hz en log-mels a 50 fps.
- Control de prosodia opcional mediante F0 y aperiodicidad de 8 bandas (WORLD); admite F0 real, contorno predicho o ausencia de F0.
- Continuacion de audio mediante infill: acepta frames de mel reales como contexto y genera la parte restante.
- Generacion de audio en ingles unicamente (idioma declarado: en).
- No soporta tool calling, agentes, vision ni razonamiento textual: es un modelo generativo de audio, no de lenguaje.
- Requiere un vocoder externo (larry-vocoder v1) para obtener audio reproducible, y un encoder externo (larry-speech-encoder v1) para generar las unidades de entrada.

## Casos de uso

- Clonacion de voz en ingles a partir de una muestra de referencia: dado un clip de audio de un hablante, se extrae su mel, se obtiene el speaker vector y se sintetiza cualquier contenido de unidades objetivo con su timbre. Es adecuado porque el speaker encoder esta disenado precisamente para hablantes que no aparecen en entrenamiento.
- Generacion de audiolibros y narracion sintetica: la ventana de contexto no limita la longitud por diseno (trabaja a nivel de frames), y el condicionamiento de F0 permite controlar la entonacion de lecturas extensas en inglés.
- Doblaje y postproduccion con continuidad prosodica: la capacidad de infill permite empalmar nuevas frases con un clip existente usando frames reales como contexto, manteniendose la coherencia de tono.
- Datos sinteticos para entrenamiento ASR en inglés: los mels pueden vocodearse a audio y etiquetarse con el texto de origen para aumentar corpus de reconocimiento, aprovechando la diversidad de fuentes (SCOTUS, Common Voice, VCTK, Libriheavy).
- Investigacion en TTS basado en unidades discretas: sirve como referencia reproducible de un decodificador de flow matching con evaluaciones publicadas de WER y Mel L1, y dispone de codigo de entrenamiento en el repositorio de GitHub.
- Prototipos de sistemas de voz para agentes en inglés: la cadena encoder-decoder-vocoder se puede integrar en un pipeline de voz si la carga computacional cabe en la GPU objetivo, aunque su uso comercial esta sujeto a CC-BY-4.0 y a la advertencia de consentimiento del autor.
- Evaluacion de prosodia controlada: con la entrada de F0 y aperiodicidad se pueden generar variantes con distinta entonacion a partir del mismo contenido de unidades, util para estudios de percepcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K). La model card publica estadisticas de evaluacion especificas del pipeline: inteligibilidad (WER) y fidelidad espectral (Mel L1) frente a los mels reales.

Inteligibilidad al paso 100.000, sobre 32 clips de validacion por fuente, con 32 pasos de generacion y CFG 2.0. Cada salida del decodificador se vocodea con larry-vocoder v1 y se transcribe con dos sistemas:

| Entrada | WER con larry-speech-encoder v1 | WER con wav2vec2-large-960h-lv60-self |
|---|---|---|
| Audio original | 3,90 % | 3,64 % |
| Mels reales vocodeados | 3,99 % | 4,18 % |
| F0 real | 6,64 % | 5,88 % |
| Contorno de F0 real, rango predicho | 6,28 % | 6,31 % |
| Sin F0 | 6,85 % | 6,71 % |
| Clip de referencia como prompt (infill) | 6,47 % | 6,44 % |

Mel L1 frente a los mels reales, sobre 2 clips por fuente:

| Entrada | Mel L1 |
|---|---|
| F0 real | 0,778 |
| Contorno de F0 real, rango predicho | 0,836 |
| Sin F0 | 0,926 |
| Clip de referencia como prompt (infill) | 0,679 |
| Primer 30 % del mismo clip como prompt, evaluado en el resto | 0,603 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 237 millones de parametros, la carga de pesos en bf16 ronda los 0,47 GB y en fp32 los 0,95 GB, mas memoria de activaciones y del vocoder, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: ninguna especificada por el autor; por tamano, cabe en RTX 3090, RTX 4090, A100 y H100 con amplio margen.
- GPU de consumo: si, con seguridad practicamente todas las GPU con 8 GB o mas de VRAM.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es `larry`, con codigo de entrenamiento en https://github.com/Mekadrom/larry (lanzamiento con `accelerate launch --multi_gpu --num_processes 2 --mixed_precision bf16`). El pipeline completo requiere tambien larry-speech-encoder v1 y larry-vocoder v1.
- Latencia y throughput: no disponibles de forma numerica; solo se indica la configuracion de evaluacion (32 pasos de flow matching, CFG 2.0).

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados de otros decodificadores unit-to-mel ni comparativas publicadas con modelos de la misma categoria. La unica referencia interna del autor es el techo del pipeline ("mels reales vocodeados", WER 3,99 % / 4,18 %) frente al que se situan las salidas del decodificador (6,3-6,9 %).

## Limitaciones y advertencias

- Solo inglés: el modelo declara `language: en` y los corpus de entrenamiento son en inglés.
- WER notablemente superior al techo del pipeline: el decodificador casi duplica el error de los mels reales vocodeados (6,3-6,9 % frente a 3,99-4,18 %), con lo que la fidelidad de contenido no es perfecta.
- Riesgo de artefactos y alucinacion acustica: es un generador probabilista condicional; no hay evaluacion publicada de naturalidad, similitud de hablante ni estabilidad en clips largos.
- Advertencia explicita de licencias: el autor senala que no se obtuvo consentimiento explicito de los titulares de derechos para el entrenamiento con IA y que se asume el consentimiento por ser datos PD, CC0 o CC-BY; no hay ND, NC ni SA en los datos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero las condiciones reales de los datos subyacentes pueden matizar ese uso.
- Clonacion de voz: la capacidad de imitar hablantes a partir de una muestra plantea riesgos de suplantacion; no se documentan mecanismos de prevencion.
- Depende de componentes externos no incluidos en este repositorio (larry-speech-encoder v1 y larry-vocoder v1); sin ellos el modelo no produce audio.
- Adopcion muy baja en la fecha de la ficha (0 descargas, 1 like), lo que implica ausencia de testeo comunitario y menor garantia de robustez en produccion.
- No hay informacion sobre cuantizacion, maximo de frames ni comportamiento fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelarryproject/larry-speech-decoder-v1
- Imagen de linaje: https://huggingface.co/thelarryproject/larry-speech-decoder-v1/resolve/main/docs/provenance.png
- Audio original de ejemplo: https://huggingface.co/thelarryproject/larry-speech-decoder-v1/resolve/main/docs/original.wav
- Audio del hablante objetivo: https://huggingface.co/thelarryproject/larry-speech-decoder-v1/resolve/main/docs/target_speaker.wav
- Salida generada: https://huggingface.co/thelarryproject/larry-speech-decoder-v1/resolve/main/docs/generated.wav
- Salida generada invertida: https://huggingface.co/thelarryproject/larry-speech-decoder-v1/resolve/main/docs/generated_flipped.wav
- Codigo del pipeline de entrenamiento: https://github.com/Mekadrom/larry
- Datasets citados: https://huggingface.co/datasets/thelarryproject/libriheavy-large-index-tts , https://huggingface.co/datasets/thelarryproject/common-voice-27-index-tts , https://huggingface.co/datasets/thelarryproject/scotus-index-tts , https://huggingface.co/datasets/thelarryproject/hifi-tts-all-index-tts , https://huggingface.co/datasets/thelarryproject/vctk-index-tts , https://huggingface.co/datasets/thelarryproject/lj-speech-index-tts , https://huggingface.co/datasets/thelarryproject/libriheavy-test_clean_large-index-tts , https://huggingface.co/datasets/thelarryproject/libriheavy-test_other_large-index-tts , https://huggingface.co/datasets/thelarryproject/librispeech-asr-index-tts-validation
