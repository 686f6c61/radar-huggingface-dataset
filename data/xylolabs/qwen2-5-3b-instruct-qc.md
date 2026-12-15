# Xylolabs/Qwen2.5-3B-Instruct-QC

## Resumen

Qwen2.5-3B-Instruct-QC es una cuantizacion del modelo Qwen/Qwen2.5-3B-Instruct preparada por Xylolabs para ejecutarse sobre las NPU Hexagon de Qualcomm mediante binarios de contexto QNN y ONNX Runtime. El modelo base es un decoder transformer de 3.000 millones de parametros con atencion GQA (36 capas), orientado a generacion de texto e instrucciones en varios idiomas, y esta version cuantizada emplea un esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) con KV cache en UINT8 y una longitud de contexto de 1024 tokens.

Su relevancia radica en que permite desplegar un LLM de 3B en hardware movil o de borde basado en Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68), donde las GPU convencionales no estan disponibles. El repositorio ocupa 3,8 GB e incluye binarios QNN listos para inferencia, junto con un script `run_qnn_llm.py` para ejecucion directa.

La licencia es la Qwen Research License (heredada del modelo base), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 36 capas |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | ONNX / binarios de contexto QNN para Hexagon NPU |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-3B-Instruct original, que emplea una arquitectura transformer decoder con attention de tipo grouped-query (GQA) y se distribuye en 36 capas. La cuantizacion aplicada por Xylolabs es W4A16: los pesos se almacenan en 4 bits y las activaciones se mantienen en 16 bits, mientras que la KV cache se comprime a UINT8. Los artefactos se empaquetan como binarios de contexto QNN compilados para la Hexagon Tensor Processor (HTP) de Qualcomm, con dos variantes de tamano (1,75 GB y 1,45 GB segun el factor de autoregresion AR=1 o AR=64).

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. Tampoco se documentan innovaciones de decodificacion especulativa ni tecnicas de atencion lineal en esta version cuantizada.

## Capacidades

- Generacion de texto e instrucciones en ingles, coreano, chino, japones y otros idiomas (multilingual).
- Razonamiento y respuesta a preguntas de proposito general, heredados del modelo base Qwen2.5-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en esta cuantizacion).
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN.
- Inferencia con contexto limitado a 1024 tokens.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en esta ficha.

## Casos de uso

- Asistentes en dispositivos moviles y de borde: el modelo cabe en 1,45-1,75 GB de binarios y se ejecuta sobre la NPU Hexagon, lo que permite asistentes conversacionales locales sin depender de la nube en dispositivos con QCS6490 o similar.
- Procesamiento de lenguaje en equipos industriales o IoT: con 170 MB de RSS medidos en QCS6490, es viable integrar generacion de texto en gateways de borde con recursos de memoria muy limitados.
- Clasificacion y resumen de textos cortos en el dispositivo: la ventana de 1024 tokens es suficiente para resumenes de parrafos, extraccion de entidades o clasificacion de mensajes en tiempo real.
- Traduccion y atencion multilingue ligera: al soportar en, ko, zh, ja y multilingual, puede emplearse para traduccion de mensajes cortos o respuestas multilingues en aplicaciones moviles.
- Prototipado de pipelines LLM sobre Qualcomm: el script `run_qnn_llm.py` y los binarios QNN permiten validar rapidamente la inferencia en NPU antes de integrar en una aplicacion mayor.
- Generacion de respuestas en entornos sin conectividad: al ejecutarse localmente, sirve para aplicaciones offline donde no se puede enviar texto a servicios externos por privacidad o falta de red.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,75 GB / 1,45 GB | 285,62 | 8,31 | 170 MB / 53,5 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el modelo se ejecuta en NPU Hexagon con un RSS medido de 170 MB en QCS6490 y binarios de 1,45-1,75 GB en disco.
- GPU recomendadas: no aplica; el despliegue esta orientado a NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato QNN esta pensado para NPU de Qualcomm, no para GPU de consumo.
- Opciones de despliegue: ONNX Runtime con proveedor QNN (`onnxruntime-qnn`), script `run_qnn_llm.py` incluido en el repositorio, descarga via `huggingface-hub`. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 285,62 tokens/s en prefill (pp128) y 8,31 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-QC | 3B | 1024 tokens | ONNX/QNN para Hexagon NPU | qwen-research | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | 32.768 tokens (segun model card original) | safetensors, GGUF (comunidad) | qwen-research | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | safetensors, GGUF | qwen-research | Hugging Face |

La comparativa se limita al modelo base y a una variante de menor tamano de la misma familia; no se dispone de datos de otros modelos cuantizados para Hexagon NPU en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia qwen-research restringe el uso comercial; es necesario revisar los terminos de la Qwen Research License antes de desplegar en produccion.
- La longitud de contexto se reduce a 1024 tokens en esta cuantizacion, muy por debajo del contexto original del modelo base.
- La cuantizacion W4A16 y la KV cache UINT8 pueden degradar la calidad respecto al modelo base en tareas de razonamiento y codigo; no se publican benchmarks de calidad que lo cuantifiquen.
- Riesgo de alucinacion inherente a un modelo de 3B, agravado por la cuantizacion.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validacion comunitaria del funcionamiento en distintos dispositivos.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El despliegue esta limitado a hardware con NPU Hexagon compatible (HTP v68 en QCS6490); no es portable a GPU o CPU convencionales sin reconversion.
- No se documenta soporte de tool calling, agentes ni modo thinking en esta version.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/tree/aa8e72537993ba99e69dfaafa59ed015b17504d1
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Licencia: NOTICE y LICENSE en el repositorio de Hugging Face
