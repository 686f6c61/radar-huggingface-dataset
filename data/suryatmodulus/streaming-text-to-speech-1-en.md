# suryatmodulus/streaming-text-to-speech-1-en

## Resumen

`Trelis/streaming-text-to-speech-1-en` es un modelo de texto a voz (TTS) en inglés desarrollado por Trelis, afinado a partir del modelo base Apache-2.0 `Qwen/Qwen3-TTS-12Hz-0.6B-Base`. Su propósito es convertir el modelo original —diseñado para sintetizar texto completo de forma offline— en un motor de TTS que funciona sobre un reloj de 80 ms (12,5 Hz), con una ventana de anticipación causal fija de 240 ms (3 ticks), y que genera audio a 24 kHz a partir de flujos incrementales de tokens.

El problema que resuelve es concreto: el modelo base se degrada gravemente cuando el texto llega de forma incremental (por ejemplo, desde un LLM en streaming a 5 tokens/s o en una cadencia de palabras de 240 ms), con tasas de error de caracteres (CER) del 72,6 % al 89,2 %, retrasos de inicio de palabra de 4,3 a 10,5 s y un 20,8 % de balbuceo residual en respuestas cortas. Este modelo mantiene la calidad conversacional y el clonado de voz zero-shot del modelo base mientras habilita streaming en tiempo real, con CER del 1,02 % en flujos lentos de LLM y del 0,00 % en rejillas cuantizadas de 160 ms.

Cuenta con 914.643.008 parámetros según los metadatos del Hub, un tamaño de repositorio de 1,8 GB, licencia Apache-2.0 y soporte exclusivo de inglés. Es relevante ahora porque cubre un caso de uso creciente: agentes de voz conversacionales que reciben texto token a token desde un LLM y necesitan audio de baja latencia con interrupción (barge-in) instantánea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo base `Qwen/Qwen3-TTS-12Hz-0.6B-Base`), con reloj de frames de 12,5 Hz (80 ms) y lookahead causal de 3 ticks (240 ms) |
| Parámetros totales | 914.643.008 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos distribuidos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`), con clonado de acentos globales: americano, irlandés, británico, escocés, australiano, indio, sudafricano y canadiense |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `SHA256SUMS.txt` de integridad; sin ficheros pickle) |
| Tokenizador de audio | `Qwen/Qwen3-TTS-Tokenizer-12Hz` (revisión `7dd38ad4e9bad454aae9cd937d0cd577604fe229`) |
| Frecuencia de muestreo de salida | 24 kHz |
| Modo de streaming | Reloj de 80 ms (12,5 Hz), `lead_mode="icl_multiturn"`, `lead_frames=3` (240 ms) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-TTS-12Hz-0.6B-Base`, un modelo de texto a voz de la familia Qwen3-TTS con tokenizador de audio a 12 Hz. Trelis lo adapta para que opere como un motor de TTS en streaming real: en lugar de esperar el texto completo, emite audio cada 80 ms con una ventana de anticipación causal fija de 3 ticks (240 ms), manteniéndose sincronizado con el ritmo conversacional. El modelo base está pensado para síntesis con texto completo por adelantado; esta variante conserva esa calidad en modo texto completo (CER del 0,49 % frente al 0,15 % del base) mientras añade el modo incremental.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documentan las innovaciones de inferencia: decodificación causal con reloj de frames, modo de clonado ICL de alta fidelidad con transcripción de referencia opcional, y reinicio en menos de 0,3 ms a mitad de frase para gestionar interrupciones del interlocutor. La configuración de muestreo recomendada para producción es `do_sample=True`, `temperature=0.80`, `top_k=50`, `repetition_penalty=1.05` y `subtalker_dosample=False`.

## Capacidades

