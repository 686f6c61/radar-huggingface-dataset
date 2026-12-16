# Trelis/streaming-text-to-speech-1-en

## Resumen

Trelis/streaming-text-to-speech-1-en es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Trelis, afinado a partir del modelo base Apache-2.0 Qwen/Qwen3-TTS-12Hz-0.6B-Base. Su objetivo es convertir un modelo de TTS offline, pensado para sintetizar texto completo de una sola vez, en un motor de TTS en streaming con reloj fijo: emite audio a 24 kHz cada 80 ms (12,5 Hz) con un lookahead causal fijo de 3 ticks (240 ms).

El problema que resuelve es concreto: el Qwen3-TTS original se degrada severamente cuando el texto llega de forma incremental (por ejemplo, desde el stream de tokens de un LLM a 5 tok/s o con un ritmo de palabras de 240 ms), con tasas de error de caracteres (CER) del 72,6 % al 89,2 %, latencias de inicio de palabra de 4,3 a 10,5 s y un 20,8 % de balbuceo final en respuestas cortas. Este fine-tuning mantiene la calidad de conversación de texto completo y habilita streaming incremental en tiempo real, además de conservar el clonado de voz zero-shot.

Es relevante ahora porque los asistentes conversacionales con LLM necesitan TTS de baja latencia que tolere streams irregulares, respuestas de 1 a 3 palabras y barge-in (interrupción a mitad de frase) sin reiniciar toda la síntesis. El modelo pesa 914.643.008 parámetros (aproximadamente 0,9 B), se distribuye en safetensors y está bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de TTS basado en Qwen3-TTS (tokenizador de audio a 12 Hz); detalles internos de la arquitectura no disponibles |
| Parámetros totales | 914.643.008 (aproximadamente 0,9 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con SHA256SUMS.txt; sin archivos pickle) |
| Pipeline | text-generation (según metadatos del Hub) |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-Base |
| Frecuencia de muestreo de audio | 24 kHz |
| Reloj de emisión | 80 ms (12,5 Hz) por frame |
| Lookahead | 240 ms (3 ticks) |
| Tokenizador de audio | Qwen/Qwen3-TTS-Tokenizer-12Hz (revisión 7dd38ad4e9bad454aae9cd937d0cd577604fe229) |
| Tamaño del repositorio | 3,7 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3-TTS-12Hz-0.6B-Base, un modelo de síntesis de voz que opera con un tokenizador de audio a 12 Hz. La innovación principal del fine-tuning es la reformulación del flujo de inferencia para streaming con reloj: el modelo emite frames de audio a 12,5 Hz con un lookahead causal fijo de 240 ms (3 ticks), lo que le permite procesar texto que llega de forma incremental (streams de LLM, ritmo de palabras, ráfagas con jitter) sin degradar la inteligibilidad.

