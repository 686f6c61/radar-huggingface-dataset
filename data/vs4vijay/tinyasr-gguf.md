# vs4vijay/TinyASR-GGUF

## Resumen

TinyASR-GGUF es una conversión no oficial a formato GGUF de los paquetes de reconocimiento automático del habla (ASR) de TinyASR, publicados originalmente por Telegram Messenger. Este repositorio cubre exclusivamente tres idiomas: coreano (`ko`), vietnamita (`vi`) y bengalí (`bn`), y emplea el codificador Zapformer del modelo base. El modelo resuelve la transcripción de audio a texto con puntuación, con un tamaño de pesos de aproximadamente 63,6 millones de parámetros y ficheros cuantizados de entre 43 y 46 MB.

Su relevancia radica en que permite ejecutar ASR de tres idiomas asiáticos en hardware muy modesto (incluso CPU) mediante audio.cpp, una alternativa ligera a whisper.cpp. No obstante, requiere aplicar un parche específico a audio.cpp en un commit concreto y no funciona en llama.cpp, whisper.cpp ni en audio.cpp sin modificar. Es una conversión no oficial, sin afiliación con Telegram, los autores de TinyASR ni audio.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transducer con codificador Zapformer |
| Parámetros totales | 63.656.866 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q4_0 y f32 (los pesos originales ya están cuantizados mayoritariamente a 4 bits) |
| Idiomas soportados | coreano (ko), vietnamita (vi), bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con audio.cpp con parche) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automático del habla de tipo transducer, con codificador Zapformer. Los pesos publicados originalmente por TinyASR ya estaban cuantizados, mayoritariamente a 4 bits, por lo que la versión `f32` de este repositorio contiene los mismos valores de peso y no recupera precisión perdida; solo sirve para verificar la implementación.

Cada fichero GGUF incluye además los pesos de Silero VAD, de modo que no se necesita ningún otro fichero de modelo para la detección de actividad vocal. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El modelo base es TelegramMessenger/TinyASR.

## Capacidades

- Transcripción de audio a texto con puntuación en coreano, vietnamita y bengalí.
- Detección de actividad vocal integrada mediante Silero VAD incluido en cada fichero GGUF.
- Decodificación con búsqueda por haz configurable (4 haces por defecto; `num_beams=1` para decodificación voraz).
- Generación opcional de marcas de tiempo por palabra (`return_timestamps=true`), aunque su precisión no ha sido medida.
- Ejecución en CPU y en Metal (Apple Silicon).
- No soporta tool calling, agentes, visión ni audio de entrada más allá de la propia tarea ASR.

## Casos de uso

- Transcripción de notas de voz en aplicaciones de mensajería para usuarios de coreano, vietnamita o bengalí: el modelo transcribe grabaciones con puntuación y su pequeño tamaño (43-46 MB en q4_0) permite ejecutarlo localmente en dispositivos con recursos limitados.
- Subtitulado y actas de reuniones en vietnamita: con 7,11 % de WER en FLEURS, ofrece una precisión razonable para actas internas o borradores de subtítulos que luego se revisan.
- Procesamiento por lotes de grabaciones en servidores sin GPU: la ejecución en CPU con 4 hilos y el tamaño reducido hacen viable transcribir cientos de minutos de audio sin acelerador dedicado.
- Integración en aplicaciones de escritorio en macOS con Apple Silicon: el backend Metal permite acelerar la transcripción en equipos de consumo (medido en un Apple M5 Max).
- Análisis de contenido de audio en bengalí para moderación o búsqueda: la inclusión de VAD y marcas de tiempo por palabra facilita segmentar y localizar fragmentos.
- Investigación y desarrollo de pipelines ASR ligeros: al ser un formato GGUF de 43-46 MB con checksums SHA256, sirve como referencia reproducible para comparar implementaciones de decodificación transducer.

## Benchmarks y rendimiento

Resultados de tasa de error (WER / CER, en %, menor es mejor) sobre los conjuntos de test de FLEURS, primera grabación de cada frase, con normalización NFKC, minúsculas y sustitución de puntuación y símbolos por espacios; CER ignora espacios. Decodificación con 4 haces.

