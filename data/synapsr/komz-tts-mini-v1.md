# Synapsr/komz-tts-mini-v1

## Resumen

Komz-TTS Mini v0.1 es un modelo de síntesis de voz neuronal (text-to-speech) con clonación de voz zero-shot, desarrollado por Synapsr y especializado exclusivamente en bretón (`br`). Se trata de un destilado del modelo profesor de 24 capas de Synapsr (316M parámetros) hacia un estudiante de 6 capas y ~100M parámetros, con la guía libre de clasificador (CFG 2.0) integrada en una única pasada de inferencia (`cfg=1.0`). Deriva de la arquitectura `kyutai/pocket-tts`, que combina un FlowLM de 6 capas con un códec Mimi de 24 kHz.

Su relevancia radica en que ofrece síntesis de voz en tiempo real sobre CPU pura (RTF 0.465, 2,15× tiempo real con 4 hilos) y en un único archivo safetensors de 418 MB, lo que lo hace apto para dispositivos edge y móviles. Incluye clonación de voz zero-shot a partir de una muestra de 3-5 segundos, con una similitud de hablante (SECS) de 0,802 sobre voz de estudio no vista durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: FlowLM de 6 capas + VAE Mimi 24 kHz |
| Parámetros totales | ~100M (109.502.146 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | bretón (`br`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (archivo único `model.safetensors`, 418 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de `kyutai/pocket-tts`: un FlowLM de 6 capas que actúa como modelo de lenguaje de flujo y un códec de audio Mimi a 24 kHz con encoder y decoder continuos de 32 dimensiones. El estudiante de 6 capas se destiló desde un profesor bretón de 24 capas (316M parámetros, 1,3 GB), integrando la guía libre de clasificador (`cfg=2.0` en el profesor) en una inferencia de una sola pasada con `cfg=1.0`. El tokenizador es un Unigram nativo de bretón con 4.000 tokens y una cobertura de caracteres del 99,991%.

El corpus de entrenamiento es un conjunto multi-dialecto de bretón a 24 kHz de estudio y habla, con 63,0 horas y 16.008 pistas multi-frase alineadas por palabra, repartidas en 222 clústeres de hablantes. El pipeline de preparación alineó a nivel de palabra 32.689 clips de bretón con `Synapsr/komz-pro-v3` y los empaquetó en pistas de estudio del mismo hablante (63,03 h, 14,2 s de media). La guía de clasificador integrada es la innovación técnica destacada, junto con la inferencia en una sola pasada que permite ejecución en CPU.

## Capacidades

- Síntesis de voz neuronal en bretón a 24 kHz con salida limpia de estudio (DNSMOS P.835 OVRL 3,27 / BAK 4,08).
- Clonación de voz zero-shot a partir de un prompt de hablante de 3-5 segundos (SECS 0,802 sobre voz no vista).
- Inferencia en tiempo real sobre CPU pura (2,15× tiempo real con 4 hilos, RTF 0,465) y 96× tiempo real en GPU RTX 5080.
- Ejecución en dispositivos edge y móviles gracias al tamaño compacto (418 MB en un único safetensors).
- Estabilidad de ritmo y fin de frase documentada como 100% limpia en EOS.
- Cobertura de dialectos KLTG, mutaciones iniciales, prosodia, números en base 20 y trampas fonéticas del bretón (`c'h`, nasales).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura de noticias en bretón: el modelo sintetiza titulares y artículos con prosodia estable (WER 7,2% en la categoría de noticias estándar), adecuado para medios digitales y boletines en lengua bretona.
- Accesibilidad y lectura de pantalla en dispositivos móviles: al ejecutarse a más de 2× tiempo real en CPU, puede integrarse en aplicaciones móviles que lean texto en bretón sin depender de la nube.
- Clonación de voz para doblaje y locución: con una muestra de 3-5 segundos de un hablante, genera nueva locución con similitud SECS de 0,802, útil para audiolibros y contenidos bajo licencia CC-BY-4.0.
- Asistentes de voz en kioscos o dispositivos empotrados: el tamaño de 418 MB y la inferencia en CPU permiten desplegar TTS local en hardware sin GPU.
- Educación lingüística: generación de material de escucha para aprendizaje del bretón, incluyendo variantes dialectales KLTG y ejercicios con números en base 20.
- Prototipado de interfaces conversacionales en bretón: base para pipelines de diálogo donde se necesite respuesta hablada de baja latencia en entornos sin GPU.
- Evaluación y benchmarking de TTS en lenguas minoritarias: el modelo y su suite de evaluación (Komz Voice Breton Gold Suite v1) sirven como referencia reproducible para comparar sistemas en bretón.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la suite Komz Voice Breton Gold v1 (60 frases, voz de estudio no vista):

| Modelo | Parámetros / Tamaño | Velocidad | Composite | WER | CER | SECS | DNSMOS OVRL / BAK |
|---|---|---|---|---|---|---|---|
| Profesor bretón 24 capas (`cfg=2.0`) | 316M / 1,3 GB | 35× RT (GPU) | 81,5 / 100 | 11,80% | 5,15% | 0,797 | 3,24 / 4,05 |
| Komz-TTS Mini v0.1 (estudiante 6L, `cfg=1.0`) | 100M / 418 MB | 2,15× RT en 4 hilos CPU (RTF 0,465) · 96× GPU | 81,8 / 100 | 12,16% | 5,49% | 0,802 | 3,27 / 4,08 |

Desglose por categoría lingüística (10 frases cada una):

| Categoría | WER profesor 24L | WER Komz-TTS Mini | CER | DNSMOS OVRL |
|---|---|---|---|---|
| Noticias estándar | 8,3% | 7,2% | 2,4% | 3,23 |
| Dialectos KLTG | 10,3% | 9,0% | 4,0% | 3,28 |
| Prosodia y diálogo | 12,2% | 12,7% | 5,9% | 3,32 |
| Mutaciones iniciales | 9,1% | 11,6% | 4,0% | 3,29 |
| Trampas fonéticas (`c'h`, nasales) | 15,7% | 14,7% | 4,5% | 3,25 |
| Números base 20 y unidades | 15,2% | 17,8% | 12,2% | 3,26 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 418 MB, por lo que la huella en memoria es reducida y el modelo está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: el autor reporta 96× tiempo real en una RTX 5080; no se documentan requisitos mínimos de GPU.
- Cabe en GPU consumer: sí, por el tamaño de 418 MB es compatible con cualquier GPU consumer; también funciona en CPU pura (2,15× tiempo real con 4 hilos).
- Opciones de despliegue: librería `pocket-tts` (con `soundfile` y `huggingface_hub` para descarga); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: RTF 0,465 en CPU con 4 hilos (2,15× tiempo real); 96× tiempo real en RTX 5080.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en bretón | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz-TTS Mini v0.1 | ~100M | no disponible | Composite 81,8; WER 12,16%; SECS 0,802 | CC-BY-4.0 | Hugging Face (`Synapsr/komz-tts-mini-v1`) |
| Profesor bretón 24 capas de Synapsr | 316M | no disponible | Composite 81,5; WER 11,80%; SECS 0,797 | no disponible | referenciado por el autor |
| `kyutai/pocket-tts` (modelo base) | no disponible | no disponible | no disponible en bretón | no disponible | Hugging Face |

No se dispone de datos de otros sistemas TTS en bretón en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en bretón (`br`); no se documenta soporte para otros idiomas.
- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tomarse como indicativos.
- El WER sube en números en base 20 (17,8%) y en prosodia y diálogo (12,7%), lo que indica debilidades en esas categorías.
- Riesgo de alucinación o errores de pronunciación en trampas fonéticas (`c'h`, nasales) y mutaciones iniciales, con WER de 14,7% y 11,6% respectivamente.
- La licencia CC-BY-4.0 exige atribución; es compatible con uso comercial siempre que se cumplan sus condiciones.
- No se documentan sesgos conocidos ni restricciones adicionales de uso.
- El modelo deriva de `kyutai/pocket-tts`; conviene revisar la licencia y condiciones del modelo base antes de producción.
- Las demos públicas usan voces sintéticas anonimizadas; la clonación de voces reales requiere consentimiento del hablante.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-tts-mini-v1
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Librería `pocket-tts`: no disponible como enlace directo en la información proporcionada
- Demos de audio: rutas relativas en el repositorio (`demos/01_mini_standard_news.wav` a `demos/06_mini_prosody_dialogue.wav`)
- Paper, blog o repositorio adicionales: no disponible en la información proporcionada
