# Xylolabs/whisper-tiny-QC

## Resumen

`Xylolabs/whisper-tiny-QC` es una version cuantizada y empaquetada para el NPU Hexagon de Qualcomm del modelo de reconocimiento automatico del habla `openai/whisper-tiny`. El autor, Xylolabs, publica los binarios de contexto QNN (Qualcomm Neural Network) en formato ONNX Runtime con el proveedor de ejecucion `onnxruntime-qnn`, lo que permite ejecutar el encoder y el decoder de Whisper directamente sobre el HTP (Hexagon Tensor Processor) de chips como el QCS6490 DragonWing, en lugar de sobre CPU o GPU.

El modelo mantiene la arquitectura original de Whisper Tiny (encoder-decoder transformer con ventana de 30 segundos de audio log-mel y decoder autorregresivo) pero con pesos cuantizados en W8A16: activaciones de 8 bits y pesos de 16 bits. El encoder se divide en dos shards que suman 24,8 MB y el decoder ocupa 29,1 MB, lo que reduce drasticamente el peso en disco (el repo completo ocupa 0,1 GB) frente al modelo FP32 original.

Su relevancia radica en que demuestra una ruta de despliegue de ASR en hardware de borde con NPU dedicada, con una paridad de WER del 0,00 % frente a FP32 en el encoder y un factor de tiempo real de 0,022 en el decoder, lo que permite transcripcion en tiempo real en dispositivos empotrados con consumo energetico bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Tiny (encoder-decoder transformer), cuantizado W8A16 para QNN/Hexagon |
| Parametros totales | no disponible (modelo base Whisper Tiny: ~39 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (log-mel) por segmento |
| Tipos de cuantizacion | W8A16 (activaciones 8 bits, pesos 16 bits); KV cache UINT16 |
| Idiomas soportados | en, ko, ja, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm) y ONNX; libreria onnxruntime |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `openai/whisper-tiny`, un transformer encoder-decoder disenado para ASR. El encoder procesa una ventana de 30 segundos de audio convertida a espectrograma log-mel y el decoder genera tokens de texto de forma autorregresiva condicionada por la salida del encoder. En esta version, el encoder se ha dividido en dos shards (dos binarios de contexto QNN) y el decoder se ejecuta con cache KV en UINT16.

No se dispone de informacion sobre el proceso de entrenamiento original de Whisper Tiny en esta ficha (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que el autor solo publica los artefactos cuantizados. La innovacion tecnica destacable es el empaquetado especifico para el NPU Hexagon mediante `onnxruntime-qnn`, con cuantizacion W8A16 que preserva la precision del encoder (0,00 % de diferencia de WER frente a FP32) y permite decodificacion a 95,2 tokens por segundo en un QCS6490.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue: transcripcion de audio en ingles, coreano, japones, chino y otros idiomas soportados por Whisper.
- Procesamiento de ventanas de audio de hasta 30 segundos por segmento.
- Decodificacion autorregresiva con cache KV en UINT16 para reducir memoria.
- Ejecucion acelerada en NPU Qualcomm Hexagon (HTP v68 en QCS6490) mediante `onnxruntime-qnn`.
- Inferencia en tiempo real: factor de tiempo real de 0,022 en el decoder sobre QCS6490.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion en dispositivos de borde: el modelo se ejecuta sobre el NPU Hexagon de un QCS6490, lo que permite transcribir audio en tiempo real en hardware empotrado sin depender de la nube, con un factor de tiempo real de 0,022.
- Subtitulado y actas de reuniones en local: al procesar ventanas de 30 segundos con baja latencia (173 ms de encoder), es adecuado para generar subtitulos o transcripciones en aplicaciones de escritorio o moviles con NPU Qualcomm.
- Asistentes de voz en robotica e IoT: la inferencia a 95,2 tokens por segundo y el bajo consumo del NPU permiten integrar ASR en robots o dispositivos industriales con restricciones energeticas.
- Pipelines de transcripcion por lotes en servidores con aceleradores Qualcomm: el formato ONNX Runtime con proveedor QNN se integra en servicios que ya usan `onnxruntime` para desplegar modelos en hardware Qualcomm.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones para personas con discapacidad auditiva en dispositivos moviles con NPU Hexagon.
- Prototipado de ASR multilingue en ingles, coreano, japones y chino: el soporte de estos idiomas y la licencia Apache-2.0 facilitan experimentos academicos y comerciales sin coste de licencia.
- Evaluacion de cuantizacion W8A16 en NPU: sirve como referencia para medir paridad de WER frente a FP32 y latencia en HTP v68.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Encoder (ventana 30 s) | QCS6490 DragonWing | W8A16 | 24,8 MB | 173,0 ms | 0,00 % WER diff vs FP32 |
| Decoder (AR=1, KV UINT16) | QCS6490 DragonWing | W8A16 | 29,1 MB | 95,2 tps (10,5 ms) | factor de tiempo real 0,022 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER absoluto en LibriSpeech, etc.) para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: el repo completo ocupa 0,1 GB; el encoder pesa 24,8 MB y el decoder 29,1 MB en W8A16, por lo que cabe en memoria muy reducida.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) es el hardware de referencia medido; no se documenta soporte en GPU NVIDIA/AMD.
- Cabe en hardware de borde con NPU Qualcomm; no se especifica compatibilidad con GPUs de consumo.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`; el script de ejemplo es `run_whisper_qc.py`.
- Latencia y throughput: encoder 173,0 ms por ventana de 30 s; decoder 95,2 tokens/s (10,5 ms por token) en QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-tiny-QC | ~39 M (base) | 30 s de audio | W8A16 (QNN/ONNX) | Apache-2.0 | Hugging Face, NPU Hexagon |
| openai/whisper-tiny | ~39 M | 30 s de audio | FP32/FP16 | Apache-2.0 | Hugging Face, CPU/GPU |
| openai/whisper-base | ~74 M | 30 s de audio | FP32/FP16 | Apache-2.0 | Hugging Face, CPU/GPU |

La ventaja de esta version es la ejecucion en NPU Hexagon con cuantizacion W8A16 y paridad de WER frente a FP32; frente a `whisper-base` sacrifica algo de precision a cambio de menor tamano y latencia. No se dispone de datos comparativos de WER absoluto en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha validado en hardware Qualcomm Hexagon (QCS6490 DragonWing); no se documenta su funcionamiento en CPU, GPU u otros NPU.
- La cuantizacion W8A16 puede introducir degradacion en idiomas o acentos poco representados, aunque el encoder reporta 0,00 % de diferencia de WER frente a FP32 en la prueba publicada.
- Ventana de audio limitada a 30 segundos por segmento; audios mas largos requieren segmentacion externa.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios o idiomas no soportados.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- No se documentan sesgos especificos ni evaluaciones de robustez en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-tiny-QC
- Modelo base: https://huggingface.co/openai/whisper-tiny/tree/169d4a4341b33bc18d8881c4b69c2e104e1cc0af
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md (referenciado en la model card, no se proporciona URL directa)
- Aviso de licencia: NOTICE (referenciado en la model card, no se proporciona URL directa)
