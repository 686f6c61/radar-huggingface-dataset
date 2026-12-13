# ToadLobe/ctg-wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8

## Resumen

ToadLobe/ctg-wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8 es una exportacion a ONNX con cuantizacion int8 del modelo facebook/wav2vec2-xlsr-53-espeak-cv-ft, desarrollado originalmente por Meta AI. No se trata de un modelo nuevo ni reentrenado: es una conversion pura de formato y precision de pesos, realizada por Cowboy Toad Games LTD, que mantiene intactos los pesos del modelo base. Su funcion es emitir log-probabilidades por fotograma sobre un vocabulario de 392 tokens foneticos IPA generados con eSpeak, lo que lo convierte en una herramienta de alineamiento forzado (forced alignment) de una secuencia de fonemas conocida contra audio grabado.

El modelo base emplea la arquitectura wav2vec2 con preentrenamiento XLSR-53 (multilingue, 53 idiomas) y una cabeza CTC afinada por los autores originales sobre Common Voice. Esta variante ONNX conserva exactamente esa arquitectura y ese comportamiento, pero reduce el peso del repositorio a 0,4 GB y elimina la dependencia de PyTorch en inferencia, lo que facilita su despliegue en entornos de produccion ligeros o en CPU.

Su relevancia actual radica en que permite ejecutar alineamiento fonetico multilingue con ONNX Runtime en CPU con cuantizacion dinamica, sin necesidad de GPU ni de framework de deep learning completo. Es una pieza util en pipelines de analisis de pronunciacion, subtitulado forzado y evaluacion de habla, aunque su naturaleza de conversion de formato implica que hereda todas las capacidades y limitaciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLSR-53) con cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio entre 400 muestras (25 ms) y 1.920.000 muestras (120 s) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime, solo capas MatMul y Gemm) |
| Idiomas soportados | no disponible (el modelo base XLSR-53 es multilingue, 53 idiomas, pero la model card no detalla la cobertura efectiva) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18), cuantizado a int8 |

## Arquitectura y entrenamiento

La arquitectura es wav2vec2 con preentrenamiento XLSR-53 y una cabeza CTC, tal como la definieron los autores originales. El modelo base fue afinado sobre Common Voice para reconocimiento fonetico zero-shot entre idiomas, segun el paper de Xu, Baevski y Auli (arXiv:2109.11680, 2021). La entrada es audio PCM mono a 16 kHz en float32, normalizado con media cero y varianza unitaria; la salida es un tensor `logprobs` de forma `[1, frames, 392]`, con un fotograma cada 20 ms y una ventana de 25 ms por fotograma. El ultimo token del vocabulario (`vocab.json`) es el blank de CTC.

Esta version concreta no introduce entrenamiento adicional ni cambios en los pesos: es una exportacion a ONNX opset 18 con cuantizacion dinamica int8 aplicada unicamente a las operaciones MatMul y Gemm mediante ONNX Runtime. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO, ya que la model card no lo detalla y corresponde al modelo base original.

## Capacidades

- Reconocimiento fonetico: emite log-probabilidades por fotograma sobre 392 tokens IPA de eSpeak, no texto ortografico.
- Alineamiento forzado: dada una secuencia de fonemas conocida, permite alinearla contra el audio mediante decodificacion CTC.
- Procesamiento multilingue: hereda el preentrenamiento XLSR-53 del modelo base (53 idiomas), aunque la model card no especifica la cobertura efectiva.
- Inferencia en CPU: la cuantizacion int8 y el formato ONNX permiten ejecucion sin GPU mediante ONNX Runtime con `CPUExecutionProvider`.
- Entrada de audio variable: acepta desde 400 muestras (25 ms) hasta 1.920.000 muestras (120 s) por inferencia.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo puramente acustico-fonetico.

## Casos de uso

- Evaluacion de pronunciacion: el modelo permite alinear la secuencia de fonemas esperada de una palabra o frase contra el audio del estudiante y detectar desviaciones foneticas, gracias a su salida CTC por fotograma cada 20 ms.
- Subtitulado forzado (forced alignment): util para sincronizar transcripciones existentes con el audio a nivel de fonema, sin necesidad de un ASR completo, aprovechando la salida de log-probabilidades por fotograma.
- Analisis fonetico en investigacion linguistica: permite extraer alineamientos precisos de corpus de habla multilingue en CPU, sin infraestructura GPU, gracias a la cuantizacion int8 y al formato ONNX.
- Preprocesamiento para sintesis de voz: la alineacion fonema-audio sirve para construir datasets de entrenamiento de TTS con duraciones por fonema.
- Deteccion de errores de pronunciacion en aprendizaje de idiomas: al comparar la secuencia fonetica emitida con la esperada, se pueden generar feedbacks concretos por fonema.
- Despliegue en entornos embebidos o sin PyTorch: al ser ONNX int8, puede integrarse en servicios ligeros o aplicaciones de escritorio que solo dispongan de ONNX Runtime, reduciendo el peso del repositorio a 0,4 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de PER (phoneme error rate), WER ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo cuantizado a int8 ocupa del orden de 0,4 GB, por lo que la VRAM necesaria es minima (no se dispone de cifra oficial).
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); no se requiere una GPU de gama alta.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna, e incluso en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con `CPUExecutionProvider` como opcion documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ToadLobe/ctg-wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8 | no disponible | audio hasta 120 s | ONNX int8 | Apache-2.0 | Conversion cuantizada del modelo base, orientada a CPU |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | no disponible | audio hasta 120 s (segun modelo base) | PyTorch (safetensors/bin) | Apache-2.0 | Modelo original de Meta AI, requiere PyTorch |
| Otros ASR multilingues (p. ej. Whisper) | no disponible | no disponible | varios | variable | Salida ortografica, no fonetica; no equivalente para alineamiento fonetico |

La comparativa directa con modelos ASR convencionales no es homogenea, ya que este modelo emite fonemas IPA y no texto. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- No es un modelo ASR de texto: su salida son log-probabilidades sobre tokens IPA de eSpeak, por lo que requiere un paso de decodificacion o alineamiento posterior para obtener texto.
- Hereda los sesgos y limitaciones del modelo base XLSR-53 y de Common Voice, incluida la cobertura desigual entre idiomas y acentos.
- Riesgo de alucinacion o errores de alineamiento en audio ruidoso, con solapamiento de hablantes o con fonemas fuera del inventario eSpeak.
- La model card no detalla los idiomas efectivamente soportados ni la calidad por idioma; la cobertura multilingue es una herencia del modelo base, no una garantia verificada en esta variante.
- La cuantizacion int8 puede introducir una ligera perdida de precision respecto al modelo original en float32; la model card no cuantifica esa degradacion.
- Licencia Apache-2.0: permite uso comercial, pero se debe mantener la atribucion a Meta AI y a Cowboy Toad Games LTD segun la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ToadLobe/ctg-wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Paper del modelo base (arXiv:2109.11680): https://arxiv.org/abs/2109.11680
