# Noobbbbb/whisper-small-bn-ctc-lite

## Resumen

`whisper-small-bn-ctc-lite` es un modelo de reconocimiento automático del habla (ASR) en bengalí (bangla) desarrollado por el usuario Noobbbbb, derivado de `Noobbbbb/whisper-small-bn-ctc`. Se trata de una versión podada de Whisper-small en la que se eliminan 4 de los 12 bloques del encoder y se sustituye el decoder autorregresivo por una cabeza CTC, de modo que la transcripción completa se genera en una sola pasada sin modelo de lenguaje. El resultado son 74,0 M de parámetros totales (frente a los 102,4 M del modelo de 12 bloques) y un repositorio de 0,2 GB.

El modelo está diseñado explícitamente para inferencia en CPU y dispositivos móviles: procesa ventanas de audio de hasta 30 segundos a 16 kHz y escribe el texto bengalí en una pasada greedy. Se distribuye en dos variantes dentro del mismo repositorio: pesos PyTorch en fp16 (148 MB) y un único fichero ONNX cuantizado a int8 (78 MB) que solo requiere `onnxruntime`, sin PyTorch. Su relevancia radica en ofrecer ASR bengalí con un coste de memoria y cómputo reducido, con métricas publicadas sobre FLEURS y Common Voice 19.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder (8 bloques, de los 12 originales) + cabeza CTC (layer norm, 2 capas transformer pequeñas, proyección lineal) |
| Parametros totales | 74,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (1500 frames de 20 ms); audio más largo se trocea en segmentos de 30 s |
| Tipos de cuantizacion | fp16 (pesos PyTorch almacenados en 16 bits, ejecutados en 32 bits) e int8 (ONNX) |
| Idiomas soportados | bengalí (bn) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors/PyTorch (carpeta `fp16/`) y ONNX (carpeta `onnx/`) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema encoder-CTC de Whisper. La entrada es audio a 16 kHz rellenado siempre hasta 30 s (480.000 muestras), convertido a características mel de forma fija (80 x 3000, sin parámetros aprendidos). Dos capas convolucionales producen una secuencia de (1500, 768), con un frame cada 20 ms. A continuación se aplican 8 bloques del encoder de Whisper (concretamente los bloques originales 1, 5, 7, 8, 9, 10, 11 y 12), cada uno con self-attention y una pequeña red feed-forward, seguidos de una layer norm final. La cabeza CTC consta de una layer norm, dos capas transformer pequeñas y una proyección lineal que emite (1500, 61): una probabilidad por carácter y frame. La decodificación es CTC greedy: mejor id por frame, fusión de ids repetidos, eliminación del id 0 (blank) y consulta en `vocab.json`.

El entrenamiento parte de `Noobbbbb/whisper-small-bn-ctc` (Whisper-small de 12 bloques), al que se eliminan 4 bloques del encoder. El modelo de 8 bloques se destiló primero y después se ajustó finamente con 450.000 clips nuevos de bengalí. No se indica en la información disponible el número total de tokens de audio, la composición detallada del dataset ni si se empleó RLHF o DPO; tampoco se mencionan innovaciones como decodificación especulativa o atención lineal. La innovación principal es la propia poda estructural del encoder combinada con la cabeza CTC, que elimina por completo el decoder autorregresivo y el modelo de lenguaje.

## Capacidades

- Transcripción de voz a texto en bengalí (bangla) para clips de hasta 30 segundos, con troceado automático para audio más largo.
- Decodificación CTC greedy sin modelo de lenguaje, lo que reduce latencia y huella de memoria.
- Ejecución en CPU sin GPU y en dispositivos móviles mediante la variante ONNX int8 con `onnxruntime`.
- Inferencia en GPU o CPU con PyTorch y `transformers` mediante la variante fp16.
- Ajuste fino posterior sobre la variante fp16 en Python.
- No dispone de decoder autorregresivo, por lo que no ofrece corrección contextual ni rescoring con LM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio distinto de ASR.

## Casos de uso

- Transcripción de audio en dispositivos móviles: la variante ONNX int8 (78 MB) se ejecuta con `onnxruntime` sin PyTorch, con un pico de RAM medido de 1044 MB en CPU de 4 hilos, adecuada para apps de dictado o notas de voz en bengalí.
- Procesamiento por lotes en servidores sin GPU: el modelo consume 2,22 s por clip de 30 s (factor de tiempo real 0,23) en una máquina CPU compartida de 4 hilos, lo que permite transcribir archivos de audio en entornos sin acelerador.
- Subtitulado y transcripción de contenidos en bengalí: el troceado automático en segmentos de 30 s permite procesar grabaciones largas (entrevistas, clases, podcasts) de forma secuencial.
- Atención al cliente en bengalí: la transcripción de llamadas o mensajes de voz puede alimentar un pipeline posterior de análisis o respuesta, con la ventaja de que el modelo no necesita GPU.
- Investigación en ASR de bajos recursos: sirve como punto de partida para ajuste fino sobre la variante fp16, con métricas de referencia publicadas (WER 0,346 en FLEURS bn_in y 0,302 en Common Voice 19 Bangla).
- Integración en aplicaciones de accesibilidad: dictado por voz en bengalí en equipos modestos, donde el coste de 2,2-2,3 s por clip de 30 s y un pico de RAM de ~1 GB son asumibles.
- Evaluación comparativa de modelos ASR bengalí: el repositorio incluye scripts (`examples/measure_resources.py`, `examples/run_fp16.py`, `examples/run_onnx.py`) para medir memoria y CPU en hardware propio.

