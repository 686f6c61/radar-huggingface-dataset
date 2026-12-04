# Tdhdcd/gigaam-multilingual-v2-rnnt-stream-int8-onnx

## Resumen

GigaAM Multilingual v2 RNN-T stream int8 ONNX es un paquete de reconocimiento automatico del habla (ASR) en streaming para 21 idiomas, derivado del modelo `multilingual_v2_rnnt` del proyecto GigaAM de Sber (salute-developers). El paquete lo publica el usuario Tdhdcd en Hugging Face y contiene los grafos ONNX exportados con el codigo oficial de los autores, con el codificador cuantizado a int8 mediante ONNX Runtime. El modelo transcribe audio mono a 16 kHz y genera texto con puntuacion y mayusculas a medida que avanza el audio, lo que lo hace apto para dictado y subtitulado en tiempo real.

La relevancia de esta publicacion es la portabilidad: al estar en formato ONNX con un unico grafo de paso que acepta cualquier tamano de fragmento via `context_frames`, se puede desplegar en entornos sin PyTorch, incluidos dispositivos de borde, y el paquete completo ocupa 801 MB. El modelo cubre un conjunto idiomatico inusualmente amplio, con enfasis en lenguas de Rusia y Asia Central (ruso, kazajo, kirguis, uzbeko, bielorruso, bashkir, georgiano, armenio, turcomano, azerbaiyano, tayiko, tatar) junto a lenguas europeas (ingles, frances, espanol, aleman, italiano, neerlandes, polaco, portugues, rumano).

El modelo base es un RNN-T (transducer) con cabeza `e2e` y vocabulario SentencePiece de 4.026 piezas. El paquete incluye un frontend de preprocesado de audio, el paso del codificador, el predictor y el combinador (joint), mas el fichero de piezas. La licencia es MIT, heredada de los pesos originales de GigaAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con cabeza `e2e`, exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming con contexto dinamico via `context_frames`) |
| Tipos de cuantizacion | int8 dinamica solo en MatMul del paso del codificador (QInt8, per_channel=False); resto de grafos sin cuantizar |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (archivo tar ustar sin compresion con `frontend.onnx`, `step.onnx`, `decoder.onnx`, `joint.onnx`, `pieces.txt`) |
| Entrada de audio | mono, 16 kHz |
| Tamano del paquete | 801.853.440 bytes (0,8 GB) |
| Vocabulario | 4.026 piezas SentencePiece |
| Seleccion de idioma | vector `language_vector` [1, N]: posicion 0 = deteccion automatica, 1-21 = idioma forzado |

## Arquitectura y entrenamiento

El modelo subyacente es un RNN-T (transducer) con cabeza de salida `e2e` del proyecto GigaAM de Sber, en su variante `multilingual_v2_rnnt`. La arquitectura transducer combina un codificador acustico que procesa el audio en pasos, un predictor que modela la secuencia de tokens previa y un combinador (joint) que produce la distribucion sobre el vocabulario en cada paso. La cabeza `e2e` emite directamente texto con puntuacion y mayusculas, sin necesidad de un modelo de posprocesado separado.

El proceso de exportacion documentado por el autor es el siguiente: se carga el modelo con `gigaam.load_model("multilingual_v2_rnnt", fp16_encoder=False)` y se convierte a grafos ONNX con `GigaAMStreaming(model, 160).to_onnx(..., dynamic_context=True)`, lo que produce un grafo de paso que acepta cualquier tamano de fragmento definido por el input `context_frames`. Posteriormente se aplica cuantizacion dinamica de ONNX Runtime sobre las operaciones MatMul del paso del codificador con `QuantType.QInt8` y `per_channel=False`. El frontend de audio, el decoder y el joint se dejan en precision original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion practica del paquete es la separacion en cuatro grafos independientes y un fichero de vocabulario, lo que permite ejecutar el pipeline completo en un runtime ONNX sin dependencias de PyTorch, y el soporte de contexto dinamico que habilita streaming con latencia configurable.

## Capacidades

- Reconocimiento automatico del habla en streaming sobre audio mono a 16 kHz.
- Transcripcion en 21 idiomas, con deteccion automatica de idioma o seleccion explicita mediante el vector de idioma.
- Generacion de puntuacion y mayusculas directamente desde la cabeza `e2e`.
- Emision incremental de texto a medida que se procesa el audio (streaming real).
- Manejo de fragmentos de audio de tamano variable mediante el input `context_frames`.
- No soporta tool calling ni function calling: es un modelo puramente ASR.
- No dispone de modo de razonamiento, vision ni audio generativo.
- Capacidades multilingues limitadas a los 21 idiomas listados.

## Casos de uso

