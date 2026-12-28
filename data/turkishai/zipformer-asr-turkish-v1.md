# turkishai/zipformer-asr-turkish-v1

## Resumen
`zipformer-asr-turkish-v1` es un modelo de reconocimiento automático del habla (ASR) en turco, distribuido por el usuario `turkishai` como réplica de los pesos del modelo original `oayk/zipformer-asr-turkish-v1`. Se trata de un sistema de transcripción en streaming de aproximadamente 19,9 millones de parámetros, formado por un codificador causal Zipformer2 y una cabeza RNN-T podada con una cabeza CTC auxiliar, entrenado con `icefall` sobre unas 2.100 horas de audio en turco. El modelo está pensado para dispositivos de borde (*edge*) y puede ejecutarse en tiempo real sobre un único núcleo de CPU con ONNX int8.

Su relevancia radica en la combinación de tamaño reducido, latencia baja y calidad competitiva: con búsqueda por haces, un pequeño modelo de lenguaje LSTM opcional y estimación de LM interno (ILME) alcanza un 5,28 % de WER en FLEURS turco (743 clips, normalizador `balbal-normalizer`) y un 8,59 % en MediaSpeech, manteniendo el modo totalmente en streaming con bloques de 640 ms. La salida es texto en turco en minúsculas y en forma hablada (sin puntuación, números escritos con palabras y muletillas conservadas).

La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos, y el repositorio ocupa aproximadamente 0,5 GB, incluyendo los artefactos ONNX para distintas modalidades de decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador causal Zipformer2 con cabeza RNN-T podada (transducer) y cabeza CTC auxiliar |
| Parametros totales | 19,9 M (modelo ASR) + 10,2 M (LM LSTM opcional) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en sentido estricto; procesa audio en bloques de 320 ms o 640 ms, o con contexto completo sin streaming |
| Tipos de cuantizacion | ONNX int8 para los artefactos exportados; pesos PyTorch en precisión completa en el checkpoint original |
| Idiomas soportados | turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint icefall) y ONNX (`streaming-640ms`, `streaming-320ms`, `offline-full-context`) |

## Arquitectura y entrenamiento
El modelo sigue el esquema estándar de `icefall` para ASR con transducer: un codificador Zipformer2 causal que consume características log-mel de 80 dimensiones a 16 kHz mono, una cabeza de predicción RNN-T podada para decodificación en streaming y una cabeza CTC auxiliar utilizada durante el entrenamiento. El vocabulario está construido con SentencePiece unigram de 500 tokens. El entrenamiento se realizó con `icefall` sobre aproximadamente 2.100 horas de voz en turco.

El checkpoint publicado corresponde a la época 29, promediando las épocas 26 a 29. No hay información disponible en la documentación proporcionada sobre la composición exacta del corpus de entrenamiento, el número de tokens o el uso de técnicas de alineación como RLHF o DPO (no aplica en ASR). La innovación práctica principal es la operación en streaming con bloques de 640 ms o 320 ms, con un factor de tiempo real (RTF) de 0,020 en un hilo de CPU de escritorio usando ONNX int8 y decodificación voraz.

## Capacidades
- Transcripción de voz en turco en modo streaming (bloques de 320 ms o 640 ms) y en modo sin streaming (contexto completo).
- Salida en turco hablado en minúsculas: sin puntuación, números escritos como palabras y muletillas conservadas.
- Decodificación con búsqueda por haces, modelo de lenguaje LSTM opcional y estimación de LM interno (ILME) para mejorar el WER.
- Ejecución en CPU de un solo hilo con ONNX int8, adecuada para dispositivos de borde.
- Integración con el ecosistema `sherpa-onnx` para despliegue en producción.
- No dispone de capacidades de visión, audio aparte de transcripción, tool calling ni razonamiento multi-paso.

## Casos de uso
- Transcripción en tiempo real en dispositivos de borde: el modelo puede ejecutarse en un único núcleo de CPU con ONNX int8 a RTF 0,020, lo que permite integrar subtitulado o dictado en dispositivos con recursos muy limitados y sin GPU.
- Subtitulado en directo de vídeo o retransmisiones en turco: la modalidad de bloques de 640 ms emite texto antes de terminar la frase, con una latencia controlada y sin necesidad de procesar el audio completo al final.
- Asistentes de voz embebidos: la salida en forma hablada y en minúsculas simplifica el postprocesado en comandos de voz y diálogos cortos, y el tamaño de 19,9 M encaja en presupuestos de memoria pequeños.
- Telefonía y atención al cliente: la decodificación en streaming con bloques de 320 ms permite transcribir llamadas con latencia baja, útil para análisis en vivo o generación de transcripciones para sistemas de calidad.
- Dictado y accesibilidad: el modelo puede integrarse en aplicaciones de escritorio o móviles para dictado en turco, ejecutándose localmente con `sherpa-onnx` sin depender de servicios en la nube.
- Anonimización y cumplimiento en local: al ejecutarse en CPU y sin salida a red, permite transcribir audios sensibles en instalaciones propias, lo que encaja con requisitos de soberanía de datos.
- Procesamiento por lotes de grabaciones: la modalidad `offline-full-context` ofrece un WER menor (5,91 % en FLEURS con `balbal-normalizer`) para transcribir archivos ya almacenados donde la latencia no es crítica.

## Benchmarks y rendimiento
Resultados de WER (%) publicados en la documentación del modelo. `Damga` y `balbal` son dos normalizadores de referencia para comparar con otros modelos abiertos de turco.

