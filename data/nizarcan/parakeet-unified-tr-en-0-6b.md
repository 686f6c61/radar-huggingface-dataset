# nizarcan/parakeet-unified-tr-en-0.6b

## Resumen

Parakeet Unified TR-EN 0.6B es un modelo de reconocimiento automático del habla (ASR) bilingüe turco-inglés desarrollado por el usuario nizarcan (Hugging Face: `nizarcan/parakeet-unified-tr-en-0.6b`), afinado a partir del modelo base `nvidia/parakeet-unified-en-0.6b` de NVIDIA. Está diseñado como un sistema "turkish-first" que transcribe dictado en turco e inglés dentro de un único modelo, sin necesidad de etiqueta de idioma ni conmutación explícita entre lenguas. El modelo tiene aproximadamente 618 millones de parámetros y una ventana de contexto de audio no especificada en la documentación disponible, aunque el entrenamiento utilizó configuraciones de streaming con 5,6 s de contexto izquierdo y fragmentos de 1,04 s o 0,56 s.

El modelo resuelve el problema de la transcripción bilingüe turco-inglés con puntuación y mayúsculas automáticas, funcionando tanto en modo offline como en streaming de baja latencia. Es relevante porque el turco ha estado históricamente menos cubierto en modelos ASR de código abierto, y esta variante ofrece un rendimiento competitivo frente a Whisper large-v3-turbo en Common Voice 22 turco (10,5 % WER offline frente a 12,5 %) con un modelo de 0,6B parámetros, mucho más ligero que las variantes grandes de Whisper. El modelo se distribuye en formato NeMo (.nemo) y GGUF cuantizado Q8_0 (731 MB) para ejecución en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) basada en NeMo |
| Parametros totales | 618.309.121 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con 5,6 s de contexto izquierdo y fragmentos de 1,04 s / 0,56 s en streaming) |
| Tipos de cuantizacion | Q8_0 (GGUF); precision completa en .nemo |
| Idiomas soportados | Turco (principal), inglés (secundario) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | .nemo (NeMo, precisión completa), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura RNNT (Transducer) implementada en NeMo, heredada de `nvidia/parakeet-unified-en-0.6b`. Se afinó con un tokenizador nuevo de 1.024 piezas y se entrenó durante 40.000 pasos en una sola RTX 3090, dedicando la mitad de los pasos a contexto completo y la otra mitad a contexto de streaming (5,6 s de contexto izquierdo, fragmentos de 1,04 s o 0,56 s). La entrada es audio mono a 16 kHz y la salida es texto con puntuación y mayúsculas sin etiqueta de idioma.

Los datos de entrenamiento suman 644 horas de audio: 593 h de YODAS turco (CC BY 3.0), 43 h de Common Voice 22 turco (CC0), 43 h de Common Voice inglés (CC0), 8 h de FLEURS turco (CC BY 4.0) y 7 h de FLEURS inglés (CC BY 4.0). Como las transcripciones de YODAS carecen mayoritariamente de puntuación, se transcribieron con Whisper large-v3-turbo y solo se conservaron las frases cuyas palabras coincidían con los subtítulos existentes. Se eliminaron los clips cuyo texto aparecía en conjuntos de desarrollo o test. El inglés es secundario: solo 50 h de audio en inglés frente a 644 h en turco.

## Capacidades

- Reconocimiento automático del habla offline en turco e inglés con puntuación y mayúsculas automáticas.
- Streaming en tiempo real con baja latencia (configuraciones de 2,1 s y 1,1 s por fragmento más contexto derecho).
- Transcripción bilingüe sin etiqueta de idioma: el modelo detecta o maneja ambos idiomas en un único pase.
- Dictado continuo con formato (puntuación, mayúsculas) en ambos idiomas.
- Ejecución en dispositivo mediante GGUF Q8_0 con transcribe.cpp.
- Inferencia con NeMo en Python (`ASRModel.from_pretrained` + `model.transcribe`).
- No dispone de capacidades de visión, audio-a-texto multilingüe general, tool calling ni agentes; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado de voz en turco para aplicaciones de escritorio o móvil: el modelo escribe puntuación y mayúsculas automáticamente y funciona offline con el GGUF Q8_0 (731 MB), adecuado para integración en apps sin conexión.
- Transcripción en streaming de reuniones o entrevistas en turco: con configuración de fragmentos de 1,1 s–2,1 s más contexto derecho, se obtiene texto casi en tiempo real con un WER de 10,9 %–11,7 % en Common Voice 22 turco.
- Atención al cliente automatizada en turco: transcripción de llamadas con ventana de contexto de 5,6 s para capturar enunciados completos, seguida de procesamiento downstream (análisis de sentimiento, extracción de entidades).
- Subtitulado y generación de transcripciones de contenido audiovisual turco: el modelo procesa audio mono 16 kHz y produce texto con formato, útil para indexación de vídeo o generación de subtítulos.
- Dictado bilingüe para profesionales que alternan turco e inglés: aunque el cambio dentro de una misma frase requiere evaluación específica, el modelo cubre ambos idiomas en un único sistema sin etiqueta de idioma.
- Despliegue en dispositivos con recursos limitados: el GGUF Q8_0 permite ejecución en CPU o GPU de consumo con transcribe.cpp, útil para grabadoras o asistentes de voz embebidos.
- Evaluación comparativa de ASR turco en investigación: sirve como modelo de referencia ligero (0,6B) frente a Whisper large-v3-turbo para experimentos de reconocimiento en turco.

