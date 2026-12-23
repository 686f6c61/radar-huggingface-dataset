# Xylolabs/whisper-large-v3-turbo-QCS6490

## Resumen

`Xylolabs/whisper-large-v3-turbo-QCS6490` es una distribucion cuantizada del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, empaquetada como binarios de contexto QNN y ejecutables con ONNX Runtime para la NPU Hexagon de Qualcomm. El modelo mantiene la arquitectura original de Whisper (encoder de 32 capas y decoder de 4 capas) y aplica cuantizacion W8A16 a ambas partes, con el objetivo de desplegar transcripcion multilingue en hardware Qualcomm QCS6490 DragonWing (Hexagon HTP v68).

Es relevante porque demuestra que un modelo de ASR de gran tamano puede ejecutarse en una NPU de borde con un factor de tiempo real (RTF) de 0,105 para ventanas de 30 s, manteniendo una tasa de error muy cercana a la version FP32 (2,39 % WER en ingles frente a 2,28 % en FP32). La revision del 22 de diciembre de 2026 reemplaza los ficheros anteriores: el encoder ejecuta LayerNorm y GELU como operaciones nativas de la NPU y es 3,69 veces mas rapido que la version previa, mientras que el decoder se ha recalibrado.

El repositorio ocupa 2,4 GB, se distribuye bajo licencia MIT y esta orientado a inferencia en dispositivo, no a entrenamiento ni a ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo): encoder de 32 capas y decoder de 4 capas |
| Parametros totales | no disponible (el binario cuantizado pesa 1.090,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s, log-mel) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en encoder y decoder |
| Idiomas soportados | multilingue; etiquetados explicitamente en y ko en la model card |
| Licencia | MIT |
| Formato de pesos | binarios de contexto QNN para ONNX Runtime QNN (libreria `onnxruntime`) |
| Modelo base | openai/whisper-large-v3-turbo (revision 41f01f3fe87f) |
| Hardware objetivo | Qualcomm QCS6490 DragonWing, Hexagon HTP v68, modo `burst` |
| Tamano del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un encoder de 32 capas que procesa representaciones log-mel de 30 s y un decoder autorregresivo de 4 capas que genera tokens de texto. Sobre esa base, Xylolabs aplica cuantizacion W8A16 y compila el grafo a binarios de contexto QNN para ejecutarse en la NPU Hexagon mediante `onnxruntime-qnn`.

No se proporcionan datos sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion corresponde al modelo base de OpenAI y no aparece en la model card. La innovacion tecnica destacable de esta distribucion es la ejecucion nativa en NPU de LayerNorm y GELU en el encoder, junto con la recalibracion del decoder en la revision del 22 de diciembre de 2026. La model card advierte que ambas partes deben usarse conjuntamente: combinar el encoder nuevo con el decoder antiguo empeora la precision en 0,18 puntos en ingles, por encima del limite de 0,5 puntos fijado antes de la prueba.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue con ventanas de audio de 30 s en formato log-mel.
- Transcripcion en ingles y coreano con tasas de error documentadas (WER y CER).
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, con modo `burst`.
- Inferencia en dispositivo con bajo consumo de memoria (RSS de 256 MB) y temperatura de 56,2 °C en la prueba de referencia.
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes, vision ni audio mas alla de la transcripcion.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion en tiempo real en dispositivos de borde: con un RTF de 0,105 para ventanas de 30 s, el modelo procesa audio mas rapido que el tiempo real en QCS6490, lo que permite subtitulado o dictado en equipos embebidos sin depender de la nube.
- Asistentes de voz en dispositivos IoT y automocion: la ejecucion en NPU Hexagon con 256 MB de RSS encaja en plataformas con memoria y consumo restringidos, como QCS6490 DragonWing.
- Actas y notas de reunion en ingles y coreano: el modelo cubre ambos idiomas con WER de 2,39 % y CER de 3,12 %, adecuado para transcripcion de reuniones o entrevistas en esos idiomas.
- Pipelines de accesibilidad: generacion de subtitulos para contenido audiovisual en dispositivos moviles o terminales empotrados, aprovechando la ventana de 30 s y el bajo coste de inferencia.
- Procesamiento por lotes en el borde: transcripcion de grabaciones almacenadas localmente en equipos con NPU Qualcomm, sin enviar audio a servidores externos por motivos de privacidad.
- Integracion en aplicaciones de analisis de llamadas o atencion al cliente en coreano e ingles: el modelo puede transcribir conversaciones grabadas en el dispositivo antes de aplicar analisis posteriores.
- Prototipado de ASR en hardware Qualcomm: el repositorio incluye `run_whisper_qc.py` y guias de ejecucion que facilitan la validacion en placas QCS6490.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ventana log-mel de 30 s):

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (AR=1, tokens/s) | RTF 30 s | RSS / Temp |
|---|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 1.090,9 MB | 1.480 ms | 27,24 | 0,105 | 256 MB / 56,2 °C |

| Tasa de error | Estos ficheros | Ficheros 2026-12-14 | FP32 | Cambio, puntos (intervalo 95 %) |
|---|---:|---:|---:|---|
| WER en ingles, 207 clips de LibriSpeech | 2,39 % | 3,75 % | 2,28 % | -1,36 (-1,91 a -0,83) |
| CER en coreano, 100 clips de FLEURS | 3,12 % | 5,04 % | 3,06 % | -1,92 (-4,75 a -0,25) |

El encoder es 3,69 veces mas rapido que en los ficheros anteriores. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM/RAM: el binario cuantizado ocupa 1.090,9 MB y el RSS medido en inferencia es de 256 MB.
- Hardware objetivo: Qualcomm QCS6490 DragonWing con Hexagon HTP v68; requiere NPU Hexagon compatible con QNN.
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para ejecucion en CPU como via principal; la distribucion son binarios de contexto QNN.
- Despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn`, junto con `numpy`, `tokenizers<1` y `huggingface-hub` para descargar el repositorio.
- Latencia y throughput medidos: encoder de 1.480 ms para 30 s de audio, decoder a 27,24 tokens/s con `AR=1`, RTF de 0,105.
- Temperatura medida en la prueba: 56,2 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-turbo-QCS6490 | no disponible (binario 1.090,9 MB) | audio de 30 s | W8A16 en NPU Hexagon | MIT | Hugging Face, ONNX Runtime QNN |
| openai/whisper-large-v3-turbo (FP32) | no disponible | audio de 30 s | FP32 | MIT | Hugging Face |
| Ficheros 2026-12-14 de Xylolabs | no disponible | audio de 30 s | W8A16 | MIT | Reemplazados por la revision actual |

La comparativa se limita al modelo base y a la revision anterior del mismo repositorio, ya que no se proporcionan datos de otras distribuciones cuantizadas comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo se documentan explicitamente ingles y coreano; aunque la etiqueta de idioma indica multilingue, no hay metricas para otros idiomas.
- La cuantizacion W8A16 introduce una degradacion minima pero medible frente a FP32 (0,11 puntos de WER en ingles y 0,06 puntos de CER en coreano).
- El encoder y el decoder deben usarse juntos: mezclar el encoder nuevo con el decoder antiguo empeora la precision en 0,18 puntos en ingles.
- Dependencia fuerte de hardware Qualcomm Hexagon HTP v68; no es portable a GPU o CPU sin reconversion.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la model card.
- Licencia MIT heredada de openai/whisper-large-v3-turbo; se recomienda revisar el fichero NOTICE.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se proporcionan datos de entrenamiento ni de composicion del dataset del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-qc/
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QCS6490/blob/main/NOTICE
