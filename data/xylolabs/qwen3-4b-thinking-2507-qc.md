# Xylolabs/Qwen3-4B-Thinking-2507-QC

## Resumen
Qwen3-4B-Thinking-2507-QC es una version cuantizada del modelo Qwen3-4B-Thinking-2507 de Qwen, empaquetada por Xylolabs como binarios de contexto QNN para ejecucion en la NPU Hexagon de Qualcomm. Se trata de un decoder de 36 capas con atencion GQA especializado en razonamiento, con cuantizacion W4A16 y KV cache en UINT8, y una longitud de contexto limitada a 1024 tokens. El objetivo es llevar inferencia local de un modelo de 4 mil millones de parametros a hardware movil y de borde con NPU integrada, evitando la necesidad de GPU dedicada.

El modelo es relevante porque demuestra un flujo de despliegue concreto sobre ONNX Runtime QNN: el repositorio incluye un script de ejecucion (`run_qnn_llm.py`), binarios AR=1 y AR=64 y benchmarks medidos en una placa QCS6490 DragonWing. El tamano total del repositorio es de 5,0 GB, y los binarios ocupan 2,27 GB y 1,89 GB respectivamente. La licencia Apache-2.0, heredada del modelo base, permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder GQA (36 capas), modelo base Qwen3-4B-Thinking-2507 |
| Parametros totales | 4B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN para Qualcomm Hexagon NPU |
| Libreria | onnxruntime, onnxruntime-qnn |
| Hardware objetivo | Qualcomm Hexagon (HTP v68) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del checkpoint Qwen3-4B-Thinking-2507 (commit `768f209d9ea8`) para ONNX Runtime QNN. La arquitectura conserva el decoder de 36 capas con Grouped Query Attention del Qwen3-4B-Thinking-2507 original, pero se compila a binarios de contexto QNN especificos para la NPU Hexagon. La cuantizacion aplica pesos en 4 bits con activaciones en 16 bits (W4A16) y cache KV en UINT8, lo que reduce el espacio en memoria a 2,27 GB (AR=1) o 1,89 GB (AR=64).

La model card no detalla el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa); solo indica que el modelo base es Qwen3-4B-Thinking-2507. Tampoco se indica si el proceso de cuantizacion fue PTQ o QAT ni la metodologia de calibracion.

## Capacidades
- Generacion de texto con modo razonamiento (el modelo base es de la familia Thinking, con etiquetas think en la salida).
- Razonamiento multi-paso para problemas matematicos y logicos.
- Capacidades multilingues en ingles, chino y coreano.
- Ejecucion local en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Inferencia con dos variantes de binario: AR=1 (autoregresivo token a token) y AR=64 (por lotes de 64).
- Contexto corto (1024 tokens), adecuado para prompts y respuestas breves.

No se indica soporte de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso
- Asistente de razonamiento en dispositivos de borde: el modelo puede ejecutar preguntas de logica y matematicas localmente en placas QCS6490 sin GPU, con un consumo de memoria de 386 MB RSS y 52,4 °C medidos.
- Validacion de resultados en movil/IoT: con W4A16 y KV cache UINT8 cabe en NPU Hexagon y permite consultas breves (1024 tokens) en entornos sin conectividad.
- Generacion de respuestas conversacionales cortas: con `pp128` de 80,45 tokens/s y `tg32` de 4,08 tokens/s, es viable para turnos cortos en asistentes embebidos.
- Evaluacion de pipelines QNN en produccion: sirve como referencia para medir prestaciones de onnxruntime-qnn en HTP v68 antes de portar modelos mayores.
- Prototipado de agentes con prompts cortos: con `ctx_len=1024` encaja en tareas de clasificacion, extraccion o Q&A breve donde no se requiere memoria extensa.
- Demostracion y benchmarking de hardware: el repositorio XylolabsInc/npu-benchmarks permite comparar rendimiento entre placas y configuraciones de cuantizacion.

## Benchmarks y rendimiento
Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,27 GB / 1,89 GB | 80,45 | 4,08 | 386 MB / 52,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM/espacio en memoria: 2,27 GB (binario AR=1) o 1,89 GB (binario AR=64); RSS medido de 386 MB en inferencia.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68). No se proporcionan requisitos para GPU NVIDIA/AMD.
- Compatibilidad con consumer GPU: no disponible; los binarios QNN no estan pensados para GPU de consumo.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn sobre hardware Qualcomm con Hexagon NPU. El repositorio incluye `run_qnn_llm.py` como punto de entrada.
- Latencia y throughput: 80,45 tokens/s en prefill (`pp128`) y 4,08 tokens/s en generacion (`tg32`), medidos en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | NPU Hexagon | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-QC | 4B | 1024 | ONNX/QNN (W4A16) | Si (HTP v68) | Apache-2.0 |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | No disponible en la informacion | Safetensors/GGUF | No (requiere conversion) | Apache-2.0 |
| Otras cuantizaciones QNN de Qwen3-4B | No disponible | No disponible | ONNX/QNN | No disponible | No disponible |

## Limitaciones y advertencias
- Contexto muy limitado: 1024 tokens, insuficiente para tareas de razonamiento extenso o documentos largos.
- Idiomas restringidos a ingles, chino y coreano; no se garantiza castellano.
- Riesgo de alucinacion propio de modelos de 4B y de la cuantizacion W4A16, que puede degradar precision frente al modelo base en FP16.
- Ligado a hardware Qualcomm Hexagon concreto (HTP v68); no es portable a GPU o CPU convencionales sin recompilacion.
- Los benchmarks miden velocidad, no calidad; no hay datos publicados de MMLU, HumanEval o GSM8K para esta version cuantizada.
- La model card indica que es un proyecto comunitario independiente y no esta afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Aunque la licencia es Apache-2.0, la cuantizacion puede introducir errores no presentes en el modelo base; se recomienda validar en tareas concretas antes de produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia del modelo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-qc/
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: incluidos en el repositorio de Hugging Face.
