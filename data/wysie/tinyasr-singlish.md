# wysie/tinyasr-singlish

## Resumen

TinyASR Singlish es un fine-tune experimental del modelo de reconocimiento automático del habla TelegramMessenger/TinyASR, publicado por el usuario wysie, especializado en la transcripción offline de inglés de Singapur y Singlish en alfabeto latino. Parte del paquete `en-ru-uk` en su modo inglés y ajusta el reconocimiento sobre conversaciones del corpus MERaLiON Multitask National Speech Corpus v1 (MNSC), mejorando de forma medible un modelo ya optimizado para ejecución en dispositivo.

La contribución principal es un paquete comprimido de 33,4 MB (38,3 MB desempaquetado) en cuantización INT4 que reduce la tasa de error de palabras (WER) del 44,84 % al 34,79 % sobre las 1.000 muestras del conjunto de test oficial de MNSC Part 3, una mejora absoluta de 10,05 puntos porcentuales (22,4 % de reducción relativa). El modelo actualiza aproximadamente 63 millones de parámetros del reconocedor sobre la arquitectura Zipformer heredada y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial.

Su relevancia inmediata es práctica: los modelos ASR de esta familia están diseñados para inferencia local sin GPU (en un Apple M4 Max con cuatro hilos de CPU promedia unas 84 veces el tiempo real), y este ajuste demuestra que con un presupuesto de entrenamiento modesto (25 horas de audio en la última etapa) se obtienen mejoras sustanciales en una variedad dialectal concreta del inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (red de reconocimiento de TinyASR) |
| Parametros totales | no disponible (el fine-tune actualiza ~63 millones de parametros de la red de reconocimiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (decodificador de archivo completo con VAD, sin ventana fija documentada) |
| Tipos de cuantizacion | INT4 (paquete comprimido de 33,4 MB) y FP32 (checkpoint de entrenamiento) |
| Idiomas soportados | Ingles de Singapur y Singlish (ingles; modo `en` del paquete `en-ru-uk`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint FP32), paquete nativo `.tzf.gz` para TinyASR (INT4) |
| Tamano del repositorio | 0,3 GB |
| Libreria | tinyasr |
| Pipeline | automatic-speech-recognition |
| Modelo base | TelegramMessenger/TinyASR |
| Dataset de fine-tune | MERaLiON/Multitask-National-Speech-Corpus-v1 (Partes 2-6) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Zipformer del paquete `en-ru-uk` de TinyASR, orientada a inferencia en dispositivo con presupuesto de memoria muy reducido. El reconocedor se entrena en formato nativo de TinyASR (checkpoint en safetensors que requiere su código de entrenamiento) y se exporta a un paquete `.tzf` en INT4 que consumen la API C del runtime. No es cargable directamente con un pipeline de Transformers: hay que usar el runtime TinyASR o compilarlo desde el repositorio de dkaraush.

El ajuste se hizo en varias ejecuciones (Runs). Las fases iniciales adaptaron capas seleccionadas a conversaciones de MNSC Part 3; la ejecución Run 7, del paso 1.000, partió de Run 3 y actualizó aproximadamente 63 millones de parámetros del reconocedor usando PyTorch sobre MPS en Apple Silicon. La etapa final cubrió 4.000 ejemplos (unas 25 horas) mezclados de las Partes 2 a 6, con un 60 % de conversaciones. Se usó el optimizador Adam con cuatro ejemplos por actualización, 300 pasos de warm-up, tasas de aprendizaje máximas entre 5e-8 y 1,5e-7, enmascaramiento de características y simulación de ruido y reflexiones. La validación empleó 800 clips cada 100 pasos, con una puntuación de selección ponderada: Part 3 al 50 %, Part 2 al 20 %, Part 4 al 15 % y Partes 5 y 6 al 7,5 % cada una. No se documentan etapas de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en inglés de Singapur y Singlish, normalizada en alfabeto latino.
- Detección de actividad de voz (VAD) mediante Silero VAD, usada en el pipeline de ejemplo para segmentar audio.
- Decodificación por haces (beam search) con ancho configurable (el ejemplo usa beam width 4).
- Inferencia completamente offline en CPU tras la configuración inicial.
- Ejecución con cuantización INT4 (paquete de 33,4 MB) o FP32 (checkpoint de entrenamiento).
- Procesamiento de archivos completos mediante decodificador de contexto completo.
- Sin soporte de tool calling, agentes, visión ni audio multimodal (tarea puramente ASR).

## Casos de uso

- Transcripción offline de reuniones en Singapur: el modelo procesa grabaciones completas sin conexión con un uso de memoria inferior a 40 MB, adecuado para entornos con requisitos de privacidad o sin internet.
- Subtitulado de contenido local: transcripción de vídeos y podcasts con acento singapurense y mezcla de malayo, mandarín o tamiles en Singlish, donde los modelos ASR convencionales tienen un WER muy alto (44,84 % de partida en el modelo base).
- Aplicaciones móviles de dictado: gracias a su arquitectura Zipformer y al paquete INT4 de 33,4 MB, cabe en dispositivos de gama media y puede integrarse mediante la API C de TinyASR.
- Sistemas de atención al cliente basados en voz para el mercado singapurense: la mejora de WER de más de 10 puntos reduce la tasa de transcripciones fallidas en grabaciones conversacionales.
- Investigación lingüística sobre Singlish: el checkpoint FP32 permite seguir ajustando variedades dialectales sin partir de cero, y el repositorio publica `metrics.json` con conteos agregados para reproducir análisis.
- Generación de datasets etiquetados a escala: el rendimiento estimado de 84 veces el tiempo real en CPU permite transcribir grandes volúmenes de audio para entrenar o evaluar otros modelos.
- Prototipado en aplicaciones de accesibilidad: transcripción de voz en tiempo cuasi-real para personas sordas en contextos donde predomina el Singlish.

## Benchmarks y rendimiento

| Conjunto de evaluación | Clips | Stock INT4 | Singlish INT4 | Singlish FP32 |
|---|---:|---:|---:|---:|
| MNSC Part 3 test oficial | 1.000 | 44,84 % | 34,79 % | 35,18 % |
| MNSC Part 3 conversaciones reservadas | 532 | — | 32,97 % | 33,65 % |
| SASRBench muestra | 256 | — | 27,59 % | 26,38 % |
| SASRBench subconjunto filtrado | 184 | — | 28,98 % | 27,93 % |

En el test oficial (7,70 horas, 74.450 palabras de referencia), los errores de palabra bajaron de 33.383 a 25.901, un 22,4 % de reducción relativa. La mejora absoluta de 10,05 puntos porcentuales tiene un intervalo bootstrap pareado del 95 % de 9,46 a 10,63 puntos sobre 10.000 remuestreos. El ajuste mejoró 860 clips, empató en 45 y empeoró en 95. El ahorro procede de menos palabras omitidas, pero aumentaron las inserciones y sustituciones.

## Requisitos de hardware

- VRAM o memoria: paquete INT4 de 33,4 MB (38,3 MB desempaquetado); checkpoint FP32 de tamaño no disponible individualmente, cabe en CPU sin GPU.
- GPU recomendadas: no requiere GPU; el benchmark oficial se realizó en CPU de Apple M4 Max con cuatro hilos.
- Compatibilidad con GPU de consumo: sí, funciona en CPU; también puede ejecutarse en GPU de consumo, aunque no hay métricas de GPU publicadas.
- Opciones de despliegue: runtime de TinyASR compilado con Cargo con la característica `c-api` (compilación estática de `libtinyasr.a` convertida a `libtinyasr.dylib` en macOS), versión de Rust 1.101.0 referenciada en el benchmark, y el script `transcribe.py` incluido en el repositorio.
- Latencia y throughput: aproximadamente 84 veces el tiempo real en Apple M4 Max con cuatro hilos de CPU, excluyendo carga del modelo y lecturas de disco, sobre 32 clips. La latencia en vivo no se midió.
- El ejemplo está orientado a macOS con Apple Silicon y requiere Git, curl, Python 3.10+, Xcode Command Line Tools y Rust con Cargo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (MNSC Part 3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Singlish (wysie) | no disponible (~63 M actualizados en fine-tune) | no disponible | 34,79 % (INT4) | Apache-2.0 | Hugging Face |
| TelegramMessenger/TinyASR (en-ru-uk, stock) | no disponible | no disponible | 44,84 % (INT4) | no disponible en la informacion proporcionada | Hugging Face |
| Whisper de OpenAI | no comparable (no hay resultados en MNSC Part 3) | no comparable | no disponible | no disponible en la informacion proporcionada | no disponible |

No se han publicado comparativas con modelos como Whisper, Wav2Vec2 o modelos específicos de Singlish en la documentación del repositorio.

## Limitaciones y advertencias

- El propio autor recomienda revisar las transcripciones antes de depender de ellas: las inserciones y sustituciones aumentaron respecto al modelo base.
- El test oficial de MNSC se ha usado en múltiples experimentos de entrenamiento, por lo que se recomienda una evaluación fresca antes de declarar rendimientos en producción.
- La mejora se centra en el modo inglés del paquete `en-ru-uk`; no se documentan resultados para ruso ni ucraniano en este fine-tune.
- No hay garantía de independencia de hablantes ni en el split oficial ni en el subconjunto filtrado de SASRBench.
- La reproducción exacta depende del toolchain y del hardware: se observó que una compilación `cdylib` directa con Cargo producía textos distintos, mientras que la compilación estática del repositorio reprodujo 20 de 20 transcripciones del test.
- El checkpoint FP32 no funciona con pipelines de Transformers estándar; requiere el código de entrenamiento de TinyASR.
- No se documenta sesgo de género, etnia ni edad; no disponible.
- El modelo solo cubre inglés de Singapur y Singlish; no es multilingüe en sentido amplio.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base TelegramMessenger/TinyASR tiene una licencia no documentada en la información proporcionada, lo que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/wysie/tinyasr-singlish
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint FP32 upstream: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/checkpoints/float32/en-ru-uk
- Código de entrenamiento upstream: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/train
- Dataset MERaLiON/Multitask-National-Speech-Corpus-v1: https://huggingface.co/datasets/MERaLiON/Multitask-National-Speech-Corpus-v1
- Dataset SASRBench-v1: https://huggingface.co/datasets/mjwong/SASRBench-v1
- Runtime TinyASR (dkaraush): https://github.com/dkaraush/tinyasr
- Paper: https://arxiv.org/abs/2501.01034
