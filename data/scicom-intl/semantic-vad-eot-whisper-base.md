# Scicom-intl/semantic-vad-eot-whisper-base

## Resumen

Semantic-VAD whisper-base es un detector de fin de turno (end-of-turn detection) para agentes de voz, desarrollado por Scicom-intl. Recibe los ultimos 8 segundos de audio del interlocutor a 16 kHz y devuelve la probabilidad de que este haya terminado de hablar. A diferencia de los detectores basados en transcripcion, no necesita ASR: opera directamente sobre la senal de audio, por lo que puede responder en el mismo instante en que comienza una pausa.

Tecnicamente es un encoder de Whisper-base (unos 20 millones de parametros) al que se anade una cabeza de clasificacion ligera. Se distribuye en dos formatos: pesos PyTorch y un export int8 ONNX de 24 MB pensado para ejecutarse en un solo hilo de CPU, lo que lo hace apto para despliegues de telefonia y voice agents con recursos limitados.

Su relevancia practica esta en el endpointing: sustituye los temporizadores de silencio fijos por una decision semantica que reduce tanto las interrupciones indebidas (falsos cortes) como la latencia percibida tras un turno terminado. La revision del 3 de octubre de 2026 mejora la version anterior en el conjunto multilingue de LiveKit, aunque empeora ligeramente en el test de telefonia propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper-base con cabeza de clasificacion (audio-classification) |
| Parametros totales | ~20 M (encoder) mas cabeza ligera |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 8 s a 16 kHz (128.000 muestras) |
| Tipos de cuantizacion | int8 (ONNX), pesos PyTorch en precision original |
| Idiomas soportados | ms, en (evaluado ademas en el conjunto de 14 idiomas de LiveKit) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (model.int8.onnx) |
| Tamano del repositorio | 0.3 GB |
| Entrada | audio PCM float32 en [-1, 1] a 16 kHz, mono |
| Salida | probabilidad escalar de fin de turno |
| Modelo base | openai/whisper-base |
| Libreria | transformers, onnxruntime |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Whisper-base, que procesa espectrogramas Mel de 80 bandas sobre ventanas de 8 segundos, y anade una cabeza de clasificacion binaria que produce la probabilidad de fin de turno. Al trabajar solo con audio, evita la dependencia de un transcriptor y elimina la latencia adicional del ASR en el bucle del agente de voz.

El entrenamiento se realizo sobre el dataset propio Scicom-intl/semantic-vad-eot, orientado a deteccion semantica de pausas en conversaciones de voz, con especial atencion a dominios de telefonia. La model card no detalla el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles. La innovacion principal es el enfoque de VAD semantico sin transcripcion y el export int8 para un solo hilo de CPU, que permite ejecutar el detector en el mismo proceso del servidor de medios.

## Capacidades

- Deteccion de fin de turno en audio: devuelve una probabilidad calibrada de que el hablante haya terminado.
- Funcionamiento sin transcripcion: no requiere ASR ni texto intermedio.
- VAD semantico: distingue pausas internas del turno de pausas finales, no solo silencio.
- Endpointing de baja latencia: puede decidir en el momento en que empieza la pausa.
- Inferencia en CPU: export int8 ONNX de 24 MB para un solo hilo.
- Compatibilidad con LiveKit: evaluado con el benchmark eot-bench de LiveKit.
- Multilingue: soporte declarado de malayo (ms) e ingles (en), con evaluacion adicional en 14 idiomas.
- Integracion con transformers: uso del WhisperFeatureExtractor para el preprocesado.
- Orientado a telefonia: incluye un conjunto de test especifico de telefonia.

## Casos de uso

- Agentes de voz en atencion al cliente: el detector decide cuando el cliente ha terminado de hablar para que el agente responda sin esperar un temporizador de silencio fijo, reduciendo la latencia percibida y los cortes.
- Telefonia y centros de llamadas: con el export int8 ONNX en un hilo de CPU, puede desplegarse junto al servidor de medios sin GPU, ajustado al test de telefonia del autor.
- Integracion con LiveKit: se puede incorporar como componente de endpointing en pipelines de LiveKit, ya que se evalua con su benchmark eot-bench.
- Asistentes conversacionales multilingues: cubre ingles y malayo de forma nativa y se ha evaluado en 14 idiomas, util para agentes con trafico internacional.
- Sistemas de dictado y transcripcion en tiempo real: segmenta el audio en turnos antes de enviarlo al ASR, evitando fragmentar frases por pausas internas.
- Robots de voz interactivos y kioscos: al ser ligero (24 MB int8) y funcionar en CPU, cabe en dispositivos de borde con recursos limitados.
- Moderacion y analisis de llamadas: permite medir tiempos de turno y pausas por hablante en grabaciones, alimentando metricas de calidad conversacional.

## Benchmarks y rendimiento

La model card presenta resultados de LiveKit eot-bench (conjunto eot-bench-data, validacion, 14 idiomas) y de un test de telefonia propio. Menos es mejor en cortes y latencia; mas es mejor en AUC.

