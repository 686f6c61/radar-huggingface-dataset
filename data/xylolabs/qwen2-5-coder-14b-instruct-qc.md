# Xylolabs/Qwen2.5-Coder-14B-Instruct-QC

## Resumen

Qwen2.5-Coder-14B-Instruct-QC es una version cuantizada en binarios de contexto QNN del modelo Qwen2.5-Coder-14B-Instruct, publicada por Xylolabs para su ejecucion en la NPU Hexagon de Qualcomm. El modelo base es un decoder de 48 capas con 14,7 mil millones de parametros y atencion GQA, especializado en generacion de codigo e instrucciones, desarrollado por Qwen (Alibaba).

La ficha corresponde a un artefacto de despliegue, no a un modelo entrenado desde cero: se ha cuantizado el modelo original a W4A16 con KV cache en UINT8 y se ha empaquetado en formato ONNX Runtime con el execution provider QNN, con una longitud de contexto de 1024 tokens y soporte para 6-PD Multi-PD. El repositorio ocupa 16,2 GB y la inferencia se realiza mediante `onnxruntime-qnn`.

Su relevancia radica en que permite ejecutar un modelo de codigo de 14B en hardware de borde con NPU Hexagon (por ejemplo, la plataforma QCS6490 DragonWing), algo que no es viable con el modelo en precision completa. La informacion disponible se limita a la model card y a los metadatos de Hugging Face; no hay datos sobre el proceso de cuantizacion mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 48 capas (modelo base Qwen2.5-Coder-14B-Instruct) |
| Parametros totales | 14,7B (segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en el artefacto QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles, chino, coreano (segun metadatos del modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto deriva de Qwen2.5-Coder-14B-Instruct, un transformer decoder de 48 capas con Grouped Query Attention y 14,7B de parametros. La model card no detalla el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO); esa informacion corresponderia a la ficha del modelo original de Qwen, no a este repositorio.

La innovacion de este repositorio es el pipeline de cuantizacion y empaquetado: pesos en W4A16, KV cache en UINT8, binarios de contexto QNN compilados para Hexagon HTP v68 y configuracion 6-PD Multi-PD. El contexto se limita a 1024 tokens, muy por debajo del contexto nativo del modelo base. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y codigo en ingles, chino y coreano.
- Instrucciones y conversacion multi-turno (modelo Instruct), limitada por el contexto de 1024 tokens del artefacto.
- Razonamiento sobre codigo: generacion, explicacion y transformacion de fragmentos, segun el proposito del modelo base.
- Ejecucion en NPU Hexagon mediante ONNX Runtime con el execution provider QNN.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo en dispositivos de borde: ejecutar el modelo en una NPU Hexagon (QCS6490 o similar) para autocompletar y explicar codigo sin depender de la nube, con un consumo de memoria de 669 MB RSS medido.
- Generacion de funciones cortas en herramientas embebidas: el contexto de 1024 tokens es suficiente para prompts de una sola funcion o fragmento, como el ejemplo de la model card ("Write a Python function to reverse a string").
- Revision y transformacion de snippets en entornos con conectividad limitada: el modelo puede reescribir o documentar fragmentos pequenos localmente.
- Prototipado de pipelines de inferencia QNN: el repositorio sirve como referencia para integrar modelos LLM cuantizados en ONNX Runtime con el execution provider QNN.
- Evaluacion de rendimiento en hardware Qualcomm: util para medir throughput y latencia de un 14B cuantizado en NPU antes de decidir un despliegue mayor.
- Educacion e investigacion sobre cuantizacion W4A16: el artefacto permite estudiar el impacto de la cuantizacion en un modelo de codigo de 14B sobre hardware de bajo consumo.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7,66 GB / 6,96 GB | 33,46 | 1,39 | 669 MB / 51,2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 (Qualcomm), probado en QCS6490 DragonWing.
- Memoria: binarios de 7,66 GB (AR=1) y 6,96 GB (AR=64); RSS medido de 669 MB durante la ejecucion.
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para A100/H100: el formato es especifico de QNN/Hexagon.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio.
- Rendimiento medido: 33,46 tokens/s en prefill (pp128) y 1,39 tokens/s en generacion (tg32) en QCS6490.
- No se dispone de datos de latencia ni throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-14B-Instruct-QC | 14,7B | 1024 | QNN/ONNX Runtime | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14,7B | No disponible en esta ficha | safetensors (modelo original) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen2.5-Coder-14B | 14,7B | Depende de la configuracion | GGUF | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones genericas; no se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens: no apto para tareas que requieran ventanas largas de codigo o conversaciones extensas.
- Rendimiento de generacion bajo (1,39 tokens/s en QCS6490): adecuado para prototipos y uso interactivo ligero, no para cargas de produccion de alto throughput.
- Dependencia de hardware Qualcomm Hexagon: no ejecutable en GPU o CPU convencionales sin recompilar o reconvertir el artefacto.
- Idiomas limitados a ingles, chino y coreano; el castellano no figura entre los idiomas soportados.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de calidad tras la cuantizacion.
- Licencia Apache-2.0 heredada del modelo base; el proyecto es independiente y no esta afiliado ni respaldado por Qualcomm.
- No se documenta soporte de tool calling ni de agentes en este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio de referencia del pipeline: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
