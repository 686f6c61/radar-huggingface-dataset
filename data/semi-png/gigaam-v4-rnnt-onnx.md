# semi-png/gigaam-v4-rnnt-onnx

## Resumen

GigaAM v4 RNNT ONNX es una conversion a formato ONNX del modelo de reconocimiento automatico del habla GigaAM v4 (variante `v4_rnnt`) desarrollado por SaluteDevices (Sber). El modelo original es un sistema ASR end-to-end basado en arquitectura RNN-T (Recurrent Neural Network Transducer) que transcribe audio en ruso e ingles, e incluye una cabeza e2e que produce puntuacion, mayusculas y numeros en cifras directamente, sin post-procesado externo. Esta version concreta la publica el usuario semi-png para su transcriber de escritorio Trans-Shakal.

La relevancia de esta ficha radica en que el modelo se distribuye ya cuantizado y empaquetado en ONNX, lo que permite ejecutarlo en cualquier entorno con ONNX Runtime (CPU, DirectML, etc.) sin dependencia de PyTorch. El encoder en int8 ocupa 270 MB y el conjunto del repositorio 0,7 GB, lo que lo hace viable en hardware de consumo. La licencia es MIT tanto en el original como en este reempaquetado.

El modelo procesa audio a 16 kHz con features log-mel de 64 bins y ventanas de 40 ms por frame. Esta pensado para transcripcion de llamadas y audio de larga duracion, con un rendimiento medido de hasta x130 en tiempo real sobre GPU y x38 sobre CPU en una llamada de 5 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder + prediction network + joint), cabeza e2e |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 28 s en la verificacion; audio de hasta 5 min por llamada en las pruebas |
| Tipos de cuantizacion | int8 por bloques de 32 (encoder, MatMulNBits), decoder y joint sin cuantizar |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder int8, decoder, joint) + vocabulario SentencePiece en texto |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RNN-T clasica de tres componentes: un encoder que transforma las features log-mel (64 bins, 16 kHz, `n_fft = win = 320`, `hop = 160`, escala HTK, sin normalizacion, `log(clamp(x, 1e-9, 1e9))`) en representaciones de 320 dimensiones a razon de 40 ms por frame; una prediction network que opera paso a paso sobre el token anterior con estado oculto y de celda de 320 dimensiones; y una joint network que combina encoder y prediccion para producir logits sobre 1025 clases (1024 tokens mas blank). La cabeza e2e anade puntuacion, mayusculas y numeros en cifras.

La decodificacion es greedy RNN-T estandar, identica a `gigaam.decoding.RNNTGreedyDecoding`: se parte de `decoder(blank, 0, 0)`, en cada frame se evalua `joint(enc[t], pred)`, y si el resultado es blank se avanza de frame; en caso contrario se emite el token y se ejecuta `decoder(token, h, c)` sin avanzar frame, con un maximo de 10 simbolos por frame. El embedding de blank es cero, por lo que el primer paso equivale a `predict(None)`. No se dispone de informacion sobre el volumen de datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla end-to-end en ruso e ingles.
- Transcripcion con puntuacion, mayusculas y numeros en cifras gracias a la cabeza e2e, sin post-procesado.
- Procesamiento de audio de larga duracion por ventanas (probado con llamadas de 5 minutos).
- Decodificacion greedy RNN-T con manejo de tokens blank y multiples emisiones por frame.
- Ejecucion en CPU y GPU mediante ONNX Runtime (incluido DirectML en Windows).
- Manejo de terminos en ingles dentro de audio en ruso, aunque con riesgo de transliteracion a cirilico en cuantizaciones agresivas.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo procesa ventanas de audio de varios minutos con un rendimiento de x38 en CPU y x130 en GPU respecto al tiempo real, lo que permite transcribir llamadas completas en pocos segundos y con puntuacion y mayusculas listas para revision.
- Subtitulado y actas de reuniones en ruso: la cabeza e2e genera texto con formato (puntuacion, mayusculas, cifras) directamente, reduciendo el trabajo de post-edicion en la generacion de actas.
- Integracion en aplicaciones de escritorio: al estar en ONNX, se puede embeber en apps nativas con ONNX Runtime sin arrastrar PyTorch, como hace el transcriber Trans-Shakal.
- Procesamiento por lotes en servidores sin GPU: la variante int8 por bloques de 32 mantiene una precision del 99,6-100 % frente al modelo fp32 y corre a x38 en tiempo real sobre un Ryzen 7 7700X, adecuado para pipelines de transcripcion masiva.
- Reconocimiento de audio bilingue ruso-ingles: util en entornos donde se mezclan ambos idiomas, con la cautela de que los terminos en ingles pueden transliterarse en cuantizaciones per-tensor.
- Analitica de voz y mineria de texto: transcripcion de archivos historicos para busqueda, clasificacion o resumen posterior con modelos de lenguaje.
- Sistemas de accesibilidad: dictado y transcripcion en tiempo real en aplicaciones de escritorio con GPU de consumo (probado con RTX 4070 Ti via DirectML).

