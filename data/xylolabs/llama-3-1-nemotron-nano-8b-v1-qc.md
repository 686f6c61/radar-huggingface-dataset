# Xylolabs/Llama-3.1-Nemotron-Nano-8B-v1-QC

## Resumen

Llama-3.1-Nemotron-Nano-8B-v1-QC es una version cuantizada del modelo nvidia/Llama-3.1-Nemotron-Nano-8B-v1 publicada por Xylolabs, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. No es un modelo nuevo: es una conversion del checkpoint base de NVIDIA a un formato optimizado para aceleracion en hardware Qualcomm mediante ONNX Runtime con el ejecutor QNN (onnxruntime-qnn).

El modelo base es un decoder de 32 capas con atencion GQA (Grouped Query Attention) de aproximadamente 8.000 millones de parametros. Esta version QC aplica cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) con cache KV en UINT8 y una longitud de contexto limitada a 1024 tokens. El repo ocupa 8,7 GB e incluye el script run_qnn_llm.py para inferencia local.

Su relevancia es practica: permite ejecutar un modelo de 8B en dispositivos con NPU Hexagon (por ejemplo, la placa QCS6490 DragonWing) sin GPU dedicada, con un consumo de memoria RSS de 501 MB y temperaturas de 52,0 C en las pruebas publicadas. Esta orientado a desarrolladores que despliegan LLMs en edge computing con hardware Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 32 capas, GQA |
| Parametros totales | ~8B (modelo base); no disponible el recuento exacto tras cuantizacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko |
| Licencia | nvidia-open-model-license (sujeta tambien a Llama 3.1 Community License) |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); repo de 8,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base nvidia/Llama-3.1-Nemotron-Nano-8B-v1: un transformer decoder de 32 capas con atencion GQA. La model card de esta version QC no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineamiento como RLHF o DPO); esa informacion corresponderia a la model card de NVIDIA y no se incluye aqui.

La innovacion tecnica de esta publicacion es la conversion a binarios QNN para la NPU Hexagon (HTP v68 en el caso de QCS6490). Se aplica cuantizacion W4A16 con cache KV en UINT8, lo que reduce el peso de los binarios a 4,09 GB (AR=1) o 3,58 GB (AR=64) y permite la ejecucion en memoria limitada. La model card indica "Built with Llama. Improved using Qwen", sin mas detalle sobre el procedimiento de cuantizacion ni sobre el papel de Qwen en el proceso.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y generacion de codigo heredados del modelo base Nemotron Nano 8B (no se detallan capacidades especificas en la model card de esta version cuantizada).
- Inferencia en NPU Hexagon mediante ONNX Runtime con el ejecutor QNN (onnxruntime-qnn).
- Ejecucion local en dispositivos edge con memoria reducida (RSS de 501 MB medida).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta version.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos edge con NPU Qualcomm: el modelo puede ejecutarse en placas como QCS6490 DragonWing usando la NPU Hexagon en lugar de una GPU, con un consumo de memoria de 501 MB, lo que lo hace adecuado para dispositivos embebidos con recursos limitados.
- Asistentes locales en ingles y coreano: la ventana de 1024 tokens permite conversaciones cortas y tareas de generacion de texto en dispositivos sin conexion a la nube.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia para desarrolladores que quieran integrar LLMs cuantizados en aplicaciones que usen el ejecutor QNN de ONNX Runtime.
- Clasificacion y resumen de textos breves: con contexto de 1024 tokens, es adecuado para tareas de procesamiento de documentos cortos o respuestas puntuales en entornos de bajo consumo.
- Evaluacion de cuantizacion W4A16 en hardware Qualcomm: el repo incluye BENCHMARKS.md con datos de precision y rendimiento, util para comparar configuraciones de cuantizacion en NPU.
- Despliegue en entornos con restricciones termicas: las pruebas reportan 52,0 C en QCS6490, lo que permite operar en dispositivos con disipacion limitada.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,09 GB / 3,58 GB | 65,51 | 2,58 | 501 MB / 52,0 C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md para el desglose completo de precision y rendimiento.

## Requisitos de hardware

- VRAM/VRAM equivalente: no aplica GPU; el modelo se ejecuta en NPU Hexagon. El binario ocupa 4,09 GB (AR=1) o 3,58 GB (AR=64) y el RSS medido es de 501 MB.
- GPU recomendadas: no aplica; el formato QNN esta orientado a NPU Qualcomm Hexagon (HTP v68 en QCS6490).
- Compatibilidad con GPU consumer: no disponible; los binarios QNN no estan pensados para GPUs NVIDIA/AMD.
- Opciones de despliegue: ONNX Runtime con ejecutor QNN (onnxruntime-qnn), script run_qnn_llm.py incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 65,51 tokens/s en prefill (pp128) y 2,58 tokens/s en generacion (tg32) en QCS6490 DragonWing con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-Nemotron-Nano-8B-v1-QC | ~8B (base) | 1024 | QNN / NPU Hexagon | nvidia-open-model-license + Llama 3.1 | Hugging Face (repo de 8,7 GB) |
| nvidia/Llama-3.1-Nemotron-Nano-8B-v1 | ~8B | no disponible en esta ficha | safetensors (formato original) | nvidia-open-model-license + Llama 3.1 | Hugging Face |
| Otras cuantizaciones GGUF de Nemotron Nano 8B | ~8B | depende de la configuracion | GGUF / CPU-GPU | segun el publicador | no disponible en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (mismo tamano u objetivo edge) no esta disponible en la informacion proporcionada; solo se dispone del modelo base y de esta conversion QNN.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Solo ingles y coreano; no hay soporte declarado de castellano.
- La cuantizacion W4A16 y el KV cache UINT8 pueden degradar la calidad respecto al modelo base; no se publican metricas de calidad (perplejidad, benchmarks) en la informacion disponible.
- Restricciones de licencia: sujeta a NVIDIA Open Model License y Llama 3.1 Community License; es necesario revisar ambas para uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento en produccion para esta version cuantizada.
- La fecha de creacion del repo (2026-12-19) es posterior a la fecha actual conocida; conviene verificar la integridad y procedencia de los artefactos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-Nemotron-Nano-8B-v1-QC
- Modelo base: https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-8B-v1
- Revision del modelo base citada: https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-8B-v1/tree/54641c1611fcff44fa4865626462445e0a153fc7
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia Llama 3.1 Community: https://www.llama.com/llama3_1/license/
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
