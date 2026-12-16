# Xylolabs/ms-marco-MiniLM-L12-v2-QC

## Resumen

ms-marco-MiniLM-L12-v2-QC es una versión cuantizada y empaquetada como binarios de contexto QNN del cross-encoder `cross-encoder/ms-marco-MiniLM-L12-v2`, orientada a la NPU Hexagon de Qualcomm. El modelo original es un reranker de pasajes de 12 capas MiniLM con dimensión oculta 384 y longitud de secuencia de 256, entrenado sobre MS MARCO y ampliamente usado como segunda etapa en pipelines de recuperación (RAG, búsqueda documental). Esta variante, publicada por Xylolabs, mantiene la tarea de clasificación de pares consulta-pasaje pero ejecuta la inferencia sobre el Hexagon Tensor Processor (HTP) mediante `onnxruntime-qnn`, con cuantización W8A16.

La relevancia de esta ficha es de nicho: no es un modelo nuevo ni un fine-tuning, sino un artefacto de despliegue para hardware Qualcomm (QCS6490 DragonWing, HTP v68). El autor reporta 38,3 ms por par (26,10 pares/s) en modo `burst`, con un binario de 41,1 MB. El repositorio ocupa 0,1 GB y la licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder MiniLM (transformer) de 12 capas, hidden=384 |
| Parametros totales | No disponible en la informacion proporcionada (MiniLM-L12-v2 ronda los 33M, pero no se confirma en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN EP (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder de 12 capas MiniLM con dimensión oculta 384, derivado de la familia `cross-encoder/ms-marco-MiniLM-L12-v2`, entrenado para puntuar pares (consulta, pasaje) en la tarea de reordenación de MS MARCO. La arquitectura es un transformer estándar con atención completa; el modelo procesa conjuntamente consulta y pasaje y produce una puntuación de relevancia escalar.

Esta variante no introduce cambios arquitectónicos: es una cuantización W8A16 compilada a binarios de contexto QNN para el Hexagon HTP (v68 en QCS6490). El autor no detalla en la información disponible el método exacto de cuantización (calibración, granularidad) ni si hubo ajuste fino posterior; la relación con el modelo base es `quantized`. No se reportan datos de entrenamiento adicionales ni técnicas como decodificación especulativa, ya que el modelo es un clasificador de pares de una sola pasada.

## Capacidades

- Clasificación de pares texto-texto: puntuación de relevancia consulta-pasaje (reranking).
- Reordenación de resultados de búsqueda en pipelines de recuperación en dos etapas.
- Inferencia sobre NPU Qualcomm Hexagon mediante ONNX Runtime QNN Execution Provider.
- Ejecución en modo `burst` con latencia medida de 38,3 ms por par a seq=256.
- Soporte exclusivo de inglés.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Reranking en pipelines RAG en dispositivos con SoC Qualcomm: el modelo reordena los candidatos recuperados por un retriever denso o BM25 antes de pasarlos al generador, aprovechando la NPU Hexagon para reducir latencia y consumo en equipos embebidos.
- Búsqueda documental en el borde (edge): integración en dispositivos con QCS6490 DragonWing para reordenar resultados localmente sin depender de la nube, con 26 pares/s en modo burst.
- Filtrado de candidatos en asistentes de voz o chatbots embebidos: al operar sobre NPU, permite puntuar pasajes de contexto en tiempo real en hardware de bajo consumo.
- Evaluación de relevancia en sistemas de recomendación de contenido textual: el cross-encoder puntúa pares usuario-documento para ordenar feeds o resultados.
- Deduplicación y selección de pasajes en pipelines de extracción: puntuar múltiples fragmentos de un mismo documento para quedarse con los más relevantes antes de alimentar a un LLM.
- Prototipado de aplicaciones de búsqueda semántica en Windows on ARM o dispositivos Snapdragon: el paquete incluye script `run_reranker_qc.py` para validación rápida y benchmark.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Cross-encoder (seq=256) | QCS6490 DragonWing (Hexagon HTP v68, burst) | W8A16 | 41,1 MB | 38,3 ms (26,10 pares/s) | pos 0,9996 vs neg 0,0043 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; el modelo es un reranker y el autor solo reporta latencia y una comprobación de paridad de puntuaciones.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) con ONNX Runtime QNN EP.
- VRAM/RAM estimada: no disponible; el binario de contexto ocupa 41,1 MB, por lo que el consumo de memoria es reducido.
- GPU recomendadas: no aplica; el artefacto está compilado para NPU Qualcomm, no para CUDA ni ROCm.
- Cabe en hardware embebido Qualcomm; no está pensado para GPUs de consumo convencionales.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers` y `huggingface-hub`; descarga mediante `hf download` y ejecución con `run_reranker_qc.py`.
- Latencia y throughput: 38,3 ms por par y 26,10 pares/s en QCS6490 en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ms-marco-MiniLM-L12-v2-QC (este) | No disponible (base MiniLM-L12) | 256 | Reranking | Apache-2.0 | Hugging Face, ONNX QNN |
| cross-encoder/ms-marco-MiniLM-L12-v2 | No disponible en la ficha | 256 | Reranking | Apache-2.0 | Hugging Face, PyTorch/safetensors |
| cross-encoder/ms-marco-MiniLM-L6-v2 | No disponible en la ficha | 256 | Reranking | Apache-2.0 | Hugging Face, PyTorch |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para consultas o pasajes en castellano.
- Ventana de contexto fija de 256 tokens: los pasajes más largos se truncan, lo que puede degradar la puntuación.
- Es un clasificador de pares, no un generador: no produce texto ni razonamiento.
- Dependencia estricta de hardware Qualcomm Hexagon; no es portable a GPU o CPU sin reconvertir el modelo.
- La cuantización W8A16 puede introducir pequeñas desviaciones de puntuación frente al modelo en precisión completa (el autor reporta paridad pos 0,9996 vs neg 0,0043, pero no se detalla el conjunto de evaluación).
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria amplia.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar el archivo NOTICE para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ms-marco-MiniLM-L12-v2-QC
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L12-v2
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
