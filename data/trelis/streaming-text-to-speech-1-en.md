# Trelis/streaming-text-to-speech-1-en

## Resumen

Trelis/streaming-text-to-speech-1-en es un modelo de texto a voz (TTS) en streaming en tiempo real para inglés, desarrollado por Trelis. Deriva de Qwen/Qwen3-TTS-12Hz-0.6B-Base, un modelo base de Qwen diseñado para síntesis de voz a partir de texto completo ya disponible, y lo adapta a un caso de uso conversacional: la síntesis a partir de flujos de tokens incrementales generados por un LLM en directo.

El modelo emite audio a 24 kHz sobre un reloj de 80 ms (12,5 Hz) con una ventana de lookahead causal fija de 240 ms (3 ticks). Esta adaptación resuelve un problema concreto del modelo base: cuando el texto llega de forma incremental (por ejemplo, 5 tokens por segundo desde un LLM), el TTS original produce errores de tasa de error de caracteres (CER) muy elevados, retrasos en el inicio de palabra y residuos de audio en respuestas cortas. El modelo de Trelis mantiene la calidad de síntesis y el clonado de voz por acento mientras habilita la emisión incremental real.

Incluye clonado de voz zero-shot con acentos ingleses globales (estadounidense, irlandés, británico, escocés, australiano, indio, sudafricano, canadiense) y tres voces integradas por defecto (aoife, oliver, maya). Se distribuye con licencia Apache 2.0, en formato safetensors, y está preparado para integración en tiempo real con interrupción a mitad de frase (barge-in).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-TTS 12Hz, con tokenizer de audio Qwen3-TTS-Tokenizer-12Hz) |
| Parametros totales | 914.643.008 (~0,91 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`); el modelo base y la variante orientada a streaming soportan múltiples acentos/regiones inglesas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (distribución exclusiva `.safetensors`, sin ficheros pickle; incluye `SHA256SUMS.txt`) |

## Arquitectura y entrenamiento

El modelo se construye como fine-tuning del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base. Qwen3-TTS trabaja con un tokenizador de audio de 12 Hz (Qwen/Qwen3-TTS-Tokenizer-12Hz, revisión 7dd38ad4e9bad454aae9cd937d0cd577604fe229) que discretiza el audio a 24 kHz en tramas temporales. La innovación principal no reside en un cambio de arquitectura radical, sino en la adaptación al régimen de streaming: emisión cada 80 ms (12,5 Hz) con un lookahead causal fijo de 3 ticks (240 ms), lo que permite generar audio a medida que llega texto incremental sin esperar a la frase completa.

El entrenamiento se orienta a mantener la calidad conversacional del modelo base y el clonado de voz multi-acento mientras se introduce la capacidad de streaming real. El modelo emplea un esquema de "lead" (`lead_mode="icl_multiturn"`, `lead_frames=3`) y ajustes de sampling específicos (`temperature=0.80`, `top_k=50`, `repetition_penalty=1.05`, `subtalker_dosample=False`). No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en streaming en tiempo real a 24 kHz con reloj de 80 ms (12,5 Hz) y lookahead causal de 240 ms.
- Clonado de voz zero-shot a partir de una referencia de 3 a 10 segundos, con modo de alta fidelidad ICL (audio más transcripción de referencia) o clonado solo de audio.
- Tres voces integradas por defecto: `voices/aoife.flac` (irlandés), `voices/oliver.flac` (británico) y `voices/maya.flac` (estadounidense).
- Soporte de acentos ingleses globales: estadounidense, irlandés, británico, escocés, australiano, indio, sudafricano y canadiense.
- Manejo de flujos de tokens incrementales (por ejemplo, 5 tokens por segundo desde un LLM) y de rejillas de tokens cuantizadas a 160 ms.
- Cierre limpio en respuestas conversacionales cortas de 1 a 3 palabras ("Got it.", "Sure.", "Oh really?").
- Interrupción a mitad de frase (barge-in) con reinicio en menos de 0,3 ms y recuperación de turno limpia.
- Procesamiento de inglés en forma hablada (números y moneda escritos como se pronuncian) preservando puntuación natural y muletillas conversacionales (`um`, `uh`, `hmm`) sin deriva de acento.
- Adecuado para flujos conversacionales de baja latencia (140-180 palabras por minuto con retardo mediano de 221-268 ms).

## Casos de uso

- Agentes de voz en tiempo real: el modelo emite audio cada 80 ms con un lookahead de 240 ms, lo que permite encadenarlo a la salida de un LLM en streaming y mantener una conversación natural con latencias de inicio de palabra de 221-268 ms a 140-180 WPM.
- Atención al cliente automatizada: el soporte de barge-in con reinicio en menos de 0,3 ms y el cierre limpio de respuestas cortas permiten gestionar interrupciones del usuario a mitad de frase sin residuos de audio (0,00 % de CER en Turn-2 tras la interrupción).
- Asistentes conversacionales con respuestas breves: el modelo muestra un 100 % de paradas nativas en respuestas de 1 a 3 palabras, lo que es adecuado para confirmaciones rápidas en diálogos de soporte o reservas.
- Clonado de voz para aplicaciones de marca o accesibilidad: con una referencia de 3 a 10 segundos y, opcionalmente, su transcripción, se puede generar una voz personalizada manteniendo el 100 % de identidad del hablante y el 92,2 % de preservación de acento en los clips evaluados.
- Locución de respuestas de lectura en voz alta: el modelo maneja inglés en forma hablada (números, moneda, secuencias de dígitos) con 0,00 % de CER en dígitos y moneda, lo que es útil para lecturas de importes, códigos de pedido o referencias.
- Integración en plugins de telefonía o videollamada (LiveKit y Pipecat disponibles según la model card), para pipelines de voz en los que el texto proviene de un LLM y el audio debe emitirse de forma continua.
- Prototipado de interfaces conversacionales con moderación de presupuesto: al ser un modelo de 0,91 B en safetensors, puede ejecutarse en hardware modesto y evaluarse con la demo interactiva del Space asociado.

## Benchmarks y rendimiento

La model card publica una comparación con el modelo base `Qwen3-TTS-12Hz-0.6B-Base` en 4 voces no vistas (inglés británico, inglés irlandés y dos voces conversacionales no vistas, 150 clips) bajo programas de streaming idénticos a 240 ms.

| Metrica | Qwen3-TTS-12Hz-0.6B-Base (starter, sin streaming en tiempo real) | Trelis/streaming-text-to-speech-1-en (v1.9) |
| --- | ---: | ---: |
| CER conversacional a texto completo (16 clips) | 0,15 % | 0,49 % |
| CER con flujo lento de LLM (5 tok/s, 12 clips) | 72,59 % | 1,02 % |
| CER con flujo marcado por palabras (16 clips) | 89,20 % | 1,89 % (0 paradas) |
| CER con ráfagas de LLM con jitter (±80 ms, 16 clips) | 102,36 % | 2,59 % |
| CER con rejilla cuantizada de tokens a 160 ms (6 clips) | N/A | 0,00 % |
| Respuestas cortas de 1 a 3 palabras (24 clips): parada nativa / balbuceo residual | 79,2 % / 20,8 % | 100,0 % / 0,0 % |
| Recuperación de barge-in a mitad de frase (cortes / CER Turn-2) | 4/4 / 87,15 % | 4/4 / 0,00 % |
| Retardo de inicio de palabra a 140 / 180 WPM (mediana) | 4.593 / 10.494 ms | 221 / 268 ms |
| Clonado multi-acento limpio (90 clips): acento / hablante / ECAPA | N/A | 92,2 % / 100,0 % / 0,780 |
| Varianza de tono expresiva (desviación estándar de F0, semitonos) | 4,25 st | 4,28 st |
| Naturalidad de audio (DNSMOS OVRL / BAK) | 3,325 / 4,123 | 3,365 / 4,160 |
| Audio de banda completa (tasa de paso de ancho de banda ≥ 10 kHz) | 81,8 % | 97,7 % |

## Requisitos de hardware

- El modelo tiene 914.643.008 parámetros (~0,91 B) y un tamaño de repositorio de 5,5 GB; la huella en VRAM depende de la precisión y del runtime, pero en FP16 el peso ronda los 1,8 GB y en configuraciones más reducidas cabe en GPUs de consumo.
- GPU recomendadas: no disponible de forma explícita en la información proporcionada. Para un modelo de ~0,91 B en tareas de TTS en streaming, GPU de consumo reciente (por ejemplo RTX 3060/4060/4090) suelen ser suficientes; GPU de datacenter como A100 o H100 ofrecen margen para mayor concurrencia, aunque no se han publicado cifras específicas.
- Cabida en GPU de consumo: plausible dado el tamaño, pero no se ha detallado en la información disponible.
- Opciones de despliegue: la model card menciona `transformers` y `safetensors`, y el pipeline declarado en el Hub es `text-generation`. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: la model card reporta una emisión de audio cada 80 ms (12,5 Hz) y un retardo de inicio de palabra de 221 ms a 140 WPM y 268 ms a 180 WPM. No se publican tasas de tokens por segundo ni throughput de sonido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER en streaming) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trelis/streaming-text-to-speech-1-en | ~0,91 B (914.643.008) | No disponible | 1,02 % (flujo lento de LLM) / 1,89 % (flujo por palabras) | Apache 2.0 | Hugging Face (`Trelis/streaming-text-to-speech-1-en`), API en trelis.com |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6 B (según nombre) | No disponible | 72,59 % (flujo lento de LLM) / 89,20 % (flujo por palabras) | Apache 2.0 | Hugging Face |
| Trelis/streaming-text-to-speech-2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint sucesor) |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado solo para inglés (`en`); no se documenta soporte para otros idiomas.
- La clonación de voz zero-shot plantea riesgos de uso indebido (suplantación) y debe restringirse conforme a la normativa aplicable y a los términos de la licencia Apache 2.0 (que no impone restricciones de uso, por lo que el control ético recae en el despliegue).
- El modelo puede alucinar contenido en salida de voz al igual que el LLM que alimenta el texto; los benchmarks se centran en la fidelidad de síntesis, no en la veracidad semántica del texto.
- Los valores de benchmarks se obtuvieron en un conjunto limitado (150 clips y 4 voces no vistas); la variabilidad en voces, acentos y dominios no evaluados puede ser mayor.
- El modelo base Qwen3-TTS está orientado a texto completo; es importante usar los ajustes recomendados (`lead_mode="icl_multiturn"`, `lead_frames=3`, `temperature=0.80`, `top_k=50`, `repetition_penalty=1.05`, `subtalker_dosample=False`) y el tokenizer `Qwen/Qwen3-TTS-Tokenizer-12Hz` en la revisión `7dd38ad4e9bad454aae9cd937d0cd577604fe229` para reproducir los resultados publicados.
- El pipeline declarado en el Hub es `text-generation` aunque el modelo es de texto a voz; conviene verificar la integración con librerías estándar de TTS.
- La ventana de contexto del modelo no se detalla, lo que limita planificar cargas largas de texto; para textos extensos habrá que segmentar en streaming.
- La latencia y el throughput en despliegues concretos dependen del runtime y del hardware, y no se publican cifras al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/streaming-text-to-speech-1-en
- Demo interactiva (Space): https://huggingface.co/spaces/Trelis/streaming-text-to-speech-1-en
- API de streaming TTS de Trelis: https://trelis.com/api/streaming-tts/
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Tokenizer de audio: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Checkpoint sucesor: https://huggingface.co/Trelis/streaming-text-to-speech-2
- Repositorio de Trelis (implícito en la model card): https://github.com/trelis
