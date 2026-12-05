# vezilka-ai/vezilka-moonshine-base-mk

## Resumen

vezilka-moonshine-base-mk es un modelo de reconocimiento automático del habla (ASR) especializado en macedonio, desarrollado por VEZILKA, la antena de la fábrica nacional de IA de Macedonia del Norte, liderada por la Facultad de Ciencias de la Computación e Ingeniería de la Universidad Ss. Cyril and Methodius de Skopje. El modelo se obtiene mediante ajuste fino completo de Moonshine Base sobre aproximadamente 3,02 millones de clips de audio macedonio por época.

La relevancia del modelo reside en su arquitectura: Moonshine procesa directamente la forma de onda a 16 kHz, de modo que su coste computacional crece con la duración real del audio en lugar de fijarse por ventanas de 30 segundos. Esto lo hace apto para inferencia en CPU y dispositivos de borde, algo poco habitual en modelos ASR multilingües de mayor tamaño.

Con 61,5 millones de parámetros almacenados en float32 y licencia Apache 2.0, el modelo cubre un hueco específico: transcripción de macedonio de alta calidad (WER del 9,20 % en el benchmark speaker-balanced) sin requisitos de GPU dedicada. Es un modelo de un solo idioma, orientado a producción ligera y a investigación sobre lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine Base (`MoonshineForConditionalGeneration`): transformer encoder-decoder sobre forma de onda cruda a 16 kHz, 8 capas de encoder y 8 de decoder, tamaño oculto 416 |
| Parametros totales | 61.513.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 segundos por clip; transcripción de hasta 192 tokens (decoder con 194 posiciones) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en float32 |
| Idiomas soportados | Macedonio (mk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder que opera sobre la forma de onda cruda a 16 kHz, sin extractor de características tipo mel ni ventanas fijas de 30 segundos. Cuenta con 8 capas de encoder y 8 de decoder con tamaño oculto de 416. Esta elección arquitectónica hace que el coste de inferencia escale con la duración del audio, lo que reduce la latencia en clips cortos y permite ejecución en CPU.

El entrenamiento consistió en un ajuste fino completo de todos los pesos de UsefulSensors/moonshine-base (revisión `7a73d8d55ac0`) con el `Seq2SeqTrainer` de Hugging Face Transformers. Se programaron 3 épocas (284.226 pasos de optimizador) y se publica el checkpoint del paso 244.000 (época 2,58). Hiperparámetros principales: AdamW con β₁ = 0,9, β₂ = 0,999, ε = 1e-8, weight decay 0,01, clipping de gradiente con norma máxima 1,0, learning rate pico de 5e-4 con warmup lineal del 1 % de los pasos (2.843) y decaimiento coseno hasta cero, precisión mixta bfloat16, batch de 32 clips en una sola GPU sin acumulación de gradiente, clips de hasta 30 segundos y transcripciones de hasta 192 tokens.

Los datos de entrenamiento suman unos 3,02 millones de clips por época, mayoritariamente procedentes de la plataforma Vezilka-ASRI: 1.018.523 clips (1.936,8 horas) de grabaciones de la FINKI, 1.296.661 clips (1.881,3 horas) de sesiones parlamentarias, 691.550 clips (1.163,1 horas) de audiolibros de la Unión Nacional de Ciegos y 3.157 clips (10,0 horas) de donaciones en doniraj.vezilka.ai, además de 5.205 clips (6,5 horas) de Mozilla Common Voice, 1.853 clips (5,7 horas) de Google FLEURS y 1.274 clips (1,4 horas) de vocabulario técnico. Las transcripciones de Vezilka-ASRI son automáticas y no fueron revisadas manualmente. No se emplearon corpus dialectales regionales.

## Capacidades

- Transcripción de voz a texto en macedonio a partir de audio a 16 kHz.
- Procesamiento de forma de onda cruda, sin extracción de características mel previa.
- Manejo de clips de hasta 30 segundos con coste proporcional a la duración real del audio.
- Transcripciones de hasta 192 tokens por clip.
- Inferencia viable en CPU y dispositivos de borde gracias a su tamaño reducido (61,5 M de parámetros).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento extendido.
- Cobertura monolingüe: únicamente macedonio.

## Casos de uso

- Transcripción de clases y material docente: el modelo se entrenó con grabaciones de la FINKI y puede transcribir clases y consultas de hasta 30 segundos por segmento, integrándose en un pipeline que corte el audio en fronteras de silencio.
- Subtitulado de sesiones parlamentarias: dado el volumen de datos de la Asamblea de Macedonia del Norte en el entrenamiento, es adecuado para generar actas y subtítulos de plenos con un WER en torno al 10 % sobre el benchmark completo.
- Accesibilidad de audiolibros: conversión de audiolibros en texto para personas con discapacidad auditiva, aprovechando que el corpus de la Unión Nacional de Ciegos forma parte del entrenamiento.
- Dictado y notas de voz en aplicaciones móviles: al ejecutarse en CPU sin GPU dedicada, puede desplegarse en el dispositivo para transcribir notas cortas en macedonio sin enviar audio a la nube.
- Investigación lingüística sobre macedonio: generación de transcripciones a escala para análisis de corpus, con la advertencia de que las transcripciones automáticas pueden contener errores que conviene revisar.
- Transcripción de vocabulario técnico: el corpus incluye 1.274 clips con terminología especializada, lo que ayuda en entornos académicos y técnicos.
- Archivado y búsqueda de audio: indexación de grabaciones largas segmentadas previamente, con coste de inferencia proporcional a la duración de cada segmento.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Vezilka FINKI Lecture ASR Benchmark (full) | WER | 10,21 % |
| Vezilka FINKI Lecture ASR Benchmark (full) | CER | 3,94 % |
| Vezilka FINKI Lecture ASR Benchmark (speaker-balanced) | WER | 9,20 % |
| Vezilka FINKI Lecture ASR Benchmark (speaker-balanced) | CER | 3,48 % |

No se han publicado resultados de benchmarks adicionales (p. ej. FLEURS o Common Voice) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 61,5 M de parámetros en float32, los pesos ocupan aproximadamente 246 MB; en float16 unos 123 MB. La memoria total depende de la longitud del audio y del batch.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1650 o superiores, con margen amplio.
- Inferencia en CPU viable por diseño de la arquitectura (coste proporcional a la duración del audio).
- Opciones de despliegue: transformers (librería nativa), vLLM y TGI no están confirmados para esta arquitectura; llama.cpp y Ollama no soportan Moonshine de forma estándar. La opción documentada es transformers con `MoonshineForConditionalGeneration`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER macedonio |
|---|---|---|---|---|---|
| vezilka-moonshine-base-mk | 61,5 M | 30 s por clip, coste proporcional | Macedonio | Apache 2.0 | 9,20-10,21 % (benchmark propio) |
| UsefulSensors/moonshine-base | ~61 M | 30 s por clip, coste proporcional | Ingles | MIT (no confirmado en la informacion) | No disponible |
| Whisper small | 244 M | Ventanas fijas de 30 s | Multilingue (incluye macedonio) | MIT | No disponible |
| Whisper large-v3 | 1.550 M | Ventanas fijas de 30 s | Multilingue | MIT | No disponible |

No se dispone de resultados comparativos de WER en macedonio para los modelos alternativos en la informacion proporcionada. La ventaja principal de vezilka-moonshine-base-mk frente a Whisper es su tamaño (4 veces menor que Whisper small) y su coste de inferencia proporcional a la duración del audio.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe macedonio; no soporta otros idiomas ni code-switching.
- Las transcripciones de entrenamiento de Vezilka-ASRI son automáticas y no fueron revisadas manualmente, por lo que los errores del transcriptor original pueden haberse propagado al modelo.
- No se utilizaron corpus dialectales regionales: el rendimiento en variantes dialectales del macedonio puede degradarse.
- El benchmark de evaluación es propio del autor y los resultados no están verificados de forma independiente (`verified: false`).
- Los datos de entrenamiento contienen voces humanas (datos personales en el sentido biométrico), aunque no se usaron nombres, identificadores ni atributos demográficos.
- Riesgo de alucinación en audio con ruido, silencios largos o solapamiento de hablantes; conviene aplicar detección de actividad vocal y segmentación previa.
- Límite de 30 segundos por clip y 192 tokens de transcripción: audios más largos deben segmentarse.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir las licencias de los corpus subyacentes (CC0, CC BY 4.0) si redistribuye datos derivados.
- No apto para tareas distintas del ASR: no genera texto libre, no razona ni ejecuta herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vezilka-ai/vezilka-moonshine-base-mk
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base
- Dataset de entrenamiento: https://huggingface.co/datasets/vezilka-ai/macedonian-speech
- Plataforma de donaciones: https://doniraj.vezilka.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Mozilla Common Voice: https://commonvoice.mozilla.org
- Contacto del autor: contact@vezilka.ai
