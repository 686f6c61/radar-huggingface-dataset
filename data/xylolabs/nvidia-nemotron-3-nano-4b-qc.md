# Xylolabs/NVIDIA-Nemotron-3-Nano-4B-QC

## Resumen

NVIDIA-Nemotron-3-Nano-4B-QC es una cuantización en formato QNN context binary del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 de NVIDIA, preparada por Xylolabs para su ejecución en la NPU Hexagon de Qualcomm. El modelo base es un language model pequeño (4B parámetros) de arquitectura híbrida Mamba-2 con capas de atención y MLP con activación ReLU al cuadrado, entrenado desde cero por NVIDIA para tareas de razonamiento y no razonamiento con trazas de razonamiento controlables mediante system prompt.

Esta versión concreta ha sido particionada en 6 context binaries W8A16 (estados Mamba-2 en UINT16, KV cache de atención en UINT8) más una LM head W8A16 repartida en 3 dominios de protección FastRPC, con una longitud de contexto de 1024 tokens. Está pensada para despliegue en dispositivos con Qualcomm Hexagon NPU (como la plataforma QCS6490 DragonWing) usando onnxruntime-qnn, lo que permite ejecutar un modelo de 4B en hardware edge con aproximadamente 3,7 GB de binarios y 507 MB de RSS.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos híbridos Mamba-2/atención en NPUs de Qualcomm mediante cuantización W8A16 y particionado en dominios FastRPC, un nicho poco cubierto por las herramientas de despliegue habituales (vLLM, llama.cpp) orientadas a GPU y CPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + atención (NoPE GQA) + MLP ReLU², 42 capas, 4 capas de atención |
| Parametros totales | 4B (denominación del modelo base; no se detalla desglose en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en esta cuantización QNN |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits); estados Mamba-2 en UINT16, KV cache en UINT8 |
| Idiomas soportados | Inglés, coreano y multilingüe (según etiquetas del repo) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | QNN context binaries (ONNX/ONNX Runtime QNN), 3,692.2 MB en 6 shards + LM head |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 es un SLM entrenado desde cero por NVIDIA, comprimido desde NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic (arXiv:2511.16664). Utiliza una arquitectura híbrida compuesta principalmente por capas Mamba-2 y MLP, combinadas con solo cuatro capas de atención NoPE GQA. El MLP emplea activación ReLU al cuadrado. La fecha de corte de los datos de preentrenamiento es septiembre de 2024.

El modelo está diseñado como modelo unificado para tareas de razonamiento y no razonamiento: genera primero una traza de razonamiento y después la respuesta final, y este comportamiento puede controlarse mediante system prompt. La model card del modelo base menciona etiquetas think para delimitar las trazas de razonamiento. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Los datasets de preentrenamiento y post-entrenamiento de la familia Nemotron están publicados en colecciones de Hugging Face.

La cuantización QC de Xylolabs particiona el modelo en 6 context binaries W8A16 más una LM head W8A16, distribuidos en 3 dominios de protección FastRPC para su ejecución en la NPU Hexagon de Qualcomm.

## Capacidades

