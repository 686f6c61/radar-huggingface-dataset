# Xylolabs/Qwen3.5-9B-QC

## Resumen

Qwen3.5-9B-QC es un paquete de binarios ya compilados para el acelerador NPU Hexagon HTP v68 de Qualcomm (context binaries QNN), derivados de Qwen/Qwen3.5-9B y preparados por Xylolabs para ejecutar el modelo sobre un QCS6490 DragonWing. Incluye un decodificador híbrido de 32 capas —24 capas de Gated DeltaNet y 8 de Gated Attention con Partial-RoPE y GQA— cuantizado a W4A16 con protección selectiva en W8 en las proyecciones down de las 8 shards, más una LM head W8A16 en dos partes sobre 4 FastRPC PD.

El paquete está orientado a despliegues on-device con onnxruntime-qnn y cubre el hueco entre los pesos oficiales de Qwen3.5-9B (formato Transformers, para GPU/servidor) y la ejecución en NPUs de bajo consumo energético. El modelo base es un transformer causal con encoder de visión, 9B de parámetros, contexto nativo de 262.144 tokens y entrenamiento multimodal temprano con RL a escala de millones de agentes.

Su relevancia actual radica en que demuestra inferencia de un modelo de 9B en un SoC de gama edge con 622 MB de RSS y 50,4 °C de pico, a 2,45 tok/s en decodificación, con licencia Apache 2.0 y trazabilidad completa del proceso de exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas Gated DeltaNet (atención lineal) + 8 capas Gated Attention (Partial-RoPE GQA); LM causal con encoder de visión |
| Parametros totales | 9B (modelo base); hidden dimension 4096; FFN intermedio 12288; 32 capas |
| Parametros activos | No disponible (el modelo base no se describe como MoE en la ficha; la model card genérica de Qwen3.5 cita MoE disperso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens; `ctx=1024` en los binarios QNN del paquete |
| Tipos de cuantizacion | W4A16 con protección selectiva W8 en proyecciones down; LM head W8A16 en dos partes |
| Idiomas soportados | No disponible en la ficha del paquete; el modelo base Qwen3.5 declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios QNN/Hexagon HTP v68 precompilados (soc_model=93, vtcm_mb=2), 8 shards + head; orquestados con ONNX Runtime QNN |

## Arquitectura y entrenamiento

El decodificador sigue un layout híbrido repetido 8 veces: 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN), lo que da 24 capas de atención lineal y 8 de atención completa. Las capas Gated DeltaNet usan 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; las capas Gated Attention usan 16 cabezas Q y 4 KV con dimensión 256 y RoPE parcial de dimensión 64. El modelo base se entrenó con multi-step MTP (multi-token prediction), lo que abre la puerta a decodificación especulativa.

El modelo base Qwen3.5 combina entrenamiento multimodal por fusión temprana (el paquete de Xylolabs solo expone la parte de generación de texto), RL escalado en entornos con millones de agentes y una arquitectura pensada para maximizar throughput con latencia mínima. Los detalles concretos de composición del dataset, número de tokens de entrenamiento y uso de RLHF/DPO no están disponibles en la información proporcionada. El paquete QC no reentrena: exporta y cuantiza los pesos de Qwen/Qwen3.5-9B para el backend QNN de Hexagon.

## Capacidades

- Generación de texto autorregresiva en el NPU Hexagon HTP v68 mediante ONNX Runtime QNN.
- Razonamiento y generación de código heredados del modelo base Qwen3.5-9B.
- Capacidad multimodal de visión en el modelo base (encoder de visión); no disponible en el paquete QNN, que solo incluye el decodificador de texto.
- Soporte multilingüe amplio en el modelo base (201 idiomas y dialectos según la model card de Qwen3.5).
- Ventana de contexto de 262.144 tokens en el base, extensible a ~1M; en el paquete QNN el contexto de ejecución es `ctx=1024`.
- Etiquetas think y modo de razonamiento del modelo base (según la model card de Qwen3.5).
- Ejecución multi-PD sobre 4 FastRPC PD con prefill y decode en `AR=1` para el caso QCS6490.

## Casos de uso

