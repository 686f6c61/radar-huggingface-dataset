# Xylolabs/Qwen3-8B-QC

## Resumen

Qwen3-8B-QC es una version cuantizada del modelo Qwen/Qwen3-8B de Alibaba, empaquetada como context binaries de QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su proposito es habilitar la inferencia local de un LLM de 8.000 millones de parametros en hardware edge con aceleracion NPU, algo que con pesos en precision completa resulta inviable en ese tipo de dispositivos.

El modelo mantiene la arquitectura original de Qwen3-8B: un decoder transformer de 36 capas con atencion GQA. La cuantizacion aplicada es W4A16 (pesos en 4 bits, activaciones en 16 bits) con cache KV en UINT8, y la longitud de contexto configurada en los binarios es de 1024 tokens, muy por debajo del contexto nativo del modelo base.

Su relevancia radica en que demuestra un flujo de despliegue de LLMs en NPUs Hexagon mediante `onnxruntime-qnn`, con benchmarks medidos en un SoC QCS6490 DragonWing (HTP v68) que reportan 57,12 tokens/s en prefill y 2,54 tokens/s en generacion, con un consumo de memoria RSS de 530 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 36 capas con GQA (heredada de Qwen3-8B) |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (configurada en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV en UINT8 |
| Idiomas soportados | Ingles, chino, coreano (segun tags del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN para ONNX Runtime (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un decoder transformer denso de 36 capas con atencion de consultas agrupadas (GQA). Esta version no reentrena el modelo: parte del checkpoint `b968826d9c46` de Qwen/Qwen3-8B y lo convierte a un formato ejecutable en la NPU Hexagon mediante el stack QNN de Qualcomm, con cuantizacion de pesos a 4 bits y activaciones a 16 bits (W4A16) y cache KV en UINT8.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales en la model card del autor; la contribucion principal es el empaquetado y la cuantizacion para el runtime QNN.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-8B (no se documentan capacidades especificas en la model card).
- Ejecucion en NPU Hexagon mediante `onnxruntime-qnn`, con soporte de modo `burst` en HTP v68.
- Inferencia local en dispositivos edge con huella de memoria reducida (530 MB RSS medidos).
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistentes locales en dispositivos edge: el modelo permite generar respuestas de texto en hardware con NPU Hexagon (por ejemplo, SoCs QCS6490) sin depender de la nube, con un consumo de memoria de 530 MB y una ventana de 1024 tokens suficiente para conversaciones cortas.
- Clasificacion y resumen de textos en el dispositivo: la ventana de 1024 tokens cubre documentos breves, notas o transcripciones cortas, y la ejecucion en NPU libera la CPU para otras tareas del sistema.
- Procesamiento de texto en ingles, chino y coreano en entornos industriales o de campo: el soporte trilingue permite atender flujos multilingues en dispositivos sin conectividad.
- Prototipado de pipelines de inferencia en NPU: el repositorio incluye `run_qnn_llm.py` y binarios con `AR=1` y `AR=64`, lo que facilita validar el rendimiento de QNN antes de integrar el modelo en una aplicacion mayor.
- Generacion de codigo asistida en entornos de desarrollo embebido: el modelo base Qwen3-8B tiene capacidad de codigo, y esta version permite ejecutarlo en un dispositivo local para autocompletado o explicacion de fragmentos cortos.
- Evaluacion de cuantizacion W4A16 en produccion: los benchmarks publicados (prefill 57,12 tokens/s, generacion 2,54 tokens/s en QCS6490) sirven como referencia para decidir si la precision cuantizada es aceptable en una aplicacion concreta.
- Chat de baja latencia en kioscos o terminales: con 2,54 tokens/s en generacion, es adecuado para respuestas breves en interfaces de atencion presencial donde no se requiere streaming rapido.

## Benchmarks y rendimiento

Resultados publicados por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,27 GB / 3,66 GB | 57,12 | 2,54 | 530 MB / 52,0 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en las pruebas publicadas, SoC QCS6490 DragonWing).
- Tamano de los binarios: 4,27 GB (`AR=1`) y 3,66 GB (`AR=64`).
- Memoria RSS medida en inferencia: 530 MB.
- Temperatura medida durante la prueba: 52,0 °C.
- No cabe en GPU consumer convencional en este formato: los binarios QNN estan pensados para la NPU Hexagon, no para CUDA ni ROCm.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 57,12 tokens/s en prefill (`pp128`) y 2,54 tokens/s en generacion (`tg32`). No se proporcionan datos de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-QC | 8.000 M | 1024 tokens (en binarios QNN) | Context binaries QNN / `onnxruntime-qnn` | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8.000 M | No disponible en la informacion proporcionada | Safetensors (modelo base) | Apache-2.0 | Hugging Face |
| Alternativas cuantizadas para NPU Hexagon | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre otras conversiones QNN de Qwen3-8B ni de modelos equivalentes para Hexagon en los datos proporcionados.

## Limitaciones y advertencias

- La longitud de contexto de los binarios es de 1024 tokens, muy inferior al contexto nativo del modelo base; las tareas que requieran contexto largo no son viables con esta conversion.
- La generacion a 2,54 tokens/s en QCS6490 limita el uso a respuestas breves o aplicaciones no interactivas en tiempo real.
- La cuantizacion W4A16 y la cache KV en UINT8 pueden degradar la calidad respecto al modelo base; no se publican evaluaciones de calidad (perplejidad, benchmarks) que cuantifiquen esa perdida.
- El modelo esta empaquetado exclusivamente para NPU Hexagon con `onnxruntime-qnn`; no es portable a GPU o CPU sin reconversion.
- Los idiomas documentados son ingles, chino y coreano; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los LLM de 8.000 millones de parametros; no se documentan mecanismos de mitigacion especificos.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
