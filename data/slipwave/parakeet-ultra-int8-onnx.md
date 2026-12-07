# slipwave/parakeet-ultra-int8-onnx

## Resumen

Parakeet Ultra int8 ONNX es una versión cuantizada a 8 bits del modelo de reconocimiento automático del habla Parakeet Ultra, desarrollado originalmente por Moondream a partir de parakeet-tdt-0.6b-v3 de NVIDIA. La conversión y cuantización la ha realizado Slipwave Group LLC para Speakey, una aplicación de dictado que se ejecuta en el propio ordenador del usuario, donde este modelo ocupa el rol de modelo "Small" para equipos que ejecutan el reconocimiento en la CPU.

El modelo emplea una arquitectura TDT (Token-and-Duration Transducer), una variante de los transductores RNN que predice conjuntamente tokens y duraciones, lo que le permite transcribir audio de forma eficiente sin necesidad de un modelo de lenguaje externo. El resultado de la cuantización reduce el tamaño en disco de 2,55 GB a 0,94 GB y aproximadamente a la mitad el tiempo de decodificación en procesador de escritorio, con una degradación de precisión muy contenida en inglés.

Es relevante ahora porque demuestra que es posible desplegar ASR multilingüe de calidad en hardware consumer sin GPU, manteniendo el mismo diseño de ficheros que otras conversiones ONNX populares, lo que facilita la integración en aplicaciones de dictado, subtitulado y transcripción local. Soporta 25 idiomas europeos y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder + decoder joint, exportado a ONNX |
| Parametros totales | no disponible (repo de 0,9 GB en int8; modelo completo 2,55 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica solo en multiplicaciones de matrices (217 en encoder, 3 en decoder), QInt8 con escala por canal de salida; convoluciones, LSTM del decoder y embeddings en float32 |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.onnx + encoder-model.onnx.data + decoder_joint-model.onnx + vocab.txt) |

## Arquitectura y entrenamiento

El modelo subyacente es un transductor TDT, una arquitectura que combina un encoder acústico con un decoder que predice de forma conjunta el siguiente token y su duración. Esta formulación permite emitir varios tokens por fotograma y reducir el coste computacional frente a transductores RNN clásicos. La conversión a ONNX separa el encoder (con pesos externos en `.data`) y el decoder joint, manteniendo el vocabulario original de NVIDIA en `vocab.txt` y el tokenizer v3 sin cambios.

La cuantización se realizó con onnxruntime 1.32.0 mediante `quantize_dynamic`, aplicando enteros de 8 bits con signo únicamente a las multiplicaciones de matrices y dejando en float32 todas las convoluciones, la LSTM del decoder y los embeddings, ya que cuantizar estos componentes degradaba notablemente la precisión. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional en la model card proporcionada.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos (inglés, alemán, francés, español, italiano, portugués, ruso, ucraniano, croata, esloveno, letón, lituano, estonio, finés, sueco, danés, neerlandés, polaco, checo, eslovaco, húngaro, rumano, búlgaro, griego y maltés).
- Reconocimiento de palabras personalizadas y vocabulario propio, según la evaluación "own words" del autor.
- Manejo de homófonos con degradación mínima respecto al modelo completo.
- Ejecución en CPU sin GPU, con latencia aproximadamente la mitad que la versión float del mismo modelo.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Dictado local en aplicaciones de escritorio: integrado como modelo "Small" en Speakey, transcribe la voz del usuario en el propio ordenador sin enviar audio a la nube, aprovechando su tamaño reducido y su decodificación rápida en CPU.
- Subtitulado automático de vídeos y pódcasts: permite generar transcripciones con marcas temporales en varios idiomas europeos en máquinas sin GPU, adecuado para flujos de postproducción ligeros.
- Transcripción de reuniones y notas de voz: su soporte multilingüe y su bajo coste de inferencia permiten procesar grabaciones largas en portátiles convencionales.
- Accesibilidad y entrada por voz: útil para usuarios con dificultades motoras que necesitan dictar texto en sistemas donde no hay acelerador gráfico disponible.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX e int8, puede desplegarse en contenedores CPU-only para transcribir grandes volúmenes de audio con coste energético bajo.
- Investigación en ASR multilingüe de bajo consumo: sirve como referencia para estudiar el impacto de la cuantización int8 en transductores TDT sobre distintos idiomas.

