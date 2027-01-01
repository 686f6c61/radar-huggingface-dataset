# Xylolabs/Qwen3-ASR-1.7B-QC

## Resumen
Qwen3-ASR-1.7B-QC es una version cuantizada del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, publicada por Xylolabs para ejecutarse sobre las NPU Hexagon de Qualcomm mediante ONNX Runtime y el backend QNN (onnxruntime-qnn). El paquete distribuye context binaries quantizados del encoder de audio y del decoder de Qwen3, de modo que un dispositivo con Hexagon HTP pueda transcribir audio sin depender de la GPU ni de la nube.

La relevancia de esta ficha es que ejemplifica el paso de modelos ASR de ~1.7B de parametros a hardware de borde (edge) qualcomm, con un encoder de 24 capas (ventana de 8 segundos, W8A16) y un decoder de 28 capas (W8A16 con KV cache en UINT8 y ctx_len=512). El repo ocupa 4,2 GB y se licencia Apache-2.0, heredada del modelo base.

Es una opcion practica para desarrolladores que quieran ASR multilingue (en, ko, zh, ja) en dispositivos Snapdragon/DragonWing, con inferencia local y una latencia medida de 204,2 ms por ventana de 8 s en un QCS6490.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio de 24 capas + decoder Qwen3 de 28 capas (arquitectura exacta del modelo base no detallada en la informacion disponible) |
| Parametros totales | 1,7B (segun nombre del modelo base Qwen3-ASR-1.7B) |
| Parametros activos | No disponible |
| Longitud de contexto | 512 tokens (ctx_len del decoder); ventana de audio de 8 s en el encoder |
| Tipos de cuantizacion | W8A16 (encoder y decoder), KV cache en UINT8 |
| Idiomas soportados | Ingles, coreano, chino, japones; etiqueta multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (ONNX Runtime / QNN), con script `run_qwen3_asr_qc.py` |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura del modelo base Qwen/Qwen3-ASR-1.7B: un encoder de audio que procesa ventanas de 8 segundos y un decoder autorregresivo Qwen3 de 28 capas. La version QC no reentrena ni modifica los pesos originales: los cuantiza a W8A16, convierte el KV cache a UINT8 y empaqueta el resultado en binarios para la NPU Hexagon (backend QNN de ONNX Runtime). El encoder ocupa 371,8 MB y el decoder 1,73 GB en configuracion AR=1 y 1,42 GB en AR=64.

La informacion disponible no detalla los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Si se explicita que la cuantizacion mantiene una paridad de 0,9962 de similitud coseno frente a FP32 en el encoder, y transcripcion exacta en clips de prueba en coreano e ingles para el decoder.

## Capacidades
- Reconocimiento automatico del habla (ASR) sobre ventanas de audio de 8 segundos.
- Transcripcion multilingue en ingles, coreano, chino y japones.
- Inferencia local sobre NPU Hexagon de Qualcomm (QNN, onnxruntime-qnn).
- Decodificacion autorregresiva con KV cache cuantizada en UINT8.
- Ejecucion en dispositivos de borde sin GPU dedicada.
- Script CLI (`run_qwen3_asr_qc.py`) para transcribir archivos WAV.
- Soporte de despliegue mediante ONNX Runtime y el runtime fastrpc de Qualcomm.
- No se documenta tool calling, agentes, vision, thinking mode ni audio streaming en la informacion disponible.

## Casos de uso
- Transcripcion local en dispositivos Snapdragon: integrar el modelo en una app Android o Linux embebida para transcribir notas de voz sin enviar audio a la nube; la ventaja es que el encoder cabe en 371,8 MB y la inferencia corre a 7,9 tokens/s en un QCS6490.
- Subtitulado en tiempo casi real de clips cortos: el encoder procesa ventanas de 8 s en 204,2 ms, lo que permite generar subtitulos por segmentos en hardware de borde.
- Asistentes de voz offline para mercados asiaticos: el soporte de coreano, chino y japones junto al ingles permite cubrir casos de dictado y transcripcion en dispositivos de consumo.
- Pipelines de transcripcion en planta o industria: procesar audio capturado por sensores o microfonos embebidos en dispositivos con NPU Hexagon, donde no hay GPU ni conectividad fiable.
- Prototipado de ASR en placas DragonWing: usar el modelo para validar rendimiento y precision antes de integrar un pipeline QNN en producto; el repo incluye benchmarks y script de arranque.
- Evaluacion comparativa de cuantizacion: servir como referencia de paridad W8A16 frente a FP32 (0,9962 de coseno en el encoder) en estudios de compresion para NPU.

## Benchmarks y rendimiento
Resultados publicados por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|
| Encoder de audio (8 s) | W8A16 | 371,8 MB | 204,2 ms | 0,9962 cos vs FP32 |
| Decoder (AR=1 / AR=64) | W8A16 + KV en UINT8 | 1,73 GB / 1,42 GB | 7,92 tokens/s (KO) / 7,83 (EN) | Transcripcion exacta en clips KO y EN |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, WER en LibriSpeech u otros) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Hexagon de Qualcomm (probado en QCS6490 DragonWing, HTP v68 en modo burst).
- Memoria del paquete: ~2,1 GB para encoder + decoder (371,8 MB + 1,73 GB en AR=1); repo de 4,2 GB.
- No cabe en GPU consumer: los pesos son context binaries QNN, no tensores safetensors/GGUF genericos; no se contempla ejecucion en RTX 4090 ni A100.
- Despliegue: ONNX Runtime con onnxruntime-qnn, fastrpc 1.0.7 en placa y paquete `fastrpc-dev` en Linux.
- Latencia y throughput: 204,2 ms por ventana de audio de 8 s en encoder; ~7,9 tokens/s en decoder sobre QCS6490.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-QC (este) | 1,7B | 512 tokens decoder, 8 s audio | Apache-2.0 | Hugging Face (QNN) | Solo NPU Hexagon, W8A16 |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7B | No disponible en la informacion | Apache-2.0 | Hugging Face | Pesos FP/BF16, no empaquetados para QNN |
| Modelos ASR edge comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos para comparar en la informacion proporcionada |

## Limitaciones y advertencias
- El decoder esta limitado a ctx_len=512, lo que restringe la longitud de transcripcion por pasada.
- El encoder procesa ventanas de 8 segundos: audios largos requieren segmentacion y ensamblado externo.
- Solo cubre en, ko, zh y ja; no se documenta soporte de espanol u otras lenguas.
- La cuantizacion W8A16 introduce una perdida minima pero medible (coseno 0,9962 en encoder); en condiciones de audio ruidoso no hay datos publicados.
- Al ser context binaries QNN, el modelo no es portable a GPU, CPU genérica ni a otros NPU sin reconversion.
- La cuantizacion y el empaquetado QNN no garantizan sesgos diferentes a los del modelo base; no se documentan evaluaciones de sesgo ni de alucinacion.
- Licencia Apache-2.0 heredada; revisar NOTICE para atribuciones del modelo base.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- En versiones previas del script `run_qwen3_asr_qc.py` un fichero de pesos rechazado por la NPU podia bloquear la placa; actualizar al script del 2026-12-29.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-asr-1.7b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets/quantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
