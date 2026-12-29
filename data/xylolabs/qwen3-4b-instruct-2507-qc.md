# Xylolabs/Qwen3-4B-Instruct-2507-QC

## Resumen

Qwen3-4B-Instruct-2507-QC es una cuantizacion del modelo Qwen/Qwen3-4B-Instruct-2507 de Alibaba Qwen, empaquetada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para su ejecucion en la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El modelo mantiene la arquitectura decodificadora GQA de 36 capas del original, con pesos cuantizados a W4A16 (pesos de 4 bits, activaciones de 16 bits) y cache KV en UINT8, con una longitud de contexto de 1024 tokens.

El proyecto es relevante para desarrolladores que quieren desplegar un modelo de lenguaje de 4.000 millones de parametros en hardware de borde con NPU Hexagon, como la placa QCS6490 DragonWing, sin depender de GPU. Los binarios publicados ocupan 2,28 GB en modo AR=1 y 1,91 GB en modo AR=64, y el repositorio completo pesa 5,0 GB.

Se distribuye bajo licencia Apache 2.0, heredada del modelo base, y soporta generacion de texto en ingles, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador GQA de 36 capas (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos W4, activaciones 16 bits), cache KV en UINT8 |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) para ONNX Runtime QNN; libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer decodificador con Grouped Query Attention (GQA) de 36 capas. Esta version QC no reentrena el modelo: parte del checkpoint `cdbee75f17c0` de Qwen y lo convierte a binarios de contexto QNN optimizados para la NPU Hexagon HTP (v68) de Qualcomm. Los pesos se cuantizan a W4A16 y la cache KV a UINT8, lo que reduce el peso a 2,28 GB (AR=1) o 1,91 GB (AR=64).

No se especifican en la informacion disponible los datos de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la cuantizacion y el empaquetado para NPU.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Ejecucion sobre NPU Hexagon de Qualcomm mediante ONNX Runtime QNN, con scripts de inferencia incluidos (`run_qnn_llm.py`, `qnn_multipd.py`).
- Modos de ejecucion AR=1 (autoregresivo paso a paso) y AR=64 (procesado en bloques de 64 tokens) con tamanos de binario distintos.
- Prefill y generacion sobre contextos de hasta 1024 tokens.
- Capacidades del modelo base Qwen3-4B-Instruct (razonamiento, codigo, matematicas, multi-turno) sujetas a las restricciones de cuantizacion W4A16 y del contexto de 1024 tokens.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para esta version cuantizada.

## Casos de uso

- Inferencia en hardware de borde con NPU Qualcomm: despliegue en placas QCS6490 DragonWing u otros SoC con Hexagon HTP v68 donde no hay GPU disponible, usando los binarios QNN directamente con ONNX Runtime QNN.
- Asistentes locales en dispositivos embebidos: generacion de respuestas en ingles, chino o coreano con un consumo de memoria RSS de 380 MB y temperatura de 49,6 °C medidos en QCS6490, adecuado para dispositivos con restricciones termicas.
- Pruebas de rendimiento y benchmarking de NPU: el repositorio XylolabsInc/npu-benchmarks y el script incluido permiten medir pp128 (79,59 tokens/s) y tg32 (4,17 tokens/s) en hardware Qualcomm.
- Prototipado de pipelines de generacion de texto en dispositivos sin GPU: el quickstart con `onnxruntime-qnn` permite arrancar inferencia con un solo comando y un prompt.
- Evaluacion de cuantizacion W4A16 frente al modelo original: util para comparar calidad de salida entre la version QNN y Qwen3-4B-Instruct-2507 en tareas cortas (menos de 1024 tokens).
- Integracion en agentes de codigo que orquestan la descarga y ejecucion: la model card incluye un prompt de quickstart para agentes que ejecutan el modelo via ONNX Runtime QNN.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,28 GB / 1,91 GB | 79,59 | 4,17 | 380 MB / 49,6 °C |

No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- VRAM/RAM: los binarios QNN ocupan 2,28 GB (AR=1) y 1,91 GB (AR=64); el RSS medido en ejecucion es de 380 MB en QCS6490.
- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm, como el SoC QCS6490 (placa DragonWing).
- No cabe en GPU consumer: el formato son binarios QNN especificos de Hexagon, no pesos GGUF o safetensors para CUDA.
- No esta pensado para A100, H100 ni RTX 4090; requiere hardware Qualcomm con NPU compatible.
- Opciones de despliegue: ONNX Runtime QNN (`onnxruntime-qnn`), con los scripts `run_qnn_llm.py` y `qnn_multipd.py` incluidos en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: pp128 de 79,59 tokens/s y tg32 de 4,17 tokens/s en QCS6490 en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-QC | 4B | 1024 | Binarios QNN (W4A16, UINT8 KV) | Apache-2.0 | Solo NPU Hexagon; 145 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Pesos originales (safetensors, segun modelo base) | Apache-2.0 | Modelo base; mayor contexto y precision |
| Otros modelos 4B para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, muy inferior a la ventana del modelo base, lo que restringe tareas de razonamiento largo y conversaciones multi-turno extensas.
- La cuantizacion W4A16 y la cache KV UINT8 pueden degradar la precision numerica respecto al modelo original; no hay benchmarks de calidad publicados que lo cuantifiquen.
- Solo funciona en NPU Hexagon de Qualcomm; no es portable a GPU NVIDIA, AMD ni CPU de forma directa.
- Idiomas limitados a ingles, chino y coreano; no hay soporte declarado de espanol.
- Riesgo de alucinacion heredado del modelo de lenguaje, agravado por la cuantizacion y el contexto corto.
- El proyecto es independiente y no esta afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Changelog del 2026-12-29: los scripts `run_qnn_llm.py` y `qnn_multipd.py` se reemplazaron porque las versiones antiguas podian colgar la placa; los pesos no cambian.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; consultar NOTICE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-QC/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-QC/blob/main/NOTICE
