# Trelis/streaming-text-to-speech-1

## Resumen

Trelis Streaming Text-to-Speech 1 es un modelo de síntesis de voz (TTS) en streaming desarrollado por Trelis, construido como un ajuste fino de `Qwen/Qwen3-TTS-12Hz-0.6B-Base` de Qwen. Su objetivo es convertir texto en audio de forma continua y en tiempo real sobre un reloj de tramas de 80 ms (12,5 Hz), con un lookahead causal fijo de 240 ms (3 tramas), produciendo voz mono a 24 kHz sin esperar a recibir oraciones completas. Incluye 914.643.008 parámetros en pesos completos (3,7 GB en el repositorio Hub).

El modelo cubre seis idiomas (inglés, francés, alemán, español, portugués e italiano) y 17 variantes dialectales explícitas, con clonación de voz zero-shot y control de acento, además de un catálogo de 17 voces de referencia incluidas en el repositorio. Su relevancia ahora reside en la combinación de streaming causal real, detención fiable al final del turno (0,00 % de paradas perdidas sobre 1.296 renders según los benchmarks internos del autor) y estabilidad en síntesis continua de hasta 60 segundos, todo con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo base `Qwen/Qwen3-TTS-12Hz-0.6B-Base`), tokenizer de audio `Qwen/Qwen3-TTS-Tokenizer-12Hz`, reloj de tramas de 12,5 Hz con lookahead causal de 3 tramas (240 ms) |
| Parámetros totales | 914.643.008 (metadatos Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; síntesis continua de hasta 60 s |
| Tipos de cuantización | no disponible; pesos publicados en safetensors sin cuantizar |
| Idiomas soportados | en, fr, de, es, pt, it + 17 tokens de dialecto regional |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sin ficheros pickle; incluye `SHA256SUMS.txt`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-TTS-12Hz-0.6B-Base`, un modelo TTS de 0,6 B de parámetros, y opera con el tokenizer `Qwen/Qwen3-TTS-Tokenizer-12Hz` (revisión `7dd38ad4e9bad454aae9cd937d0cd577604fe229`). Genera audio mono a 24 kHz sobre un reloj de tramas de 80 ms (12,5 Hz) con un lookahead causal de 240 ms (`lead_mode="icl_multiturn"`, `lead_frames=3`). La configuración de muestreo recomendada es `do_sample=True`, `temperature=0.80`, `top_k=50`, `repetition_penalty=1.05` y `subtalker_dosample=False`.

La condicionación de voz admite dos modos: `icl`, que usa un clip de referencia limpio de 3 a 10 s junto con su transcripción para máxima fidelidad de voz y fraseo, y `x_vector_only`, que emplea un embedding de hablante junto con un token de idioma o dialecto para dirigir el acento. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en streaming causal real: emite audio a 24 kHz desde la salida de tokens de un LLM en vivo, sin esperar a la oración completa; también soporta síntesis de texto completo con los mismos pesos.
- Multilingüe: 6 idiomas base y 17 tokens de dialecto regional explícitos (`en-us`, `en-gb`, `en-ie`, `en-au`, `en-ca`, `en-in`, `en-za`, `fr-fr`, `fr-ca`, `de-de`, `de-at`, `de-ch`, `es-es`, `es-mx`, `pt-br`, `pt-pt`, `it-it`).
- Clonación de voz zero-shot en modo `icl` con clips de 3 a 10 s y su transcripción.
- Control de acento/dialecto en modo `x_vector_only` pasando un token de dialecto.
- Detención fiable al final del turno: 0,00 % de paradas perdidas (0 de 1.296 renders) en los benchmarks internos de Trelis, en modo streamed y whole-text, con múltiples voces.
- Estabilidad de formato largo: síntesis continua de hasta 60 s sin truncamiento temprano.
- Catálogo incluido de 17 voces de referencia FLAC a 24 kHz con transcripciones verificadas en `voices/catalog.json`.
- API WebSocket alojada con salida PCM a 24 kHz y timestamps opcionales (`timestamps=true`).
- No se documentan capacidades de visión, audio de entrada general ni tool calling.

## Casos de uso

- Atención al cliente en tiempo real: conectar el modelo a un LLM por streaming para que la respuesta empiece a sonar 240 ms después de los primeros tokens, con voces locales por región (`es-es`, `es-mx`, `fr-ca`, `pt-br`) y detención fiable al final del turno.
- Asistentes de voz conversacionales multi-turno: el modelo permite pasar de texto completo a streaming sobre los mismos pesos, lo que simplifica alternar entre respuestas rápidas y precomputadas.
- Locución automática para audiolibros o boletines: la estabilidad de hasta 60 s por toma y el modo whole-text permiten generar fragmentos largos sin truncamiento temprano.
- Doblaje y localización: usando `x_vector_only` con un embedding de hablante y un token de dialecto se puede conservar la identidad de voz mientras se cambia el acento regional.
- Telefonía y mensajería automatizada: la salida PCM a 24 kHz sobre WebSocket encaja en pipelines de telefonía IP y sistemas IVR con latencia de turno reducida.
- Accesibilidad y lectura de contenido: lectura en voz alta de textos con clonación de la propia voz del usuario a partir de 3-10 s de referencia (modo `icl`).
- Generación de voz para prototipado de videojuegos o pruebas de producto, con 17 voces listas para usar y sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, WER, MOS, etc.) en la información disponible. Los únicos datos del autor son los benchmarks internos de Trelis:

| Prueba | Resultado |
|---|---|
| Paradas perdidas al final del turno (6 idiomas, streamed y whole-text, múltiples voces) | 0,00 % (0 / 1.296 renders) |
| Duración máxima de síntesis continua sin truncamiento | 60 s |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,7 GB y los pesos tienen 914.643.008 parámetros; en bf16 el peso ronda 1,8 GB, aunque no se publican cifras oficiales de VRAM.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Compatibilidad con GPU de consumo: alta probabilidad de caber en GPUs consumer como RTX 3060/4060/4090, aunque no hay medidas publicadas.
- Opciones de despliegue: librería `transformers` (biblioteca declarada), API WebSocket alojada de Trelis (`wss://api.trelis.com/v1/audio/speech/stream`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor indica un lookahead causal fijo de 240 ms (3 tramas de 80 ms) y reloj de emisión a 12,5 Hz; no se publican medidas de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas y dialectos | Licencia | Clonación de voz | Streaming causal |
|---|---|---|---|---|---|
| Trelis/streaming-text-to-speech-1 | 914.643.008 | 6 idiomas, 17 dialectos | Apache 2.0 | Sí (zero-shot) | Sí, lookahead 240 ms |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | no disponible (base sobre ~0,6 B) | no disponible | no disponible | no disponible | no disponible |
| Otros modelos TTS de 2026 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no se publica análisis de sesgos por género, edad o variedad dialectal; las voces del catálogo muestran equilibrio parcial (varias variantes solo femeninas o solo masculinas).
- Riesgo de alucinación y artefactos: al ser un modelo TTS, los fallos se manifiestan como errores de pronunciación o artefactos de audio; se recomienda texto en forma hablada limpia o normalización dependiente de la configuración regional para fechas, monedas, códigos y abreviaturas.
- La detención fiable se ha medido únicamente en los benchmarks internos del autor, no en conjuntos externos.
- La clonación de voz plantea riesgos de uso indebido (suplantación, deepfakes); la licencia Apache 2.0 no restringe el uso comercial ni la clonación, así que la responsabilidad legal recae en el despliegue.
- No se ha documentado el comportamiento fuera de los 6 idiomas ni con acentos no incluidos en los 17 tokens.
- La síntesis continua está validada hasta 60 s; no hay datos sobre tomas más largas.
- La API alojada requiere clave de consola y envía tokens por WebSocket; para datos sensibles conviene desplegar los pesos localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/streaming-text-to-speech-1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Tokenizer de audio: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- API alojada (streaming TTS): https://trelis.com/api/streaming-tts/
- Consola para API key: https://console.trelis.com
