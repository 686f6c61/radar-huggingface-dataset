# oayk/zipformer-asr-turkish-v2

## Resumen

Zipformer ASR Turkish v2 es un modelo de reconocimiento automático del habla (ASR) de tipo streaming, desarrollado por el usuario oayk y publicado en Hugging Face. Se trata de un reconocedor bilingüe turco-inglés con aproximadamente 20,7 millones de parámetros para el módulo ASR, más un modelo de lenguaje LSTM opcional de 11 millones de parámetros. Está orientado a dispositivos edge, con inferencia en tiempo real sobre un único núcleo de CPU usando ONNX en int8 y una latencia de 640 ms (también disponible en modo de 320 ms o con contexto completo sin streaming).

El modelo resuelve el problema del reconocimiento de voz turco en entornos reales con code-switching turco-inglés, degradaciones de audio (codecs de telefonía, pérdida de paquetes, reverberación, hablantes simultáneos) y artefactos de procesamiento de voz (cancelación de eco, supresión de ruido, control automático de ganancia). Respecto a la versión v1, el WER en LibriSpeech test-clean inglés pasa del 99,9 % al 10,22 %, y en una suite de robustez de 13 condiciones mejora en 12 de ellas con una reducción media del 17 % de WER.

Su relevancia actual radica en que ofrece un modelo pequeño, con licencia Apache 2.0 y entrenado desde cero con icefall, que cubre tanto turco limpio como audio degradado y palabras inglesas dentro de frases turcas, sin requerir GPU para su despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 encoder causal con cabeza RNN-T (transducer) podada y cabeza CTC auxiliar |
| Parámetros totales | 20,7M (ASR) + 11,0M (LM LSTM opcional) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | Streaming con chunks de 640 ms (también 320 ms) o contexto completo sin streaming |
| Tipos de cuantización | ONNX int8 (streaming-640ms, streaming-320ms, offline-full-context); pesos PyTorch en precisión completa |
| Idiomas soportados | Turco (tr) e inglés (en), incluyendo code-switching turco-inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sherpa-onnx) y PyTorch (icefall) |
| Entrada | Audio mono a 16 kHz, 80-dim log-mel fbank |
| Vocabulario | SentencePiece unigram, 1024 tokens compartidos entre turco e inglés |
| Salida | Texto en minúsculas en forma hablada: sin puntuación, números escritos en palabras, muletillas conservadas |
| Velocidad | RTF 0,022 en un hilo de CPU de escritorio (int8, greedy, 640 ms) |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer2 de icefall: un encoder causal de tipo transformer con atención lineal y parametrizaciones específicas de Zipformer, acoplado a una cabeza RNN-T (transducer) podada y a una cabeza CTC auxiliar para estabilidad del entrenamiento. El tamaño de la ventana de contexto configurable (640 ms por defecto, 320 ms o contexto completo) permite seleccionar entre latencia baja y precisión mayor sin cambiar los pesos.

El entrenamiento se realizó desde cero con icefall sobre voz turca, voz inglesa y voz con code-switching turco-inglés, con aproximadamente un 20 % de horas en inglés. Se incorporó una nueva pipeline de aumentación de datos que incluye codecs de telefonía, pérdida de paquetes, artefactos de cancelación de eco y supresión de ruido, hablantes de fondo, multitudes y respuestas de impulso de sala reales, con una curva de dificultad progresiva. El vocabulario SentencePiece unigram compartido de 1024 tokens sustituye al vocabulario turco de 500 tokens de v1. El modelo de lenguaje LSTM opcional (11,0M de parámetros) se reentrenó sobre texto turco, inglés y code-switched. No se han publicado detalles sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de voz en tiempo real en dispositivos edge con un único núcleo de CPU (ONNX int8).
- Reconocimiento de turco e inglés, incluyendo code-switching: escribe las palabras inglesas con ortografía inglesa y sufijos turcos añadidos (por ejemplo, "laptopu", "like butonu").
- Robustez ante audio degradado: codecs GSM y Opus, pérdida de paquetes, reverberación, ruido de fondo, hablantes simultáneos y artefactos de procesamiento de voz.
- Modos de decodificación con distintas latencias: streaming de 640 ms, streaming de 320 ms y contexto completo sin streaming.
- Decodificación con beam search, modelo de lenguaje LSTM y componentes ILME en el runtime PyTorch (icefall).
- Inferencia mediante sherpa-onnx con pesos ONNX int8.
- Salida en forma hablada normalizada: minúsculas, números en palabras, sin puntuación.

