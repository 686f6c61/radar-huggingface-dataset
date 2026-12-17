# sahillatif0/faster-whisper-medium-sindhi-int8

## Resumen

`faster-whisper-medium-sindhi-int8` es una version cuantizada a INT8 en formato CTranslate2 del modelo de reconocimiento automatico del habla (ASR) Whisper-medium de OpenAI, ajustado especificamente para transcribir sindhi hablado a escritura perso-arabe (`سنڌي`). Lo publica el usuario sahillatif0 y deriva del modelo base `sahillatif0/whisper-medium-sindhi`, que a su vez parte de `openai/whisper-medium` (769 millones de parametros).

El modelo resuelve un problema concreto: Whisper-medium original obtiene tasas de error superiores al 100 % en sindhi y alucina texto en devanagari, jemer o ingles. Tras el ajuste fino con LoRA sobre FLEURS (`sd_in`) y Rasa, este modelo alcanza un 19,97 % de WER y un 8,60 % de CER en el conjunto de test de FLEURS, y un 17,50 % de WER en voces no vistas. Su relevancia radica en que ofrece inferencia en CPU con un peso de solo 738 MB y un consumo de RAM de aproximadamente 1,5 a 2 GB, lo que facilita el despliegue en entornos sin GPU o de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-medium), exportado a CTranslate2 |
| Parametros totales | 769 millones (heredados de `openai/whisper-medium`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | INT8 (este repositorio); tambien existen variantes FP16 en CTranslate2 y safetensors |
| Idiomas soportados | Sindhi (`sd`), con decodificacion forzada a escritura perso-arabe |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 INT8 (738 MB); repositorios hermanos en CTranslate2 FP16 y safetensors FP16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de Whisper: un transformer encoder-decoder orientado a tareas de secuencia a secuencia sobre espectrogramas de audio de 30 segundos. El ajuste fino se realizo mediante LoRA con rango 32, alpha 64 y modulos objetivo `q_proj`, `v_proj`, `k_proj`, `out_proj`, `fc1` y `fc2`, que posteriormente se fusionaron en pesos independientes.

Los datos de entrenamiento fueron 3.443 clips de `google/fleurs` (`sd_in`) y 4.500 clips de `ai4bharat/Rasa` transliterados a escritura perso-arabe. No se menciona el uso de RLHF ni DPO. La innovacion practica del repositorio es la exportacion a CTranslate2 INT8 con paridad de precision: el CER de PyTorch FP16 frente a CTranslate2 INT8 es de 5,42 % en radio sindhi no vista, y de 5,47 % entre FP16 e INT8 en CTranslate2, con una inferencia en CPU aproximadamente dos veces mas rapida y la mitad de tamano de descarga.

## Capacidades

- Transcripcion de voz a texto en sindhi con salida en escritura perso-arabe, preservando caracteres especificos como `ڪ`, `ک`, `ڳ`, `ٻ`, `ڏ`, `ڇ`, `ڻ` y `ڱ`.
- Decodificacion con haz de busqueda (beam size 5) y guardrails recomendados: `language="sd"`, `without_timestamps=True`, `no_repeat_ngram_size=6` y `repetition_penalty=1.05`.
- Filtrado de actividad de voz (VAD) integrado en `faster-whisper`.
- Inferencia en CPU con cuantizacion INT8 y en GPU con FP16 o INT8_FP16.
- Capacidad multilingue limitada: el modelo esta forzado a decodificar en sindhi, por lo que otra lengua se transcribira foneticamente en perso-arabe.
- No dispone de tool calling, modo de razonamiento ni capacidades de vision o audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de emisiones de radio sindhi: el modelo se evaluo sobre radio sindhi no vista con un CER de 5,42 %, lo que lo hace adecuado para archivar y subtitular contenido radiofonico en entornos con CPU.
- Subtitulado de videos en sindhi: con `without_timestamps=True` y decodificacion en haz de 5, se pueden generar transcripciones limpias para plataformas de video con recursos limitados.
- Atencion al cliente por voz en sindhi: el bajo consumo de RAM (1,5-2 GB) permite desplegar el modelo en servidores modestos para transcribir llamadas y alimentar sistemas de analisis.
- Procesamiento de audio en dispositivos perifericos: el tamano de 738 MB y la inferencia en CPU habilitan su ejecucion en portatiles o equipos sin GPU para aplicaciones de dictado.
- Generacion de datasets de habla sindhi: el modelo puede transcribir grabaciones para crear corpus etiquetados en perso-arabe, utiles para entrenar otros sistemas ASR de bajos recursos.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible para comparar tecnicas de ajuste fino y cuantizacion en lenguas con pocos datos.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en comunidades sindhi parlantes, con despliegue local sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con decodificacion en haz de 5 y texto perso-arabe normalizado:

| Conjunto de evaluacion | Clips | Base `openai/whisper-medium` (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| `google/fleurs` (`sd_in` test, todos) | 980 | ~100 %+ | 19,97 % / 8,60 % |
| `google/fleurs` (`sd_in` test, sindhi puro sin latin ni digitos) | 737 | no disponible | 16,17 % / 5,56 % |
| `ai4bharat/Rasa` (validacion retenida) | 500 | no disponible | 8,22 % / 2,35 % |
| `SaUrSiSynth` test no visto (voces zero-shot) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| Barrido de ruido FLEURS (limpio / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (limpio) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Paridad de cuantizacion en radio sindhi no vista (25 s): CER de 5,42 % entre PyTorch FP16 y CTranslate2 INT8, y 5,47 % entre CTranslate2 FP16 e INT8.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU consume aproximadamente 1,5 a 2 GB de RAM.
- GPU recomendadas: cualquier GPU compatible con CTranslate2; el modelo tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 o superiores, aunque su diseno prioriza CPU.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (CPU `int8` o GPU `float16`/`int8_float16`); la variante safetensors se usa con `transformers`.
- Latencia y throughput: no se publican cifras concretas; el autor indica que CTranslate2 INT8 es aproximadamente dos veces mas rapido en CPU que FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER FLEURS sd_in | Licencia | Formato |
|---|---:|---|---:|---|---|
| `sahillatif0/faster-whisper-medium-sindhi-int8` (este) | 769 M | 30 s | 19,97 % | CC-BY-4.0 | CTranslate2 INT8 |
| `sahillatif0/whisper-medium-sindhi` | 769 M | 30 s | no disponible | CC-BY-4.0 | safetensors FP16 |
| `openai/whisper-medium` | 769 M | 30 s | ~100 %+ | MIT (modelo base) | safetensors |
| `sahillatif0/faster-whisper-medium-sindhi` | 769 M | 30 s | no disponible | CC-BY-4.0 | CTranslate2 FP16 |

## Limitaciones y advertencias

- Entrenado principalmente con audio limpio de lectura y estudio; la precision cae con ruido de fondo intenso (5 dB SNR) y con cambio de codigo rapido entre ingles y sindhi.
- Los acronimos en latin pueden provocar repeticiones si no se aplican los guardrails de decodificacion (`no_repeat_ngram_size=6`, `without_timestamps=True`).
- Al forzar la decodificacion en sindhi, el habla en otros idiomas (hindi, urdu) se transcribe foneticamente en perso-arabe.
- Riesgo de alucinacion en segmentos de silencio o audio no relacionado, comun en modelos Whisper.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor y respetar las condiciones de las licencias de los datasets de origen.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Modelo base ajustado: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Variante CTranslate2 FP16: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Modelo original: https://huggingface.co/openai/whisper-medium
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
