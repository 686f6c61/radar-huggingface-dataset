# slipwave/parakeet-ultra-int8-onnx

## Resumen

Parakeet Ultra int8 ONNX es una conversión cuantizada a 8 bits del modelo de reconocimiento automático del habla Parakeet Ultra de Moondream, publicada por Slipwave Group LLC para su aplicación de dictado Speakey. El modelo original deriva de parakeet-tdt-0.6b-v3 de NVIDIA y emplea una arquitectura TDT (Token-and-Duration Transducer) con un encoder y un decoder-joint, distribuida en formato ONNX para ejecución en CPU.

La versión int8 reduce el tamaño en disco de 2,55 GB a 0,94 GB y decodifica más rápido en procesadores de escritorio, manteniendo una precisión muy cercana al modelo completo (diferencias de entre 0,02 y 0,54 puntos de WER en los conjuntos evaluados). Soporta 25 idiomas europeos y está pensada para inferencia local en el procesador, sin necesidad de GPU.

Es relevante porque demuestra que es posible ejecutar un modelo ASR multilingüe de calidad en hardware de consumo mediante cuantización selectiva (solo las multiplicaciones matriciales), con una receta reproducible y mediciones de precisión publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer): encoder + decoder-joint con LSTM |
| Parametros totales | no disponible (modelo base de 0,6B según la referencia a parakeet-tdt-0.6b-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con rango reducido a 7 bits (QInt8, per_channel=True, reduce_range=True) en multiplicaciones matriciales; convoluciones, LSTM y embeddings en float32 |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.onnx + encoder-model.onnx.data, decoder_joint-model.onnx, vocab.txt) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA, compuesta por un encoder y un decoder-joint. La cuantización se aplica únicamente a las multiplicaciones matriciales (217 en el encoder y 3 en el decoder), con pesos con signo, una escala por canal de salida y rango reducido a 7 bits. Las convoluciones, la LSTM del decoder y los embeddings permanecen en float32 porque cuantizarlos degradaba notablemente la precisión. La receta de construcción es `quantization/quantize_v2.py C` seguida de `quantization/split_external.py`, usando onnxruntime 1.32.0 con `quantize_dynamic`.

El modelo base es parakeet-tdt-0.6b-v3 de NVIDIA (CC-BY-4.0), adaptado por Moondream como Parakeet Ultra y convertido a ONNX por Slipwave. En la conversión se eliminó la cabeza de detección de actividad de voz (VAD). No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO. La build actual (receta C, desde 2026-12-10) corrige un problema de la primera subida (receta B) que producía texto vacío en procesadores x86-64 sin VNNI (solo AVX2).

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Transcripción de audio en streaming o por lotes mediante el pipeline `automatic-speech-recognition`.
- Ejecución en CPU sin GPU, con decodificación más rápida que el modelo completo en procesadores de escritorio.
- Compatibilidad de layout con `istupakov/parakeet-tdt-0.6b-v3-onnx`, de modo que un programa que carga uno carga el otro del mismo modo.
- Funcionamiento en procesadores x86-64 sin VNNI (AVX2 únicamente) gracias al rango reducido de 7 bits.
- No incluye cabeza de VAD (eliminada en la conversión).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado local en escritorio: es el modelo "Small" de la aplicación Speakey para ordenadores que ejecutan el reconocimiento en el procesador, con 0,94 GB en disco y sin GPU.
- Transcripción multilingüe en servidores sin acelerador: al ejecutarse en ONNX Runtime sobre CPU, permite desplegar ASR en 25 idiomas europeos en infraestructura sin GPU.
- Procesamiento por lotes de grabaciones en CPU: el menor tamaño y la decodificación más rápida que el modelo completo lo hacen adecuado para transcribir grandes volúmenes de audio en máquinas de escritorio.
- Aplicaciones de accesibilidad: dictado por voz integrado en herramientas de escritorio para usuarios que necesitan entrada de texto hablada, con inferencia local y sin envío de audio a la nube.
- Transcripción de reuniones y notas de voz: el soporte de 25 idiomas permite transcribir contenido en inglés, alemán, francés, español, italiano, polaco, etc., con un único modelo.
- Integración en pipelines de software existentes: el layout compatible con la conversión de istupakov permite sustituir el modelo completo por esta versión int8 sin cambiar el código de carga.
- Evaluación y prototipado de ASR en entornos con recursos limitados: útil para investigadores que necesitan un modelo multilingüe ejecutable en CPU con métricas de precisión publicadas.