## Benchmarks y rendimiento

Precision frente al modelo PyTorch original (mismas ventanas de 28 s, decodificacion greedy, comparacion de palabras sin mayusculas ni puntuacion):

| Encoder | Clip de 30 s | 3 llamadas de 5 min | Notas |
|---|---|---|---|
| fp32 (952 MB, no publicado) | 100 % | 100 / 100 / 100 % | Referencia |
| Este: int8 bloques de 32 | 100 % | 99,6 / 100 / 99,9 % | Publicado |
| int8 bloques de 128 | 100 % | 99,6 / 99,8 / 99,6 % | Alternativa |
| int8 per-channel | 100 % | 98,8 / 99,7 / 99,2 % | DirectML cae a CPU: 7x mas lento en GPU |
| int8 per-tensor | no disponible | 97,1 / 99,5 / 98,2 % | Terminos en ingles transliterados a cirilico |

Velocidad en una llamada de 5 min (multiplicador sobre tiempo real):

| Plataforma | CPU | GPU |
|---|---|---|
| Windows (Ryzen 7 7700X / RTX 4070 Ti, DirectML) | x38 | x130 |
| Apple M5 | x74 | no disponible |

No se han publicado resultados de benchmarks academicos (WER sobre datasets estandar, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el encoder int8 ocupa 270 MB en disco; el conjunto del repositorio son 0,7 GB. La huella en memoria es reducida y cabe en cualquier GPU de consumo.
- GPU recomendadas: RTX 4070 Ti probada con DirectML a x130 en tiempo real; cualquier GPU con soporte de ONNX Runtime (DirectML, CUDA) es valida. No se documentan requisitos minimos.
- Cabe en GPU de consumo: si, dado el tamano del encoder int8 y de los componentes decoder (5 MB) y joint (1,3 MB).
- Opciones de despliegue: ONNX Runtime (CPU, DirectML); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: x38 en CPU (Ryzen 7 7700X) y x130 en GPU (RTX 4070 Ti, DirectML) sobre una llamada de 5 min; x74 en CPU Apple M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM v4 RNNT ONNX (este) | no disponible | ventanas de 28 s / audio largo | ru, en | MIT | ONNX int8 |
| GigaAM v4 (original, PyTorch) | no disponible | ventanas de 28 s / audio largo | ru, en | MIT | PyTorch (fp32) |
| Whisper (variantes) | no disponible en la informacion | no disponible | multilingue | MIT | PyTorch, ONNX, GGUF |
| Wav2Vec2 / otros ASR | no disponible en la informacion | no disponible | varios | variable | variable |

No se dispone de datos comparativos de rendimiento (WER) frente a Whisper u otros sistemas ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no es multilingue.
- En cuantizaciones per-tensor los terminos en ingles pueden transliterarse a cirilico ("Android" a "андроид"), degradando la precision al 97,1-99,5 % en llamadas largas.
- La decodificacion es greedy, sin beam search ni rescoring, lo que limita la precision frente a sistemas con decodificacion mas sofisticada.
- El modelo esta pensado para ventanas de audio; no se documenta el comportamiento en audio muy largo sin segmentacion.
- Es un reempaquetado de pesos: el mantenimiento y los posibles fallos dependen del autor del repositorio (semi-png), no de SaluteDevices.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o terminologia tecnica no vista en entrenamiento; no se dispone de datos de sesgo.
- Licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base y citar a SaluteDevices.
- No se documentan limitaciones especificas de sesgo en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/semi-png/gigaam-v4-rnnt-onnx
- Modelo base en Hugging Face: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio oficial de GigaAM (SaluteDevices): https://github.com/salute-developers/GigaAM
- Transcriber Trans-Shakal: https://semipng.ru/trans-shakal