- Asistentes de texto en dispositivos edge: desplegar un 9B en un QCS6490 DragonWing sin GPU dedicada, con 622 MB de RSS y pico de 50,4 °C, para asistentes locales en kioscos, cámaras o equipamiento industrial.
- Automatización industrial embebida: generación de informes y resúmenes de registros en el propio SoC, aprovechando que el paquete QNN funciona íntegramente sobre el NPU y libera la CPU.
- Procesado de documentos con contexto corto: los binarios usan `ctx=1024`, adecuados para clasificación, resumen y extracción de campos en formularios y tickets dentro de un pipeline on-device.
- Prototipado de inferencia Neuronal Processing Unit: usar `XylolabsInc/npu-benchmarks` como base para comparar latencias entre SoCs Qualcomm y validar el flujo de exportación QNN.
- Validación de calidad de cuantización en producción: el paquete reporta 5/5 prompts exactos frente al modelo base, lo que permite usarlo como control de regresión al cambiar esquemas de cuantización.
- Investigación en arquitecturas híbridas DeltaNet/GQA: permite medir el comportamiento real de las 24 capas de atención lineal y las 8 de atención completa en hardware dedicado.
- Razonamiento de código de tamaño medio en entornos sin conectividad: con 9B parámetros y licencia Apache 2.0 se puede integrar en herramientas de desarrollo licenciadas comercialmente sin restricciones de uso.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre QCS6490 DragonWing (ONNX Runtime 1.32.0, onnxruntime-qnn 2.9.0 / QNN 2.53.0, 4-PD `AR=1`):

| Hardware | Precision | Binarios (shards+head) | Prefill (`pp128`, `AR=1`) | Decode (`tg32`) | Quality Check |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 selectivo + head W8 | 4.850,8 MB | 2,88 tok/s | 2,45 tok/s | 5/5 prompts exactos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para este paquete ni para el modelo base Qwen3.5-9B.

## Requisitos de hardware

- VRAM equivalente: 4.850,8 MB de binarios QNN (shards + head) en almacenamiento; 622 MB de RSS en ejecución.
- NPU objetivo: Qualcomm Hexagon HTP v68 con `soc_model=93` y `vtcm_mb=2`, probado sobre un QCS6490 DragonWing.
- No cabe en GPU consumer ni en GPUs de datacenter: es un paquete específico para el backend QNN, no para CUDA/ROCm.
- Despliegue: `onnxruntime` + `onnxruntime-qnn` + `numpy` + `tokenizers<1` + `huggingface-hub`, y `fastrpc` 1.0.7 con `fastrpc-dev` instalado en la placa. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 2,88 tok/s en prefill (`pp128`) y 2,45 tok/s en decode (`tg32`), 4 FastRPC PD con `AR=1`, pico térmico de 50,4 °C.
- Runner incluido: `run_qwen3_5_qcs6490.py` con `--bench` y `--max-new 48`.

## Comparativa con modelos similares

No disponible: en la información proporcionada no se describen paquetes QNN comparables de otros autores ni alternativas on-device del mismo tamaño y backend. Como referencia del modelo base cabe citar Qwen/Qwen3.5-9B en formato Transformers (Apache 2.0, compatible con vLLM, SGLang y KTransformers), pero no hay datos de rendimiento del paquete QC frente a él en NPU.

## Limitaciones y advertencias

- El paquete está acoplado a un SoC concreto (`soc_model=93`, `vtcm_mb=2`, Hexagon HTP v68) y a versiones específicas de `onnxruntime-qnn` y QNN; no es portable a GPUs ni a otros NPUs sin reexportar.
- Ventana de contexto limitada al `ctx=1024` configurado en los binarios, muy por debajo de los 262.144 tokens del modelo base.
- Solo incluye la parte de texto: el encoder de visión de Qwen3.5 queda fuera del paquete.
- Riesgo de alucinación propio de un LM de 9B con cuantización W4 sobre activaciones; el autor solo valida 5/5 prompts exactos, una muestra mínima.
- Los tipos de cuantización mixtos (W4A16 con W8 selectivo en down y head W8A16) degradan calidad respecto a los pesos FP16/BF16 originales.
- Rendimiento muy bajo en términos absolutos: 2,45 tok/s en decode limita su uso a tareas de respuesta breve o por lotes.
- Licencia Apache 2.0 heredada de Qwen/Qwen3.5-9B, permisiva para uso comercial; los scripts de exportación y el runner son Copyright 2026 Jiyong Youn (hletrd) y Xylolabs Inc. según NOTICE.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El changelog avisa de que los scripts `run_qwen3_5_qcs6490.py` y `qnn_multipd.py` se sustituyeron el 2026-12-29; si el NPU rechaza un archivo de pesos, ahora termina con error. Los pesos no cambiaron.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de exportación/cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
