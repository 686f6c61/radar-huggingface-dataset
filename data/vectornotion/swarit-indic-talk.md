# VectorNotion/swarit-indic-talk

## Resumen

Swarit Indic Talk es un sistema modular de conversación voz a voz (speech-to-speech) desarrollado por VectorNotion, orientado a once lenguas indias (asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, oriya, panyabí, tamil y telugu) más inglés. El artefacto publicado en Hugging Face es la versión v1.0.0, un paquete de solo pesos (14,4 GB) que combina componentes entrenados por separado: no se trata de un modelo de audio end-to-end entrenado de forma conjunta, sino de un pipeline modular con reconocimiento de voz, generación de respuesta, síntesis de voz, detector conversacional y memoria de conversación.

La propuesta diferencial es la conversación hablada de baja latencia con clonación de voz condicionada por hablante y capacidad de mantener un mismo timbre a través de los doce idiomas soportados, además de gestión de turnos y memoria conversacional. El modelo se orienta a casos de atención al cliente, reservas, consultas de pedidos y asistencia en comercio, clínicas, aulas y soporte, donde el usuario habla en su lengua y recibe la respuesta también en voz.

Es relevante porque cubre un hueco poco poblado: sistemas de voz conversacional multilingües centrados en lenguas indias con licencia Apache 2.0 y pesos descargables. Conviene señalar que la model card distingue explícitamente entre este paquete v1 y el sistema alojado en producción, que en noviembre de 2026 ya usaba otros componentes (Qwen3-ASR época 26, Sarvam 105B para respuestas y VoxCPM2 para TTS), no incluidos en la descarga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline modular speech-to-speech (ASR + LLM + TTS + detector conversacional + memoria) |
| Parámetros totales | No disponible como cifra agregada; suma de componentes: ASR 1,7B, generación de respuesta Gemma 4 E4B, TTS 0,6B, detector 300M, más encoder de memoria XLM-R Large |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (ASR y TTS talker/predictor), NF4 en lineales base e INT4 en embeddings por capa (generación de respuesta), FP32 en códec de audio y vectores de hablante, selección publicada `quantized-20261016` |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te (12) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bundle de solo pesos, 14,4 GB) |

## Arquitectura y entrenamiento

El sistema es un pipeline modular compuesto por cinco bloques. El ASR es Qwen3-ASR 1,7B afinado hasta la época 3 (paso acumulado 5391) en BF16. La generación de respuesta emplea Gemma 4 E4B afinado hasta la época 2, con lineales base en NF4, embeddings por capa en INT4 y un adaptador LoRA separado sin fusionar. La síntesis de voz es Qwen3-TTS 12 Hz 0,6B afinado hasta la época 12 (paso 26264), con talker/predictor en BF16 y códec en FP32. El detector conversacional es un wav2vec2 XLS-R 300M con época acústica 9 y cabeza de política 29, que gestiona actividad de voz, idioma, finalización de turno y política conversacional. La memoria conversacional usa un encoder XLM-R Large XNLI congelado con adaptadores y cabezas de estado. Se incluyen dos vectores de hablante extraídos offline en float32, reutilizados en todas las lenguas de salida.

El entrenamiento se realizó por componentes separados, no de forma conjunta end-to-end. La model card no detalla el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación principal es el runtime de streaming: la entrada de voz se procesa de forma incremental, el texto generado se envía al TTS por streaming y los fragmentos de audio se reproducen antes de completar la respuesta, lo que reduce la latencia percibida. El detector implementa gestión de turnos y política conversacional, y el sistema soporta clonación de voz condicionada por hablante entre idiomas.

## Capacidades

- Conversación voz a voz en 12 idiomas (once lenguas indias más inglés), con entrada hablada y salida hablada.
- Clonación de voz condicionada por hablante, con reutilización del mismo timbre en todas las lenguas de salida.
- Streaming de baja latencia: ASR incremental, texto hacia TTS por streaming y reproducción de audio por fragmentos.
- Memoria conversacional para mantener el estado del diálogo a lo largo de varios turnos.
- Gestión natural de turnos mediante detector acústico (actividad de voz, idioma, finalización de turno).
- Detección de idioma en la señal de voz.
- Conversaciones multilingües con cambio de lengua dentro del mismo intercambio.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada más allá de la voz.

## Casos de uso