## Casos de uso

- Transcripción en tiempo real en dispositivos edge: el modelo funciona con RTF 0,022 en un solo hilo de CPU, lo que permite integrarlo en dispositivos con recursos limitados que necesitan latencia de 640 ms.
- Subtitulado y transcripción de reuniones bilingües turco-inglés: gracias al vocabulario compartido y al entrenamiento con code-switching, las palabras inglesas dentro de frases turcas se transcriben correctamente.
- Atención al cliente por telefonía y VoIP: la pipeline de aumentación incluye codecs de telefonía, pérdida de paquetes y artefactos de AEC/NS/AGC, condiciones que reducen el WER hasta un 45 % respecto a v1.
- Transcripción de contenido multimedia grabado: el modo de contexto completo (`offline-full-context`) reduce a 6,81 de WER en FLEURS Damga, adecuado para conversiones por lotes.
- Sistemas de reconocimiento desplegados con sherpa-onnx: los pesos ONNX int8 permiten integrar el modelo en aplicaciones nativas sin GPU ni frameworks de PyTorch.
- Asistencia a la accesibilidad lingüística en aplicaciones de voz turcas con préstamos ingleses frecuentes, como nombres de productos o términos técnicos.
- Transcripción de audio en entornos ruidosos (calles, centros comerciales): los resultados de robustez muestran un WER de 17,88 en ambience street/mall a 5 dB.

## Benchmarks y rendimiento

### Turco: FLEURS tr (743 clips) y MediaSpeech tr (252 clips)

| Decodificación | Runtime | FLEURS Damga | FLEURS balbal | MediaSpeech Damga | MediaSpeech balbal |
|---|---|---|---|---|---|
| 640 ms, greedy | PyTorch | 7,70 | 6,50 | 10,63 | 10,61 |
| 640 ms, beam 8 | PyTorch | 7,61 | 6,33 | 10,48 | 10,49 |
| 640 ms, beam 8 + LSTM LM + ILME | PyTorch | 6,78 | 5,51 | 9,80 | 9,79 |
| 640 ms, greedy | ONNX int8 | 7,73 | 6,50 | 10,53 | 10,54 |
| 320 ms, greedy | ONNX int8 | 8,44 | 7,01 | 10,98 | 10,98 |
| contexto completo, greedy | ONNX int8 | 6,81 | 5,62 | 9,74 | 9,75 |
| v1, 640 ms, beam 8 + LM + ILME | PyTorch | 6,50 | 5,28 | 8,59 | 8,44 |
| v1, 640 ms, greedy | ONNX int8 | 8,05 | 6,80 | 10,22 | 10,23 |

### Inglés: LibriSpeech test-clean

| Decodificación | v2 | v1 |
|---|---|---|
| 640 ms, greedy, ONNX int8 | 10,22 | 99,9 |
| 320 ms, greedy, ONNX int8 | 11,00 | no disponible |
| 640 ms, beam 8, PyTorch | 9,73 | no disponible |
| 640 ms, beam 8 + LM, PyTorch | 9,56 | no disponible |
| contexto completo, greedy, ONNX int8 | 9,10 | no disponible |

### Robustez (500 clips turcos retenidos, 1,07 h × 13 condiciones, 640 ms greedy ONNX int8)

