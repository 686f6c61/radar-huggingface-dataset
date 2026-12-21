# Xylolabs/NVIDIA-Nemotron-3-Nano-4B-QC

## Resumen

NVIDIA-Nemotron-3-Nano-4B-QC es una version cuantizada y empaquetada para NPU de Qualcomm Hexagon del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado originalmente por NVIDIA Corporation. El modelo base es un SLM (small language model) de 4.000 millones de parametros entrenado desde cero, disenado como modelo unificado para tareas de razonamiento y no razonamiento, con arquitectura hibrida compuesta principalmente por capas Mamba-2 y MLP, complementadas con solo cuatro capas de atencion.

Xylolabs ha realizado la conversion a binarios de contexto QNN en precision W8A16, particionados en 6 binarios de contexto mas una cabeza LM, distribuidos en 3 dominios de proteccion FastRPC para ejecucion en la NPU Hexagon de Qualcomm. El resultado es un paquete de 4,5 GB en el repositorio, con un contexto de 1024 tokens y un consumo de memoria RSS de 507 MB durante la inferencia.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con arquitectura Mamba-2 hibrida directamente sobre hardware Qualcomm DragonWing (QCS6490), un escenario de despliegue en el borde (edge) donde las opciones de modelos cuantizados para NPU son escasas. El modelo base fue comprimido desde NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MLP con 4 capas de atencion (NoPE GQA), 42 capas en total |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W8A16 (UINT16 para estados Mamba-2, UINT8 para KV cache de atencion) |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN), 6 shards + LM head |
| Tamano del repo | 4,5 GB |
| Libreria | onnxruntime (onnxruntime-qnn) |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (commit dfaf35de3e30) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 fue entrenado desde cero por NVIDIA con fecha de corte de datos en septiembre de 2024, y fechas de modelo entre diciembre de 2025 y enero de 2026. Su arquitectura es hibrida: 42 capas compuestas principalmente por bloques Mamba-2 y capas MLP con activacion ReLU-squared, mas cuatro capas de atencion con GQA sin codificacion posicional (NoPE GQA). Esta combinacion busca reducir el coste computacional de la atencion cuadratica manteniendo capacidad de modelado de secuencias.

El modelo fue comprimido desde el modelo padre NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic (arXiv:2511.16664), que permite reducir el tamano del modelo preservando capacidades. El modelo base soporta un modo de razonamiento controlable mediante system prompt: puede generar una traza de razonamiento antes de la respuesta final, o responder directamente sin traza (con ligera perdida de precision en prompts dificiles). La version QC de Xylolabs no modifica el entrenamiento, solo el formato de despliegue: particiona el modelo en 6 binarios de contexto W8A16 y una cabeza LM W8A16, con estados Mamba-2 en UINT16 y KV cache en UINT8, distribuidos en 3 dominios de proteccion FastRPC para la NPU Hexagon.

## Capacidades

- Generacion de texto en ingles, coreano y multilingue.
- Razonamiento controlable: modo con traza de razonamiento (etiquetas think) o modo directo sin traza, configurable via system prompt.
- Tareas de razonamiento y no razonamiento en un unico modelo unificado.
- Generacion de codigo y matematicas (capacidades inferidas del modelo base, no verificadas en la informacion disponible).
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia en el borde sobre hardware Qualcomm DragonWing (QCS6490): el modelo esta empaquetado especificamente para la NPU Hexagon HTP v68, con 507 MB de RSS y 50,4 °C de temperatura en modo burst, lo que lo hace adecuado para dispositivos embebidos con restricciones termicas y de memoria.
- Asistentes locales en dispositivos IoT o industriales: con 4B de parametros y contexto de 1024 tokens, el modelo puede gestionar conversaciones cortas y tareas de clasificacion o extraccion en dispositivos sin GPU dedicada.
- Razonamiento ligero en produccion: el modo de razonamiento controlable permite activar trazas de razonamiento solo en prompts que lo requieran, optimizando latencia en el resto de casos.
- Prototipado de pipelines ONNX Runtime QNN: el repositorio incluye un script de ejecucion (`run_nemotron_h_qcs6490.py`) y un modo de benchmark, util para validar despliegues QNN antes de integrarlos en aplicaciones mayores.
- Evaluacion de modelos hibridos Mamba-2 en hardware NPU: sirve como referencia para medir el rendimiento de arquitecturas Mamba-2 cuantizadas en Hexagon, con datos publicados de prefill (2,67 tok/s) y decode (2,49 tok/s).
- Aplicaciones multilingues ligeras en ingles y coreano: el modelo soporta ambos idiomas, adecuado para tareas de traduccion o generacion de texto en dispositivos con recursos limitados.
- Benchmarking de NPU: el repositorio XylolabsInc/npu-benchmarks y el Model Zoo run guide permiten reproducir y comparar resultados en hardware Qualcomm.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, pp128 / tg32, ctx_len=1024, 3-PD AR=1):

| Hardware | Precision | Binarios (shards+head) | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 3.692,2 MB | 2,67 tok/s | 2,49 tok/s | 507 MB / 50,4 °C |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 507 MB de RSS en QCS6490 con los binarios W8A16 (3.692,2 MB de binarios en disco).
- GPU recomendadas: no aplica; el paquete esta disenado para NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). No se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible (el formato QNN es especifico de NPU Qualcomm).
- Opciones de despliegue: ONNX Runtime con backend QNN (`onnxruntime-qnn`), script `run_nemotron_h_qcs6490.py` incluido en el repositorio.
- Latencia y throughput: prefill 2,67 tok/s y decode 2,49 tok/s en QCS6490 en modo burst con ctx_len=1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-QC (este) | 4B | 1024 | QNN (W8A16) | NVIDIA Nemotron Open Model License | Hugging Face (Xylolabs) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 (safetensors) | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |
| NVIDIA-Nemotron-Nano-9B-v2 | 9B | no disponible | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre la version QC y la BF16 es el formato de despliegue (QNN para NPU frente a BF16 para GPU/CPU) y la cuantizacion W8A16.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en los binarios QNN, muy inferior al contexto tipico de modelos de 4B en GPU.
- Rendimiento bajo en terminos absolutos: 2,67 tok/s de prefill y 2,49 tok/s de decode en QCS6490, adecuado solo para aplicaciones de baja latencia exigida.
- La cuantizacion W8A16 puede degradar la precision respecto al modelo base BF16; no se han publicado metricas de degradacion.
- El modelo base tiene fecha de corte de datos en septiembre de 2024, por lo que no conoce eventos posteriores.
- Idiomas soportados limitados a ingles, coreano y multilingue generico; no se detalla la calidad por idioma.
- Licencia NVIDIA Nemotron Open Model License: es necesario revisar los terminos completos para uso comercial y redistribucion; no es una licencia permisiva tipo Apache 2.0.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El paquete QNN es especifico de la NPU Hexagon HTP v68 (QCS6490); no es portable a otras NPU o GPU sin reconversion.
- Riesgo de alucinacion inherente a modelos de 4B; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- No se dispone de informacion sobre tool calling, agentes o multi-step reasoning en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-QC
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-4b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Nemotron Developer Page: https://developer.nvidia.com/nemotron
- Paper Nemotron Elastic: https://arxiv.org/pdf/2511.16664
- Paper Nemotron-H tech report: https://arxiv.org/abs/2504.03624
- Coleccion de datasets de pre-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Coleccion de datasets de post-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
