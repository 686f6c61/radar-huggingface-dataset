# Xylolabs/whisper-base-QC

## Resumen

whisper-base-QC es una version cuantizada de openai/whisper-base preparada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo mantiene la arquitectura original de Whisper Base (encoder-decoder transformer para reconocimiento automatico de voz) e incluye un encoder de ventana de 30 segundos partido en dos shards y un decoder autorregresivo, ambos en precision W8A16. El objetivo es ejecutar transcripcion de voz en hardware Qualcomm con aceleracion NPU mediante ONNX Runtime QNN, en lugar de GPU o CPU generica.

El repositorio ocupa aproximadamente 0,2 GB y se distribuye con la libreria onnxruntime, con pesos en formato ONNX/QNN. La licencia es Apache-2.0, heredada del modelo base. Esta orientado a despliegues en dispositivos con Hexagon HTP, como la plataforma QCS6490 DragonWing, donde el autor reporta latencias de 348,7 ms para el encoder y 49,5 tokens por segundo en el decoder.

Su relevancia actual radica en que permite ejecutar ASR de Whisper en NPUs integradas de bajo consumo, un escenario habitual en dispositivos embebidos, IoT y edge computing, sin depender de infraestructura cloud ni de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper Base) |
| Parametros totales | no disponible (modelo base Whisper Base, ~74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, ja, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries |
| Libreria | onnxruntime (onnxruntime-qnn) |
| Tamano del repo | 0,2 GB |
| Modelo base | openai/whisper-base (commit e37978b90ca9) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-base: un encoder que procesa espectrogramas log-mel de 30 segundos y un decoder autorregresivo que genera tokens de texto. En esta version, el encoder se divide en dos shards y tanto encoder como decoder se cuantizan a W8A16 para su ejecucion en la NPU Hexagon mediante ONNX Runtime QNN. El decoder emplea una cache KV en UINT16.

No se dispone de informacion sobre el proceso de entrenamiento original de Whisper Base en la documentacion proporcionada, ni sobre datos adicionales, RLHF o fine-tuning. La cuantizacion se realizo sobre el checkpoint e37978b90ca9 de openai/whisper-base. El autor reporta paridad "char-exact" frente a FP32 en el encoder, lo que indica que la cuantizacion no degrada la salida a nivel de caracter en las pruebas realizadas.

## Capacidades

- Reconocimiento automatico de voz (ASR) sobre ventanas de audio de 30 segundos.
- Transcripcion multilingue con soporte para ingles, coreano, japones, chino y otros idiomas del modelo base.
- Decodificacion autorregresiva con cache KV en UINT16.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Inferencia en modo burst sobre Hexagon HTP v68.
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Transcripcion en dispositivos embebidos: el modelo se ejecuta en NPU Hexagon de plataformas como QCS6490, lo que permite ASR local en equipos de bajo consumo sin conexion a cloud.
- Subtitulado en tiempo real en edge: con un factor de tiempo real de 0,042 en el decoder y 348,7 ms de encoder para 30 segundos de audio, es adecuado para generar subtitulos con latencia baja en dispositivos con NPU Qualcomm.
- Asistentes de voz offline: integracion en dispositivos IoT o industriales que requieren transcripcion local por privacidad o falta de conectividad.
- Procesamiento de audio en camaras y sensores: transcripcion de audio capturado por dispositivos de vigilancia o monitorizacion con NPU integrada.
- Aplicaciones de accesibilidad: dictado y transcripcion en tiempo real en hardware movil o portatil con chip Qualcomm.
- Pipelines de analitica de voz en edge: extraccion de transcripciones en el dispositivo antes de enviar solo texto a sistemas centrales, reduciendo ancho de banda.
- Prototipado de ASR multilingue en plataformas Qualcomm: validacion de Whisper Base cuantizado en W8A16 sobre QNN antes de pasar a produccion.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (ventana 30 s) | QCS6490 DragonWing | W8A16 | 56,3 MB | 348,7 ms | char-exact vs FP32 |
| Decoder (AR=1, KV UINT16) | QCS6490 DragonWing | W8A16 | 51,1 MB | 49,5 tps (20,2 ms) | factor tiempo real 0,042 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, WER en datasets publicos) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, probado en QCS6490 DragonWing con HTP v68.
- VRAM: no aplica; el modelo usa memoria del sistema y la NPU Hexagon. Los binarios QNN ocupan 56,3 MB (encoder) y 51,1 MB (decoder).
- GPU recomendadas: no aplica; el modelo esta empaquetado para QNN/Hexagon, no para GPU generica.
- Compatibilidad con GPU consumer: no disponible; requiere onnxruntime-qnn y hardware Qualcomm compatible.
- Opciones de despliegue: onnxruntime con el proveedor de ejecucion QNN (onnxruntime-qnn), con script run_whisper_qc.py incluido en el repositorio.
- Latencia y throughput: 348,7 ms para el encoder de 30 segundos y 49,5 tokens por segundo en el decoder (20,2 ms por token) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| whisper-base-QC | ~74 M (base) | 30 s audio | ONNX/QNN | Apache-2.0 | NPU Qualcomm Hexagon |
| openai/whisper-base | ~74 M | 30 s audio | PyTorch/safetensors | Apache-2.0 | GPU/CPU |
| whisper-small | ~244 M | 30 s audio | PyTorch/safetensors | Apache-2.0 | GPU/CPU |
| whisper-tiny | ~39 M | 30 s audio | PyTorch/safetensors | Apache-2.0 | GPU/CPU |

La ventaja especifica de whisper-base-QC frente a los checkpoints originales es la ejecucion nativa en NPU Hexagon con cuantizacion W8A16 y paridad char-exact en el encoder. Frente a whisper-small y whisper-tiny, el tamano es intermedio y el enfoque es distinto: estos ultimos no estan empaquetados para QNN.

## Limitaciones y advertencias

- El modelo esta restringido a hardware Qualcomm con soporte QNN/Hexagon; no es ejecutable directamente en GPU o CPU generica sin conversion adicional.
- Ventana fija de 30 segundos por inferencia; audios mas largos requieren segmentacion externa.
- No se documentan metricas de WER en datasets publicos, por lo que el rendimiento en produccion debe validarse con datos propios.
- La cuantizacion W8A16 puede introducir degradaciones en casos limite no cubiertos por la prueba char-exact del encoder.
- El decoder usa cache KV en UINT16, lo que puede afectar a la precision en secuencias largas.
- Licencia Apache-2.0 permite uso comercial con atribucion; revisar NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-base-QC
- Modelo base: https://huggingface.co/openai/whisper-base/tree/e37978b90ca9030d5170a5c07aadb050351a65bb
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
- Script de ejecucion: whisper-base-qc/run_whisper_qc.py (incluido en el repositorio)