- Generación de texto en inglés, coreano y multilingüe.
- Razonamiento con trazas explícitas controlables mediante system prompt (etiquetas think).
- Modo de respuesta directa sin traza de razonamiento (con ligera pérdida de precisión en prompts difíciles).
- Ejecución en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia edge en dispositivos Qualcomm: el modelo está empaquetado como context binaries QNN para ejecutarse en la NPU Hexagon de plataformas como QCS6490 DragonWing, lo que permite generar texto en dispositivos embebidos sin GPU dedicada, con 507 MB de RSS y unos 2,5 tok/s de decodificación.
- Asistentes locales de bajo consumo: al ejecutarse en NPU con W8A16 y contexto de 1024 tokens, es adecuado para asistentes de voz o texto en dispositivos IoT que requieren respuestas cortas y privacidad local.
- Evaluación y benchmarking de NPUs: el repo incluye scripts de benchmark (`run_nemotron_h_qcs6490.py --bench`) y resultados verificados, útil para medir rendimiento de NPUs en tareas de generación de texto.
- Prototipado de modelos híbridos Mamba-2 en edge: sirve como referencia para desarrolladores que quieran desplegar arquitecturas híbridas Mamba-2/atención en hardware Qualcomm con onnxruntime-qnn.
- Razonamiento controlable en entornos con recursos limitados: la posibilidad de activar o desactivar trazas de razonamiento mediante system prompt permite ajustar latencia y precisión según la tarea, útil en aplicaciones edge donde el presupuesto de cómputo es escaso.
- Clasificación y generación de texto corto en coreano e inglés: para aplicaciones multilingües en dispositivos con NPU Qualcomm, por ejemplo etiquetado o resúmenes breves dentro de la ventana de 1024 tokens.
- Integración en pipelines de CI/CD para validación de cuantizaciones: el script de benchmark y las instrucciones de descarga permiten automatizar la verificación de binarios QNN tras cambios en el proceso de cuantización.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128` / `tg32`, `ctx_len=1024`, 3-PD `AR=1`):

| Hardware | Precision | Binaries (shards+head) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temp |
|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 3,692.2 MB | 2.67 tok/s | 2.49 tok/s | 507 MB / 50.4 °C |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 3,692.2 MB de binarios QNN (6 shards + LM head); RSS en ejecución de 507 MB en QCS6490.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing) con onnxruntime-qnn.
- GPU dedicadas (A100, H100, RTX 4090, etc.): no disponible; esta cuantización está orientada a NPU Qualcomm, no a GPU.
- Consumer GPU: no aplica para esta cuantización; para el modelo base BF16 de 4B se necesitaría aproximadamente 8-10 GB de VRAM, pero no se proporcionan datos de despliegue en GPU en la información disponible.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn; se requieren `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`. vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados para esta cuantización.
- Latencia y throughput: prefill 2.67 tok/s y decode 2.49 tok/s en QCS6490 con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-QC (este) | 4B | 1024 (QNN) | 2.67 tok/s prefill, 2.49 tok/s decode en QCS6490 | NVIDIA Nemotron Open Model License | Hugging Face (repo comunitario Xylolabs) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | 4B | no disponible | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |
| NVIDIA-Nemotron-Nano-9B-v2 (modelo padre) | 9B | no disponible | no disponible | no disponible | Hugging Face (nvidia) |

No se dispone en la información proporcionada de datos de rendimiento de los modelos comparables ni de alternativas cuantizadas para NPU Qualcomm.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta cuantización QNN, muy inferior al de modelos de propósito general; no apta para conversaciones o documentos largos.
- Rendimiento de decodificación bajo (2.49 tok/s en QCS6490), lo que restringe su uso a aplicaciones donde la latencia no es crítica.
- La cuantización W8A16 puede degradar la precisión respecto al modelo base BF16; no se publican métricas de calidad comparativas en la información disponible.
- Riesgo de alucinación inherente a un SLM de 4B; no se documentan evaluaciones de fidelidad.
- Idiomas soportados limitados a inglés, coreano y multilingüe según etiquetas; el modelo base indica inglés como idioma principal con mejora no detallada.
- Restricciones de licencia: NVIDIA Nemotron Open Model License; es necesario revisar los términos de uso comercial en el enlace de licencia antes de producción.
- Proyecto comunitario de Xylolabs no afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Los binarios están atados a la NPU Hexagon HTP v68 (QCS6490); no son portables a otras plataformas sin reprocesado.
- El modelo base tiene fecha de corte de datos en septiembre de 2024; no conoce eventos posteriores.
- No se documenta soporte de tool calling, agentes ni visión en la información disponible.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-QC
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Guía de ejecución: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-4b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Paper Nemotron Elastic: https://arxiv.org/pdf/2511.16664
- Paper Nemotron-H: https://arxiv.org/abs/2504.03624
- Página de desarrollo Nemotron: https://developer.nvidia.com/nemotron
- Colección de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Colección de datasets de post-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