| Condición | v1 | v2 | Cambio |
|---|---|---|---|
| clean | 4,87 | 4,20 | -14 % |
| quiet | 5,73 | 5,18 | -10 % |
| GSM codec | 8,03 | 7,35 | -8 % |
| reverb | 9,28 | 8,42 | -9 % |
| narrowband Opus + pérdida de paquetes | 9,70 | 7,39 | -24 % |
| phone (cadena narrowband) | 16,27 | 14,10 | -13 % |
| hablante simultáneo, 10 dB | 16,69 | 13,00 | -22 % |
| ambience calle/centro comercial, 5 dB | 19,30 | 17,88 | -7 % |
| artefactos AEC/NS/AGC | 19,44 | 10,65 | -45 % |
| mixed, 0 dB | 19,78 | 18,12 | no indicado |

Velocidad ONNX int8 en un hilo de CPU de escritorio (greedy): RTF 0,022 a 640 ms, 0,031 a 320 ms y 0,015 en contexto completo.

## Requisitos de hardware

- Inferencia en CPU sin GPU: un único núcleo de CPU de escritorio con ONNX int8, RTF 0,022 a 640 ms.
- VRAM: no requiere GPU; con 20,7M de parámetros (más 11M del LM opcional) el peso en int8 es inferior a 100 MB.
- GPU opcionales: puede ejecutarse en GPUs de consumo como RTX 4090 o inferiores con PyTorch/icefall, aunque el diseño está optimizado para CPU.
- Despliegue: sherpa-onnx para inferencia ONNX int8; icefall/PyTorch para decodificación con beam search, LSTM LM e ILME.
- Latencia: 640 ms por chunk (también 320 ms o contexto completo).
- Throughput: adecuado para múltiples flujos concurrentes en CPU, dado el RTF de 0,022 por hilo.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados con otros modelos de la misma categoría en la información proporcionada. La propia model card compara v2 con v1 de este mismo modelo, cuyos datos se incluyen en las tablas de benchmarks anteriores: v2 sacrifica entre 0,2 y 1,2 puntos de WER en turco limpio respecto a v1 a cambio de pasar del 99,9 % al 10,22 % en inglés y mejorar un 17 % de media en condiciones degradadas.

## Limitaciones y advertencias

- El modelo está orientado al turco; el inglés existe para no descartar palabras o frases inglesas dentro de voz turca, no como un ASR inglés de propósito general (WER de 10,22 en LibriSpeech test-clean, comparado con modelos de inglés dedicados de menor WER).
- La salida está en forma hablada: sin puntuación, números escritos en palabras y muletillas conservadas; no es adecuada para transcripción con puntuación natural sin postprocesado.
- Con el mejor modo PyTorch (beam + LM + ILME), v2 está 0,2-0,3 puntos por detrás de v1 en FLEURS y aproximadamente 1,2 puntos por detrás en MediaSpeech.
- El modo de 320 ms presenta mayor WER que el de 640 ms (8,44 frente a 7,73 en FLEURS Damga).
- La model card no documenta sesgos demográficos ni riesgos específicos de alucinación, aunque al ser un modelo de reconocimiento de voz pequeño, los errores en audio muy degradado o fuera de dominio son esperables.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales.
- El número de descargas y likes es 0 en el momento de la consulta; se trata de un modelo recién publicado (creado el 2026-12-24).
- No se han publicado detalles sobre la composición exacta del dataset de entrenamiento ni sobre el número de horas totales.

## Enlaces

- Hugging Face: https://huggingface.co/oayk/zipformer-asr-turkish-v2
- Versión anterior: https://huggingface.co/oayk/zipformer-asr-turkish-v1
- icefall (repositorio de entrenamiento): https://github.com/k2-fsa/icefall
- Damga (normalizador de evaluación): https://pypi.org/project/damga/
- balbal normalizer: https://github.com/erayyap/balbal/tree/main/balbal/normalizer
