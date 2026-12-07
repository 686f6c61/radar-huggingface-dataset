# veripazari/ufakzeka-kulak

## Resumen

ufakzeka-kulak es un modelo de reconocimiento automatico del habla (ASR) para turco, desarrollado originalmente por ufak AI y archivado por VeriPazari. Se trata de un modelo pequeno, de solo 31,59 millones de parametros, disenado para transcripcion de voz a texto en turco que funciona de forma totalmente offline sobre CPU. Su relevancia radica en que combina un tamano muy reducido con una licencia Apache-2.0 permisiva y una precision competitiva (WER normalizado de 0,0921 en FLEURS turco), lo que lo hace adecuado para despliegues en dispositivos de borde y entornos sin conectividad.

La arquitectura se basa en un codificador FastConformer de 16 capas con anchura 256 y 4 cabezas de atencion, con un factor de reduccion temporal de 8, que alimenta simultaneamente un decodificador Token-and-Duration Transducer (TDT) y una cabeza CTC. El modelo se entreno desde cero sobre un corpus de aproximadamente 4.696 horas de audio turco y se distribuye en multiples formatos (NeMo, transformers, sherpa-onnx, GGUF y MLX), lo que facilita su integracion en distintos runtimes.

El modelo esta pensado para escenarios donde importan la licencia comercial clara, el origen conocido de los datos de entrenamiento y la capacidad de ejecucion offline en portatiles, servidores o navegador. No es un modelo de streaming ni realiza diarizacion de hablantes, y su rendimiento cae de forma notable en habla conversacional espontanea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decodificador TDT y cabeza CTC |
| Parametros totales | 31.594.087 (31,59 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa un segmento de audio por inferencia, sin ventana de tokens declarada) |
| Tipos de cuantizacion | float32, int8 (sherpa-onnx), f32 y q8_0 (GGUF), float32/bfloat16 en MLX |
| Idiomas soportados | turco (tr) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | .nemo, safetensors (transformers-tdt/, transformers-ctc/), ONNX (sherpa-onnx-tdt/, sherpa-onnx-ctc/), GGUF (gguf/), MLX (mlx/) |

## Arquitectura y entrenamiento

El modelo emplea un codificador FastConformer de 16 capas, anchura 256, 4 cabezas de atencion y un factor de reduccion temporal de 8. Sobre la salida del codificador se situan dos cabezas: un decodificador Token-and-Duration Transducer (TDT) con duraciones 0, 1, 2, 3 y 4, y una cabeza CTC independiente. El vocabulario es SentencePiece BPE con 1.024 piezas, entrenado exclusivamente sobre los textos de entrenamiento tras el proceso de decontaminacion. La entrada es audio mono a 16.000 Hz con 80 caracteristicas log-mel, procesando un segmento de habla por inferencia.

El entrenamiento se realizo desde cero sobre un corpus de aproximadamente 4.696,2 horas, compuesto por espnet/yodas_owsmv4, espnet/yodas3, espnet/yodas2, issai/Turkish_Speech_Corpus, cloud0day3/antalia-voice-corpus y cloud0day3/alania-speech-captions-tr. De las horas de YODAS, 4.326,6 fueron reetiquetadas mediante un reconocedor y verificadas por otro cuando el subtitulo del cargador no coincidia con el texto, de modo que los errores en los que ambos coincidieron permanecen en el texto de entrenamiento. El entrenamiento consumio 52,3 horas de sesion en GPU A100 de 80 GB, incluyendo configuracion, pasadas de validacion y guardado de checkpoints. No se menciona uso de RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en turco con salida en escritura latina, mayusculas, puntos, comas, signos de interrogacion, apostrofos y guiones intra-palabra.
- Decodificacion dual: TDT (token-and-duration transducer) y CTC, con pesos compartidos entre ambas cabezas.
- Ejecucion offline sobre CPU, sin dependencia de servicios en la nube.
- Multiples runtimes: NeMo 3.0.0, transformers 5.20.1, sherpa-onnx 1.13.8, parakeet.cpp v0.6.1 (GGUF) y parakeet-mlx 0.5.3 (MLX).
- Normalizacion de puntuacion: los signos de exclamacion se mapean a punto y los punto y coma o dos puntos a coma; los numeros se escriben como palabras; los caracteres con circunflejo se escriben sin el.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No realiza diarizacion ni identificacion de hablantes; no se han evaluado marcas de tiempo por palabra.
- No es un modelo de streaming: procesa un unico segmento de habla por inferencia.

## Casos de uso

