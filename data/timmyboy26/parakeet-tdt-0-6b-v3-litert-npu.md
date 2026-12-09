# timmyboy26/parakeet-tdt-0.6b-v3-LiteRT-NPU

## Resumen

Parakeet TDT 0.6B v3 LiteRT NPU es una conversión del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-tdt-0.6b-v3 al formato LiteRT/TFLite, compilado de forma anticipada (AOT) para ejecutarse en la NPU de chips móviles MediaTek Dimensity y Qualcomm Snapdragon. Lo publica el usuario timmyboy26 (LLM Hub) como sustituto directo de los builds de litert-community/parakeet-tdt-0.6b-v3, manteniendo la misma nomenclatura de ficheros, las firmas `encode`, `decode` y `decode_1` y las mismas formas de tensor.

El problema que resuelve es concreto: el codificador FastConformer tiene 120 capas LayerNorm cuyas entradas alcanzan sumas de cuadrados del orden de 1.3e9, mientras que float16 satura en 65504. En NPUs que ejecutan el grafo en float16 esto provoca desbordamiento: en Snapdragon 8 Elite la salida del codificador es todo NaN y en Dimensity 9400/9500 devuelve la misma salida para cualquier audio. Estos builds parchean cada LayerNorm multiplicando su entrada por una potencia de dos (de 1/16 a 1/2048, elegida por capa a partir de calibración), lo que es matemáticamente equivalente porque LayerNorm es invariante a escala.

El resultado son grafos de aproximadamente 1,26 GB por SoC que transcriben audio en la NPU con latencias de 1,8 a 2,4 segundos para 13 segundos de audio en dispositivos físicos verificados. Es relevante para desarrolladores que necesitan ASR de calidad en el propio dispositivo (on-device) en Android, sin depender de la nube, sobre hardware móvil de gama alta de 2024 en adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decodificador TDT (Token-and-Duration Transducer); grafo LiteRT compilado para NPU |
| Parametros totales | 0.6B (heredados de nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 5 s por inferencia (500 frames, hop de 10 ms); estado LSTM para streaming entre ventanas |
| Tipos de cuantizacion | float32 en origen, ejecucion en float16 en NPU con parche de escala en LayerNorm; ficheros de ~1,26 GB |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base NVIDIA) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (LiteRT), grafos AOT por SoC; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de NVIDIA (NeMo) con decodificador TDT, una variante de transducer que predice conjuntamente tokens y duraciones, lo que permite decodificacion greedy eficiente sin modelo de lenguaje externo. Este repositorio no reentrena nada: parte de `parakeet_tdt_0.6b_v3_5s_f32_stateful.tflite` de litert-community/parakeet-tdt-0.6b-v3 (commit `3ce205aa928f443f423214195cfe83ebe4802826`), le aplica el parche `make_fp16_safe.py` y lo compila AOT con `ai-edge-litert` 2.3.0 mediante `compile_npu.py`.

La innovacion tecnica es el parche de estabilidad numérica en float16: multiplicar la entrada de cada LayerNorm por una potencia de dos (entre 1/16 y 1/2048, seleccionada por capa mediante calibración) antes de la normalización. En CPU, el modelo float32 parcheado coincide con el original con un error de aproximadamente 1e-3 en salidas del codificador en el rango -0.15 a 0.19. La compilación usa el NeuroPilot SDK de `ai-edge-litert-sdk-mediatek` 2.3.0 para MediaTek y QAIRT 2.50.0 para Qualcomm, salvo los builds `Qualcomm_SM8950` y `Qualcomm_SM8975`, que usan LiteRT 2.4.1 y QAIRT 2.52.0.261104. No hay datos publicados sobre tokens de entrenamiento ni composicion del dataset en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en el dispositivo, ejecutado en la NPU.
- Procesamiento por ventanas de 5 segundos (500 frames) con estado LSTM persistente entre ventanas, lo que permite audio continuo en streaming.
- Decodificacion TDT greedy integrada en el grafo; el tokenizador y el front-end log-mel (128 bins) los aporta la aplicacion.
- Front-end requerido: pre-enfasis 0.97, FFT de 512 puntos, ventana Hann de 25 ms, hop de 10 ms, normalizacion por banda.
- Ejecucion en NPU de MediaTek Dimensity 9300/9400/9500 y Qualcomm Snapdragon 8 Elite (y variantes Gen 5/Gen 6), con builds adicionales compilados pero no verificados en dispositivo.
- No soporta tool calling, function calling, agentes, vision ni audio multimodal: es exclusivamente ASR.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de voz en tiempo real en apps Android: el modelo procesa ventanas de 5 s con estado LSTM, lo que permite dictado continuo con latencias de 1,8 a 2,4 s para 13 s de audio en NPU de gama alta, sin enviar audio a la nube.
- Subtitulado automatico de video en el dispositivo: al ejecutarse sobre la NPU, libera CPU y GPU para la reproduccion y el renderizado mientras transcribe la pista de audio.
- Asistentes de voz offline: integrado en un pipeline de wake-word + ASR local, permite asistentes que funcionan sin conectividad y sin coste por inferencia.
- Notas de voz y actas de reunion: transcripcion por lotes de grabaciones largas divididas en ventanas de 5 s, aprovechando el estado LSTM para mantener coherencia entre ventanas.
- Accesibilidad: subtitulos en directo para personas con discapacidad auditiva en conversaciones presenciales, ejecutado enteramente en el telefono o tablet.
- Cumplimiento y privacidad: aplicaciones sanitarias, legales o corporativas que no pueden enviar audio a servicios externos encuentran aqui una via de ASR on-device con licencia CC-BY-4.0.
- Integracion en apps de terceros via LiteRT `CompiledModel` API (2.3.x) sobre `Accelerator.NPU`, siguiendo el ejemplo `speech_recognition` de litert-samples.