| Modelo | Telefonia: cortes a 300 ms | Telefonia: latencia a 5 % | Telefonia AUC | eot-bench: cortes a 300 ms | eot-bench: latencia a 5 % | eot-bench AUC |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo, int8 ONNX | 44.2 % | 1.803 ms | 0.847 | 26.5 % | 861 ms | 0.879 |
| Este modelo, PyTorch | 43.9 % | 1.785 ms | 0.848 | 25.0 % | 858 ms | 0.885 |
| Release anterior, int8 ONNX | 43.2 % | 1.803 ms | 0.850 | 28.3 % | 874 ms | 0.870 |
| Release anterior, PyTorch | 44.0 % | 1.810 ms | 0.847 | 27.2 % | 858 ms | 0.877 |
| LiveKit Turn Detector v1 | no ejecutado | no ejecutado | no ejecutado | 14.8 % | 688 ms | 0.941 |
| LiveKit Turn Detector v1-mini, audio | 61.6 % | 2.043 ms | 0.748 | 29.9 % | 924 ms | 0.840 |
| SmartTurn v3.2, CPU int8 | 69.6 % | 2.274 ms | 0.670 | 39.0 % | 914 ms | 0.789 |
| Scicom Semantic VAD, large, GPU | 40.7 % | 1.779 ms | 0.861 | 15.8 % | 718 ms | 0.937 |
| Solo temporizador de silencio | 77.6 % | 2.020 ms | no disponible | 54.9 % | 1.100 ms | no disponible |

Segun el autor, en int8 el modelo mejora al release anterior en 1,8 puntos de cortes y 13 ms de espera en el conjunto de LiveKit, pero empeora 1,0 punto en telefonia. En PyTorch supera al release anterior en ambos conjuntos. El AUC se mide a 0,2 s dentro de cada pausa.

## Requisitos de hardware

- Inferencia en CPU: el export int8 ONNX ocupa 24 MB y esta pensado para un unico hilo (intra_op_num_threads = 1).
- VRAM: no requiere GPU; en PyTorch el modelo completo ocupa del orden de decenas de MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no necesarias; cualquier GPU consumer (RTX 3060 o superior) sobra si se quiere acelerar la variante PyTorch.
- Despliegue: onnxruntime (CPUExecutionProvider) es la via recomendada; tambien transformers con los pesos PyTorch.
- Latencia: el modelo procesa ventanas de 8 s; la latencia de decision depende del bucle del agente y de la politica de umbral, no del coste de inferencia, que es minimo en un solo hilo.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Semantic-VAD whisper-base | ~20 M | 8 s a 16 kHz | Audio, sin transcripcion, int8 ONNX | apache-2.0 | Hugging Face |
| LiveKit Turn Detector v1 | no disponible | no disponible | Detector de turno de LiveKit | no disponible | LiveKit |
| LiveKit Turn Detector v1-mini (audio) | no disponible | no disponible | Version mini, audio | no disponible | LiveKit |
| SmartTurn v3.2 | no disponible | no disponible | Detector de turno en CPU int8 | no disponible | no disponible |
| Scicom Semantic VAD large | mayor que base | no disponible | Version large, requiere GPU | no disponible | no disponible |

En eot-bench-data, LiveKit Turn Detector v1 obtiene mejores cifras (14,8 % de cortes a 300 ms y AUC 0,941) que este modelo, aunque la comparacion no es completamente equivalente porque el modelo de LiveKit puede apoyarse en otras senales. Frente a SmartTurn v3.2 y al temporizador de silencio, el modelo de Scicom-intl reduce los cortes de forma clara.

## Limitaciones y advertencias

- Ventana fija de 8 s: no procesa contextos mas largos; pausas que dependan de informacion anterior pueden clasificarse mal.
- Idiomas declarados limitados a malayo e ingles; el resto de idiomas solo esta evaluado, no garantizado.
- En telefonia, el release anterior (revision release-2026-09-07) obtiene mejores cifras en int8; conviene evaluar ambos si el trafico es exclusivamente telefonico.
- Riesgo de falsos cortes: con la politica de umbral elegida, el modelo interrumpe un porcentaje de pausas internas (26,5 % a 300 ms en eot-bench-data), lo que puede degradar la experiencia si no se ajusta el umbral.
- No es un modelo generativo: no produce texto ni razonamiento; su unica salida es una probabilidad.
- Dependencia de la calibracion del umbral y de la politica de timeout del agente para obtener las cifras publicadas.
- Sesgos: la model card no documenta analisis de sesgos por acento, edad, genero o ruido de canal; no disponible.
- Licencia apache-2.0: permite uso comercial, pero se recomienda verificar los terminos del modelo base Whisper y del dataset de entrenamiento.
- El modelo tiene pocas descargas y likes en Hugging Face, por lo que la validacion externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/semantic-vad-eot-whisper-base
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Scicom-intl/semantic-vad-eot
- Benchmark de LiveKit: https://github.com/livekit/eot-bench
- Conjunto de evaluacion de LiveKit: https://huggingface.co/datasets/livekit/eot-bench-data
- Revision anterior: https://huggingface.co/Scicom-intl/semantic-vad-eot-whisper-base/tree/release-2026-09-07