- Atención al cliente en lengua materna: el usuario llama o habla en hindi, tamil o bengalí y el sistema responde en voz con el mismo timbre, usando la memoria conversacional para recordar el contexto de la llamada y el detector de turnos para no solapar la voz.
- Reserva de citas en clínicas: conversación de varios turnos para recoger síntomas, disponibilidad y confirmación, con streaming que permite responder antes de que el usuario termine de hablar en pausas naturales.
- Consulta de estado de pedidos en comercio electrónico: el ASR transcribe la consulta hablada, la generación de respuesta formula la respuesta y el TTS la devuelve en voz, manteniendo el idioma del cliente.
- Soporte en comercios locales: interacción presencial o telefónica en la lengua del cliente (maratí, guyaratí, panyabí) sin necesidad de interfaz de texto.
- Asistencia en aulas y entornos educativos: diálogo hablado multilingüe con memoria de la conversación para tutoría básica o resolución de dudas administrativas.
- Accesibilidad para personas con baja alfabetización digital: la interfaz exclusivamente de voz elimina la necesidad de escribir, lo que encaja con el diseño voz-a-voz del sistema.
- Kioscos o líneas de ayuda pública en zonas con varias lenguas oficiales: un único pipeline cubre las doce lenguas y permite cambiar de idioma dentro de la misma conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los resultados de evaluación existen y están asociados a un checkpoint concreto, pero no incluye cifras en el extracto proporcionado, y advierte que no deben atribuirse al stack alojado más reciente.

## Requisitos de hardware

- El paquete descargable ocupa 14,4 GB en almacenamiento; la model card advierte que el tamaño del paquete no equivale a la memoria GPU en tiempo de ejecución, que incluye activaciones, cachés y otra sobrecarga.
- VRAM estimada para inferencia: no disponible con precisión. Como referencia, el conjunto de pesos en BF16/INT4/FP32 supera los 14 GB, por lo que se requiere al menos una GPU con 16-24 GB para cargar todos los componentes, y más para activaciones y cachés.
- GPU recomendadas: no especificadas por el autor. Por tamaño de componentes, una A100 o H100 ofrece margen holgado; una RTX 4090 (24 GB) podría ser ajustada y requeriría cuantización adicional y gestión cuidadosa de memoria.
- Compatibilidad con GPU de consumo: no confirmada; probablemente limitada a modelos con 24 GB o más y con posibles restricciones por el códec en FP32 y los vectores de hablante.
- Opciones de despliegue: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; el diseño prioriza streaming incremental para reducir la latencia percibida, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (speech-to-speech multilingüe para lenguas indias) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El artefacto descargable es un bundle de solo pesos de componentes entrenados por separado; no es un modelo end-to-end y requiere montar el pipeline completo para funcionar.
- El sistema alojado en producción (noviembre de 2026) usa componentes distintos (Qwen3-ASR época 26, Sarvam 105B, VoxCPM2, 24 voces aprobadas y tres modos de entrega basados en referencia) que no se incluyen en la descarga v1; los resultados de evaluación de la model card corresponden a checkpoints concretos y no deben extrapolarse al stack alojado.
- Solo se incluyen dos vectores de hablante preextraídos; no hay clonación arbitraria de voces nuevas en este paquete.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso.
- Longitud de contexto no especificada, lo que impide planificar conversaciones de contexto muy largo.
- No se detallan datos de entrenamiento, composición del dataset ni procesos de alineación (RLHF/DPO), lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente al componente de generación de respuesta (Gemma 4 E4B) y de errores de transcripción en el ASR en entornos ruidosos o con acentos no representados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los componentes base (Qwen3-ASR, Gemma 4, Qwen3-TTS, wav2vec2 XLS-R, XLM-R) antes de desplegar en producción.
- La información sobre latencia, throughput y requisitos de VRAM es insuficiente para garantizar un dimensionamiento de producción.

## Enlaces

- Hugging Face: https://huggingface.co/VectorNotion/swarit-indic-talk
- Sitio del proyecto: https://swarit.ai/
- Pesos: https://huggingface.co/VectorNotion/swarit-indic-talk/blob/main/swarit-indic-talk-v1.safetensors
- Manifiesto de la release: https://huggingface.co/VectorNotion/swarit-indic-talk/blob/main/manifest.json
- Demo de vídeo: https://huggingface.co/VectorNotion/swarit-indic-talk/resolve/main/media/swarit-appointment-demo.mp4
- Demo de audio: https://huggingface.co/VectorNotion/swarit-indic-talk/resolve/main/media/swarit-appointment-demo.m4a