## Benchmarks y rendimiento

Resultados de WER (menor es mejor), ignorando mayúsculas y puntuación. Latencia de streaming = fragmento + contexto derecho.

**Conjuntos de test en turco**

| Conjunto de test | Clips | Offline | Live, 2.1 s | Live, 1.1 s | Whisper large-v3-turbo, offline |
|---|---|---|---|---|---|
| Common Voice 22 (subconjunto) | 1.000 | 10,5 % | 10,9 % | 11,7 % | 12,5 % |
| FLEURS | 743 | 8,3 % | 8,9 % | 9,4 % | 5,6 % |
| Combinado | 1.743 | 9,0 % | 9,5 % | 10,1 % | 7,7 % |

El combinado cuenta errores sobre 18.539 palabras de referencia; FLEURS aporta el 70 % de esas palabras. El streaming a 2,1 s añadió 89 errores de palabra sobre decodificación offline.

**Inglés, clips de desarrollo**

| Conjunto | Clips | Offline | Live, 2.1 s | Live, 1.1 s |
|---|---|---|---|---|
| Common Voice | 150 | 12,5 % | 14,5 % | 17,1 % |
| FLEURS | 150 | 9,9 % | 10,9 % | 14,1 % |
| Combinado | 300 | 10,7 % | 12,1 % | 15,1 % |

Notas del autor: Whisper se ejecutó con beam size 5 y idioma fijado a turco; el modelo se entrenó con las particiones de entrenamiento de Common Voice y FLEURS, por lo que ambos tests están próximos a sus datos de entrenamiento; números escritos de forma distinta cuentan como errores (`17` frente a `on yedi`); los resultados corresponden al archivo `.nemo`, y el GGUF comprimido puede puntuar ligeramente peor.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (.nemo): aproximadamente 2,5–3 GB para pesos en fp16/bf16 más overhead de NeMo (no confirmado en la documentación).
- GGUF Q8_0: 731 MB en disco, ejecutable en CPU o GPU de consumo con transcribe.cpp.
- El entrenamiento se realizó en una sola RTX 3090 (24 GB VRAM) durante 40.000 pasos.
- Cabe en GPUs de consumo como RTX 3090; no se publican requisitos mínimos oficiales para GPUs inferiores.
- Opciones de despliegue: NeMo (Python) para inferencia offline y streaming; transcribe.cpp con GGUF para ejecución en dispositivo (`transcribe-cli -m parakeet-unified-tr-en-0.6b-Q8_0.gguf -l tr audio.wav`).
- No se publican latencia ni throughput numéricos más allá de los resultados de WER condicionados al tamaño de fragmento (2,1 s y 1,1 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER combinado turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet Unified TR-EN 0.6B (este) | ~0,6B | Turco, inglés | 9,0 % offline (10,5 % CV22) | NVIDIA Open Model License | .nemo, GGUF Q8_0 |
| Whisper large-v3-turbo | ~809M (turbo) | Multilingüe | 7,7 % offline (12,5 % CV22) | MIT (Whisper) | Múltiples (GGUF, etc.) |
| Parakeet Unified EN 0.6B (base) | ~0,6B | Inglés | no aplica (solo inglés) | NVIDIA Open Model License | .nemo |

Whisper large-v3-turbo obtiene mejor WER combinado en turco (7,7 % frente a 9,0 %), pero peor en Common Voice 22 (12,5 % frente a 10,5 %), y es más pesado. El modelo base `nvidia/parakeet-unified-en-0.6b` es preferible para uso exclusivamente en inglés según el propio autor.

## Limitaciones y advertencias

- El inglés es secundario: para uso solo en inglés, el modelo base `nvidia/parakeet-unified-en-0.6b` es la mejor opción.
- Términos técnicos en inglés dentro de frases en turco, nombres propios y palabras raras pueden ser difíciles; los resultados en inglés miden solo habla exclusivamente inglesa, y la conmutación de idioma dentro de una misma frase requiere evaluación separada.
- La mayor parte de las etiquetas de entrenamiento proviene de Whisper, por lo que sus hábitos de formato y algunos de sus errores se heredan.
- La coincidencia entre Whisper y los subtítulos favorece habla clara; habla ruidosa, solapada o con acento marcado está menos cubierta y no se evaluó.
- El modelo se entrenó con las particiones de entrenamiento de Common Voice y FLEURS, por lo que los benchmarks están próximos a sus datos de entrenamiento.
- Los resultados de WER corresponden al archivo `.nemo`; el GGUF Q8_0 comprimido puede puntuar ligeramente peor.
- Licencia NVIDIA Open Model License: revisar `LICENSE` y `NOTICE` para restricciones de uso comercial y atribución antes de desplegar en producción.
- Números escritos de forma distinta (por ejemplo `17` frente a `on yedi`) cuentan como errores en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nizarcan/parakeet-unified-tr-en-0.6b
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Benchmarks, 18 ejecuciones de entrenamiento y transcripciones de muestra: https://parakeet-tr-en.nizarcan.dev/
- Herramienta transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Sección de streaming del modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b#streaming-inference
