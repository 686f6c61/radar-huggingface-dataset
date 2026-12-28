# Xylolabs/Qwen3.5-9B-QC

## Resumen

Qwen3.5-9B-QC es una exportación precompilada para Qualcomm Hexagon HTP v68 del modelo base Qwen/Qwen3.5-9B, empaquetada por Xylolabs para su ejecución en el SoC QCS6490 DragonWing mediante ONNX Runtime QNN. El paquete incluye binarios de contexto QNN (con `soc_model=93` y `vtcm_mb=2`) listos para desplegarse en el acelerador NPU Hexagon del chip, sin necesidad de recompilar el grafo.

El modelo subyacente Qwen3.5-9B es un transformer causal híbrido de 9.000 millones de parámetros con 32 capas que combina 24 capas de Gated DeltaNet (atención lineal) y 8 capas de Gated Attention con Partial-RoPE y GQA. La exportación de Xylolabs cuantiza el decodificador a W4A16 con protección selectiva W8 en las proyecciones down de 8 shards, más una LM head W8A16 en dos partes, distribuida en 4 FastRPC PDs con contexto de 1024.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de 9B con arquitectura híbrida moderna sobre hardware edge de Qualcomm (QCS6490), con un consumo de memoria de 622 MB RSS y un rendimiento medido de 2,88 tok/s en prefill y 2,45 tok/s en decode, manteniendo una calidad de 5/5 prompts exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 24 capas Gated DeltaNet (atención lineal) + 8 capas Gated Attention con Partial-RoPE y GQA |
| Parametros totales | 9B |
| Parametros activos | no disponible (no es MoE en esta variante) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | W4A16 con protección selectiva W8 en down-projection; LM head W8A16 en 2 partes |
| Idiomas soportados | no disponible en la model card de la exportación; el modelo base Qwen3.5 declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (Hexagon HTP v68) para ONNX Runtime QNN; 8 shards + LM head en 2 partes |
| Dimension oculta | 4096 |
| Capas | 32 |
| Cabezas de atencion | Gated DeltaNet: 32 para V y 16 para QK (dim 128); Gated Attention: 16 para Q y 4 para KV (dim 256) |
| Dimension intermedia FFN | 12288 |
| Vocabulario | 248.320 (padded) |
| Tamano del repo | 6,9 GB |
| Tamano de binarios | 4.850,8 MB (shards + head) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea un layout híbrido de 8 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de FFN y 1 sub-bloque de Gated Attention seguido de FFN. La Gated DeltaNet es un mecanismo de atención lineal con 32 cabezas para V y 16 para QK (dimensión de cabeza 128), mientras que la Gated Attention usa 16 cabezas para Q y 4 para KV (dimensión 256) con Rotary Position Embedding parcial de dimensión 64. El FFN tiene dimensión intermedia 12288. El modelo está entrenado con multi-token prediction (MTP) en varios pasos y, según la model card del base, incorpora un encoder de visión con fusión temprana de tokens multimodales.

El entrenamiento del base combina pre-training y post-training con RL escalado a entornos de millones de agentes, según declara Qwen. La exportación de Xylolabs no añade entrenamiento: es una conversión de pesos a formato QNN con cuantización W4A16 (activaciones en 16 bits, pesos en 4 bits) y protección selectiva W8 en las proyecciones down de 8 shards para preservar calidad, más una LM head W8A16 dividida en dos partes. La inferencia se ejecuta en 4 FastRPC PDs con `AR=1` tanto en prefill como en decode y contexto de 1024.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.
- Razonamiento y matemáticas heredados del modelo base Qwen3.5-9B (la model card del base menciona paridad con Qwen3 en razonamiento, código, agentes y comprensión visual).
- Generación de código y soporte de agentes multi-paso según las capacidades declaradas del base.
- Capacidades multilingües: el base declara 201 idiomas y dialectos; la exportación no restringe el vocabulario (248.320 tokens).
- Capacidad multimodal (visión) presente en el base Qwen3.5-9B mediante encoder de visión con fusión temprana; no se confirma que la exportación QNN incluya el encoder de visión.
- Soporte de tool calling / function calling: heredado del base, no verificado en la exportación.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en NPU Hexagon HTP v68 de QCS6490 mediante ONNX Runtime QNN con 4 FastRPC PDs.

## Casos de uso

