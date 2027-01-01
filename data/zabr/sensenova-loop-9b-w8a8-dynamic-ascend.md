# zabr/SenseNova-Loop-9B-W8A8-Dynamic-Ascend

## Resumen

SenseNova-Loop-9B-W8A8-Dynamic-Ascend es una cuantizacion W8A8 con activaciones dinamicas del modelo multimodal SenseNova-Loop-9B, publicada por el usuario zabr y orientada especificamente al hardware NPU de Huawei Ascend (910B/910C) mediante CANN y ModelSlim. El modelo base emplea una arquitectura de transformer con bucle (looped transformer) de 32 capas fisicas ejecutadas en 56 visitas, enrutamiento de dos flujos mHC con Sinkhorn de 20 pasos y 24 capas Gated DeltaNet, con una torre de vision de 27 capas y MTP integrado.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones nativas en formato AscendV1 para un modelo de esta familia: reduce el HBM cargado en una Ascend 910C de 21,30 GiB a 15,05 GiB (-29,3%) y el tamano en disco de 17,99 GiB a 11,93 GiB (-33,7%), manteniendo 176/176 capas lineales en INT8 con un coseno minimo de 0,99983. El modelo resuelve el problema de desplegar un modelo de ~9B con vision en una sola tarjeta Ascend sin perder fidelidad en las rutas recurrentes y de enrutamiento, que se mantienen en FP32.

El pipeline declarado es image-text-to-text y la licencia Apache-2.0, heredada del modelo base sensenova/SenseNova-Loop-9B. No se declaran idiomas soportados en los metadatos de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (32 capas fisicas, 56 visitas en bucle [4, 28) x 2 pasadas) con two-stream mHC (Sinkhorn 20 pasos) y 24 capas Gated DeltaNet; torre de vision de 27 capas y MTP integrado |
| Parametros totales | 9B (segun denominacion del modelo; no disponible el desglose exacto) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 dynamic (pesos y activaciones INT8 con cuantizacion dinamica por token); capas mHC, loop gate, GDN recurrent, embeddings, lm_head, vision y MTP en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato AscendV1 / ModelSlim, version 1.0.0, group_size 0); repo de 12,8 GB con 1.048 tensores exportados (352 cuantizados y 696 en FLOAT) |

## Arquitectura y entrenamiento

El modelo base es un transformer con ejecucion en bucle: 32 capas fisicas se recorren 56 veces (bloque [4, 28) repetido en dos pasadas), lo que permite profundidad efectiva sin crecer en parametros ni en memoria de pesos. Combina dos mecanismos de atencion: atencion completa en parte de las capas y 24 capas Gated DeltaNet (GDN) para atencion lineal recurrente. El enrutamiento entre flujos se hace con mHC (multi-head/hidden routing con Sinkhorn de 20 pasos), que se mantiene en FP32 para preservar la estabilidad numerica.

