# tomato949/zipformer-ko-streaming-323m

## Resumen

zipformer-ko-streaming-323m es un modelo de reconocimiento automático del habla (ASR) en coreano desarrollado por el usuario tomato949, basado en una arquitectura Zipformer2 de tipo transducer causal y orientado a decodificación en streaming. Con 323 millones de parámetros, resuelve el problema de la transcripción en tiempo real sobre CPU sin necesidad de GPU, gracias a su exportación a ONNX y a la librería sherpa-onnx. Se publica el 23 de diciembre de 2026 y su versión v1.0 data del 28 de diciembre de 2026.

El modelo se entrenó con unos 38.000 horas de audio coreano procedente de 20 conjuntos de datos de AI-Hub (NIA), y ofrece dos granularidades de decodificación fijadas en el propio grafo ONNX: chunks de 320 ms (orientado a subtitulado en directo) y de 2,56 s (orientado a grabaciones, con menor tasa de error). Reporta un CER de 6,85 % (320 ms) y 6,57 % (2,56 s) sobre el conjunto de evaluación de KsponSpeech, con un tamaño de 0,22 GB por variante en cuantización int4.

Su relevancia actual reside en la combinación de latencia baja, coste de cómputo mínimo (una hora de audio en unos 15 minutos con un núcleo de Intel i5-10400), precisión competitiva frente a Whisper large-v3 en coreano conversacional y un formato directamente desplegable con sherpa-onnx. La licencia CC BY-NC 4.0 restringe su uso a fines no comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 transducer (encoder-decoder-joiner), causal y en streaming |
| Parámetros totales | 323 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming con chunks de 320 ms o 2,56 s fijados en el encoder ONNX) |
| Tipos de cuantización | int4 (recomendada, 0,22 GB por tamaño de chunk) y fp32 (1,28 GB, solo 320 ms) |
| Idiomas soportados | coreano (ko) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | ONNX (encoder, decoder y joiner); tokens.txt; scripts de transcripción en Python |

## Arquitectura y entrenamiento

El modelo sigue el esquema Zipformer2 transducer de icefall/k2: un encoder causal que procesa el audio por bloques, un decoder que modela el historial de tokens de salida y un joiner que combina ambos para predecir el siguiente token (incluido el token blank). El tamaño de chunk (320 ms o 2,56 s) está codificado dentro del fichero ONNX del encoder, por lo que cambiar la granularidad implica cambiar `encoder.int4.onnx` por `encoder-2560ms.int4.onnx`; el resto de artefactos (decoder, joiner, tokens) se comparten. La decodificación es totalmente en streaming: se alimenta audio con `accept_waveform` y se invoca `decode_stream` a medida que llegan muestras.

El entrenamiento emplea aproximadamente 38.000 horas de audio en coreano extraídas de 20 conjuntos de datos de AI-Hub (proyecto de la NIA de Corea del Sur). No se detalla en la información disponible la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO (en ASR transducer no son habituales). Tampoco se indican técnicas adicionales como decodificación especulativa o atención lineal; el atributo destacable es el propio Zipformer2 causal, diseñado para inferencia de bajo coste.

## Capacidades

- Reconocimiento de voz en coreano en modo streaming, con dos modos de chunk: 320 ms para baja latencia y 2,56 s para mayor precisión.
- Ejecución en CPU sin GPU, mediante sherpa-onnx (un núcleo de Intel i5-10400 procesa una hora de audio en unos 15 minutos a 320 ms o 10 minutos a 2,56 s).
- Reconocimiento en 18 dominios: conversación, teléfono, reuniones, conferencias, noticias, comandos, voz en vehículo, entre otros.
- Transcripción de grabaciones largas (se reportan pruebas con audios reales de 3 a 10 minutos).
- Tolerancia parcial a ruido de fondo tipo babble (CER de 10,35 % a 320 ms y 10,44 % a 2,56 s a 10 dB).
- No soporta tool calling, agentes, visión, audio multimodal ni otras capacidades generativas: es exclusivamente un sistema ASR.

## Casos de uso

