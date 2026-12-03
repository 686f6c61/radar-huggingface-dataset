# Serkan007/openai-whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz, publicado originalmente por OpenAI y redistribuido en este repositorio de Hugging Face por el usuario Serkan007 bajo licencia MIT. Se trata de una version podada y reajustada de Whisper large-v3: mantiene el encoder intacto pero reduce las capas del decoder de 32 a 4, lo que rebaja el total de parametros a aproximadamente 809 millones y acelera notablemente la inferencia a cambio de una degradacion menor de la calidad de transcripcion.

El modelo resuelve el problema de transcribir y traducir audio en mas de 90 idiomas en regimen zero-shot, gracias a un entrenamiento original sobre mas de 5 millones de horas de audio etiquetado. Su relevancia actual radica en que ofrece una relacion calidad/latencia muy favorable para despliegues en produccion, incluidos entornos con GPU de consumo, manteniendo el soporte multilingue amplio y la prediccion automatica del idioma de origen.

La arquitectura es un transformer encoder-decoder de tipo seq2seq orientado a audio, con ventana de contexto de audio de 30 segundos por segmento y decodificacion autorregresiva de hasta 448 tokens por pasada. El repositorio ocupa 1,6 GB en formato safetensors y es compatible con la libreria transformers y con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (Whisper) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento; hasta 448 tokens de salida por pasada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con fp16, fp32 e int8 via herramientas externas) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Whisper large-v3-turbo es una variante podada de Whisper large-v3. La poda afecta exclusivamente al decoder: se reduce de 32 a 4 capas, mientras que el encoder conserva su profundidad original. Este desequilibrio encoder/decoder es la clave de su eficiencia, ya que la mayor parte del coste computacional en ASR recae en el encoder sobre la señal de audio, y el decoder ligero acelera la generacion autorregresiva de texto. El resultado es un modelo de unos 809 millones de parametros, frente a los 1.550 millones de large-v3.

El entrenamiento original de Whisper se realizo sobre mas de 5 millones de horas de audio etiquetado, con una supervision debil a gran escala que le confiere una fuerte capacidad de generalizacion zero-shot a dominios y datasets no vistos. La model card no detalla la composicion exacta del dataset ni si hubo fases de RLHF o DPO; Whisper se entrena con aprendizaje supervisado estandar de seq2seq. Entre las innovaciones destacables estan la prediccion automatica del idioma, la decodificacion con temperature fallback, el filtrado por umbral de compresion (compression ratio threshold) y la generacion de marcas temporales a nivel de frase y de palabra.

## Capacidades

- Transcripcion automatica del habla (ASR) en 99 idiomas, con deteccion automatica del idioma de origen.
- Traduccion de voz a texto en ingles desde cualquiera de los idiomas soportados (tarea `translate`).
- Generacion de marcas temporales a nivel de frase (`return_timestamps=True`) y a nivel de palabra (`return_timestamps="word"`).
- Manejo de audio de longitud arbitraria mediante segmentacion interna en ventanas de 30 segundos.
- Procesamiento por lotes de multiples ficheros de audio con el parametro `batch_size`.
- Decodificacion configurable: beam search, temperature fallback, condicionamiento sobre tokens previos, umbrales de logprob y de no-speech.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente ASR.
- No procesa vision ni audio generativo; su salida es exclusivamente texto.

## Casos de uso

