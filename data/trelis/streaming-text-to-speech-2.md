# Trelis/streaming-text-to-speech-2

## Resumen

Trelis/streaming-text-to-speech-2 es un modelo de síntesis de voz (text-to-speech) en streaming desarrollado por Trelis, ajustado a partir de Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice. Genera audio mono a 24 kHz sobre un reloj de tramas de 80 ms (12,5 Hz) con un lookahead causal fijo de 240 ms (3 tramas), lo que permite emitir voz en tiempo real directamente a medida que un LLM produce tokens, sin esperar a completar la frase. También soporta síntesis de texto completo en modo buffer con los mismos pesos.

El modelo destaca por incluir 24 voces integradas no-ICL (slots `spk_id` 2900-2923), 6 idiomas y 17 tokens explícitos de dialecto regional (`codec_language_id` 2300-2316), además de un codificador de hablante (`speaker_encoder`) para clonación zero-shot `x_vector_only` sin transcripción de referencia. Con 1.928.677.440 parámetros y licencia Apache 2.0, es relevante para pipelines de voz conversacional en producción donde la latencia y la variación dialectal son críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz basado en Qwen3-TTS (arquitectura del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice), con reloj de tramas de 12,5 Hz y lookahead causal de 3 tramas |
| Parametros totales | 1.928.677.440 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (duración recomendada por turno: hasta 30 s de audio) |
| Tipos de cuantizacion | No disponible (distribuido en safetensors; cuantizaciones adicionales no especificadas) |
| Idiomas soportados | en, fr, de, es, pt, it (con 17 tokens de dialecto regional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con SHA256SUMS.txt y release-manifest.json; sin ficheros pickle) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo de texto a voz de Qwen con tokenizador de audio Qwen/Qwen3-TTS-Tokenizer-12Hz (revisión 7dd38ad4e9bad454aae9cd937d0cd577604fe229). La generación opera en un reloj de tramas de 80 ms (12,5 Hz) con `lead_mode="codec_pad_lead"` y `lead_frames=3`, equivalente a 240 ms de lookahead causal. El ajuste de Trelis incorpora 24 voces integradas no-ICL mediante filas `spk_id` dedicadas (2900-2923), evitando el bucle de pitch asociado a clips de referencia y reduciendo el coste de prefill del prefijo.

El modelo incluye pesos de `speaker_encoder` para clonación de voz zero-shot `x_vector_only` en un solo clip, sin requerir transcripción de referencia, combinable con cualquier token de dialecto regional. Los parámetros de muestreo recomendados son `do_sample=True`, `temperature=0.88`, `top_k=50`, `repetition_penalty=1.05`, `subtalker_dosample=True`, `subtalker_temperature=0.75` y `subtalker_top_k=50`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en streaming en tiempo real a 24 kHz mono con reloj de 80 ms y lookahead causal de 240 ms.
- Síntesis de texto completo en modo buffer con los mismos pesos.
- 24 voces integradas no-ICL mediante tokens `spk_id` (2900-2923) con variantes de género y región.
- 6 idiomas: inglés, francés, alemán, español, portugués e italiano.
- 17 tokens explícitos de dialecto regional: en-us, en-gb, en-ie, en-au, en-in, en-za, en-ca, fr-fr, fr-ca, de-de, de-at, de-ch, es-es, es-mx, pt-br, pt-pt, it-it.
- Clonación de voz zero-shot `x_vector_only` sin transcripción de referencia, combinable con tokens de dialecto.
- Parada fiable de turno: 0,00 % de paradas perdidas (1.296/1.296 renders en los 6 idiomas) en el stop gate de Trelis Internal Benchmarks.
- Integración con salida de tokens de LLM en vivo para voz conversacional de baja latencia.
- API WebSocket alojada con marcas de tiempo opcionales (`timestamps=true`).

## Casos de uso