## Benchmarks y rendimiento

Resultados de precisión publicados en la model card (300 clips por conjunto de test, decodificación greedy sin modelo de lenguaje, texto limpiado a letras y espacios bengalíes, WER y CER con `jiwer`):

| Conjunto de test | WER antes del ajuste | WER después (este modelo) | CER antes | CER después |
|---|---|---|---|---|
| FLEURS bn_in test | 0,473 | 0,346 | 0,151 | 0,105 |
| Common Voice 19 Bangla test | 0,482 | 0,302 | 0,142 | 0,076 |
| Clips reservados de Bengali.AI (misma fuente que el entrenamiento) | 0,446 | 0,278 | 0,126 | 0,065 |

"Antes" corresponde al modelo de 8 bloques tras la destilación únicamente. FLEURS y Common Voice no se usaron para entrenar ni para seleccionar checkpoint. La variante ONNX int8 es ligeramente menos precisa que la fp16 (aproximadamente 1 a 2 puntos de WER en 100 clips por conjunto).

Rendimiento medido en una máquina CPU compartida de Kaggle, 4 hilos, un clip a la vez, 200 clips de test (FLEURS + Common Voice), ventana de 30 s:

| Versión | Tamano (MB) | Tiempo de carga (s) | RAM tras carga (MB) | Pico de RAM (MB) | Núcleos CPU ocupados (media) | Segundos por clip | Factor de tiempo real |
|---|---|---|---|---|---|---|---|
| fp16 (PyTorch) | 148 | 35,9 | 919 | 1140 | 3,95 | 2,31 | 0,24 |
| int8 ONNX | 78 | 6,1 | 541 | 1044 | 3,95 | 2,22 | 0,23 |

La comparativa con otros modelos ASR bengalíes que aparece en la model card está truncada en la información disponible, por lo que no se pueden reproducir sus cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (las mediciones publicadas son en CPU; el modelo es de 74,0 M de parámetros y puede ejecutarse en GPU con la variante fp16).
- GPU recomendadas: no disponible en la información proporcionada; la variante fp16 admite `device="cuda"`, pero no se publican mediciones en GPU.
- Cabe en GPU de consumo: no disponible como dato medido; por tamaño (148 MB de pesos) es compatible con cualquier GPU con al menos ~1 GB de memoria libre, aunque no se aportan cifras verificadas.
- Pico de RAM en CPU: 1140 MB (fp16 PyTorch) y 1044 MB (int8 ONNX) con 4 hilos, incluyendo Python y librerías; RAM tras carga de 919 MB y 541 MB respectivamente.
- Opciones de despliegue: PyTorch + `transformers` + `safetensors` + `librosa` (variante fp16); `onnxruntime` + `numpy` + `transformers` + `librosa` (variante ONNX int8). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,31 s por clip de 30 s (fp16) y 2,22 s por clip (int8 ONNX), factor de tiempo real 0,24 y 0,23, en CPU de 4 hilos. Tiempo de carga: 35,9 s (fp16) y 6,1 s (ONNX).
- No se han medido prestaciones en teléfono móvil.

## Comparativa con modelos similares

La model card incluye una sección de comparación con otros modelos ASR bengalíes, pero el contenido está truncado en la información disponible. Los datos internos comparables son:

| Modelo | Parametros | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|
| whisper-small-bn-ctc-lite (este modelo) | 74,0 M | 30 s | apache-2.0 | PyTorch fp16, ONNX int8 |
| Noobbbbb/whisper-small-bn-ctc (modelo base) | 102,4 M | 30 s | no disponible | no disponible |
| Whisper-small original (referencia de arquitectura) | 244 M | 30 s | no disponible en la información | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta bengalí (bn); no se documenta multilingüismo.
- Al carecer de decoder y de modelo de lenguaje, no hay corrección contextual ni rescoring; los errores de CTC greedy no se mitigan con LM.
- La variante ONNX int8 pierde aproximadamente 1 a 2 puntos de WER respecto a la fp16.
- Whisper procesa siempre una ventana completa de 30 s, por lo que un clip corto cuesta prácticamente lo mismo que uno largo.
- La variante fp16 se almacena en 16 bits pero se ejecuta en 32 bits en PyTorch, por lo que consume más RAM de la que sugiere el tamaño del fichero.
- El conjunto de test de Bengali.AI comparte fuente con los datos de entrenamiento, por lo que sus métricas (WER 0,278) son optimistas respecto a FLEURS (0,346) y Common Voice (0,302).
- No se han medido prestaciones en dispositivos móviles ni en GPU.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero el modelo base `Noobbbbb/whisper-small-bn-ctc` no tiene licencia indicada en la información disponible, lo que conviene verificar antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc-lite
- Modelo base: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