- Síntesis de voz en tiempo real con reloj de 80 ms (12,5 Hz) y anticipación causal de 240 ms, con salida a 24 kHz.
- Procesamiento de flujos incrementales de texto: flujos lentos de LLM (5 tokens/s), cadencia por palabras y ráfagas con jitter de ±80 ms.
- Clonado de voz zero-shot multiacento a partir de un clip de 3 a 10 s, con modo ICL de alta fidelidad (transcripción de referencia opcional) o clonado solo con audio.
- Tres voces integradas por defecto: `voices/aoife.flac` (irlandés), `voices/oliver.flac` (británico) y `voices/maya.flac` (americano).
- Respuestas conversacionales cortas de 1 a 3 palabras con parada nativa de fin de turno (100 % de paradas nativas, 0,0 % de balbuceo residual).
- Interrupción (barge-in) a mitad de frase con reinicio en menos de 0,3 ms y CER del 0,00 % en el turno 2.
- Inglés en forma hablada (números, moneda, secuencias de dígitos) con preservación de puntuación natural (`!`, `?`, `...`) y muletillas conversacionales (`um`, `uh`, `hmm`) sin deriva de acento.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Agentes de voz conversacionales con LLM en streaming: el modelo consume tokens a medida que el LLM los genera (probado a 5 tokens/s con CER del 1,02 %) y emite audio cada 80 ms, lo que permite respuestas habladas fluidas sin esperar a que el LLM termine la frase.
- Atención al cliente telefónica con interrupciones: el reinicio en menos de 0,3 ms a mitad de frase y el CER del 0,00 % en el turno 2 permiten que el usuario interrumpa al bot y que este retome la conversación sin degradación.
- Clonado de voz de marca o de locutor: a partir de un clip de 3 a 10 s en inglés (americano, británico, irlandés, escocés, australiano, indio, sudafricano o canadiense) se genera una voz consistente, con 92,2 % de preservación de acento y 100 % de preservación de identidad del hablante en acentos no vistos.
- Respuestas conversacionales cortas en asistentes: turnos de 1 a 3 palabras ("Got it.", "Sure.", "Oh really?") se cierran limpiamente con parada nativa del 100 %, evitando el balbuceo residual que aparece en el modelo base (20,8 %).
- Lectura de datos en forma hablada: importes ("twenty-four dollars and fifty cents") y secuencias de dígitos ("order seven seven four nine") se sintetizan con CER del 0,00 % en dígitos y moneda, adecuado para confirmaciones de pedidos o mensajes financieros.
- Integración en pipelines de agentes con cadencia por palabras: el modelo mantiene 0 paradas en flujos con cadencia de palabras (CER del 1,89 %) y 0,00 % de CER en rejillas cuantizadas de 160 ms, útil cuando el texto llega troceado por un orquestador.
- Despliegue vía API alojada o demo interactiva: Trelis ofrece una API hospedada y un Space de Hugging Face para probar el modelo sin infraestructura propia.

## Benchmarks y rendimiento

Evaluación sobre 4 voces reservadas (inglés británico, inglés irlandés y dos voces conversacionales no vistas; 150 clips) con horarios de streaming idénticos de 240 ms (`lead_mode="icl_multiturn"`, `delay_frames=3`, `temperature=0.80`, `top_k=50`, `repetition_penalty=1.05`, `subtalker_dosample=False`):