- Asistentes de voz conversacionales en tiempo real: el modelo puede consumir tokens de un LLM en streaming y emitir audio con 240 ms de lookahead, lo que permite respuestas habladas fluidas en agentes telefónicos o asistentes de escritorio sin esperar a completar la frase.
- Atención al cliente automatizada multilingüe: con 6 idiomas y 17 dialectos regionales (por ejemplo es-mx frente a es-es, o en-gb frente a en-us), se puede adaptar la voz al mercado local del usuario en una misma infraestructura.
- Clonación de voz para locuciones personalizadas: el `speaker_encoder` incluido permite generar una voz a partir de un único clip de referencia sin transcripción, útil para narración de contenidos, audiolibros o avatares de marca.
- Integración en pipelines de LLM en producción: la API WebSocket con eventos `text`, `flush` y `done` facilita conectar la salida de un modelo de lenguaje a un flujo de audio PCM de 24 kHz para aplicaciones de voz de baja latencia.
- Generación de audio para vídeo y publicidad con variantes dialectales: los tokens de dialecto permiten producir versiones localizadas (por ejemplo de-at o de-ch para mercados germanófonos) sin reentrenar el modelo.
- Sistemas de accesibilidad y lectura en voz alta: la síntesis en buffer sobre los mismos pesos permite convertir texto de documentos o interfaces en audio inteligible, con normalización previa de decimales, monedas, fechas y códigos mediante herramientas como `zyphra-textnorm`.
- Prototipado rápido con API alojada: el endpoint `wss://api.trelis.com/v1/audio/speech/stream` permite validar casos de uso de voz sin desplegar infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible, salvo el dato interno de parada de turno:

| Metrica | Resultado | Contexto |
|---|---|---|
| Paradas de turno perdidas | 0,00 % (1.296/1.296 renders) | Trelis Internal Benchmarks stop gate, 6 idiomas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 3,9 GB en safetensors con 1.928.677.440 parámetros, lo que orienta a un rango de varios GB en precisión completa y menos con cuantización.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se especifican requisitos mínimos.
- Opciones de despliegue: librería `transformers` (según metadatos del Hub) y API WebSocket alojada de Trelis (`wss://api.trelis.com/v1/audio/speech/stream`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el modelo opera con reloj de 80 ms por trama y lookahead causal de 240 ms (3 tramas); no se publican cifras de throughput ni latencia extremo a extremo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia del linaje, el modelo base es Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (Apache 2.0), sobre el que Trelis añade voces integradas no-ICL, tokens de dialecto regional y clonación sin transcripción.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Trelis/streaming-text-to-speech-2 | 1.928.677.440 | No disponible | Apache 2.0 | Hugging Face + API WebSocket |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de voz multilingüe con voces predefinidas, la representación de acentos y géneros está limitada a las 24 voces integradas y los 17 dialectos listados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la síntesis puede producir pronunciaciones incorrectas si no se aplica normalización de forma hablada; la model card recomienda normalización con reconocimiento de locale (por ejemplo `zyphra-textnorm`) para decimales europeos, monedas, fechas, horas y códigos.
- Limitaciones de contexto o idioma: la calidad óptima se alcanza hasta 30 s por turno; los párrafos más largos deben trocearse en fronteras de frase. Solo se soportan 6 idiomas (en, fr, de, es, pt, it).
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; el modelo base también es Apache 2.0.
- Caveats para producción: el modelo está orientado a streaming con lookahead causal de 240 ms, por lo que existe una latencia mínima inherente; la clonación de voz `x_vector_only` sin transcripción puede ser menos fiel que enfoques con transcripción; no se han publicado benchmarks públicos de calidad de audio (MOS u similares) en la información disponible.
- Integridad de artefactos: se distribuye solo en safetensors con hashes SHA256 y sin ficheros pickle, lo que reduce riesgos de deserialización.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/streaming-text-to-speech-2
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Tokenizador de audio: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- API alojada de streaming TTS: https://trelis.com/api/streaming-tts/
- Consola de claves API: https://console.trelis.com
- Endpoint WebSocket: wss://api.trelis.com/v1/audio/speech/stream
