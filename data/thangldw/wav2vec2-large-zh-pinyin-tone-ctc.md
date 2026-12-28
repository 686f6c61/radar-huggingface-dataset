# thangldw/wav2vec2-large-zh-pinyin-tone-ctc

## Resumen

wav2vec2-large-zh-pinyin-tone-ctc es un modelo de reconocimiento fonetico del mandarin desarrollado por el usuario thangldw, derivado de TencentGameMate/chinese-wav2vec2-large mediante ajuste fino con CTC. Su objetivo no es la transcripcion de texto, sino la identificacion de iniciales, finales y tonos (pinyin con tono) para dar retroalimentacion de pronunciacion en la aplicacion Kowairo, un entrenador gratuito de pronunciacion orientado a hablantes nativos de vietnamita.

El modelo emite etiquetas a nivel de fonema en tramas de 20 ms, lo que permite senalar que inicial, final o tono se ha percibido en cada instante. Se distribuye en formato ONNX cuantizado a 4 bits (0,2 GB) para ejecucion con onnxruntime y onnxruntime-web, lo que facilita su despliegue tanto en servidor como en navegador.

Su relevancia actual radica en la combinacion de un rendimiento alto en la deteccion de tonos sobre habla nativa (96,6 % en test de FLEURS mandarin) con un tamano reducido y una licencia permisiva Apache-2.0. La precision sobre habla de aprendices no ha sido medida, lo que marca el principal limite de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder preentrenado para habla), cabeza CTC |
| Parametros totales | no disponible (modelo base wav2vec2-large; el repo pesa 0,2 GB en ONNX 4-bit) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz; tramas de salida de 20 ms) |
| Tipos de cuantizacion | 4-bit MatMul (pesos cuantizados a 4 bits en ONNX) |
| Idiomas soportados | chino mandarin (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_q4.onnx) y vocab.json |

## Arquitectura y entrenamiento

El modelo parte de TencentGameMate/chinese-wav2vec2-large, un encoder wav2vec2 preentrenado por Tencent sobre WenetSpeech, y se ajusta con una cabeza de clasificacion CTC sobre etiquetas de pinyin con tono. Las etiquetas provienen del pinyin de los corpus, aplicando sandhi tonal mediante pypinyin, de modo que el modelo aprende a reconocer la forma fonetica realmente pronunciada y no solo la transcripcion canonica.

El entrenamiento utiliza aproximadamente 300 horas de audio de tres corpus publicos: THCHS-30 (OpenSLR 18), AISHELL-3 (OpenSLR 93) y AISHELL-1 (OpenSLR 33), todos con licencia Apache-2.0. La entrada esperada es audio mono a 16 kHz, normalizado a media cero y varianza unitaria, con 0,2 s de silencio a ambos lados. El codigo de entrenamiento se encuentra en tools/zh-train/ del repositorio Kowairo. No se dispone de informacion sobre el uso de RLHF o DPO, ni sobre el numero exacto de tokens de entrenamiento mas alla de las horas de audio citadas.

## Capacidades

- Reconocimiento de iniciales, finales y tonos del mandarin como etiquetas CTC en tramas de 20 ms.
- Deteccion especifica de errores de tono: identifica cuando el tono percibido no coincide con el objetivo.
- Salida de probabilidades por fonema que pueden compararse contra una referencia para generar retroalimentacion de pronunciacion.
- Ejecucion en navegador mediante onnxruntime-web y en servidor mediante onnxruntime, gracias al formato ONNX 4-bit.
- No es un modelo de transcripcion de texto: no genera caracteres chinos ni texto libre, solo etiquetas foneticas.
- No se ha documentado soporte de tool calling, agentes, vision ni audio mas alla del reconocimiento fonetico.

## Casos de uso

- Entrenador de pronunciacion para aprendices de mandarin: el modelo compara la secuencia de iniciales, finales y tonos emitida con la pronunciacion objetivo y senala que segmento concreto falla, gracias a la granularidad de 20 ms.
- Retroalimentacion en tiempo real en aplicaciones web: al ejecutarse con onnxruntime-web y pesos 4-bit (0,2 GB), puede integrarse en el navegador del usuario sin enviar audio a servidores, reduciendo latencia y mejorando la privacidad.
- Evaluacion automatica de ejercicios de tonos: en una plataforma de idiomas, el modelo clasifica cada silaba y marca si el tono producido coincide con el esperado, con una tasa de deteccion de tono erroneo del 98,4 % en test sobre habla nativa.
- Herramientas de investigacion en fonetica del mandarin: permite extraer secuencias de fonemas con marcas temporales para estudios de produccion o de adquisicion de segundas lenguas.
- Integracion en aplicaciones moviles o de escritorio con recursos limitados: el modelo cuantizado a 4 bits cabe en entornos sin GPU dedicada y puede ejecutarse con onnxruntime en CPU.
- Sistemas de evaluacion de calidad de locucion o doblaje: verificar que un hablante produce los tonos e iniciales esperados en guiones de mandarin.
- Complemento a un sistema ASR: usar la salida fonetica del modelo como verificacion independiente de la transcripcion textual en pipelines de reconocimiento de voz.