- Transcripcion de reuniones y videoconferencias: el modelo gestiona audio de duracion arbitraria mediante segmentacion en ventanas de 30 segundos y puede devolver marcas temporales por frase, lo que permite generar actas alineadas con el audio y atribuir intervenciones por marca de tiempo.
- Subtitulado automatico multilingue: con `return_timestamps="word"` se obtienen marcas a nivel de palabra, adecuadas para generar ficheros de subtitulos sincronizados en cualquiera de los 99 idiomas soportados, incluido el castellano.
- Traduccion de contenido audiovisual al ingles: la tarea `translate` convierte directamente audio en otros idiomas a texto en ingles, util para internacionalizar podcasts o cursos sin pasar por un pipeline separado de traduccion de texto.
- Atencion al cliente con analitica de llamadas: transcripcion por lotes de grabaciones de call center para alimentar sistemas de analisis de sentimiento, busqueda semantica o cumplimiento normativo, aprovechando la velocidad del decoder podado para procesar grandes volumenes.
- Generacion de actas y notas en entornos sanitarios o legales: la transcripcion con marcas temporales y deteccion de silencios (`no_speech_threshold`) permite separar turnos de habla y descartar fragmentos sin voz, reduciendo ruido en documentos finales.
- Accesibilidad: conversion de contenido hablado en texto para personas con discapacidad auditiva, con soporte de mas de 90 idiomas que cubre comunidades linguisticas minoritarias poco atendidas por otros sistemas ASR.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de archivos historicos o de archivos de medios para construir indices de busqueda textual, donde el throughput del modelo turbo reduce el coste por hora de audio procesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de WER (word error rate) ni comparaciones numericas con otros modelos; solo menciona cualitativamente una "degradacion menor de la calidad" respecto a large-v3 a cambio de una mayor velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los pesos, mas overhead de activaciones y del pipeline; en la practica suele requerir entre 2 y 4 GB segun la longitud del audio y el tamano de lote.
- En fp32, la huella de pesos ronda los 3,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y GPUs integradas de portatiles recientes con suficiente memoria compartida.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4 GB o mas; tambien puede ejecutarse en CPU con `torch_dtype=torch.float32`, a costa de mayor latencia.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (el repositorio esta marcado como compatible con endpoints), y herramientas de inferencia optimizada como faster-whisper o whisper.cpp, aunque estas ultimas no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; la model card solo indica que es "mucho mas rapido" que large-v3 gracias a la reduccion del decoder de 32 a 4 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v3-turbo (este repo) | ~809 M | 30 s por segmento | 99 | MIT | Hugging Face, transformers |
| Whisper large-v3 | ~1.550 M | 30 s por segmento | 99 | MIT | Hugging Face, transformers |
| Whisper large-v3-turbo (original OpenAI) | ~809 M | 30 s por segmento | 99 | MIT | Hugging Face, transformers |

La comparativa se limita a las variantes de la propia familia Whisper, ya que la informacion proporcionada no incluye datos de otros sistemas ASR como Wav2Vec2, Conformer o modelos comerciales. Frente a large-v3, este modelo reduce parametros a la mitad aproximadamente y acelera la decodificacion, con una calidad ligeramente inferior segun la model card.

## Limitaciones y advertencias

- La reduccion del decoder de 32 a 4 capas implica una degradacion de calidad respecto a large-v3; la model card la califica de "menor" pero no cuantifica el impacto en WER.
- Riesgo de alucinacion en segmentos con silencio, ruido o audio musical; los umbrales `no_speech_threshold` y `compression_ratio_threshold` mitigan pero no eliminan este comportamiento.
- La ventana de contexto es de 30 segundos por segmento; audios mas largos requieren segmentacion externa o el manejo interno del pipeline, lo que puede introducir errores en las fronteras entre segmentos.
- Rendimiento desigual entre idiomas: los idiomas con menos datos de entrenamiento (por ejemplo, idiomas de bajos recursos incluidos en la lista de 99) presentan tasas de error superiores a las del ingles.
- Sesgos conocidos: el modelo puede reflejar sesgos presentes en los datos de entrenamiento, especialmente en la transcripcion de variedades dialectales o de habla no estandar.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor del repositorio es un redistribuidor (Serkan007) y no OpenAI; conviene verificar la procedencia de los pesos antes de desplegarlos en produccion.
- No dispone de funcionalidades de agente, tool calling ni razonamiento multi-paso; es exclusivamente un modelo ASR.
- El repositorio tiene un volumen muy bajo de descargas (41) y ningun "like", lo que sugiere poca validacion por parte de la comunidad; para produccion es preferible referenciar el repositorio oficial `openai/whisper-large-v3-turbo`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/openai-whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper: https://huggingface.co/papers/2212.04356 (Robust Speech Recognition via Large-Scale Weak Supervision)
- Discusion sobre large-v3-turbo en el repositorio de OpenAI: https://github.com/openai/whisper/discussions/2363