| Error, % (WER / CER) | Coreano | Vietnamita | Bengalí |
|---|---:|---:|---:|
| Grabaciones (tiempo total) | 270 (57,5 min) | 347 (74,6 min) | 349 (80,2 min) |
| TinyASR original | 13,21 / 5,99 | 7,11 / 4,83 | 14,23 / 4,92 |
| `q4_0`, CPU | 13,48 / 6,15 | 7,11 / 4,73 | 13,82 / 4,23 |
| `q4_0`, Metal | 13,41 / 6,08 | 7,12 / 4,75 | 13,86 / 4,23 |
| `f32`, CPU | 13,36 / 6,08 | 7,20 / 4,77 | 13,79 / 4,19 |

Diferencias respecto al original en puntos porcentuales (intervalo de confianza del 95 %, bootstrap pareado con 10.000 muestras):

| | Coreano | Vietnamita | Bengalí |
|---|---:|---:|---:|
| `q4_0` CPU, WER | +0,27 [-0,24, +0,80] | +0,01 [-0,25, +0,27] | -0,41 [-1,24, +0,25] |
| `q4_0` CPU, CER | +0,16 [-0,02, +0,38] | -0,09 [-0,32, +0,10] | -0,69 [-1,79, +0,10] |
| `q4_0` Metal, WER | +0,20 [-0,25, +0,69] | +0,02 [-0,26, +0,29] | -0,36 [-1,16, +0,27] |
| `q4_0` Metal, CER | +0,09 [-0,07, +0,28] | -0,08 [-0,29, +0,11] | -0,69 [-1,79, +0,09] |

Todos los intervalos incluyen el cero, por lo que no se observa una diferencia clara frente al original; no se demuestra equivalencia. No se recomienda comparar estas cifras con resultados que usen otra normalización, incluido el benchmark de TinyASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los ficheros `q4_0` ocupan entre 43,4 y 45,7 MB y los `f32` entre 254,7 y 263,2 MB, por lo que caben en cualquier GPU de consumo.
- GPU recomendadas: no se listan modelos concretos; las mediciones se realizaron en un Apple M5 Max con 64 GB de memoria y macOS 27.3 usando el backend Metal.
- Cabe en GPU de consumo: sí, con total holgura (tamaños de decenas o centenas de MB).
- Opciones de despliegue: exclusivamente audio.cpp en el commit `b0d6e74d` con el parche `source/tinyasr-zapformer.patch`, compilando con `-DAUDIOCPP_MODEL_SET=custom -DAUDIOCPP_MODELS=tinyasr`. No funciona en llama.cpp, whisper.cpp ni audio.cpp sin el parche. Backends: CPU (con `--threads`) y Metal.
- Latencia y throughput: no disponibles en la información proporcionada (la tabla de velocidad y memoria aparece cortada en la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-GGUF (este) | 63,6 M | ko, vi, bn | no disponible | Apache 2.0 | GGUF, audio.cpp con parche |
| amx-community/TinyASR-GGUF | no disponible | 12 idiomas con Zipformer2 (en, es, fr, de, ru, hi, ar, zh, etc.) | no disponible | no disponible | GGUF, audio.cpp |
| TelegramMessenger/TinyASR (original) | 63,6 M | ko, vi, bn y otros packs | no disponible | no disponible | Pesos originales |
| whisper.cpp | no disponible | multilingüe | no disponible | MIT (whisper.cpp) | GGUF-like, ampliamente soportado |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Telegram, los autores de TinyASR ni audio.cpp.
- Requiere un parche específico sobre audio.cpp en el commit `b0d6e74d`; no funciona en llama.cpp, whisper.cpp ni audio.cpp sin modificar.
- Solo cubre tres idiomas (ko, vi, bn); para inglés, español, francés, alemán, ruso, hindi, árabe y chino hay que acudir a amx-community/TinyASR-GGUF.
- La versión `f32` no mejora la precisión, ya que los pesos originales ya estaban cuantizados; es más grande y lenta.
- La precisión de las marcas de tiempo por palabra no ha sido medida.
- En coreano, la normalización que distingue dígitos de números escritos con letras eleva la tasa de error; no comparar con otras normalizaciones.
- Los tests de diferencia frente al original no prueban equivalencia estadística, solo ausencia de diferencia clara.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y el parche de audio.cpp deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vs4vijay/TinyASR-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio alternativo con 12 idiomas: https://huggingface.co/amx-community/TinyASR-GGUF
- audio.cpp: https://github.com/0xShug0/audio.cpp
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Ficheros del repositorio: https://huggingface.co/vs4vijay/TinyASR-GGUF/tree/main