## Benchmarks y rendimiento

Word error rate (WER) medido en procesador, mismo decoder y misma normalización de texto, comparando el modelo completo con la versión int8:

| Conjunto | Clips | Modelo completo | int8 | Diferencia (puntos) |
|---|---|---|---|---|
| LibriSpeech test-clean | 2.620 | 2,12% | 2,16% | +0,04 |
| VoxPopuli (inglés) | 1.842 | 7,20% | 7,32% | +0,11 |
| FLEURS (inglés) | 647 | 5,14% | 5,19% | +0,05 |
| Homophones | 75 | 4,10% | 4,14% | +0,04 |
| Own words | 147 | 4,72% | 4,61% | −0,11 |
| FLEURS alemán | 862 | 4,85% | 4,98% | +0,13 |
| FLEURS francés | 200 | 5,14% | 5,42% | +0,29 |
| FLEURS español | 200 | 4,00% | 4,15% | +0,16 |
| FLEURS italiano | 200 | 3,20% | 3,18% | −0,02 |
| FLEURS polaco | 200 | 6,19% | 6,73% | +0,54 |

El inglés queda a menos de 0,11 puntos del modelo completo; polaco y francés son los que más pierden. No hubo tokens `<unk>` en ninguna de las 6.993 salidas. Una única salida quedó vacía: un clip de VoxPopuli de 1,4 segundos. Las mediciones se realizaron en un procesador AMD Zen 4.

## Requisitos de hardware

- Tamaño en disco: 0,94 GB (frente a 2,55 GB del modelo completo).
- Inferencia en CPU; no requiere GPU.
- Procesadores x86-64 con AVX2 son suficientes; la build actual funciona sin VNNI (por ejemplo, Intel Core anteriores a la 11.ª generación y AMD anteriores a Zen 4).
- Despliegue mediante ONNX Runtime (versión de referencia 1.32.0).
- No se publican cifras de latencia ni throughput concretas; la model card indica únicamente que decodifica más rápido que el modelo completo en un procesador de escritorio.
- No se documentan requisitos de VRAM ni GPU recomendadas, ya que el modelo está orientado a CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slipwave/parakeet-ultra-int8-onnx | no disponible (base 0,6B) | no disponible | ONNX int8 | CC-BY-4.0 | Hugging Face |
| slipwave/parakeet-ultra-onnx | no disponible (base 0,6B) | no disponible | ONNX float32 | CC-BY-4.0 | Hugging Face |
| moondream/parakeet-ultra | no disponible (base 0,6B) | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6B | no disponible | ONNX | CC-BY-4.0 | Hugging Face |

La versión int8 ocupa 0,94 GB frente a los 2,55 GB de la conversión ONNX float32 y mantiene el mismo layout de archivos. Frente al modelo base de NVIDIA (parakeet-tdt-0.6b-v3), la conversión de Slipwave elimina la cabeza de VAD y aplica cuantización int8. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es una versión oficial de Moondream ni de NVIDIA; es una conversión de terceros (Slipwave Group LLC).
- La cuantización degrada más la precisión en polaco (+0,54 puntos de WER) y francés (+0,29 puntos) que en el resto de idiomas.
- Se observó una salida vacía en un clip corto (1,4 segundos) de VoxPopuli.
- La build anterior (receta B, revisión `963b230d5367383917a046293f5b55c6acbeffb4`) producía texto vacío en procesadores sin VNNI; debe usarse la build actual (receta C).
- No incluye cabeza de VAD, por lo que la detección de actividad de voz debe gestionarse externamente.
- La licencia CC-BY-4.0 exige atribución a Moondream, NVIDIA, istupakov y Slipwave.
- No se dispone de información sobre sesgos, riesgo de alucinación, límites de longitud de audio ni rendimiento fuera de los conjuntos evaluados.
- No se documentan datos de entrenamiento ni de ajuste, lo que limita la evaluación de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slipwave/parakeet-ultra-int8-onnx
- Conversión ONNX float32 de referencia: https://huggingface.co/slipwave/parakeet-ultra-onnx
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión ONNX de referencia de istupakov: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Aplicación Speakey: https://speakey.io