Esta release no entrena el modelo: aplica una cuantizacion post-entrenamiento W8A8 dinamica sobre 176 matrices lineales (96 de MLP, 32 de proyecciones self_attn q/k/v/o y 48 de linear_attn in_proj_qkv/in_proj_z). El resto de tensores criticos (mhc_attn y mhc_ffn, loop_gate.logits, proyecciones GDN in_proj_a/in_proj_b/out_proj, lm_head, embed_tokens, torre visual y MTP) se mantienen en FP32 o BF16. No se han publicado en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multimodal: pipeline image-text-to-text, con torre de vision de 27 capas integrada.
- Razonamiento y conversacion multi-turno (tag conversational).
- Inferencia en bucle: 56 visitas sobre 32 capas fisicas, lo que aporta profundidad efectiva sin aumentar el numero de pesos.
- Atencion hibrida: atencion completa combinada con 24 capas Gated DeltaNet para modelado de secuencias largas.
- MTP (multi-token prediction) integrado en el modelo base.
- Capacidades de codigo, matematicas y tool calling: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de ~9B en una sola Ascend 910C: la cuantizacion W8A8 reduce el HBM a 15,05 GiB, lo que permite cargar el modelo completo en una unica tarjeta junto con margen para KV cache.
- Servicio de chat con imagenes en infraestructura Huawei Ascend: el pipeline image-text-to-text y la torre visual en BF16 permiten atender consultas sobre imagenes en entornos donde no es viable usar GPUs NVIDIA.
- Sustitucion de un despliegue BF16 para reducir coste de memoria: el -29,3% de HBM y el -33,7% en disco permiten consolidar mas instancias por nodo sin recuantizar el modelo base.
- Integracion en vLLM-Ascend o SGLang NPU: el formato AscendV1 (version 1.0.0, group_size 0, sin offset) esta disenado para encajar en los PRs upstream de SenseNovaLoopForConditionalGeneration (vllm#64832, sglang#47281).
- Evaluacion de fidelidad numerica en NPU: permite comparar la salida W8A8 frente al baseline BF16 en 176 capas con npu_quant_matmul y validar max_rel_L2 y min_cos en pipelines de QA.
- Inferencia con PyTorch + torch_npu: los 176 lineales W8A8_DYNAMIC se enlazan directamente con torch_npu.npu_dynamic_quant y npu_quant_matmul, lo que permite ejecutar el modelo sin hooks personalizados.
- Protocolos de verificacion de integridad en produccion: el repositorio incluye 18/18 SHA256SUMS.txt y modeling_sensenova_loop.py sin modificar, lo que facilita auditorias y despliegues reproducibles.

## Benchmarks y rendimiento

Los datos publicados en la model card son de fidelidad numerica y de memoria en Ascend 910C (CANN 9.0.0, bucle de 56 visitas), no de benchmarks estandar de tareas:

| Metrica | BF16 baseline | W8A8 dynamic (176L) | Ganancia verificada |
|---|---|---|---|
| HBM cargada (1x 910C) | 21,30 GiB | 15,05 GiB | -29,3% (-6,25 GiB) |
| Tamano en disco | 17,99 GiB | 11,93 GiB | -33,7% |
| Alineacion INT8 Cube (176 capas) | referencia | 176/176, min_cos 0,99983 | max_rel_L2 0,01846; 96/96 mHC en FP32 intactas |
| Greedy bilingue y PPL de bucle (N=1023, 6 dominios) | 12/12 PASS (23,49) | 12/12 PASS (27,85, calibracion gratuita) | sin hooks personalizados; vision y MTP intactos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/HBM estimada: 15,05 GiB cargados en una Ascend 910C (frente a 21,30 GiB en BF16); 11,93 GiB en disco.
- GPU/NPU recomendada: Huawei Ascend 910C (validado), y por compatibilidad de formato AscendV1 con CANN y ModelSlim, Ascend 910B (sin datos especificos de esta ultima).
- Cabe en placa consumer GPU: no disponible; el formato es AscendV1 y esta orientado a NPU, no a CUDA.
- Opciones de despliegue: PyTorch + torch_npu (hoy disponible, con npu_dynamic_quant y npu_quant_matmul); vLLM-Ascend y SGLang NPU a la espera de los PRs vllm#64832 y sglang#47281; llama.cpp, Ollama y TGI no disponibles para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad/formato |
|---|---|---|---|---|
| SenseNova-Loop-9B-W8A8-Dynamic-Ascend (esta ficha) | 9B (exactos no disponibles) | no disponible | Apache-2.0 | Safetensors AscendV1, 12,8 GB, 0 descargas y 0 likes |
| sensenova/SenseNova-Loop-9B (modelo base) | 9B (exactos no disponibles) | no disponible | Apache-2.0 | Safetensors BF16, 17,99 GiB en disco, uso general PyTorch |
| zabr/Qwen3.5-9B-W8A8-Dynamic-Ascend | ~9B | no disponible | no disponible | W8A8 Ascend, companion release del mismo autor |
| zabr/Qwen3.8-27B-W8A8-Dynamic-Ascend | ~27B | no disponible | no disponible | W8A8 Ascend, companion release del mismo autor |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base no ha publicado datos de benchmarks de tareas.
- Fidelidad numerica acotada al hardware: las metricas de fidelidad (min_cos 0,99983, max_rel_L2 0,01846, PPL 27,85 frente a 23,49 en BF16) se midieron en Ascend 910C con CANN 9.0.0; otros entornos NPU no estan verificados.
- Degradacion de PPL: el score de bucle PPL sube de 23,49 a 27,85 (-18,6%) pese al 12/12 PASS en greedy, por lo que conviene validar tarea a tarea antes de produccion.
- Formato exclusivo Ascend: el formato ModelSlim AscendV1 no es directamente usable en GPU NVIDIA; requiere CANN y torch_npu.
- Estabilidad numerica preservada solo en subconjuntos: mHC, loop gate y proyecciones GDN recurrent no se cuantizan, lo que limita cuanta memoria adicional se puede ahorrar sin romper la fidelidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el modelo base debe atribuirse y respetarse los ficheros de licencia y avisos de la distribucion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha, lo que implica cero validacion comunitaria adicional sobre los resultados del autor.
- Idiomas soportados no declarados en metadatos, aunque la evaluacion cita greedy bilingue sobre 6 dominios; no se especifica que idiomas exactos cubre dicha prueba.
- Requiere copiar el modeling_sensenova_loop.py sin modificar: cualquier cambio en hooks de cuantizacion puede invalidar los resultados de fidelidad publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zabr/SenseNova-Loop-9B-W8A8-Dynamic-Ascend
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Mirror en ModelScope: https://modelscope.cn/models/zabr1314/SenseNova-Loop-9B-W8A8-Dynamic-Ascend
- Coleccion W8A8 Ascend 910B/910C: https://huggingface.co/collections/zabr/single-card-ascend-910b-910c-drop-in-w8a8-6b37770ad617dd42fee292dd
- Qwen3.8-27B-W8A8-Dynamic-Ascend: https://huggingface.co/zabr/Qwen3.8-27B-W8A8-Dynamic-Ascend
- Qwen3.5-9B-W8A8-Dynamic-Ascend: https://huggingface.co/zabr/Qwen3.5-9B-W8A8-Dynamic-Ascend
- Matrix-Game-4.0-W8A8-Ascend: https://huggingface.co/zabr/Matrix-Game-4.0-W8A8-Ascend
- npu-truth (repositorio del autor): https://github.com/zabr1314/npu-truth
- GitHub del autor: https://github.com/zabr1314
- Perfil X del autor: https://x.com/Gprofessor516
- Perfil ModelScope del autor: https://modelscope.cn/profile/zabr1314
- Contacto tecnico: yulin@yuyuanaigc.com