| Decodificacion | Runtime | FLEURS Damga | FLEURS balbal | MediaSpeech Damga | MediaSpeech balbal | dev | test |
|---|---|---|---|---|---|---|---|
| 640 ms, greedy | PyTorch | 7,99 | 6,75 | 10,34 | 10,31 | 4,24 | 4,21 |
| 640 ms, beam 4 | PyTorch | 7,82 | 6,57 | 9,77 | 9,73 | 4,00 | 4,00 |
| 640 ms, beam 4 + LSTM LM + LODR | PyTorch | 6,86 | 5,77 | 8,94 | 8,89 | 3,67 | 3,59 |
| 640 ms, beam 8 + LSTM LM + ILME | PyTorch | 6,50 | 5,28 | 8,59 | 8,44 | 3,47 | 3,51 |
| 640 ms, greedy | ONNX int8 (`streaming-640ms`) | 8,05 | 6,80 | 10,22 | 10,23 | no disponible | no disponible |
| 320 ms, greedy | ONNX int8 (`streaming-320ms`) | 8,66 | 7,42 | 10,87 | 10,81 | no disponible | no disponible |
| full context, greedy | ONNX int8 (`offline-full-context`) | 7,09 | 5,91 | 8,73 | 8,71 | no disponible | no disponible |

Velocidad ONNX int8 en un hilo de CPU de escritorio con decodificación voraz: RTF 0,020 a 640 ms, 0,028 a 320 ms y 0,013 en contexto completo. La documentación menciona además una comparación con otros sistemas sobre los mismos clips (por ejemplo, Whisper large-v3 con 3,77 en FLEURS `balbal`), pero la tabla comparativa aparece truncada en la información disponible.

## Requisitos de hardware
- VRAM estimada: el modelo ASR tiene 19,9 M de parámetros, por lo que en precisión completa ocupa del orden de decenas de MB y en ONNX int8 bastante menos; el LM LSTM opcional añade 10,2 M de parámetros. No se publica un desglose exacto de memoria en la documentación.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y no requiere GPU.
- GPU de consumo: no aplica como requisito; cabe con holgura en cualquier GPU de consumo e incluso en hardware embebido.
- Opciones de despliegue: ONNX Runtime y `sherpa-onnx` (artefactos `streaming-640ms`, `streaming-320ms` y `offline-full-context`); el checkpoint original es PyTorch bajo `icefall`.
- Latencia y throughput: RTF 0,020 en un hilo de CPU de escritorio con ONNX int8 y bloques de 640 ms (decodificación voraz), es decir, unas 50 veces más rápido que el tiempo real; con bloques de 320 ms, RTF 0,028; en contexto completo, RTF 0,013.

## Comparativa con modelos similares

| Modelo | Parametros | Streaming | FLEURS `balbal` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkishai/zipformer-asr-turkish-v1` | 19,9 M (+10,2 M LM opcional) | Si (320 o 640 ms) | 5,28 (beam 8 + LSTM LM + ILME) | Apache 2.0 | Hugging Face, ONNX |
| `oayk/zipformer-asr-turkish-v1` | 19,9 M (+10,2 M LM opcional) | Si | 5,28 | Apache 2.0 | Hugging Face, modelo original del que derivan estos pesos |
| `mihuai/turkish-stt-66m-v2` | 66 M | No disponible en la información proporcionada | No disponible | No disponible | Hugging Face (referenciado por la documentación) |
| `balbal-v2` | No disponible | No disponible | No disponible | No disponible | Referenciado en la documentación |

## Limitaciones y advertencias
- Solo soporta turco; no es multilingüe.
- La salida no incluye puntuación, mayúsculas ni normalización de números (se escriben como palabras) y conserva muletillas, por lo que requiere postprocesado si se necesita texto formal.
- La licencia Apache 2.0 permite uso comercial, pero la documentación pide citar el trabajo original (`oayk/zipformer-asr-turkish-v1`) y no la réplica de `turkishai`.
- No se han publicado datos sobre sesgos, robustez frente a ruido, acentos o audio de baja calidad.
- Como todo sistema ASR, existe riesgo de errores de transcripción y de alucinación en segmentos de silencio o ruido, especialmente en modo streaming.
- El rendimiento en conjuntos fuera de dominio (dev/test internos no publicados) no puede verificarse de forma independiente.
- Los conjuntos de desarrollo y test internos utilizados en las tablas no se han publicado.

## Enlaces
- Hugging Face: https://huggingface.co/turkishai/zipformer-asr-turkish-v1
- Modelo original: https://huggingface.co/oayk/zipformer-asr-turkish-v1
- Versión fuente concreta: https://huggingface.co/oayk/zipformer-asr-turkish-v1/tree/adc8d7e604ee6aabd96ee3d67d7f41332547f478
- Ficha de prueba: https://turkishai-blog.static.hf.space/kartlar/zipformer-asr-turkish-v1.html
- Entrada de prueba: https://turkishai-blog.static.hf.space/kartlar/zipformer-asr-turkish-v1.html#dene
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Otros modelos: https://turkishai-blog.static.hf.space/modeller.html
- `icefall`: https://github.com/k2-fsa/icefall
- Conjunto FLEURS: https://huggingface.co/datasets/google/fleurs
- Normalizador Damga: https://pypi.org/project/damga/
- Normalizador balbal: https://github.com/erayyap/balbal/tree/main/balbal/normalizer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