## Benchmarks y rendimiento

Resultados de tasa de error por palabra (WER) medidos por el autor, comparando el modelo completo y la versión int8 con el mismo decoder y normalización de texto:

| Conjunto | Clips | Modelo completo | int8 | Diferencia (puntos) |
|---|---|---|---|---|
| LibriSpeech test-clean | 2.620 | 2,12% | 2,15% | +0,02 |
| VoxPopuli (inglés) | 1.842 | 7,20% | 7,27% | +0,07 |
| FLEURS (inglés) | 647 | 5,14% | 5,16% | +0,02 |
| Homófonos | 75 | 4,10% | 4,14% | +0,04 |
| Palabras propias | 147 | 4,72% | 4,56% | −0,16 |
| FLEURS alemán | 862 | 4,85% | 4,98% | +0,13 |
| FLEURS francés | 200 | 5,14% | 5,49% | +0,35 |
| FLEURS español | 200 | 4,00% | 4,09% | +0,10 |
| FLEURS italiano | 200 | 3,20% | 3,28% | +0,08 |
| FLEURS polaco | 200 | 6,19% | 6,57% | +0,38 |

El inglés se mantiene dentro de 0,07 puntos del modelo completo; francés y polaco son los que más pierden. No se generaron transcripciones vacías ni tokens `<unk>` en las 6.993 salidas evaluadas.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el modelo ocupa 0,94 GB en disco y puede cargarse íntegramente en memoria RAM.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Podría ejecutarse en GPU con onnxruntime, pero no se documentan requisitos.
- Cabe en GPU consumer: sí, por tamaño, aunque el caso de uso declarado es procesador.
- Opciones de despliegue: onnxruntime (versión 1.32.0 usada en la cuantización); compatible con cargadores que acepten el mismo layout que `istupakov/parakeet-tdt-0.6b-v3-onnx`.
- Latencia y throughput: aproximadamente la mitad de tiempo de decodificación que el modelo completo en un procesador de escritorio, según el autor; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| slipwave/parakeet-ultra-int8-onnx | no disponible (0,94 GB int8) | no disponible | 25 | CC-BY-4.0 | ONNX int8 |
| slipwave/parakeet-ultra-onnx | no disponible (2,55 GB) | no disponible | 25 | CC-BY-4.0 | ONNX float |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6B | no disponible | no disponible | CC-BY-4.0 | ONNX |
| moondream/parakeet-ultra | no disponible | no disponible | 25 | CC-BY-4.0 | no disponible |

La comparativa se limita a variantes del mismo linaje, ya que la información proporcionada no incluye otros modelos ASR comparables con datos de rendimiento.

## Limitaciones y advertencias

- La cuantización int8 está calibrada y medida en un procesador con VNNI (AMD Zen 4); en CPUs x86-64 sin VNNI (solo AVX2, por ejemplo Intel anteriores a la 11.ª generación o AMD anteriores a Zen 4) los pesos de 8 bits pueden saturar sumas intermedias y la precisión no ha sido medida en ese hardware.
- El autor indica que una variante con `reduce_range=True` para CPUs sin VNNI empeoró en polaco (+0,54 puntos), por lo que no se incluye.
- El francés y el polaco son los idiomas con mayor degradación frente al modelo completo (+0,35 y +0,38 puntos de WER respectivamente).
- Riesgo de alucinación en ASR: no se han reportado transcripciones vacías ni tokens `<unk>` en la evaluación, pero no se documentan métricas de inserción de texto no presente en el audio.
- No es una versión oficial de Moondream ni de NVIDIA; es una conversión de terceros.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Moondream, NVIDIA y los autores de la conversión.
- No se documentan sesgos por idioma, acento o dominio; la evaluación se limita a los conjuntos indicados.
- No se dispone de información sobre longitud máxima de audio procesable ni sobre el contexto del encoder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slipwave/parakeet-ultra-int8-onnx
- Conversión ONNX de referencia: https://huggingface.co/slipwave/parakeet-ultra-onnx
- Modelo base original: https://huggingface.co/moondream/parakeet-ultra
- Modelo NVIDIA de origen: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Layout ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Aplicación Speakey: https://speakey.io
