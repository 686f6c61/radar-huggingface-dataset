# Trelis/streaming-text-to-speech-1

## Resumen
Trelis streaming-text-to-speech-1 es un modelo de texto a voz (TTS) multilingüe en tiempo real desarrollado por Trelis, afinado a partir de Qwen/Qwen3-TTS-12Hz-0.6B-Base. Su rasgo diferencial es la síntesis verdaderamente en streaming: genera audio mono a 24 kHz sobre un reloj de tramas de 80 ms (12,5 Hz) con un lookahead causal fijo de 3 tramas (240 ms), de modo que puede emitir voz directamente a partir de los tokens que va produciendo un LLM sin esperar a completar frases.

El modelo cubre 6 idiomas (inglés, francés, alemán, español, portugués e italiano) con 17 tokens explícitos de dialecto regional, clonación de voz zero-shot a partir de clips de 3 a 10 segundos y control del acento mediante tokens de dialecto. Incluye 17 voces de referencia en FLAC a 24 kHz listas para usar y mantiene síntesis continua estable hasta 60 segundos. Su licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (tokenizador de audio a 12 Hz, reloj de tramas de 80 ms) |
| Parametros totales | 914.643.008 (~0,91 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (lookahead causal de 3 tramas / 240 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr, de, es, pt, it (17 tokens de dialecto regional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con SHA256SUMS.txt) |

## Arquitectura y entrenamiento
El modelo es un fine-tuning de Qwen/Qwen3-TTS-12Hz-0.6B-Base, un modelo de texto a voz de la familia Qwen3-TTS que emplea un tokenizador de audio a 12 Hz (Qwen/Qwen3-TTS-Tokenizer-12Hz, revisión 7dd38ad4e9bad454aae9cd937d0cd577604fe229). La salida es audio mono a 24 kHz generado sobre un reloj de tramas de 80 ms (12,5 Hz) con un lookahead causal fijo de 3 tramas (240 ms), lo que permite streaming real sin esperar a frases completas y, simultáneamente, síntesis de texto completo con los mismos pesos.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se especifica el esquema de condicionamiento: slots de idioma base o tokens de dialecto regional en `codec_language_id`, y dos modos de condicionamiento de voz (`icl` con clip de 3 a 10 s y transcripción, o `x_vector_only` con embedding de hablante más token de dialecto para dirigir el acento). Los ajustes de muestreo recomendados son `do_sample=True`, `temperature=0.80`, `top_k=50`, `repetition_penalty=1.05` y `subtalker_dosample=False`.

## Capacidades
- Síntesis de voz en streaming con 240 ms de lookahead causal y reloj de 80 ms, además de síntesis de texto completo con los mismos pesos.
- 6 idiomas (inglés, francés, alemán, español, portugués, italiano) y 17 tokens de dialecto regional explícitos: en-in, en-ie, en-gb, en-au, en-ca, en-za, en-us, fr-ca, fr-fr, pt-br, pt-pt, de-ch, de-at, de-de, es-mx, es-es, it-it.
- Clonación de voz zero-shot desde clips limpios de 3 a 10 segundos.
- Dirección de dialecto/accento mediante tokens de dialecto en modo `x_vector_only`.
- Parada fiable de fin de turno: 0,00 % de paradas perdidas (0 de 1.296 renders) en los benchmarks internos de Trelis.
- Estabilidad en formato largo: síntesis continua limpia hasta 60 segundos sin truncamiento prematuro.
- 17 voces de referencia en FLAC a 24 kHz incluidas en el repositorio, con transcripciones verificadas en `voices/catalog.json`.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso
- Asistentes de voz conversacionales en tiempo real: el modelo puede emitir audio a partir de los tokens del LLM con solo 240 ms de lookahead, lo que reduce la latencia percibida en diálogos multi-turno.
- Atención al cliente automatizada multilingüe: cubre inglés, francés, alemán, español, portugués e italiano con variantes regionales (es-mx, es-es, pt-br, pt-pt, fr-ca), adecuado para mercados con acentos diferenciados.
- Lectura de respuestas de LLM en pipelines de generación aumentada: la síntesis en streaming permite reproducir la respuesta mientras el modelo la genera, sin esperar a completar el texto.
- Localización de contenidos y audiolibros: la clonación zero-shot desde clips de 3 a 10 s permite mantener una voz de marca consistente en varios idiomas y dialectos.
- Sistemas de navegación o anuncios por voz: la parada fiable de fin de turno (0 % de paradas perdidas) evita cortes o continuaciones indebidas en mensajes cortos.
- Integración en aplicaciones web mediante WebSocket: la API alojada de Trelis (`wss://api.trelis.com/v1/audio/speech/stream`) permite transmitir PCM a 24 kHz directamente al cliente con marcas de tiempo opcionales.
- Generación de voz para agentes de voz con control de acento: el modo `x_vector_only` con token de dialecto permite ajustar el acento sin necesidad de una grabación específica.

## Benchmarks y rendimiento
La información disponible solo incluye el resultado del benchmark interno de parada de fin de turno:

| Benchmark | Resultado | Detalle |
|---|---|---|
| Trelis Internal Benchmarks stop gate | 0,00 % de paradas perdidas | 0 / 1.296 renders en 6 idiomas, modos streamed y texto completo, múltiples voces |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo TTS) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~0,91 B de parámetros en safetensors (repo de 3,7 GB), es esperable que quepa en GPU de consumo, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del modelo (~0,91 B) sugiere viabilidad en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: librería `transformers` (según metadatos del Hub); API alojada de Trelis vía WebSocket (`wss://api.trelis.com/v1/audio/speech/stream`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; se especifica un lookahead causal de 240 ms y un reloj de tramas de 80 ms.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible. El modelo base declarado es Qwen/Qwen3-TTS-12Hz-0.6B-Base, que podría servir como referencia, pero no se incluyen métricas comparativas.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; no obstante, no se documentan tasas de error de pronunciación.
- Limitaciones de contexto o idioma: solo 6 idiomas y 17 tokens de dialecto; el resto de variantes no están cubiertas explícitamente.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft; no se indican restricciones adicionales.
- Para una pronunciación correcta de fechas, monedas, códigos y abreviaturas se recomienda pasar texto en forma hablada o aplicar normalización ligera dependiente de la locale.
- El modelo se distribuye únicamente en safetensors con hashes SHA256; no se incluyen ficheros pickle.
- No se documentan requisitos de hardware ni cuantizaciones soportadas, lo que limita la planificación de despliegue en producción.

## Enlaces
- Hugging Face: https://huggingface.co/Trelis/streaming-text-to-speech-1
- API alojada de streaming TTS: https://trelis.com/api/streaming-english-tts/
- Consola para API keys: https://console.trelis.com
- Endpoint WebSocket: wss://api.trelis.com/v1/audio/speech/stream
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Tokenizador de audio: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz (revisión 7dd38ad4e9bad454aae9cd937d0cd577604fe229)
