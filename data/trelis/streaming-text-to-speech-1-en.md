# Trelis/streaming-text-to-speech-1-en

## Resumen

Trelis/streaming-text-to-speech-1-en es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Trelis, ajustado a partir del modelo base Apache-2.0 Qwen/Qwen3-TTS-12Hz-0.6B-Base. Su propósito es convertir un modelo de TTS offline (que requiere el texto completo antes de sintetizar) en un motor de streaming en tiempo real capaz de consumir flujos incrementales de tokens generados por un LLM y emitir audio de forma continua con una latencia muy baja.

El modelo emite audio a 24 kHz sobre un reloj de tramas de 80 ms (12,5 Hz) con un lookahead causal fijo de 3 tramas (240 ms), lo que le permite mantenerse sincronizado con el ritmo conversacional de un LLM en vivo. Soporta clonación de voz zero-shot con múltiples acentos del inglés (americano, irlandés, británico, escocés, australiano, indio, sudafricano y canadiense) a partir de clips de 3 a 10 segundos, además de incluir tres voces por defecto.

Es relevante porque resuelve un problema práctico de los asistentes de voz basados en LLM: el texto llega de forma incremental y el TTS debe empezar a hablar antes de tener la frase completa. El modelo base falla en ese escenario (CER de hasta el 89,2 % con flujo de palabras), mientras que este ajuste mantiene un CER por debajo del 3 % en los mismos escenarios y gestiona interrupciones a mitad de frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo de generación de tokens de audio, 12,5 Hz), ajustado sobre Qwen/Qwen3-TTS-12Hz-0.6B-Base |
| Parametros totales | 914.643.008 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribuido en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con SHA256SUMS.txt; sin ficheros pickle) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-0.6B-Base, un modelo de TTS con tokenizador de audio a 12 Hz (Qwen/Qwen3-TTS-Tokenizer-12Hz) que genera tokens de audio a partir de texto. Trelis lo ajusta para operar en modo streaming con un reloj de 80 ms por trama y un lookahead causal fijo de 3 tramas (240 ms), de modo que el modelo puede emitir audio mientras el texto llega de forma incremental, ya sea desde un LLM en vivo o desde un planificador de palabras.

El ajuste se realiza con el esquema de inferencia `lead_mode="icl_multiturn"` y `lead_frames=3`, y está optimizado para los siguientes regímenes: flujos lentos de LLM (5 tokens/s), flujos sincronizados por palabras, rejillas cuantizadas de tokens a 160 ms, respuestas cortas de 1 a 3 palabras y reinicios a mitad de frase (barge-in). No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO.

## Capacidades

- Síntesis de voz en inglés con salida a 24 kHz sobre reloj de 80 ms (12,5 Hz) y lookahead fijo de 240 ms.
- Streaming en tiempo real: consume flujos incrementales de texto (LLM token a token, ritmo por palabras o rejillas cuantizadas de 160 ms) sin esperar la frase completa.
- Clonación de voz zero-shot a partir de clips de 3 a 10 s, con modo ICL de alta fidelidad (clip + transcripción de referencia) o clonación solo con audio.
- Preservación de acentos del inglés global: americano, irlandés, británico, escocés, australiano, indio, sudafricano y canadiense.
- Tres voces por defecto incluidas: `voices/aoife.flac` (irlandés), `voices/oliver.flac` (británico) y `voices/maya.flac` (americano).
- Gestión limpia de respuestas cortas de 1 a 3 palabras ("Got it.", "Sure.", "Oh really?") con parada nativa de fin de turno.
- Barge-in instantáneo: reinicio en menos de 0,3 ms a mitad de frase ante interrupciones del interlocutor.
- Soporte de inglés hablado (formas verbales de números y moneda) y preservación de puntuación natural (!, ?, ...) y muletillas conversacionales (um, uh, hmm).
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo consume el flujo de tokens de un LLM y empieza a hablar con una latencia mediana de 221 a 268 ms a 140 y 180 WPM, lo que permite conversaciones fluidas sin esperar a que el LLM termine la respuesta.
- Atención al cliente automatizada: gestiona turnos cortos ("Got it.", "Sure.") con parada nativa de fin de turno (100 % en las pruebas) y reinicio en menos de 0,3 ms ante interrupciones del cliente, requisito habitual en telefonía y chat de voz.
- Clonación de voz para marcas o personajes: con un clip de 3 a 10 s y transcripción opcional se obtiene una voz clonada con 92,2 % de preservación de acento y 100 % de preservación de identidad de hablante en las pruebas publicadas.
- Locución de contenido dinámico: síntesis de respuestas generadas por LLM en asistentes de productividad, resúmenes o notificaciones, donde el texto no está disponible de antemano.
- Integración en pipelines de agentes conversacionales: el modelo está pensado para recibir texto de un LLM en streaming y devolver audio en streaming, encajando en arquitecturas de voz a voz con barge-in.
- Demos y prototipos de voz: el autor publica una API alojada y un Space interactivo, lo que permite evaluar el modelo sin infraestructura propia.
- Síntesis con acentos específicos: útil para productos dirigidos a mercados con acento británico, irlandés, australiano, indio, etc., usando las voces incluidas o clonación zero-shot.