- Subtitulado en directo de eventos y reuniones: el modo 320 ms entrega texto cada 320 milisegundos, adecuado para mostrar transcripción casi simultánea en pantallas o interfaces de videoconferencia con coste de CPU bajo.
- Dictado por voz en aplicaciones de escritorio: integrado mediante sherpa-onnx en un flujo de micrófono, el modelo transcribe con latencia mínima y sin GPU, viable en portátiles modestos.
- Transcripción de llamadas de atención al cliente: el modo 2,56 s reduce los errores en un 4-7 % respecto al de 320 ms, lo que resulta preferible cuando la latencia no es crítica y se prioriza precisión (CER de 6,57 % en KsponSpeech eval).
- Indexación y búsqueda de archivos de audio: procesar horas de grabaciones (reuniones, clases, entrevistas) en CPU con coste energético bajo permite generar transcripciones indexables para búsqueda semántica posterior.
- Accesibilidad en entornos sin GPU: equipos de bajo presupuesto o servidores sin acelerador pueden ofrecer transcripción en coreano a 15 minutos de cómputo por hora de audio con un solo núcleo.
- Análisis de audios de dominios específicos (noticias, conferencias, comandos de voz en vehículo): el modelo fue entrenado con datos de 18 dominios de AI-Hub y reporta CER de 3,14 % (2,56 s) y 3,36 % (320 ms) en ese conjunto, por lo que es adecuado para pipelines de analítica de voz en esos entornos.
- Prototipado de investigación en ASR en coreano: el formato ONNX y los scripts de transcripción incluidos permiten reproducir resultados y comparar frente a Whisper large-v3 con un coste de recursos muy inferior.

## Benchmarks y rendimiento

CER en %, menor es mejor. Puntuación sin espacios ni puntuación y con números normalizados. Los resultados del modelo corresponden a los ficheros int4.

| Modelo | Tamaño | KsponSpeech eval | 18 dominios | Grabaciones largas | Ruido babble |
|---|---:|---:|---:|---:|---:|
| Este modelo, 2,56 s | 0,22 GB | 6,57 | 3,14 | 6,55 | 10,44 |
| Este modelo, 320 ms | 0,22 GB | 6,85 | 3,36 | 6,81 | 10,35 |
| Zipformer 174M (kangkyu), int8 | 0,16 GB | 8,61 | 9,31 | 13,79 | 18,00 |
| Whisper large-v3 (no streaming) | 3,09 GB | 11,69* | 6,37 | 9,98 | 21,94 |

Notas de la tabla:
- KsponSpeech eval corresponde al conjunto de test oficial de conversación cotidiana (5.998 enunciados). Desglose de este modelo: `eval_clean`/`eval_other` de 6,87/6,83 a 320 ms y 6,51/6,61 a 2,56 s.
- El asterisco de Whisper indica que se evaluó sobre 1.200 enunciados aleatorios; en ese mismo subconjunto este modelo obtiene 7,09 (320 ms) y 6,74 (2,56 s).
- Los 18 dominios proceden de los mismos datasets de entrenamiento, por lo que otros modelos pueden no haber visto ese tipo de habla.
- Grabaciones largas: 14 grabaciones reales de 3 a 10 minutos.
- Ruido babble: 120 enunciados de dev con voces de fondo a 10 dB; en un conjunto de 500 el modelo obtiene 10,31 (320 ms) y 9,55 (2,56 s).
- Para comparar con cifras publicadas que usan la ortografía y los números originales de KsponSpeech (tabla de RTZR), equivalen a 7,48 % (320 ms) y 7,23 % (2,56 s).

## Requisitos de hardware

