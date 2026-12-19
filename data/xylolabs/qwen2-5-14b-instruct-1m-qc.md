# Xylolabs/Qwen2.5-14B-Instruct-1M-QC

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-QC es una cuantizacion en formato de contexto binario QNN (QNN context binaries) del modelo Qwen/Qwen2.5-14B-Instruct-1M, preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante onnxruntime-qnn. El modelo base es un decoder de 48 capas con atencion GQA de 14.000 millones de parametros, ajustado para instrucciones y con una ventana de contexto nominal de 1M tokens en su version original.

La version cuantizada emplea pesos W4A16 (4 bits de peso, 16 bits de activacion) con cache KV en UINT8 y una longitud de contexto configurada de 1024 tokens. El repositorio ocupa 16,2 GB y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial con atribucion.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de 14B en hardware de borde con NPU dedicada (QCS6490 DragonWing, Hexagon HTP v68), alcanzando 31,72 tokens/s en prefill y 1,42 tokens/s en generacion con un consumo de memoria RSS de 323 MB, algo inusual para un modelo de este tamano en un SoC de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 48 capas, GQA (Grouped Query Attention) |
| Parametros totales | 14B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (en esta cuantizacion); 1M tokens en el modelo base |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder de 48 capas con atencion GQA, disenado para instrucciones y con soporte de contexto extendido hasta 1M tokens mediante tecnicas de atencion eficiente del linaje Qwen2.5. La cuantizacion de Xylolabs mantiene la arquitectura del modelo original pero compila los pesos a binarios de contexto QNN especificos para la NPU Hexagon, con cuantizacion de pesos a 4 bits y cache KV en UINT8.

No se dispone de informacion detallada sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion tecnica destacable de esta version es la compilacion a QNN context binaries para despliegue en NPU, con un binario de 7,66 GB (AR=1) o 6,96 GB (AR=64), lo que permite ejecutar inferencia en hardware de borde sin GPU dedicada.

## Capacidades

- Generacion de texto y seguimiento de instrucciones (modelo Instruct).
- Razonamiento y matematicas (heredadas del modelo base Qwen2.5).
- Generacion de codigo (capacidad estandar de Qwen2.5-14B-Instruct).
- Soporte multilingue limitado a ingles, chino y coreano segun los tags del repositorio.
- Inferencia en NPU Hexagon mediante onnxruntime-qnn.
- Contexto efectivo reducido a 1024 tokens en esta cuantizacion (frente a 1M en el modelo base).
- No se documenta soporte de tool calling, agentes o vision en la informacion disponible.

## Casos de uso

- Inferencia en dispositivos de borde: el modelo puede ejecutarse en SoCs con NPU Hexagon (como QCS6490) para tareas de generacion de texto sin conexion, gracias a su compilacion QNN y bajo consumo de memoria (323 MB RSS).
- Asistentes locales en ingles, chino o coreano: con 1024 tokens de contexto, es adecuado para conversaciones cortas o consultas puntuales en dispositivos con recursos limitados.
- Prototipado de pipelines onnxruntime-qnn: sirve como referencia para desarrolladores que quieran integrar modelos LLM en flujos de Qualcomm AI Engine Direct.
- Evaluacion de cuantizacion W4A16: util para investigar el impacto de la cuantizacion a 4 bits en la calidad de salida de un modelo de 14B.
- Despliegue en entornos industriales o IoT: la NPU Hexagon permite inferencia de bajo consumo energetico en equipos embebidos.
- Generacion de texto en aplicaciones de automocion o robotica con SoCs Qualcomm, donde no hay GPU dedicada.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7,66 GB / 6,96 GB | 31,72 | 1,42 | 323 MB / 51,2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el binario QNN ocupa 7,66 GB (AR=1) o 6,96 GB (AR=64); el RSS medido en inferencia es de 323 MB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Hexagon (HTP v68) y no para GPU.
- Compatibilidad consumer: no cabe en GPU consumer estandar porque el formato QNN es especifico de NPU Qualcomm; requiere SoC con Hexagon (por ejemplo, QCS6490 DragonWing).
- Opciones de despliegue: onnxruntime-qnn con el script `run_qnn_llm.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 31,72 tokens/s en prefill (pp128) y 1,42 tokens/s en generacion (tg32) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-QC | 14B | 1024 (cuantizado) / 1M (base) | Apache-2.0 | QNN context binaries | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct-1M | 14B | 1M | Apache-2.0 | safetensors | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | 14B | 32K (tipico) | Apache-2.0 | safetensors | Hugging Face |

La diferencia principal frente al modelo base es el formato de despliegue (QNN para NPU frente a safetensors para GPU/CPU) y la reduccion drastica del contexto efectivo (1024 frente a 1M tokens).

## Limitaciones y advertencias

- Contexto efectivo limitado a 1024 tokens en esta cuantizacion, muy inferior al 1M del modelo base.
- Solo soporta ingles, chino y coreano segun los tags; no se documenta espanol.
- La cuantizacion W4A16 puede degradar la calidad de salida frente al modelo en precision completa; no se han publicado benchmarks de calidad.
- El formato QNN es especifico de NPU Qualcomm Hexagon; no es portable a GPU o CPU convencionales.
- Riesgo de alucinacion inherente a modelos de 14B, no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial con atribucion; consultar NOTICE para detalles.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documenta soporte de tool calling, agentes ni vision en esta version.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de referencia (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
