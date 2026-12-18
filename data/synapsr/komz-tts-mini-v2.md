# Synapsr/komz-tts-mini-v2

## Resumen

Komz-TTS Mini v0.2 es un modelo de síntesis de voz (text-to-speech) en bretón desarrollado por Synapsr, destilado del modelo base `kyutai/pocket-tts`. Se trata de un modelo especializado en un único idioma (bretón, código `br`) con capacidad de clonación de voz zero-shot a partir de una muestra de audio de 3 a 5 segundos. Con aproximadamente 100 millones de parámetros y un único archivo de pesos de 418 MB, está diseñado para inferencia en tiempo real sobre CPU y dispositivos edge, sin necesidad de GPU.

El modelo emplea una arquitectura Pocket TTS de 6 capas FlowLM combinada con un VAE Mimi de 24 kHz, y se distribuye como destilación de un modelo profesor bretón de 24 capas y 316 millones de parámetros. La destilación integra la guía de clasificador libre (CFG 2.0) en una única pasada con `cfg=1.0`, lo que reduce el coste computacional sin degradar la calidad. Su relevancia radica en cubrir un idioma de bajos recursos como el bretón con un modelo compacto, ejecutable en hardware modesto y con licencia CC-BY-4.0 que permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS: FlowLM de 6 capas + VAE Mimi de 24 kHz (encoder y decoder continuos de 32 dimensiones) |
| Parámetros totales | 109.502.146 (aproximadamente 100M según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el autor no documenta cuantizaciones alternativas) |
| Idiomas soportados | Bretón (`br`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (archivo único `model.safetensors` de 418 MB) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño Pocket TTS de Kyutai: un FlowLM de 6 capas que modela la secuencia latente y un VAE Mimi de 24 kHz con encoder y decoder continuos de 32 dimensiones que convierte entre audio y representaciones latentes. El modelo es un estudiante destilado de un profesor bretón de 24 capas y 316 millones de parámetros, y la destilación incorpora el CFG 2.0 del profesor dentro de una inferencia de una sola pasada con `cfg=1.0`. El tokenizador es un Unigram nativo de bretón con 4.000 tokens y una cobertura de caracteres del 99,99%.

El corpus de entrenamiento es Emilia-Breizh v2, con 118,30 horas de audio bretón único a 24 kHz procedente de 372 voces verificadas con WeSpeaker, incluyendo 47,29 horas de habla de calidad de estudio (denominada Diamond) y cobertura de todos los dialectos KLTG. El pipeline de preparación incluyó alineamiento a nivel de palabra de 48.566 clips bretones (99,91% de éxito) con `Synapsr/komz-pro-v3`, empaquetados en 28.699 pistas de estudio multi-frase del mismo hablante (117,0 horas, 14,68 segundos de media). No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en bretón a 24 kHz con salida limpia de estudio.
- Clonación de voz zero-shot a partir de un prompt de 3 a 5 segundos de un hablante bretón.
- Inferencia en tiempo real sobre CPU pura: 4,41× tiempo real con 4 hilos de CPU (RTF 0,227) y aproximadamente 100× tiempo real en GPU de consumo.
- Estabilidad de fin de frase (EOS) del 100% según el autor.
- Normalización de texto bretón para TTS mediante el módulo `breton_tts_norm` incluido en el repositorio.
- Cobertura de dialectos KLTG y de fenómenos lingüísticos bretones como mutaciones iniciales, números en base 20 y trampas fonéticas (`c'h`, nasales).
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada más allá del prompt de voz para clonación.

## Casos de uso

- Lectura de noticias y boletines en bretón: el modelo sintetiza texto periodístico con una WER del 6,1% en la categoría de noticias estándar del benchmark del autor, adecuado para medios digitales o radios comunitarias que publiquen contenido en bretón.
- Audiolibros y narración de contenidos educativos: con clonación zero-shot se puede mantener una voz consistente a lo largo de capítulos usando un prompt de 3 a 5 segundos del narrador, y la salida a 24 kHz con DNSMOS OVRL de 3,26 es apta para escucha en auriculares.
- Asistentes de voz en dispositivos edge: al ejecutarse a 4,41× tiempo real en 4 hilos de CPU sin GPU, puede integrarse en Raspberry Pi, móviles o sistemas empotrados para interfaces habladas en bretón.
- Accesibilidad y lectura de pantalla: síntesis en tiempo real en CPU permite convertir texto de aplicaciones o documentos en voz para usuarios con discapacidad visual que usen bretón.
- Doblaje y locución de bajo coste: la clonación zero-shot con SECS de 0,805 sobre voz no vista permite generar locuciones con una voz de referencia concreta para vídeos, promociones o materiales divulgativos.
- Aprendizaje de idiomas: generación de ejercicios de pronunciación y dictados en bretón con distintos dialectos KLTG, aprovechando la cobertura dialectal del corpus de entrenamiento.
- Prototipado de interfaces conversacionales: al ser un archivo único de 418 MB y cargarse con la librería `pocket-tts`, permite iterar rápidamente en demos y pruebas de concepto de asistentes en bretón.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark Komz Voice Breton Gold Suite v1 (60 frases, voz de estudio no vista). Los valores están marcados como no verificados (`verified: false`).

| Métrica | Valor |
|---|---|
| Komz Voice Composite Score (6L 100M, cfg=1.0) | 84,2 |
| Round-Trip WER | 9,94% |
| Round-Trip CER | 4,08% |
| Zero-Shot Speaker Similarity (WeSpeaker SECS) | 0,805 |
| Studio Audio Quality (DNSMOS P.835 OVRL) | 3,262 |
| Background Cleanliness (DNSMOS P.835 BAK) | 4,078 |

Comparación con el modelo profesor según la model card del autor:

| Modelo | Parámetros / Tamaño | Velocidad | Composite | WER | CER | SECS | DNSMOS OVRL / BAK |
|---|---|---|---|---|---|---|---|
| Profesor bretón 24 capas (cfg=2.0) | 316M / 1,3 GB | ~17–35× RT (GPU) | 83,5 / 100 | 10,04% | 3,92% | 0,798 | 3,24 / 4,05 |
| Komz-TTS Mini v0.2 (6L, cfg=1.0) | 100M / 418 MB | 4,41× RT en 4 hilos CPU (RTF 0,227); ~100× GPU | 84,2 / 100 | 9,94% | 4,08% | 0,805 | 3,26 / 4,08 |

Desglose por categoría lingüística (10 frases por categoría):

| Categoría | WER profesor 24L | WER Mini | CER | DNSMOS OVRL |
|---|---|---|---|---|
| Noticias estándar | 8,8% | 6,1% | 2,5% | 3,19 |
| Dialectos KLTG | 7,1% | 6,8% | 2,6% | 3,27 |
| Prosodia y diálogo | 9,8% | 7,1% | 3,3% | 3,34 |
| Mutaciones iniciales | 8,7% | 8,9% | 2,3% | 3,29 |
| Trampas fonéticas (`c'h`, nasales) | 12,2% | 16,4% | 5,8% | 3,19 |
| Números en base 20 y unidades | 13,7% | 14,4% | 8,0% | 3,29 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo pesa 418 MB en safetensors y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: cualquier GPU de consumo (el autor indica ~100× tiempo real en GPU de consumo, sin especificar modelo).
- Cabe en GPU de consumo: sí, con amplio margen; también en CPU y dispositivos edge.
- Opciones de despliegue: librería `pocket-tts` (con `soundfile` para escritura de WAV), ejecutable en CPU pura o GPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: RTF 0,227 (4,41× tiempo real) con 4 hilos de CPU; aproximadamente 100× tiempo real en GPU de consumo. El quickstart del autor indica más de 2× tiempo real en CPU con la configuración de ejemplo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz-TTS Mini v0.2 | ~100M (109,5M) | No disponible | Composite 84,2; WER 9,94%; SECS 0,805 | CC-BY-4.0 | Hugging Face (`Synapsr/komz-tts-mini-v2`) |
| Profesor bretón 24 capas (referencia del autor) | 316M | No disponible | Composite 83,5; WER 10,04%; SECS 0,798 | No disponible | No disponible |
| `kyutai/pocket-tts` (modelo base) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (`kyutai/pocket-tts`) |

No se dispone en la información proporcionada de otros modelos TTS en bretón comparables con datos de rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta bretón (`br`); no se documenta multilingüismo.
- Los resultados del benchmark están marcados como no verificados (`verified: false`) y proceden del propio autor.
- El rendimiento empeora en trampas fonéticas (`c'h`, nasales) con WER del 16,4% y en números en base 20 con WER del 14,4%, frente a valores por debajo del 9% en otras categorías.
- La clonación de voz zero-shot plantea riesgos de suplantación de identidad y uso indebido; el autor anonimiza las voces de las demos públicas, pero no se documentan salvaguardas técnicas en el modelo.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige mantener la atribución a Synapsr y al modelo base `kyutai/pocket-tts`; no se documentan restricciones adicionales.
- No se documenta la longitud máxima de texto por inferencia ni el comportamiento con entradas muy largas.
- El modelo se distribuye sin cuantizaciones alternativas documentadas; el despliegue depende de la librería `pocket-tts` y del módulo de normalización `breton_tts_norm` incluido en el repositorio.
- Al ser un modelo de síntesis de voz, no ofrece razonamiento, generación de código ni tool calling; no debe evaluarse fuera de su ámbito TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-tts-mini-v2
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio del modelo (demos de audio y quickstart): https://huggingface.co/Synapsr/komz-tts-mini-v2/tree/main
- Librería `pocket-tts`: no disponible como enlace directo en la información proporcionada (se instala con `pip install pocket-tts`)