## Benchmarks y rendimiento

Evaluacion sobre FLEURS mandarin (no usado en entrenamiento), con umbrales ajustados sobre una mitad del split y medidos sobre la otra, replicando el funcionamiento real de la aplicacion:

| Medida | Dev este modelo | Dev modelo anterior | Test este modelo | Test modelo anterior |
|---|---|---|---|---|
| Tono reconocido en habla nativa | 97,4 % | 85,8 % | 96,6 % | 85,3 % |
| Nativos marcados erroneamente | 2,1 % | 10,2 % | 2,6 % | 10,0 % |
| Tono erroneo detectado (tono objetivo intercambiado) | 98,8 % | 91,4 % | 98,4 % | 90,7 % |
| Iniciales y finales de nativos bajo umbral | 1,5 % | 4,2 % | 1,5 % | 3,7 % |

Las cifras corresponden solo a habla leida de hablantes nativos. La precision sobre habla de aprendices no ha sido medida.

## Requisitos de hardware

- Pesos cuantizados a 4 bits en ONNX: el repositorio ocupa 0,2 GB, por lo que el modelo cabe en CPU y en GPU de consumo con margen amplio.
- GPU recomendadas: no se especifican; al ser un modelo ONNX 4-bit, cualquier GPU compatible con onnxruntime (o incluso CPU) es suficiente. No es necesario A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, incluso en tarjetas de gama baja o en ejecucion solo con CPU.
- Opciones de despliegue: onnxruntime (servidor, Python, C++) y onnxruntime-web (navegador). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-large-zh-pinyin-tone-ctc | no disponible (base wav2vec2-large, ONNX 4-bit de 0,2 GB) | no disponible / etiquetas CTC en tramas de 20 ms | 96,6 % tono reconocido en test FLEURS mandarin | Apache-2.0 | Hugging Face |
| TencentGameMate/chinese-wav2vec2-large | wav2vec2-large (no disponible exacto) | no disponible | no disponible en la informacion | MIT | Hugging Face |
| Modelo anterior de Kowairo | no disponible | no disponible | 85,3 % tono reconocido en test FLEURS mandarin | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otras alternativas de reconocimiento fonetico del mandarin.

## Limitaciones y advertencias

- La evaluacion solo cubre habla leida de hablantes nativos; no hay mediciones de precision sobre habla de aprendices, que es precisamente el publico objetivo de la aplicacion.
- El modelo no transcribe caracteres chinos ni texto: solo emite etiquetas de pinyin con tono. No debe usarse como ASR general.
- Solo soporta mandarin (zh); no se ha documentado soporte de otros idiomas ni de variantes dialectales.
- La cuantizacion a 4 bits puede degradar ligeramente la precision frente a los pesos originales; no se han publicado cifras de esa degradacion.
- Advertencia de licencia: aunque el modelo se publica bajo Apache-2.0 y los pesos base llevan MIT, el preentrenamiento de Tencent se realizo sobre WenetSpeech, cuyos terminos son, segun el autor, de uso no comercial en la medida en que el proyecto conoce. Conviene revisar esos terminos antes de un uso comercial.
- La etiquetacion aplica sandhi tonal con pypinyin; puede no reflejar todas las variantes de pronunciacion de la lengua real.
- No se han publicado resultados de benchmarks adicionales (WER textual, MMLU u otros) porque el modelo no realiza esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangldw/wav2vec2-large-zh-pinyin-tone-ctc
- Modelo base: https://huggingface.co/TencentGameMate/chinese-wav2vec2-large
- Repositorio Kowairo: https://github.com/thangldw/kowairo
- Codigo de entrenamiento: tools/zh-train/ en el repositorio Kowairo
- Script de calibracion: tools/phoneme-calibrate-zh.py en el repositorio Kowairo
- Corpus THCHS-30 (OpenSLR 18), AISHELL-3 (OpenSLR 93) y AISHELL-1 (OpenSLR 33): disponibles en openslr.org
- Benchmark FLEURS mandarin: no se proporciona enlace en la informacion disponible