- Transcripcion offline en portatiles: el modelo cabe en CPU y funciona sin conexion, por lo que se puede integrar en herramientas de escritorio para dictado o conversion de notas de voz a texto en turco, con la ventaja de una licencia Apache-2.0 y un origen de datos conocido.
- Subtitulado de videos en turco: dividiendo el audio con deteccion de actividad de voz (VAD) en segmentos con unos cientos de milisegundos de silencio alrededor, se pueden generar subtitulos con puntuacion basica; es adecuado por su bajo coste computacional y su capacidad de ejecucion en servidor sin GPU.
- Procesamiento por lotes en servidor: al distribuirse en formato ONNX (sherpa-onnx) y GGUF (parakeet.cpp), se puede desplegar en pipelines de transcripcion masiva sobre CPU, con cuantizacion int8 o q8_0 para reducir memoria y aumentar throughput.
- Aplicaciones web en el navegador: la disponibilidad en sherpa-onnx y MLX permite ejecutar la inferencia en el cliente, lo que resulta util para aplicaciones de accesibilidad o transcripcion local sin enviar audio a terceros.
- Archivado y busqueda de audio: transcripcion de grabaciones historicas o corpora de voz en turco para indexacion y busqueda textual, aprovechando el WER de 0,0916 en Common Voice 27.0 y 0,0921 en FLEURS turco en habla leida.
- Investigacion en ASR de bajos recursos: al ser un modelo pequeno, entrenado desde cero y con licencia permisiva, sirve como linea base reproducible para experimentos de destilacion, cuantizacion o adaptacion a dominio en turco.
- Integracion en dispositivos de borde: su tamano de 31,59 M de parametros y su soporte de int8/q8_0 lo hacen viable en hardware con recursos limitados para asistentes de voz locales en turco.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| FLEURS Turkish (test) | WER normalizado | 0,0921 |
| FLEURS Turkish (test) | CER normalizado | 0,0335 |
| Common Voice Scripted Speech 27.0 Turkish (test) | WER normalizado | 0,0916 |
| Common Voice Scripted Speech 27.0 Turkish (test) | CER normalizado | 0,0242 |

Datos adicionales aportados en la model card:

| Conjunto | Metrica | Valor |
|---|---|---|
| Real-TurnTurk (6 hablantes, habla conversacional) | WER normalizado | 0,3807 |
| FLEURS Turkish (test) | Recall de comas | 0,359 |
| FLEURS Turkish (test) | Recall de puntos | 0,839 |
| Common Voice 27.0 Turkish (test) | Recall de comas | 0,612 |
| Common Voice 27.0 Turkish (test) | Recall de puntos | 0,939 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta disenado para ejecucion en CPU. El fichero NeMo ocupa 126.955.520 bytes (unos 127 MB) en float32.
- GPU recomendadas: el entrenamiento se realizo en A100 de 80 GB, pero para inferencia no se requiere GPU; cualquier GPU moderna puede ejecutarlo, aunque no es necesario.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.), aunque su uso previsto es CPU.
- Opciones de despliegue: NeMo 3.0.0, transformers 5.20.1, sherpa-onnx 1.13.8, parakeet.cpp v0.6.1 (GGUF) y parakeet-mlx 0.5.3 (MLX).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de ASR en turco con los que establecer una comparacion cuantitativa fiable. La model card no incluye una tabla comparativa con otros modelos. Por tanto, la comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ufakzeka-kulak | 31,59 M | no disponible | Apache-2.0 | Hugging Face (multiples formatos) |
| Alternativas de ASR turco | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo turco: no se han evaluado otros idiomas ni mezclas de turco con otras lenguas.
- Procesa un unico segmento de habla por inferencia; no es un modelo de streaming. Los segmentos cortados justo en el limite del habla pueden producir salidas sin mayusculas ni puntuacion.
- No identifica quien habla; no se han evaluado marcas de tiempo por palabra.
- Los numeros se escriben como palabras, por lo que una aplicacion que necesite digitos debe convertirlos.
- Las comas se pierden con frecuencia: recall de 0,359 en FLEURS y 0,612 en Common Voice 27.0 (frente a 0,839 y 0,939 para los puntos).
- El habla conversacional es mucho mas dificil: WER normalizado de 0,3807 en Real-TurnTurk frente a 0,0921 en FLEURS; el intervalo es amplio por el reducido numero de hablantes.
- Parte de los textos de entrenamiento de YODAS (4.326,6 de 4.696,2 horas) fueron generados por un reconocedor y verificados por otro; los errores en los que ambos coincidieron permanecen en el texto de entrenamiento.
- No se ha medido la precision por genero, edad o acento regional del hablante.
- Cada runtime tiene sus propias limitaciones, listadas en la seccion "Known limitations" de la model card original.
- El modelo no esta destinado a identificacion, seguimiento o perfilado de hablantes, ni al procesamiento de transcripciones sobre una persona sin control de otra.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datasets de entrenamiento si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/ufakzeka-kulak
- Fuente original: https://huggingface.co/ufakai/ufakzeka-kulak
- Plataforma del compilador: https://veripazari.com.tr
- Demo: https://kulak.ufakzeka.com
- Paper FastConformer (arxiv:2311.17741): https://arxiv.org/abs/2311.17741
- Paper relacionado (arxiv:2310.02943): https://arxiv.org/abs/2310.02943
- Paper relacionado (arxiv:2611.03605): https://arxiv.org/abs/2611.03605
