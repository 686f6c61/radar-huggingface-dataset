# Xylolabs/Qwen3-4B-Instruct-2507-QC

## Resumen

Qwen3-4B-Instruct-2507-QC es una cuantizacion del modelo Qwen/Qwen3-4B-Instruct-2507 preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante los binarios de contexto QNN (Qualcomm Neural Network) y el backend onnxruntime-qnn. El modelo base es un decoder de 36 capas con atencion GQA (Grouped Query Attention) de aproximadamente 4.000 millones de parametros, publicado por Alibaba Qwen bajo licencia Apache 2.0.

El paquete distribuye pesos cuantizados en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) con cache KV en UINT8 y una longitud de contexto configurada en 1024 tokens. El repositorio ocupa 5,0 GB e incluye un script `run_qnn_llm.py` para inferencia local. Su relevancia radica en que permite desplegar un LLM de 4B en hardware de borde (edge) con NPU integrada, como la plataforma QCS6490 DragonWing, sin necesidad de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 36 capas (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | ~4.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (configurada en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV UINT8 |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN), ejecutables con onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer decoder denso de 36 capas con atencion GQA, entrenado por Alibaba Qwen y afinado para instrucciones en la version 2507. Xylolabs no ha reentrenado el modelo: ha tomado los pesos del checkpoint `cdbee75f17c0` y los ha convertido a binarios de contexto QNN cuantizados en W4A16, optimizados para el motor Hexagon HTP v68 de Qualcomm.

La innovacion tecnica principal de esta ficha no esta en el modelo sino en el pipeline de despliegue: la cuantizacion W4A16 reduce el peso de los pesos a 4 bits manteniendo activaciones en 16 bits, y la cache KV en UINT8 reduce el consumo de memoria durante la generacion. El contexto se limita a 1024 tokens para encajar en las restricciones de memoria de la NPU de borde. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento y respuesta a instrucciones (variante Instruct del modelo base).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3-4B-Instruct-2507).
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn, sin GPU dedicada.
- Inferencia local en hardware de borde con bajo consumo de memoria (RSS de 380 MB medido).
- Soporte de dos modos de ejecucion medidos: `AR=1` (autoregresivo token a token) y `AR=64` (procesamiento en bloque de 64 tokens).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en la NPU Hexagon de plataformas como QCS6490 DragonWing con 380 MB de RSS, lo que permite integrar un asistente conversacional en dispositivos IoT, terminales industriales o equipos embebidos sin conexion a la nube.
- Clasificacion y resumen de texto en el dispositivo: con contexto de 1024 tokens, es adecuado para resumir documentos cortos, correos o registros de telemetria directamente en el hardware, evitando enviar datos sensibles a servidores externos.
- Generacion de codigo asistida en entornos embebidos: el modelo hereda capacidades de codigo del Qwen3-4B-Instruct-2507 y puede ofrecer autocompletado o explicacion de fragmentos en IDE locales sobre hardware con NPU Qualcomm.
- Procesamiento de texto multilingue (en/zh/ko): util en aplicaciones de atencion al cliente o traduccion basica para mercados asiaticos desplegadas en dispositivos de borde.
- Prototipado y evaluacion de pipelines QNN: el repositorio incluye `run_qnn_llm.py` y benchmarks publicados, lo que lo convierte en una referencia practica para desarrolladores que quieran medir throughput y latencia de LLMs en NPU Hexagon.
- Inferencia offline en entornos sin GPU: al ejecutarse sobre onnxruntime-qnn, permite desplegar generacion de texto en equipos donde no hay CUDA ni aceleradores dedicados, con un throughput medido de 4,17 tokens/s en generacion y 79,59 tokens/s en prefill sobre QCS6490.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,28 GB / 1,91 GB | 79,59 | 4,17 | 380 MB / 49,6 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: los binarios QNN ocupan 2,28 GB (AR=1) o 1,91 GB (AR=64); el RSS medido durante la inferencia es de 380 MB.
- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm (medido en QCS6490 DragonWing). No se documenta compatibilidad con otras NPUs ni con GPU.
- No cabe en GPU consumer en el sentido habitual: el paquete esta orientado a onnxruntime-qnn, no a CUDA/ROCm. No se proporcionan requisitos para RTX 4090, A100 o H100.
- Despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers<1 + huggingface-hub. Script de ejecucion incluido: `run_qnn_llm.py`.
- Latencia y throughput: 79,59 tokens/s en prefill (pp128) y 4,17 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo `burst`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-QC | ~4B | 1024 | QNN (W4A16) | Apache 2.0 | NPU Hexagon Qualcomm |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible en esta ficha | Safetensors | Apache 2.0 | GPU/CPU generica |
| Otros LLM de 4B en ONNX | ~4B | Variable | ONNX | Variable | CPU/GPU via onnxruntime |

La diferencia clave frente al modelo base es el formato y el hardware objetivo: el original se distribuye en safetensors para GPU/CPU, mientras que esta version esta empaquetada como binarios QNN para NPU Hexagon con cuantizacion W4A16 y contexto reducido a 1024 tokens.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas (documentos extensos, conversaciones multi-turno largas).
- Solo soporta ingles, chino y coreano; no hay soporte documentado de espanol.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en tareas de razonamiento complejo o generacion de codigo; no se publican comparativas de calidad.
- Dependencia de hardware Qualcomm Hexagon: no es portable a GPU NVIDIA/AMD ni a CPU generica sin reconversion.
- Throughput de generacion bajo (4,17 tokens/s en QCS6490), lo que limita su uso interactivo en tiempo real.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documenta soporte de tool calling, agentes ni modo thinking en esta ficha.
- Riesgo de alucinacion inherente a modelos de 4B; no se han publicado evaluaciones de fiabilidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
