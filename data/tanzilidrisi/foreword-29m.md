# tanzilidrisi/Foreword-29M

## Resumen

Foreword 29M es un modelo de reconocimiento automático del habla (ASR) en inglés, especializado en transcripción en streaming de baja latencia. Lo desarrolla el usuario tanzilidrisi como un fine-tune del modelo Moonshine Streaming Tiny de Moonshine AI, y está pensado para integrarse en agentes de voz que necesitan emitir texto mientras el usuario todavía está hablando. Con 29,2 millones de parámetros y pesos cuantizados a 4 bits, el archivo de pesos ocupa 16,79 MB (17,61 MB incluyendo configuración y tokenizer), lo que lo sitúa en la categoría de modelos on-device ejecutables en una sola hebra de CPU.

La propuesta diferencial del modelo es la anticipación: según las mediciones del autor, Foreword emite de media las palabras 90 ms antes de que el hablante las termine en clips de audiolibro y 80 ms antes en clips de reunión, mientras que los modelos comparables (Moonshine Tiny, Whistle y Whisper base.en) solo completan las palabras después de que el hablante las haya terminado. Esta característica lo hace relevante para interfaces conversacionales donde la latencia percibida es crítica, como asistentes de voz, subtitulado en vivo o agentes telefónicos.

El modelo es de licencia MIT, solo soporta inglés y se distribuye a través de la librería transformers con un script propio (`foreword.py`) que gestiona la decodificación en streaming. No se han publicado detalles sobre la composición exacta del dataset de fine-tuning ni sobre el proceso de entrenamiento más allá de su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR en streaming (derivada de Moonshine Streaming Tiny) |
| Parametros totales | 29,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos a 4 bits (archivo de 16,79 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No especificado en la información disponible (repo de 0.0 GB, presumiblemente safetensors o similar) |

## Arquitectura y entrenamiento

Foreword 29M es un fine-tune de `moonshine-ai/moonshine-streaming-tiny`, un modelo de la familia Moonshine diseñado específicamente para ASR en streaming con cómputo reducido. La arquitectura subyacente es de tipo encoder-decoder orientada a procesar audio en fragmentos incrementales, lo que permite emitir hipótesis parciales de transcripción a medida que llega el audio. El modelo resultante mantiene el tamaño compacto del base (29,2 M de parámetros) pero con pesos cuantizados a 4 bits, lo que reduce el archivo a 16,79 MB.

No se dispone de información detallada sobre el dataset de fine-tuning, el número de tokens de audio utilizados, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que los conjuntos de entrenamiento de LibriSpeech, AMI y VoxPopuli forman parte de los datos de entrenamiento, mientras que TED-LIUM, Earnings22, GigaSpeech y SPGISpeech no lo están. La innovación técnica principal es la capacidad de emitir palabras antes de que el hablante las complete, con una latencia de cómputo de 12 a 13 ms por cada 80 ms de audio en una sola hebra de Apple M5, lo que supone un factor de tiempo real de aproximadamente 0,15.

## Capacidades

- Transcripción de voz a texto en inglés con emisión incremental: el modelo produce actualizaciones cada 80 ms de audio, incluyendo la palabra que se está pronunciando en ese momento.
- Predicción anticipada: cada actualización incluye hasta dos palabras que el modelo espera a continuación, con sus confidencias asociadas.
- Revisión de hipótesis: las palabras emitidas con anterioridad pueden ser corregidas por actualizaciones posteriores, lo que permite mantener coherencia en la transcripción final.
- Confianza por palabra: cada palabra emitida va acompañada de una puntuación de confianza.
- Procesamiento en streaming con cualquier tamaño de fragmento de audio de entrada (16 kHz mono float32).
- Ejecución en una sola hebra de CPU, sin necesidad de GPU.
- No soporta tool calling, function calling ni capacidades de agente multi-paso; es exclusivamente un modelo ASR.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Agentes de voz conversacionales: el modelo puede alimentar un agente telefónico o un asistente de voz que necesite empezar a responder antes de que el usuario termine de hablar, gracias a la emisión anticipada de palabras (90 ms de media antes del final de la palabra en clips de audiolibro).
- Subtitulado en vivo de baja latencia: para retransmisiones o reuniones donde se requiere texto en pantalla con retardo mínimo, el modelo emite la mayoría de palabras antes de que el hablante las complete, con un WER del 4,58% en LibriSpeech test-clean.
- Transcripción de reuniones en tiempo real: con un WER del 9,86% en NOTSOFAR-1 eval y capacidad de revisión de hipótesis, es adecuado para generar actas o notas mientras se desarrolla la reunión.
- Asistentes de voz on-device: al ocupar 17 MB y ejecutarse en una hebra de CPU, puede integrarse en dispositivos con recursos limitados (wearables, teléfonos, sistemas embebidos) sin depender de la nube.
- Interfaces de dictado con feedback inmediato: la predicción de las próximas dos palabras permite mostrar sugerencias de autocompletado al usuario mientras habla, mejorando la experiencia en aplicaciones de escritura por voz.
- Anotación y accesibilidad: para generar subtítulos automáticos en contenidos de audio en inglés con requisitos de latencia estrictos, como transmisiones en directo o vídeos pregrabados que se procesan en streaming.

## Benchmarks y rendimiento

Resultados de precisión sobre clips completos (normalizador de texto estilo Whisper):

| Test set | WER |
|---|---|
| LibriSpeech test-clean | 4,58% |
| LibriSpeech test-other | 13,16% |
| AMI test (re-cut) | 18,50% |
| NOTSOFAR-1 eval | 9,86% |

Resultados en los conjuntos del Open ASR Leaderboard (clip completo en un paso):

| TED-LIUM | VoxPopuli | LibriSpeech clean | Earnings22 | LibriSpeech other | AMI | GigaSpeech | SPGISpeech | Media |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6,77% | 12,30% | 4,50% | 22,42% | 13,09% | 18,08% | 14,07% | 7,79% | 12,38% |

Comparativa en streaming (fragmentos de 80 ms) frente a modelos similares:

| Clips | Modelo | Archivo | Palabras correctas antes de terminar | Tiempo mediano respecto al final de la palabra | WER |
|---|---|---|---|---|---|
| 100 LibriSpeech test-clean | Foreword 29M | 17 MB | 77,5% | 90 ms antes | 4,87% |
| | Moonshine Tiny | 45 MB | 3,3% | 270 ms después | 6,14% |
| | Whistle | 17 MB | 11,3% | 390 ms después | 3,60% |
| | Whisper base.en | 145 MB | 29,8% | 100 ms después | 3,49% |
| 272 NOTSOFAR-1 meeting | Foreword 29M | 17 MB | 67,8% | 80 ms antes | 8,17% |
| | Moonshine Tiny | 45 MB | 5,2% | 300 ms después | 11,43% |
| | Whistle | 17 MB | 7,9% | 490 ms después | 15,88% |
| | Whisper base.en | 145 MB | 24,8% | 130 ms después | 14,96% |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para ejecutarse en CPU. El archivo de pesos de 16,79 MB cabe holgadamente en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no aplica; el modelo no está pensado para GPU. En caso de usarse, cualquier GPU con al menos 1 GB de VRAM sería suficiente.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada (móviles, Raspberry Pi, wearables).
- Opciones de despliegue: el autor proporciona un script propio (`foreword.py`) que se integra con `transformers>=5`, `torch`, `soundfile` y `huggingface_hub`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 12 a 13 ms de cómputo por cada 80 ms de audio en una sola hebra de Apple M5, lo que equivale a un factor de tiempo real de aproximadamente 0,15 (unas 6,7 veces más rápido que tiempo real). El throughput en otras CPUs no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER LibriSpeech clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foreword 29M | 29,2 M | No disponible | 4,58% | MIT | Hugging Face |
| Moonshine Tiny (streaming) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Whistle | No disponible (archivo 16,9 MB) | No disponible | No disponible | No disponible | No disponible |
| Whisper base.en | 74 M (archivo 145 MB) | No disponible | No disponible | MIT | OpenAI / Hugging Face |

En la comparativa de streaming sobre los mismos clips, Foreword 29M obtiene un 77,5% de palabras correctas antes de terminar en LibriSpeech test-clean frente al 3,3% de Moonshine Tiny, el 11,3% de Whistle y el 29,8% de Whisper base.en. En WER sobre esos mismos clips, Foreword obtiene 4,87% frente a 6,14% de Moonshine Tiny, 3,60% de Whistle y 3,49% de Whisper base.en. En clips de reunión (NOTSOFAR-1), Foreword obtiene 8,17% frente a 11,43%, 15,88% y 14,96% respectivamente.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El modelo está especializado exclusivamente en ASR; no genera texto libre, no razona, no escribe código ni soporta tool calling.
- Riesgo de alucinación en la predicción anticipada: las palabras emitidas antes de que el hablante las complete pueden ser revisadas, pero en un flujo en tiempo real el consumidor debe gestionar correcciones.
- Los conjuntos de entrenamiento de LibriSpeech, AMI y VoxPopuli están incluidos en los datos de entrenamiento, por lo que los resultados en esos test sets pueden estar inflados respecto a datos no vistos.
- En clips de audiolibro, Whistle y Whisper base.en obtienen un WER ligeramente inferior (aproximadamente 1,3 puntos menos), aunque Foreword es mejor en clips de reunión.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento del modelo base.
- No se dispone de información sobre sesgos demográficos, acústicos o dialectales del modelo.
- El rendimiento en otras CPUs distintas de Apple M5 no está documentado; la latencia de 12-13 ms por 80 ms de audio puede variar significativamente en hardware menos potente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanzilidrisi/Foreword-29M
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-tiny
