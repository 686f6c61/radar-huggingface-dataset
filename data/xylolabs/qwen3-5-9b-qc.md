# Xylolabs/Qwen3.5-9B-QC

## Resumen

Qwen3.5-9B-QC es un paquete de binarios de contexto QNN precompilados para el Hexagon HTP v68 de Qualcomm, generados a partir del modelo base Qwen/Qwen3.5-9B. Lo publica Xylolabs y su objetivo es ejecutar un modelo de 9B de parametros en hardware edge de Qualcomm (QCS6490 DragonWing) mediante ONNX Runtime con el execution provider `onnxruntime-qnn`, sin necesidad de compilar el grafo en el dispositivo.

El modelo base Qwen3.5-9B es un modelo causal con codificador de vision, de arquitectura hibrida: 32 capas compuestas por 24 capas de Gated DeltaNet (atencion lineal) y 8 capas de Gated Attention con Partial-RoPE y GQA. El paquete cuantiza el decoder a W4A16 con proteccion selectiva W8 en las proyecciones down, repartido en 8 shards, mas una LM head W8A16 en dos partes, todo sobre 4 FastRPC PD con contexto de 1024.

Su relevancia es practica: demuestra que un modelo de 9B con contexto nativo de 262.144 tokens puede ejecutarse en un SoC de Qualcomm con 622 MB de RSS y picos de 50,4 C, a costa de un throughput bajo (2,88 tok/s en prefill y 2,45 tok/s en decode). Es un artefacto de despliegue, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: 24 capas Gated DeltaNet + 8 capas Gated Attention (Partial-RoPE, GQA) |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion del paquete; el modelo base se describe como hibrido DeltaNet + atencion) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 (modelo base); binarios QNN con `ctx=1024` |
| Tipos de cuantizacion | W4A16 con W8 selectivo en proyecciones down; LM head W8A16 |
| Idiomas soportados | no disponible en la ficha del paquete; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`), 8 shards + LM head en 2 partes; libreria `onnxruntime` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B tiene dimension oculta de 4096, embedding de tokens de 248.320 (con padding), 32 capas y un layout de 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN). Las capas Gated DeltaNet usan 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 4 para KV, dimension de cabeza 256 y dimension de RoPE parcial de 64. El FFN tiene dimension intermedia de 12.288 y la salida LM tiene 248.320 entradas. El modelo se entreno con MTP multi-paso.

El modelo base se entreno con fusion temprana multimodal (tokens de vision y texto), con RL escalado en entornos de millones de agentes y una infraestructura de entrenamiento multimodal asincrona. La model card del base menciona paridad con Qwen3 y mejoras sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual, pero no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

El paquete QC no reentrena nada: exporta el grafo a ONNX, lo cuantiza a W4A16 con proteccion W8 selectiva en las proyecciones down y compila los binarios de contexto para el HTP v68 del QCS6490. Se reparte en 8 shards mas una LM head en dos partes, distribuidos en 4 FastRPC PD.

## Capacidades

- Generacion de texto autoregresiva en el dispositivo, con el modelo base Qwen3.5-9B.
- Razonamiento, codigo, matematicas y comprension visual heredados del modelo base (que incluye vision encoder).
- Capacidad multimodal del base: el paquete QC es solo de decodificador de texto segun la descripcion (32 capas del decoder); no se documenta el encoder de vision en los binarios.
- Soporte de tool calling y function calling: no disponible en la informacion del paquete; el modelo base lo declara implicitamente al citarse como compatible con vLLM, SGLang y KTransformers.
- Razonamiento multi-paso y agentes: el modelo base se entreno con RL en entornos multi-agente; el paquete QC no documenta si conserva el modo de razonamiento extendido ni las etiquetas think.
- Capacidades multilingues: el base declara 201 idiomas; el paquete no especifica cobertura efectiva tras la cuantizacion.
- Decodificacion especulativa / MTP: el base se entreno con MTP multi-paso, pero los binarios QNN documentan `AR=1` (autoregresivo puro), sin MTP activado.

## Casos de uso

- Inferencia local en dispositivos edge con QCS6490 DragonWing: el paquete esta compilado especificamente para `soc_model=93` y `vtcm_mb=2`, por lo que se usa como artefacto listo para ejecutar en ese SoC sin compilar el grafo en el dispositivo.
- Asistentes offline en dispositivos industriales o embebidos: con 622 MB de RSS y picos de 50,4 C, cabe en un dispositivo sin refrigeracion activa; el throughput de 2,45 tok/s en decode limita su uso a respuestas cortas y tareas de clasificacion o extraccion.
- Prototipado de pipelines ONNX Runtime + QNN: sirve como referencia reproducible (scripts de exportacion y runner incluidos) para validar cuantizacion W4A16 con proteccion W8 selectiva en HTP.
- Evaluacion de cuantizacion en hardware real: el paquete reporta 5/5 prompts exactos en el quality check, lo que permite comparar fidelidad de cuantizacion frente al modelo base en un entorno controlado.
- Clasificacion y resumen de documentos cortos en el dispositivo: con `ctx=1024` en los binarios, es adecuado para entradas de hasta ~1.000 tokens, como resumenes de correos, extraccion de campos o etiquetado.
- Validacion de despliegue en produccion antes de portar a otros SoC de Qualcomm: el mismo flujo (export ONNX -> cuantizacion -> compilacion QNN) se puede replicar para otros `soc_model` y `vtcm_mb`.

## Benchmarks y rendimiento

Datos medidos por el autor en QCS6490 DragonWing (`burst`, ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 / QNN 2.53.0, 4-PD, `AR=1`, 622 MB RSS, pico 50,4 C):

| Hardware | Precision | Binarios (shards + head) | Prefill (`pp128`, `AR=1`) | Decode (`tg32`) | Quality check |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 selectivo + W8 head | 4.850,8 MB | 2,88 tok/s | 2,45 tok/s | 5/5 prompts exactos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este paquete. La model card del modelo base incluye una tabla de benchmarks de lenguaje, pero los datos de la misma no estan completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: 622 MB de RSS en ejecucion segun la medicion del autor; el repositorio ocupa 16,0 GB (incluye 8 shards + LM head de 4.850,8 MB en total, mas scripts y artefactos).
- GPU/SoC recomendado: QCS6490 DragonWing (Hexagon HTP v68, `soc_model=93`, `vtcm_mb=2`). No es un paquete para GPU de escritorio.
- Cabe en consumer GPU: no aplica; los binarios son especificos de QNN/HTP y no se ejecutan en CUDA ni en ROCm.
- Opciones de despliegue: ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 y QNN 2.53.0, mediante el runner incluido `run_qwen3_5_qcs6490.py`. Para el modelo base en servidor se citan vLLM, SGLang, KTransformers y Hugging Face Transformers.
- Latencia y throughput: 2,88 tok/s en prefill (`pp128`) y 2,45 tok/s en decode (`tg32`) en QCS6490 con `AR=1`. No se reportan latencias por token ni throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-QC (este) | 9B | 1.024 en binarios QNN; 262.144 nativos en el base | Binarios QNN HTP v68 para QCS6490 | Apache 2.0 | W4A16 + W8 selectivo, 4,85 GB, 2,45 tok/s decode |
| Qwen/Qwen3.5-9B (base) | 9B | 262.144 nativos, extensible a 1.010.000 | Safetensors / Transformers, vLLM, SGLang, KTransformers | Apache 2.0 | Sin cuantizar; requiere GPU o servidor |
| Alternativas de 9B en edge | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion |

No se dispone de datos de otros paquetes QNN comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- El paquete esta compilado exclusivamente para QCS6490 DragonWing (`soc_model=93`, `vtcm_mb=2`); no es portable a otras GPU ni a otros SoC de Qualcomm sin recompilar.
- El contexto efectivo en los binarios es de 1.024 tokens, muy inferior al contexto nativo de 262.144 tokens del modelo base; no sirve para tareas de contexto largo.
- El throughput es bajo (2,45 tok/s en decode); no es adecuado para interaccion conversacional fluida ni para generacion de codigo extensa.
- La cuantizacion W4A16 con W8 selectivo puede degradar la calidad en tareas de razonamiento o codigo; el unico control reportado es 5/5 prompts exactos, insuficiente para garantizar fidelidad en produccion.
- No se documenta el soporte multilingue efectivo tras la cuantizacion ni el comportamiento con las etiquetas think del modelo base.
- El encoder de vision del modelo base no aparece en la descripcion de los binarios; no se debe asumir capacidad multimodal en esta version QC.
- Riesgo de alucinacion inherente al modelo base; no hay evaluacion de seguridad ni de sesgos en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base; el empaquetado, scripts de exportacion y runner tienen copyright de Jiyong Youn (hletrd) y Xylolabs Inc. segun el NOTICE. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm.
- El repositorio ocupa 16,0 GB, muy por encima de los 4,85 GB de binarios en ejecucion; hay que prever espacio en disco para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de scripts de exportacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (transcripciones por prompt y tamanos de shard): incluido en el repositorio de Hugging Face del modelo