## Benchmarks y rendimiento

Evaluación sobre 4 voces retenidas (inglés británico, irlandés y dos voces conversacionales no vistas; 150 clips) con el mismo esquema de streaming a 240 ms (`lead_mode="icl_multiturn"`, `delay_frames=3`, `temperature=0.80`, `top_k=50`, `repetition_penalty=1.05`, `subtalker_dosample=False`):

| Metrica | Qwen3-TTS-12Hz-0.6B-Base (sin streaming) | Trelis/streaming-text-to-speech-1-en (v1.9) |
|---|---:|---:|
| CER conversacional con texto completo (16 clips) | 0,15 % | 0,49 % |
| CER con flujo lento de LLM (5 tok/s, 12 clips) | 72,59 % | 1,02 % |
| CER con flujo sincronizado por palabras (16 clips) | 89,20 % | 1,89 % (0 paradas) |
| CER con ráfagas de LLM con jitter (±80 ms, 16 clips) | 102,36 % | 2,59 % |
| CER en rejilla cuantizada de tokens a 160 ms (6 clips) | N/A | 0,00 % |
| Respuestas cortas de 1 a 3 palabras (24 clips): parada nativa / balbuceo | 79,2 % / 20,8 % | 100,0 % / 0,0 % |
| Recuperación tras barge-in a mitad de frase (cortes / CER turno 2) | 4/4 / 87,15 % | 4/4 / 0,00 % |
| Latencia de inicio de palabra a 140 / 180 WPM (mediana) | 4.593 / 10.494 ms | 221 / 268 ms |
| Clonación multi-acento (90 clips): acento / hablante / ECAPA | N/A | 92,2 % / 100,0 % / 0,780 |
| Varianza de tono expresiva (F0 std, semitonos) | 4,25 st | 4,28 st |
| Naturalidad de audio (DNSMOS OVRL / BAK) | 3,325 / 4,123 | 3,365 / 4,160 |
| Audio de banda completa (>= 10 kHz, tasa de aprobación) | 81,8 % | 97,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo tiene 914.643.008 parámetros y el repo ocupa 5,5 GB en safetensors; como referencia orientativa, una carga en fp16 rondaría los 1,8 GB de pesos, pero no se publican cifras de VRAM medidas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: librería `transformers`; el autor ofrece además una API alojada (https://trelis.com/api/streaming-english-tts/) y un Space interactivo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de inicio de palabra de 221 ms a 140 WPM y 268 ms a 180 WPM; reinicio de barge-in inferior a 0,3 ms; reloj de emisión de 80 ms por trama con lookahead de 240 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Streaming en tiempo real | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trelis/streaming-text-to-speech-1-en | 914.643.008 | no disponible | Sí (reloj de 80 ms, lookahead 240 ms) | Apache-2.0 | Hugging Face + API alojada + Space |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0.6B (según nombre) | no disponible | No (síntesis con texto completo) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-TTS-Tokenizer-12Hz | no disponible | no disponible | Es el tokenizador de audio, no un TTS completo | no disponible | Hugging Face |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no se documenta cobertura de otros idiomas.
- Está diseñado para inglés hablado: espera formas verbales de números y moneda ("twenty-four dollars and fifty cents", "order seven seven four nine"), no dígitos en bruto.
- La clonación de voz zero-shot plantea riesgos de uso indebido (suplantación, deepfakes); la licencia Apache-2.0 no impone restricciones de uso, por lo que la responsabilidad recae en el desplegador.
- El CER con texto completo es ligeramente superior al del modelo base (0,49 % frente a 0,15 %), aunque la diferencia es pequeña.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de longitud de contexto en la información disponible.
- No se documentan requisitos de hardware ni opciones de cuantización; el despliegue en producción exige validar la infraestructura por cuenta propia.
- El modelo depende del tokenizador externo Qwen/Qwen3-TTS-Tokenizer-12Hz (revisión `7dd38ad4e9bad454aae9cd937d0cd577604fe229`), lo que añade una dependencia adicional en el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/streaming-text-to-speech-1-en
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Tokenizador de audio: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- API alojada: https://trelis.com/api/streaming-english-tts/
- Demo interactiva (Space): https://huggingface.co/spaces/Trelis/streaming-text-to-speech-1-en
