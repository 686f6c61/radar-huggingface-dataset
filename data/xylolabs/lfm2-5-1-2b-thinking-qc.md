# Xylolabs/LFM2.5-1.2B-Thinking-QC

## Resumen

LFM2.5-1.2B-Thinking-QC es una cuantizacion en formato QNN context binary del modelo LiquidAI/LFM2.5-1.2B-Thinking, publicada por Xylolabs para su ejecucion en NPUs Qualcomm Hexagon mediante ONNX Runtime QNN. El modelo base es un decoder hibrido de 16 capas y 1.2B de parametros con modo de razonamiento (etiquetas think), orientado a generacion de texto multilingue en ingles, coreano, chino, japones y otros idiomas.

La relevancia de esta variante es que permite llevar un modelo de razonamiento de 1.2B a hardware movil y embebido con NPU (Qualcomm QCS6490 DragonWing, Hexagon HTP v68), con cuantizacion W4A16 y KV cache UINT8, alcanzando 456,47 tokens/s de prefill y 19,33 tokens/s de generacion en modo burst con contexto de 1024 tokens. El repositorio ocupa 1,5 GB y se distribuye bajo licencia LFM Open License v1.0.

Es una opcion util para desarrolladores que necesitan inferencia local de bajo consumo en dispositivos con NPU Qualcomm, no para servidores GPU de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido de 16 capas (LFM2.5) con modo de razonamiento |
| Parametros totales | 1.2B (modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens en los binaries QNN (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 con KV cache UINT8 (QNN context binaries) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | QNN context binaries (ONNX Runtime QNN); tamano de repo 1.5 GB |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-1.2B-Thinking, un decoder hibrido de 16 capas con 1.2B de parametros y capacidad de razonamiento mediante etiquetas think. La informacion disponible no detalla la composicion exacta del entrenamiento (tokens, dataset, RLHF/DPO) del modelo base.

Sobre esta variante, Xylolabs ha generado context binaries QNN para Qualcomm Hexagon NPU a partir de la revision fa4681e33c27 del modelo base. La cuantizacion emplea pesos W4A16 y KV cache UINT8, con una longitud de contexto fijada en 1024 tokens. El resultado se ejecuta con ONNX Runtime QNN (paquete onnxruntime-qnn) y se acompania de un script de inferencia run_lfm25_qc.py.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento.
- Capacidades multilingues: ingles, coreano, chino, japones y otros idiomas.
- Ejecucion en NPU Qualcomm Hexagon via ONNX Runtime QNN.
- No se documentan tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos moviles y embebidos: el modelo se ejecuta en NPU Qualcomm con consumo reducido (126 MB RSS, 51,9 °C en QCS6490) y puede gestionar conversaciones de hasta 1024 tokens.
- Aplicaciones IoT y edge con NPU Hexagon: integracion de generacion de texto en dispositivos con QCS6490 u otros chips con HTP v68 sin depender de la nube.
- Prototipado de razonamiento en bajo consumo: uso del modo thinking para tareas de razonamiento breve en entornos sin GPU.
- Clasificacion y resumen de texto corto en dispositivos: con contexto de 1024 tokens y prefill a 456 tokens/s, adecuado para entradas breves.
- Aplicaciones multilingues en Asia-Pacifico: soporte de ingles, coreano, chino y japones para interfaces de usuario localizadas.
- Evaluacion y benchmarking de NPUs: el repositorio incluye el script de ejecucion y enlaces a npu-benchmarks para comparar rendimiento entre dispositivos.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binary (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 456.47 | 19.33 | 126 MB / 51.9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: los binaries QNN ocupan 658 MB (AR=1) o 526 MB (AR=64); el proceso consume 126 MB de RSS en el dispositivo medido.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, probado en QCS6490 DragonWing en modo burst.
- No es un modelo para GPU consumer (RTX 4090, etc.) en este formato; los context binaries QNN estan orientados a NPU Qualcomm.
- Despliegue: ONNX Runtime con el paquete onnxruntime-qnn, junto con numpy, tokenizers<1 y huggingface-hub.
- Latencia y throughput: prefill pp128 de 456,47 tokens/s y generacion tg32 de 19,33 tokens/s en QCS6490 con contexto de 1024 tokens y temperatura de 51,9 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Thinking-QC | 1.2B | 1024 (QNN) | QNN context binaries | LFM 1.0 | HF, 77 descargas |
| LiquidAI/LFM2.5-1.2B-Thinking | 1.2B | no disponible | safetensors/ONNX (base) | LFM 1.0 | HF oficial |
| Otros modelos 1.2B para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto fijado en 1024 tokens en los binaries QNN; no apto para tareas que requieran ventanas largas.
- Formato especifico para NPU Qualcomm Hexagon; no ejecutable en GPU o CPU convencional sin reconversion.
- No se documentan resultados de calidad (benchmarks) del modelo cuantizado frente al original; la cuantizacion W4A16 puede degradar la precision.
- Riesgo de alucinacion propio de un modelo de 1.2B, especialmente en razonamiento complejo.
- Licencia LFM Open License v1.0: revisar las restricciones de uso comercial en el archivo LICENSE y NOTICE antes de produccion.
- Proyecto comunitario independiente; no afiliado ni patrocinado por Qualcomm Incorporated.
- Idiomas: ingles, coreano, chino y japones documentados; el rendimiento en castellano no esta verificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