## Benchmarks y rendimiento

Rendimiento medido en dispositivo fisico (transcripcion palabra por palabra de un pasaje hablado de 13 s):

| SoC | Chip | Dispositivo | Tiempo para 13 s de audio |
|---|---|---|---|
| MediaTek_MT6989 | Dimensity 9300 / 9300+ | Galaxy Tab S10 Plus, Android 15 | 1,8 s |
| MediaTek_MT6991 | Dimensity 9400 / 9400+ | Galaxy Tab S11, Android 16 | 1,8 s |
| MediaTek_MT6993 | Dimensity 9500 | Galaxy Tab S12 Ultra, Android 17 | 2,2 s |
| Qualcomm_SM8750 | Snapdragon 8 Elite | Galaxy S25, Android 16 | 2,4 s |
| Qualcomm_SM8850 | Snapdragon 8 Elite Gen 5 | Galaxy S26, Android 16 | 2,2 s |
| Qualcomm_SM8975 | Snapdragon 8 Elite Extreme Gen 6 | QDC board, Android 17 | 0,47 s (solo transcripcion, tras carga) |
| Qualcomm_SM8950 | Snapdragon 8 Elite Gen 6 | no ejecutado en dispositivo | no disponible |

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 1,26 GB por fichero TFLite de un SoC concreto; el repo completo ocupa 18,9 GB por incluir todos los builds.
- VRAM/RAM: no disponible de forma explicita; el grafo se ejecuta en la NPU del SoC, no en GPU de escritorio.
- GPUs recomendadas: no aplica; el objetivo es la NPU integrada en chips moviles MediaTek Dimensity y Qualcomm Snapdragon.
- Cabe en consumer GPU: no es el caso de uso; no se proporcionan builds para CUDA ni ROCm.
- Opciones de despliegue: LiteRT `CompiledModel` API 2.3.x con `Accelerator.NPU`; en Qualcomm se requieren las librerias de runtime QAIRT 2.50; en MediaTek, el SDK NeuroPilot de `ai-edge-litert-sdk-mediatek` 2.3.0. El ejemplo de referencia es el sample `speech_recognition` de google-ai-edge/litert-samples.
- Latencia: 1,8-2,4 s para 13 s de audio en los dispositivos verificados; 0,47 s en SM8975 tras la carga inicial.
- Throughput: no disponible de forma agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| timmyboy26/parakeet-tdt-0.6b-v3-LiteRT-NPU (este) | 0.6B | 5 s por ventana, estado LSTM | NPU movil (MediaTek, Qualcomm) | CC-BY-4.0 | Hugging Face, 746 descargas |
| litert-community/parakeet-tdt-0.6b-v3 | 0.6B | 5 s por ventana | NPU movil (falla en float16 en varios SoC) | CC-BY-4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0.6B | no disponible | GPU/CPU (NeMo) | CC-BY-4.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona, no hace tool calling ni soporta vision. Solo transcribe audio.
- Los grafos son "bare graphs": la aplicacion debe aportar el front-end log-mel (128 bins, pre-enfasis 0.97, FFT 512, Hann 25 ms, hop 10 ms, normalizacion por banda), la decodificacion TDT greedy y el tokenizador del modelo base NVIDIA.
- Snapdragon 8 Gen 1 (SM8450) sigue fallando con este parche y MT6879 no compila; Snapdragon 8 Gen 2, 8 Gen 3 y Tensor G6 funcionan con los builds de litert-community sin necesidad de este.
- Varios builds (`MediaTek_MT6877`, `MT6878`, `MT6897`, `MT6983`, `MT6985`, `MT8171`, `MT8188`, `MT8189`) estan compilados pero no verificados en dispositivo fisico.
- En Qualcomm hay que mantener un conjunto de buffers de entrada/salida por firma y copiar datos entre ellos; pasar buffers de una firma a otra o intercambiar los buffers de estado LSTM entre ejecuciones hace que el dispatch pierda los registros de buffers a mitad de decodificacion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; como todo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento del modelo base.
- Licencia CC-BY-4.0: permite uso comercial con atribucion a NVIDIA (modelo base), a los autores de litert-community (conversion a LiteRT) y a LLM Hub (parche float16 y estos builds).
- Idiomas soportados: no disponibles en la informacion proporcionada; conviene consultar la model card de nvidia/parakeet-tdt-0.6b-v3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timmyboy26/parakeet-tdt-0.6b-v3-LiteRT-NPU
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Builds de referencia litert-community: https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3
- Repositorio LLM Hub (autor del parche): https://github.com/timmyy123/LLM-Hub
- Ejemplo de reconocimiento de voz de LiteRT: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/speech_recognition
