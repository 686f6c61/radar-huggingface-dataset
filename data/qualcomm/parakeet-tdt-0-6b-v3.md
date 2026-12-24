# qualcomm/Parakeet-TDT-0.6B-v3

## Resumen

Parakeet-TDT-0.6B-v3 es un modelo de reconocimiento automatico del habla (ASR) de 627 millones de parametros desarrollado originalmente por NVIDIA y redistribuido por Qualcomm como exportacion optimizada para dispositivos con aceleradores Qualcomm. Emplea la arquitectura TDT (Token-and-Duration Transducer) con un codificador FastConformer y un predictor LSTM de dos capas, dividido en tres componentes (encoder, decoder y joint) para inferencia eficiente en el dispositivo.

El modelo transcribe audio mono de 16 kHz con 128 bins mel y cubre ingles y 25 idiomas europeos, con un vocabulario BPE de 8192 tokens mas un token blank y cinco duraciones TDT (0 a 4 fotogramas). Su relevancia actual radica en que Qualcomm proporciona artefactos pre-exportados (ONNX Runtime 1.28.0 y QNN_DLC para QAIRT 2.51) que se ejecutan en la NPU de chipsets Snapdragon y Dragonwing, con tiempos de inferencia del decoder inferiores a 0,4 ms.

Este repositorio no contiene los pesos originales en formato de entrenamiento, sino artefactos compilados y perfilados mediante Qualcomm AI Hub Workbench, pensados para despliegue on-device a traves del Qualcomm Voice AI SDK o de la libreria `ai-hub-models`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) con encoder FastConformer, predictor LSTM de 2 capas y modulo joint |
| Parametros totales | 627,0 M (encoder 609,5 M; decoder 12,2 M; joint 5,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: 128 bins mel x tiempo variable, audio mono 16 kHz) |
| Tipos de cuantizacion | float y mixed_with_float (artefactos ONNX y QNN_DLC) |
| Idiomas soportados | Ingles y 25 idiomas europeos |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX y QNN_DLC (pre-exportados); exportacion personalizada via `ai-hub-models` |

## Arquitectura y entrenamiento

Parakeet-TDT-0.6B-v3 sigue el esquema Token-and-Duration Transducer, una variante de los transducers RNN-T en la que el modelo predice simultaneamente el token emitido y su duracion en fotogramas, con cinco duraciones posibles (0, 1, 2, 3 y 4 fotogramas). El codificador es un FastConformer de 609,5 M de parametros, el predictor es una LSTM de dos capas con 12,2 M y el modulo joint aporta 5,3 M. El vocabulario es de 8193 entradas (8192 BPE mas un token blank). La separacion en encoder, decoder y joint permite compilar cada subgrafo por separado para la NPU.

La implementacion de referencia procede de NVIDIA NeMo, y el checkpoint original es `nvidia/parakeet-tdt-0.6b-v3`. Qualcomm no documenta en esta ficha el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos deben consultarse en la model card del checkpoint original de NVIDIA. La innovacion practica de esta distribucion es la exportacion con precision mixta (`mixed_with_float`) y la compilacion para QAIRT 2.51, que reduce el tiempo de inferencia del decoder hasta 0,147 ms en Snapdragon X2 Elite.

## Capacidades

- Reconocimiento automatico del habla en tiempo real sobre audio mono de 16 kHz con 128 bins mel.
- Transcripcion multilingue: ingles mas 25 idiomas europeos.
- Prediccion conjunta de tokens y duraciones (TDT), lo que reduce el numero de pasos de decodificacion frente a RNN-T clasico.
- Ejecucion en NPU de chipsets Snapdragon y Dragonwing mediante ONNX Runtime o QNN_DLC.
- Exportacion con formas de entrada personalizadas y pesos ajustados mediante la libreria `ai-hub-models`.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion, vision, tool calling ni modo de razonamiento.

## Casos de uso

- Dictado y notas de voz en movil: el modelo cabe en NPU con precision mixta y tiempos de decoder de 0,15 a 0,25 ms, adecuado para transcripcion continua en segundo plano en telefonos Snapdragon.
- Subtitulado en directo de reuniones en ingles y lenguas europeas: permite generar subtitulos de baja latencia sin enviar audio a la nube.
- Asistentes de voz integrados en vehiculo o dispositivos IoT: la ejecucion local en Dragonwing IQ-8275 o IQ-9075 evita la dependencia de conectividad.
- Transcripcion de llamadas de atencion al cliente: al cubrir 26 idiomas, un mismo despliegue puede atender lineas multilingues en el propio dispositivo.
- Sistemas de accesibilidad para personas con discapacidad auditiva: la inferencia on-device garantiza que el audio no sale del terminal.
- Investigacion en ASR y ajuste fino: el checkpoint original en NeMo permite reentrenar y reexportar con `ai-hub-models` para dominios especificos (medico, legal, tecnico).
- Pipelines de transcripcion embebida en grabadoras y camaras: el tamaño total de 627 M de parametros y la separacion en tres subgrafos facilitan la integracion en firmware con memoria limitada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER LibriSpeech test-clean | 1,93 % |
| WER LibriSpeech test-other | 3,59 % |