| Métrica | Qwen3-TTS-12Hz-0.6B-Base (sin streaming en tiempo real) | Trelis/streaming-text-to-speech-1-en (v1.9) |
|---|---:|---:|
| CER conversacional con texto completo (instantáneo, 16 clips) | 0,15 % | 0,49 % |
| CER con flujo lento de LLM (5 tok/s, 12 clips) | 72,59 % | 1,02 % |
| CER con flujo por palabras (16 clips) | 89,20 % | 1,89 % (0 paradas) |
| CER con ráfagas de LLM con jitter (±80 ms, 16 clips) | 102,36 % | 2,59 % |
| CER en rejilla cuantizada de 160 ms (6 clips) | N/A | 0,00 % |
| Respuestas cortas de 1 a 3 palabras (24 clips): parada nativa / balbuceo | 79,2 % / 20,8 % | 100,0 % / 0,0 % |
| Recuperación tras barge-in a mitad de frase (cortes / CER turno 2) | 4/4 / 87,15 % | 4/4 / 0,00 % |
| Retraso de inicio de palabra a 140 / 180 WPM (mediana) | 4.593 / 10.494 ms | 221 / 268 ms |
| Clonado multiacento limpio (90 clips): acento / hablante / ECAPA | N/A | 92,2 % / 100,0 % / 0,780 |
| Varianza de tono expresiva (F0 std, semitonos) | 4,25 st | 4,28 st |
| Naturalidad de audio (DNSMOS OVRL / BAK) | 3,325 / 4,123 | 3,365 / 4,160 |
| Audio de banda completa (tasa de paso de ancho de banda >= 10 kHz) | 81,8 % | 97,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 914.643.008 parámetros en safetensors (repositorio de 1,8 GB), la inferencia en precisión nativa requiere del orden de 2 a 4 GB de VRAM, más el tokenizador de audio `Qwen/Qwen3-TTS-Tokenizer-12Hz`.
- GPU recomendadas: no se especifican en la documentación; por tamaño, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (menos de mil millones de parámetros), aunque no se detallan modelos concretos.
- Opciones de despliegue: la librería indicada es `transformers`; el modelo es compatible con endpoints (`endpoints_compatible` en los tags). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el modelo emite audio cada 80 ms (12,5 Hz) con lookahead causal de 240 ms; el retraso mediano de inicio de palabra es de 221 ms a 140 WPM y 268 ms a 180 WPM. El throughput en tokens de audio por segundo no se detalla más allá del reloj de 12,5 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Trelis/streaming-text-to-speech-1-en` | 914.643.008 | No disponible | CER 1,02 % en flujo lento de LLM; 100 % paradas nativas en respuestas cortas; retraso de 221/268 ms a 140/180 WPM | Apache-2.0 | Hugging Face, API hospedada y Space |
| `Qwen/Qwen3-TTS-12Hz-0.6B-Base` | No disponible (familia 0.6B) | No disponible | CER 72,59 % en flujo lento de LLM; 79,2 % paradas nativas; retraso de 4.593/10.494 ms | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3-TTS-Tokenizer-12Hz` | No disponible | No disponible | Tokenizador de audio a 12 Hz requerido por ambos modelos | No disponible | Hugging Face |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documentan otros idiomas.
- El clonado de voz zero-shot plantea riesgos de suplantación de identidad y uso indebido; aunque la licencia es Apache-2.0, conviene aplicar controles de consentimiento y verificación en producción.
- El modelo espera inglés en forma hablada (números y moneda escritos como se pronuncian); el texto con dígitos o símbolos sin normalizar puede degradar la síntesis, aunque el CER de dígitos y moneda reportado es del 0,00 % en las pruebas.
- La CER con texto completo es ligeramente superior a la del modelo base (0,49 % frente a 0,15 %), por lo que en escenarios puramente offline el base puede ser preferible.
- Riesgo de alucinación no documentado; en TTS el riesgo equivalente es balbuceo o artefactos de audio, mitigado en las pruebas (0,0 % de balbuceo en respuestas cortas).
- No se documentan sesgos conocidos, límites de longitud de contexto ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es un modelo reciente (creado el 17 de diciembre de 2026) sin validación comunitaria extensa.
- Requiere el tokenizador de audio `Qwen/Qwen3-TTS-Tokenizer-12Hz` en una revisión concreta; hay que fijar esa revisión para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryatmodulus/streaming-text-to-speech-1-en
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Tokenizador de audio: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- API hospedada: https://trelis.com/api/streaming-english-tts/
- Demo interactiva (Space): https://huggingface.co/spaces/Trelis/streaming-text-to-speech-1-en