- VRAM: no aplica en el modo CPU; en cuantización int4 el paquete pesa 0,22 GB por tamaño de chunk y en fp32 1,28 GB (solo 320 ms). En GPU la huella de memoria será previsiblemente inferior a 1 GB en int4.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y funciona con sherpa-onnx como backend ONNX Runtime. En GPU se puede usar ONNX Runtime con aceleración CUDA, pero no hay cifras publicadas.
- Cabe en cualquier equipo consumer: el entrenamiento y la inferencia están documentados sobre un Intel i5-10400 con un solo núcleo y `int4`. También cabe en Raspberry Pi o mini-PC con CPU compatible ONNX Runtime, sin datos oficiales de latencia en esas plataformas.
- Despliegue: sherpa-onnx en Python (recomendado en la model card) o en C++ vía el mismo ecosistema; al ser ONNX el formato, es compatible con ONNX Runtime en CPU/GPU. No hay ficheros GGUF ni integración directa con llama.cpp, Ollama, vLLM o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: una hora de audio en ~15 minutos (320 ms) o ~10 minutos (2,56 s) con un núcleo de Intel i5-10400 e int4. Con 2 hilos (`num_threads=2`, valor sugerido en el ejemplo) el throughput será mayor, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros / Tamaño | Contexto / Streaming | CER KsponSpeech eval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zipformer-ko-streaming-323m | 323 M / 0,22 GB int4 | Streaming, chunks 320 ms o 2,56 s | 6,57-6,85 | CC BY-NC 4.0 (no comercial) | Hugging Face (tomato949) |
| icefall-asr-ko-streaming-zipformer-174m | 174 M / 0,16 GB int8 | Streaming | 8,61 | no disponible en la información proporcionada | Hugging Face (kangkyu) |
| Whisper large-v3 | 1.550 M / 3,09 GB | No streaming, segmentos de 30 s | 11,69* (subconjunto de 1.200) | MIT (whisper de OpenAI) | OpenAI / Hugging Face |
| Zenodo / modelos KsponSpeech de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

Observaciones: frente a Whisper large-v3, este modelo reduce el CER a la mitad en KsponSpeech eval (con la salvedad de la diferente cobertura del test) y ocupa 14 veces menos espacio, con la contrapartida de perder en Whisper casos de palabras raras en habla leída (FLEURS 2,3 % frente a 3,5 % / 3,1 % del modelo) y en presencia de voces de fondo ajenas (CER 7 % de Whisper frente a 20-26 % del modelo en 320 preguntas de voz con otra persona hablando).

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: no se permite el uso comercial del modelo ni, previsiblemente, de los derivados. Cualquier producto que monetice la transcripción deberá buscar un modelo con licencia permisiva o negociar otra licencia.
- Ruido de múltiples voces: cuando otra persona habla de fondo, el modelo transcribe también sus palabras, con CER del 26 % (320 ms) o 20 % (2,56 s) frente al 7 % de Whisper large-v3 en 320 preguntas de voz con ruido de fondo.
- Palabras raras en habla leída: el modelo comete más errores que Whisper large-v3 (FLEURS 3,5 % a 320 ms y 3,1 % a 2,56 s, frente a 2,3 %).
- Degradación con la distancia al micrófono: a 320 ms el CER crece de 6,2 % (cerca) a 7,0 % (0,5 m) y 10,3 % (2 m). Se recomienda desactivar el control automático de ganancia, que amplifica voces lejanas y provoca transcripciones no deseadas.
- Nombres propios y de empresa: a veces se sustituyen por las palabras genéricas `이름` o `상호명`.
- Abreviaturas poco frecuentes: se transcriben en hangul (por ejemplo, `아이비엠` en lugar de `IBM`).
- Obligación de añadir silencio al final: sin 2 s (320 ms) o 3 s (2,56 s) de silencio tras el audio se pierden las últimas letras. Es un requisito práctico importante para usuarios.
- `blank_penalty` debe dejarse en 0; el valor necesario ya está incrustado en los ONNX.
- Idiomas: solo coreano; no está entrenado para otras lenguas ni para code-switching documentado.
- Alucinación en ASR: existe riesgo de insertar texto en zonas no verbales o con ruido; no hay datos específicos publicados sobre esta métrica.
- Datos de entrenamiento: proceden de AI-Hub y el resto de condiciones (sesgo demográfico, dialectal, acento) no se detalla; los conjuntos de evaluación de "18 dominios" provienen de los mismos datasets que el entrenamiento, lo que puede sobreestimar el rendimiento en esos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomato949/zipformer-ko-streaming-323m
- README en coreano: README_ko.md dentro del repositorio del modelo
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- AI-Hub (datos de entrenamiento): https://aihub.or.kr
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Zipformer 174M de kangkyu (comparativa): https://huggingface.co/kangkyu/icefall-asr-ko-streaming-zipformer-174m
- Tabla RTZR de ASR en coreano: https://github.com/rtzr/Awesome-Korean-Speech-Recognition