Rendimiento del subgrafo decoder en NPU (extracto de la tabla publicada):

| Chipset | Precision | Tiempo de inferencia | Memoria pico | Unidad |
|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | float | 0,243 ms | 0-31 MB | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | mixed_with_float | 0,16 ms | 0-34 MB | NPU |
| Snapdragon X2 Elite | float | 0,201 ms | 1-1 MB | NPU |
| Snapdragon X2 Elite | mixed_with_float | 0,147 ms | 1-1 MB | NPU |
| Snapdragon X Elite | float | 0,27 ms | 23-23 MB | NPU |
| Snapdragon X Elite | mixed_with_float | 0,176 ms | 12-12 MB | NPU |
| Dragonwing IQ-8275 | float | 0,36 ms | 0-4 MB | NPU |
| Dragonwing IQ-9075 | float | 0,349 ms | 0-4 MB | NPU |
| Dragonwing Q-8750 | float | 0,247 ms | 0-33 MB | NPU |
| Dragonwing Q-8750 | mixed_with_float | 0,17 ms | 0-33 MB | NPU |

No se han publicado en la informacion disponible resultados de benchmarks del encoder ni del modulo joint, ni metricas WER por idioma distintos del ingles.

## Requisitos de hardware

- VRAM o memoria estimada: encoder en float 2270 MB, decoder 47 MB y joint 20 MB; en precision `mixed_with_float` el consumo se reduce, aunque la ficha no detalla el tamaño exacto de los artefactos mixtos.
- GPU recomendadas: no aplica como caso principal; el modelo esta orientado a NPU de Qualcomm (Snapdragon 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181 y Q-8750).
- Compatibilidad con GPU consumer: el artefacto ONNX float es universal y podria ejecutarse en CPU o GPU via ONNX Runtime, pero no se publican metricas para esas configuraciones.
- Opciones de despliegue: ONNX Runtime 1.28.0, QAIRT 2.51 con QNN_DLC y Qualcomm Voice AI SDK descargable desde Qualcomm Package Manager.
- Latencia: el decoder se ejecuta entre 0,147 y 0,36 ms segun chipset y precision; no se publica latencia extremo a extremo de transcripcion ni throughput en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet-TDT-0.6B-v3 (Qualcomm) | 627,0 M | Audio 16 kHz, 128 bins mel, tiempo variable | Ingles + 25 europeos | CC-BY-4.0 | ONNX y QNN_DLC en AI Hub |
| Parakeet-TDT-0.6B-v3 (NVIDIA NeMo) | 600 M | Igual | Igual | No disponible en esta ficha | Checkpoint NeMo |
| Whisper large-v3 | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| Otros modelos ASR de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos suficientes para una comparativa cuantitativa con alternativas; las filas de modelos de terceros figuran como no disponibles.

## Limitaciones y advertencias

- Solo se han publicado metricas WER para LibriSpeech en ingles; el rendimiento real en los 25 idiomas europeos adicionales no esta cuantificado en esta ficha.
- El repositorio contiene artefactos optimizados para chipsets Qualcomm; sin hardware Qualcomm la ventaja de latencia desaparece y el rendimiento en CPU o GPU no esta documentado.
- La entrada esta restringida a audio mono de 16 kHz con 128 bins mel; audio en otros formatos requiere remuestreo previo.
- Al ser un modelo ASR, no realiza traduccion, correccion de estilo ni verificacion factual: las transcripciones pueden contener errores en condiciones de ruido, acentos no representados en entrenamiento o solapamiento de hablantes.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario conservar la referencia a NVIDIA y Qualcomm.
- El checkpoint original es de NVIDIA; antes de desplegar conviene revisar las condiciones y limites de la model card de `nvidia/parakeet-tdt-0.6b-v3` en NeMo.
- El estado del repositorio (0 descargas y 0 likes en la fecha de consulta) indica que se trata de una publicacion reciente, sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Parakeet-TDT-0.6B-v3
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/parakeet_tdt
- Qualcomm AI Hub Models en GitHub: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/parakeet_tdt
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion de referencia NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Qualcomm Voice AI SDK: https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Paper (arXiv 2509.14128): https://arxiv.org/abs/2509.14128
- Demo visual: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/parakeet_tdt/web-assets/model_demo.png
- Artefacto ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/parakeet_tdt/releases/v0.70.0/parakeet_tdt-onnx-float.zip
- Artefacto QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/parakeet_tdt/releases/v0.70.0/parakeet_tdt-qnn_dlc-float.zip