- Subtitulado en tiempo real: el modelo procesa fragmentos de audio de duracion configurable y emite texto con puntuacion de forma incremental, lo que permite generar subtitulos en directo para reuniones, webinars o retransmisiones en cualquiera de los 21 idiomas soportados.
- Dictado por voz en aplicaciones de escritorio y moviles: al estar en ONNX e int8, el paquete de 801 MB se puede integrar en aplicaciones nativas sin PyTorch, con el frontend incluido para el preprocesado del audio.
- Transcripcion de reuniones multilingues: la deteccion automatica de idioma (posicion 0 del vector) permite alternar entre hablantes de distintas lenguas sin configuracion manual, util en equipos distribuidos en Europa del Este y Asia Central.
- Atencion al cliente con analitica de voz: transcripcion de llamadas en ruso, kazajo, uzbeko o espanol para alimentar sistemas de analisis de sentimiento y control de calidad, con la ventaja de que el modelo cubre idiomas poco atendidos por los ASR comerciales.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en vivo en entornos de borde o sin conexion, gracias al formato ONNX y a la cuantizacion int8 que reduce los requisitos de computo.
- Archivado y busqueda de contenido audiovisual: transcripcion por lotes de grabaciones en 21 idiomas para indexacion y busqueda semantica, con la puntuacion y mayusculas ya incluidas en la salida.
- Investigacion en ASR multilingue: el paquete sirve como referencia reproducible para comparar el rendimiento de un transducer cuantizado a int8 frente al modelo original en fp16, dado que el autor documenta el proceso exacto de exportacion y los hashes SHA-256 de cada grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de error de palabra (WER) ni comparaciones con otros modelos. Tampoco se documentan latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa 801 MB en disco; el grafo del paso del codificador pesa 777 MB, por lo que la inferencia cabe holgadamente en GPUs con 2 GB o mas de VRAM. En CPU, el modelo int8 esta pensado para ejecutarse sin acelerador.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT), incluidas RTX 3060, RTX 4090, A100 y H100. Para streaming de baja latencia, una GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU o dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), ONNX Runtime con TensorRT, o cualquier runtime compatible con ONNX. No se distribuye en formato GGUF ni como modelo de Ollama o vLLM, ya que es un pipeline ASR con cuatro grafos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La latencia dependera del tamano de fragmento configurado en `context_frames` y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 RNN-T stream int8 ONNX (este) | no disponible | streaming dinamico | 21 | MIT | ONNX int8 |
| GigaAM v4 RNN-T stream int8 ONNX (Tdhdcd) | no disponible | streaming dinamico | no disponible | MIT | ONNX int8 |
| Whisper (OpenAI) | 39M a 1.550M | 30 s por ventana | ~99 | MIT | PyTorch, ONNX, GGUF |
| Vosk | no disponible | streaming | variable por modelo | Apache 2.0 | Kaldi/ONNX |

La comparativa con Whisper es la mas relevante: Whisper no es nativo de streaming y requiere procesar ventanas de 30 segundos, mientras que este paquete esta disenado para emision incremental. Frente a Vosk, la cobertura de lenguas de Rusia y Asia Central es mayor. No se dispone de datos de WER para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- No se han publicado tasas de error (WER) ni evaluaciones de calidad en la model card; el rendimiento real por idioma es desconocido.
- La cuantizacion int8 se aplica solo a las MatMul del paso del codificador; puede introducir una degradacion de precision no cuantificada respecto al modelo fp16 original.
- El modelo es exclusivamente ASR: no soporta tool calling, agentes, vision ni generacion de texto libre.
- La deteccion automatica de idioma (posicion 0) puede confundirse en audio con cambios de lengua o acentos marcados; para produccion conviene forzar el idioma cuando se conozca.
- El rendimiento en lenguas de bajos recursos (bashkir, tatar, turcomano, tayiko) no esta documentado y podria ser inferior al de ruso o ingles.
- El paquete se distribuye como archivo tar sin compresion; hay que verificar los hashes SHA-256 documentados antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular (Tdhdcd), no el equipo de GigaAM; la trazabilidad depende de los hashes publicados.
- La licencia MIT permite uso comercial, pero se hereda de los pesos originales de GigaAM; conviene revisar los terminos del proyecto salute-developers/GigaAM.
- No se documentan requisitos de normalizacion del audio mas alla de mono a 16 kHz; el frontend ONNX incluido asume ese formato.

## Enlaces

- Hugging Face: https://huggingface.co/Tdhdcd/gigaam-multilingual-v2-rnnt-stream-int8-onnx
- Repositorio GigaAM (salute-developers): https://github.com/salute-developers/GigaAM
- Paquete hermano GigaAM v4 RNN-T stream int8 ONNX: https://huggingface.co/Tdhdcd/gigaam-v4-rnnt-stream-int8-onnx
