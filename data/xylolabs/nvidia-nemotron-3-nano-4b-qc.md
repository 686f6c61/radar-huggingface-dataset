# Xylolabs/NVIDIA-Nemotron-3-Nano-4B-QC

## Resumen

NVIDIA-Nemotron-3-Nano-4B-QC es una distribucion cuantizada del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs como proyecto comunitario independiente. Consiste en seis context binaries W8A16 en formato ONNX Runtime QNN, mas una cabeza LM W8A16, empaquetados en tres dominios de proteccion FastRPC para ejecutarse sobre el NPU Qualcomm Hexagon (QNN). El modelo esta disenado para inferencia en dispositivos con NPU Qualcomm, como el QCS6490 DragonWing (Hexagon HTP v68), lo que permite ejecutar un LLM de 4B parametros sin GPU dedicada.

El modelo base es un SLM de 4B parametros entrenado desde cero por NVIDIA, con arquitectura hibrida de 42 capas que combina Mamba-2, atencion GQA NoPE y MLP ReLU-squared. Esta comprimido a partir de NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic. La version QC tiene una longitud de contexto de 1024 tokens, y las etiquetas del repo indican soporte de ingles, coreano y multilingue.

La relevancia actual radica en que ofrece una via practica para desplegar un modelo de razonamiento de 4B en hardware embebido con NPU Qualcomm, con un consumo de memoria de unos 507 MB en ejecucion y un rendimiento medido de 2.67 tok/s en prefill y 2.49 tok/s en decode sobre QCS6490. Es un caso de cuantizacion especifica para NPU, no un checkpoint generico para GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2, atencion GQA NoPE y MLP ReLU-squared, 42 capas |
| Parametros totales | 4B (modelo base NVIDIA-Nemotron-3-Nano-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los context binaries) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones FP16); estados Mamba-2 UINT16; KV cache de atencion UINT8 |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Context binaries ONNX Runtime QNN (6 shards W8A16 + cabeza LM W8A16), UINT16/UINT8; script Python de ejecucion incluido |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer hibrido de 42 capas que alterna capas Mamba-2 con capas de atencion GQA NoPE (Grouped Query Attention sin positional encoding) y MLP con activacion ReLU-squared. Esta combinacion reduce el coste de atencion a contexto largo y se adapta a ejecucion en NPU. El modelo se ha comprimido desde NVIDIA-Nemotron-Nano-9B-v2 usando el framework Nemotron Elastic (paper arXiv:2511.16664), que permite derivar modelos mas pequenos del original.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La model card indica una fecha de corte de datos de septiembre de 2024 y que el modelo responde generando primero una traza de razonamiento y luego la respuesta final; este comportamiento de razonamiento se controla mediante system prompt, aunque no se detalla el mecanismo de post-entrenamiento. La version QC anade una cuantizacion especifica W8A16 con estados Mamba-2 en UINT16 y KV cache en UINT8, particionada en seis context binaries y una cabeza LM sobre tres dominios FastRPC.

## Capacidades

- Generacion de texto autoregresiva para tareas de razonamiento y no razonamiento.
- Modo de razonamiento controlable: el modelo puede generar una traza de razonamiento previa a la respuesta final o responder directamente, con una ligera perdida de precision en prompts dificiles cuando se desactiva el razonamiento.
- Soporte multilingue limitado a ingles, coreano y otros idiomas multilingues, segun las etiquetas del repo.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, con particion en context binaries y FastRPC.
- Pipeline de text-generation con tokenizador (`tokenizers<1`) y script de ejecucion incluido.
- No se indica soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Inferencia en dispositivos embebidos con NPU Qualcomm: el modelo se ejecuta en el Hexagon HTP v68 del QCS6490 con 507 MB de RSS, lo que permite incorporar generacion de texto a equipos sin GPU dedicada.
- Asistentes locales en dispositivos edge: con 1024 tokens de contexto y modo de razonamiento configurable, puede gestionar consultas cortas y tareas de clasificacion o resumen en local.
- Prototipado de aplicaciones de texto en entornos con NPU: el paquete incluye binarios QNN y un script `run_nemotron_h_qcs6490.py` con opcion `--bench`, lo que facilita validar latencia y throughput antes de integrar el modelo.
- Evaluacion de cuantizacion W8A16 en hardware Qualcomm: util para comparar precision y rendimiento de la cuantizacion QNN frente al modelo BF16 original en tareas de generacion.
- Tareas de razonamiento de baja latencia en dispositivos de borde: la arquitectura Mamba-2 y la atencion GQA NoPE reducen el coste computacional respecto a transformers densos, adecuado para prompts cortos.
- Despliegue en equipos de bajo consumo termico: el benchmark reporta 50.4 C de temperatura en QCS6490, adecuado para aplicaciones donde el consumo y el calor son criticos.
- Generacion de texto multilingue basica en ingles y coreano: el modelo soporta ambos idiomas, aunque el contexto limitado a 1024 tokens restringe conversaciones largas.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128` / `tg32`, `ctx_len=1024`, 3-PD `AR=1`):

| Hardware | Precision | Binaries (shards+head) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 | 3,692.2 MB | 2.67 tok/s | 2.49 tok/s | 507 MB / 50.4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: los binarios suman 3,692.2 MB (shards y cabeza), con un RSS medido de 507 MB en ejecucion sobre QCS6490.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) con ONNX Runtime QNN; no es un formato para GPU NVIDIA/AMD.
- No cabe en GPU consumer en formato QNN: el modelo esta empaquetado como context binaries QNN especificos de Qualcomm, no como safetensors/GGUF para GPU.
- Despliegue: `onnxruntime` y `onnxruntime-qnn`, con script `run_nemotron_h_qcs6490.py`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 2.67 tok/s en prefill (`pp128`) y 2.49 tok/s en decode (`tg32`) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-QC | 4B | 1024 | ONNX Runtime QNN W8A16 | NVIDIA Nemotron Open Model License | NPU Qualcomm Hexagon |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 (Hugging Face) | NVIDIA Nemotron Open Model License | GPU/CPU generico |
| NVIDIA-Nemotron-Nano-9B-v2 | 9B | no disponible | no disponible | no disponible | GPU generico |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El contexto esta limitado a 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Los context binaries QNN son especificos de Qualcomm Hexagon; no son portables a GPU NVIDIA/AMD ni a CPU generica sin el runtime QNN.
- La licencia NVIDIA Nemotron Open Model License no es una licencia open source estandar; es necesario revisar sus terminos para uso comercial.
- Es un proyecto comunitario independiente de Xylolabs, no afiliado ni respaldado por Qualcomm ni NVIDIA.
- Riesgo de alucinacion inherente a un SLM de 4B; no se han publicado evaluaciones de fiabilidad.
- El modo de razonamiento puede degradar la precision si se desactiva en prompts dificiles, segun la model card.
- Soporte de idiomas limitado a ingles, coreano y multilingue; no se garantiza calidad en castellano.
- No se indica soporte de tool calling, agentes ni vision; no asumir estas capacidades.
- Fecha de corte de datos: septiembre de 2024; el modelo no conoce informacion posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-QC
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-4b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Paper Nemotron Elastic: https://arxiv.org/pdf/2511.16664
- Papers referenciados en tags: arXiv:2504.03624, arXiv:2512.20856, arXiv:2512.20848, arXiv:2412.02595
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