Los datos de entrenamiento específicos (número de tokens, composición exacta del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card sí atribuye los corpus de voz conversacional utilizados a OpenYAP, SSSD (CC-BY-4.0), OtoSpeech (CC-BY-4.0) y YODAS3 (CC-BY-4.0). Se mencionan tres voces sintéticas incluidas (aoife, irlandés; oliver, británico; maya, americano) verificadas frente a hablantes reales. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en inglés con salida de audio a 24 kHz.
- Streaming en tiempo real con reloj de 80 ms (12,5 Hz) y lookahead causal de 240 ms (3 ticks).
- Tolerancia a streams de texto incrementales: LLM a 5 tok/s, ritmo de palabras y ráfagas con jitter de ±80 ms.
- Clonado de voz zero-shot a partir de un clip de 3 a 10 s, con modo ICL (audio más transcripción de referencia) o clonado solo con audio sin transcripción.
- Tres voces por defecto incluidas (irlandés, británico y americano).
- Respuestas cortas de 1 a 3 palabras con parada limpia de fin de turno (100 % de paradas nativas, 0 % de balbuceo final).
- Barge-in: reinicio limpio a mitad de frase ante interrupciones.
- Inglés en forma hablada (por ejemplo, "twenty-four dollars and fifty cents", "order seven seven four nine") y preservación de puntuación natural (!, ?, ...) y muletillas conversacionales (um, uh, hmm).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz conversacionales con LLM: el modelo consume el stream de tokens del LLM y emite audio cada 80 ms, con lo que la latencia de inicio de palabra se mantiene en 258-634 ms según el ritmo (140-215 WPM), frente a 4,3-10,5 s del modelo base.
- Atención al cliente automatizada: gestiona turnos cortos ("Got it.", "Sure.") con parada limpia del 100 % y sin balbuceo, y permite barge-in a mitad de frase con recuperación de turno sin degradación (CER de turno 2 del 0,00 % frente al 87,15 % del modelo base).
- Clonado de voz para locuciones personalizadas: con un clip de 3 a 10 s se replica una voz concreta; la similitud medida es 0,781 con transcripción y 0,660 solo con audio, prácticamente igual al modelo base.
- Lectura de datos y cifras en inglés hablado: el modelo está entrenado para formas habladas ("order seven seven four nine"), adecuado para lectura de pedidos, números de teléfono o importes en flujos de voz.
- Integración en pipelines de agentes de voz en tiempo real: soporta ráfagas irregulares de texto con jitter de ±80 ms (CER del 2,09 %), lo que lo hace apto para orquestadores que no entregan texto a ritmo constante.
- Demos interactivas y prototipado: hay una API alojada siempre activa y un Space de demostración interactiva, útiles para evaluar la latencia y la calidad antes de desplegar en producción.
- Generación de audio para contenido conversacional con muletillas: preserva "um", "uh", "hmm" y puntuación natural, útil para guiones que buscan naturalidad oral.

## Benchmarks y rendimiento

Evaluación sobre 4 voces no vistas (inglés británico, irlandés y dos voces conversacionales; 150 clips) con el mismo calendario de streaming de 240 ms (`lead_mode="icl_multiturn"`, `delay_frames=3`, `temperature=0.80`, `top_k=50`, `repetition_penalty=1.05`, `subtalker_dosample=False`):

| Métrica | Qwen3-TTS-12Hz-0.6B-Base (sin streaming en tiempo real) | Trelis/streaming-text-to-speech-1-en |
|---|---:|---:|
| CER de conversación a texto completo (instantáneo, 16 clips) | 0,15 % | 0,00 % |
| CER con stream lento de LLM (5 tok/s, 12 clips) | 72,59 % | 0,67 % |
| CER con stream a ritmo de palabras (16 clips) | 89,20 % | 2,75 % (0 paradas) |
| CER con ráfagas de LLM con jitter (±80 ms, 12 clips) | 102,36 % | 2,09 % |
| Respuestas cortas de 1 a 3 palabras (24 clips): CER / parada limpia / balbuceo | 0,60 % / 79,2 % / 20,8 % | 0,60 % / 100,0 % / 0,0 % |
| Recuperación de barge-in a mitad de frase (cortes / CER turno 2) | 4/4 / 87,15 % | 4/4 / 0,00 % |
| Latencia de inicio de palabra a 140 / 180 / 215 WPM (mediana) | 4.593 / 10.494 / 4.313 ms | 258 / 472 / 634 ms |
| Similitud de clonado de voz (referencia de 10 s con transcripción / solo audio) | 0,784 / 0,672 | 0,781 / 0,660 |
| Audio de banda completa (tasa de paso de ancho de banda >= 10 kHz) | 81,8 % | 93,2 % |
| Preferencia humana a ciegas frente al base (10 pares: instantáneo + stream) | 20 % de victorias | 80 % de victoria o empate (6W-2L-2T; 4/4 en stream, 2W-1L-2T en instantáneo) |
| A/B a ciegas con el mismo calendario frente al base (20 pares, dos jueces de audio) | 10 % a 20 % | 80 % a 85 % de victoria o empate |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 914.643.008 parámetros y pesos en safetensors (repositorio de 3,7 GB), la inferencia en precisión completa requeriría del orden de 2 GB solo para pesos; no se documentan cifras oficiales de VRAM ni cuantizaciones.
- GPU recomendadas: no disponible. No se documentan GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: librería transformers; el modelo base está en formato safetensors y pipeline text-generation. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la latencia de inicio de palabra medida es de 258 / 472 / 634 ms (mediana) a 140 / 180 / 215 WPM; la emisión es de un frame cada 80 ms (12,5 Hz). No se documenta throughput en tokens por segundo ni tiempo real factor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trelis/streaming-text-to-speech-1-en | 914.643.008 | No disponible | Reloj de 80 ms, lookahead de 240 ms | Apache 2.0 | Hugging Face, API alojada y Space |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6 B (según nombre) | No disponible | Offline / texto completo | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-TTS-Tokenizer-12Hz | No disponible | No disponible | Tokenizador de audio (componente) | No disponible | Hugging Face |

No se dispone de datos de otros modelos de TTS comparables en la información proporcionada. La comparativa principal es frente al modelo base, sobre el que el fine-tuning mejora el CER en streaming de 72,59-102,36 % a 0,67-2,75 %, reduce la latencia de inicio de palabra de 4,3-10,5 s a 258-634 ms y eleva la tasa de paso de banda completa del 81,8 % al 93,2 %, con una preferencia humana del 80 % de victoria o empate.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Entrada esperada en inglés en forma hablada: no está diseñado para texto con formato crudo (cifras, abreviaturas) sin normalización previa.
- Sin datos de sesgos conocidos en la información proporcionada; al ser un modelo de voz clonada, existe riesgo de uso indebido de voces de terceros, aunque la licencia Apache 2.0 no impone restricciones específicas de uso.
- Riesgo de alucinación no aplicable en el sentido de texto generativo, pero sí de artefactos de audio; la model card reporta 0 % de balbuceo final en respuestas cortas bajo el calendario evaluado.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con textos muy largos sin evaluar.
- Requisitos de hardware y cuantizaciones no documentados; la ausencia de cifras de VRAM y de soporte de motores de despliegue (vLLM, llama.cpp, Ollama, TGI) obliga a validar el despliegue en producción.
- Los benchmarks se basan en 150 clips y 4 voces no vistas; la generalización a otras voces y acentos no está garantizada.
- La licencia Apache 2.0 permite uso comercial, pero los corpus de atribución (OpenYAP, SSSD, OtoSpeech, YODAS3) tienen sus propias condiciones (CC-BY-4.0 en tres de ellos) que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de adopción todavía incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/streaming-text-to-speech-1-en
- API alojada: https://trelis.com/api/streaming-english-tts/
- Demo interactiva (Space): https://huggingface.co/spaces/Trelis/streaming-text-to-speech-1-en
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Tokenizador de audio: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
