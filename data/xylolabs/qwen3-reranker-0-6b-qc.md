# Xylolabs/Qwen3-Reranker-0.6B-QC

## Resumen

Qwen3-Reranker-0.6B-QC es una versión cuantizada y empaquetada para el NPU Hexagon de Qualcomm del modelo Qwen/Qwen3-Reranker-0.6B, publicada por Xylolabs. Se trata de un reranker cross-encoder de 28 capas con 0,6 mil millones de parámetros, orientado a la reordenación de pares consulta-documento en pipelines de recuperación (RAG, búsqueda semántica, ranking de candidatos).

El artefacto no contiene pesos en formato estándar de PyTorch, sino context binaries QNN (Qualcomm Neural Network) listos para ejecutarse en el Hexagon Tensor Processor (HTP) mediante `onnxruntime-qnn`. La cuantización es W8A16 (pesos de 8 bits, activaciones de 16 bits) y el modelo está dividido en dos shards con una longitud de secuencia fija de 256 tokens.

Su relevancia actual radica en que permite ejecutar un reranker multilingüe de calidad en hardware edge con NPU Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing), sin necesidad de GPU, con un binario de 456,3 MB y una latencia medida de 417,7 ms por par (2,39 pares/s). Es un proyecto comunitario independiente, no afiliado a Qualcomm, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer de 28 capas (Qwen3-Reranker-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija en el binario QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles, coreano, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN para Hexagon NPU (2 shards, 456,3 MB); libreria onnxruntime / onnxruntime-qnn |
| Tamano del repo | 0,8 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en QCS6490 DragonWing) |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Reranker-0.6B, un cross-encoder de 28 capas que puntúa pares (consulta, documento) conjuntamente para producir una relevancia. Esta versión QC no reentrena ni modifica el modelo: aplica cuantización W8A16 y compila los pesos a context binaries QNN divididos en dos shards, con una longitud de secuencia fijada en 256 tokens, para ejecutarse en el Hexagon Tensor Processor mediante el backend `onnxruntime-qnn`.

No se proporcionan en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, composición, ni si hubo RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización W8A16 y el particionado en dos shards para el NPU. El modelo base se referencia en el commit `e61197ed4502` del repositorio de Qwen.

## Capacidades

- Reranking de pares consulta-documento (pipeline `text-ranking`), orientado a reordenar candidatos devueltos por un retriever.
- Cross-encoder: evalúa consulta y documento de forma conjunta, lo que suele ofrecer mejor precisión que un bi-encoder en la fase de reordenación.
- Soporte multilingüe declarado: inglés, coreano, chino y multilingüe.
- Ejecución en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`, con backend de aceleración QNN.
- Integración con el ecosistema ONNX Runtime (`onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`).
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de ranking, no un modelo generativo de propósito general.

## Casos de uso

- RAG en dispositivos edge: reordenar los documentos recuperados por un retriever vectorial en un dispositivo con NPU Qualcomm (por ejemplo, QCS6490) antes de pasarlos al LLM generador, reduciendo el ruido en el contexto y sin depender de GPU.
- Búsqueda semántica en movilidad o IoT: sistemas de búsqueda local en inglés, coreano o chino que necesitan reordenar resultados con baja latencia (417,7 ms por par medidos) en hardware embebido.
- Asistentes de documentación en dispositivos sin conexión: reordenación de fragmentos de manuales o bases de conocimiento locales en equipos con NPU Hexagon.
- Filtrado de candidatos en pipelines de recomendación: puntuar pares usuario-ítem o consulta-ítem en un primer filtro de alta precisión antes de etapas más costosas.
- Evaluación de calidad de respuestas: comparar respuestas candidatas frente a una consulta para seleccionar la más relevante en sistemas de QA.
- Prototipado de rerankers en hardware Qualcomm: validar el rendimiento de un cross-encoder de 0,6B en NPU antes de integrarlo en producción, usando los scripts de ejemplo del repositorio.
- Búsqueda multilingüe en mercados asiáticos: reordenación de resultados en coreano y chino en dispositivos edge, aprovechando el soporte multilingüe declarado.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la medición en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Reranker (2 shards) | QCS6490 DragonWing | W8A16 | 456,3 MB | 417,7 ms (2,39 pares/s) | 6/6 separación EN+KO |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible. La paridad reportada es una comprobación de separación de relevancia en 6 de 6 casos en inglés y coreano, no una métrica de benchmark pública.

## Requisitos de hardware

- VRAM: no aplica; el modelo está compilado para NPU Qualcomm Hexagon, no para GPU.
- Hardware objetivo: Qualcomm Hexagon NPU, con HTP v68 validado en QCS6490 DragonWing; otros SoC con Hexagon pueden requerir recompilación de los context binaries QNN.
- No cabe en GPU consumer ni en GPU de centro de datos en este formato: los pesos son context binaries QNN, no safetensors ni GGUF.
- Opciones de despliegue: `onnxruntime-qnn` sobre el NPU Hexagon; el repositorio incluye `run_qwen3_reranker_qc.py` como script de ejemplo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta versión.
- Latencia y throughput medidos: 417,7 ms por par y 2,39 pares/s en QCS6490 DragonWing en modo `burst`, con 2 shards y W8A16.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-QC (este) | 0,6B | 256 tokens (fijo en el binario) | Context binaries QNN (Hexagon NPU) | Apache-2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-Reranker-0.6B (base) | 0,6B | No disponible en esta ficha | Pesos originales (no QNN) | Apache-2.0 | Hugging Face (Qwen) |
| Otros rerankers de ~0,6B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es frente al modelo base: esta versión QC añade cuantización W8A16 y empaquetado QNN para Hexagon NPU, a cambio de fijar la longitud de secuencia en 256 tokens y limitar el despliegue a hardware Qualcomm. No se dispone de datos de benchmarks comparativos frente a otros rerankers en la información proporcionada.

## Limitaciones y advertencias

- Longitud de contexto fija de 256 tokens en el binario QNN: documentos o consultas más largos deben truncarse, lo que puede degradar la precisión del ranking.
- Dependencia de hardware Qualcomm Hexagon: los context binaries QNN no son portables a GPU, CPU ni a otros NPU sin recompilación.
- Cuantización W8A16: puede introducir una pérdida de precisión frente al modelo base en FP16/BF16; no se publican métricas de degradación más allá de la comprobación de separación 6/6 EN+KO.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes; su uso está restringido a ranking de pares.
- Idiomas: el soporte declarado se centra en inglés, coreano, chino y multilingüe; no se documenta evaluación específica en castellano.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al heredar del modelo base, pueden persistir los sesgos de los datos de entrenamiento de Qwen3.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el ranking puede priorizar documentos incorrectos si la consulta es ambigua o excede la ventana de 256 tokens.
- Licencia Apache-2.0: permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio para atribuciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Reranker-0.6B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Commit del modelo base referenciado: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/e61197ed45024b0ed8a2d74b80b4d909f1255473
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Archivo de licencia y atribuciones: NOTICE (referenciado en la model card, sin URL directa disponible)