- Inferencia edge en dispositivos QCS6490 DragonWing: el paquete está precompilado para `soc_model=93` con `vtcm_mb=2`, por lo que se despliega directamente con `onnxruntime-qnn` sin recompilar, ideal para prototipos en hardware Qualcomm.
- Asistentes locales con contexto largo: los 262.144 tokens nativos permiten mantener conversaciones multi-turno extensas o procesar documentos largos en el dispositivo sin depender de la nube.
- Procesamiento de documentos en el borde: resumen y extracción de información sobre textos extensos aprovechando la ventana de contexto y el consumo contenido (622 MB RSS).
- Generación de código asistida en entornos embebidos: el modelo base soporta código y tool calling, útil para asistentes de desarrollo en equipos con NPU Qualcomm.
- Evaluación de arquitecturas híbridas: la combinación Gated DeltaNet + Gated Attention sirve como referencia para investigar atención lineal en hardware edge con cuantización agresiva W4A16.
- Benchmarks de NPU: el repo incluye `BENCHMARKS.md` y el runner `run_qwen3_5_qcs6490.py` con flag `--bench`, útil para medir throughput y latencia en QCS6490.
- Despliegue de agentes multi-paso en entornos con recursos limitados: el base está entrenado con RL a escala de agentes y MTP, adecuado para tareas de razonamiento encadenado en el dispositivo.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (modo `burst`, ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 / QNN 2.53.0, 4-PD `AR=1` en prefill y decode, 622 MB RSS, pico 50,4 °C):

| Hardware | Precision | Binarios (shards+head) | Prefill (`pp128`, `AR=1`) | Decode (`tg32`) | Quality Check |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 selectivo + head W8 | 4.850,8 MB | 2,88 tok/s | 2,45 tok/s | 5/5 prompts exactos |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros en la información disponible para esta exportación. La model card del base Qwen3.5-9B incluye una imagen de resultados de benchmarks, pero los valores numéricos no están disponibles en el texto proporcionado.

## Requisitos de hardware

- Hardware objetivo: Qualcomm QCS6490 DragonWing con Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`).
- VRAM/RAM: 622 MB RSS medidos en ejecución; binarios totales de 4.850,8 MB en disco (8 shards + LM head en 2 partes).
- GPU recomendadas: no aplica; el paquete está compilado para NPU Hexagon, no para GPU.
- Cabe en consumer GPU: no, los binarios son específicos de QNN Hexagon HTP v68 y no son portables a CUDA/ROCm.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` 2.9.0 y QNN 2.53.0; runner incluido `run_qwen3_5_qcs6490.py`; instalación vía `pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub`.
- Latencia y throughput: prefill 2,88 tok/s (`pp128`, `AR=1`), decode 2,45 tok/s (`tg32`); temperatura pico 50,4 °C.
- Contexto de ejecución: 4 FastRPC PDs con `ctx=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-QC | 9B | 262.144 (extensible a 1.010.000) | QNN Hexagon HTP v68 | Apache 2.0 | Hugging Face, 135 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | 262.144 (extensible a 1.010.000) | Safetensors (Transformers) | Apache 2.0 | Hugging Face, oficial |
| Alternativas de 9B en edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras exportaciones QNN de modelos de 9B no está disponible en la información proporcionada. El base Qwen3.5-9B es la referencia natural: misma arquitectura y licencia, pero en formato Transformers para vLLM, SGLang o KTransformers, no para NPU Hexagon.

## Limitaciones y advertencias

- El paquete está acoplado a QCS6490 DragonWing con `soc_model=93` y `vtcm_mb=2`; no es portable a otros SoC Qualcomm sin recompilación.
- La cuantización W4A16 con protección selectiva W8 puede degradar calidad frente al base en tareas sensibles; solo se reporta un quality check de 5/5 prompts exactos, insuficiente para validar producción.
- El throughput es bajo (2,45 tok/s en decode), adecuado para prototipos y demos, no para cargas interactivas de alta demanda.
- No se confirma que la exportación incluya el encoder de visión del base; las capacidades multimodales pueden no estar disponibles.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del base Qwen3.5-9B.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el empaquetado, scripts de exportación y runner son Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; consultar NOTICE.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El contexto de ejecución en la exportación es `ctx=1024` en 4 FastRPC PDs, muy inferior a la ventana nativa de 262.144 tokens del base; el contexto largo puede no estar disponible en esta configuración.
- Idiomas soportados por la exportación no disponibles; el base declara 201 idiomas y dialectos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-9b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
