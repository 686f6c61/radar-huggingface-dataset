# Xylolabs/LFM3-1.7B-QC

## Resumen
LFM3-1.7B-QC es una cuantizacion de LiquidAI/LFM3-1.7B preparada por Xylolabs para ejecutarse sobre la NPU Qualcomm Hexagon mediante ONNX Runtime QNN. Se distribuye como binarios de contexto QNN compilados, no como pesos genericos en safetensors o GGUF, y esta pensada para despliegue en dispositivos con acelerador Hexagon.

El modelo base es un LFM3 de 1.7B parametros de LiquidAI. La variante QC emplea cuantizacion W4A16, con gates de atencion, LM head y cache KV en precision de 8 bits y longitud de contexto de 1024 tokens. El repositorio ocupa 2.3 GB e incluye un script de inferencia (`run_lfm3_qc.py`).

Su interes practico esta en ejecutar un modelo de lenguaje de 1.7B en hardware embebido con NPU, con un rendimiento publicado de 227,44 tokens/s en prellenado (`pp128`) y 10,51 tokens/s en generacion (`tg32`) sobre QCS6490 DragonWing. La licencia es LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | derivada de LiquidAI/LFM3-1.7B; no se detalla en la informacion disponible |
| Parametros totales | 1,7B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16; gates de atencion, LM head y cache KV en 8 bits (UINT8 KV, W8 head) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | binarios de contexto QNN para ONNX Runtime QNN; repo de 2.3 GB |
| Modelo base | LiquidAI/LFM3-1.7B (commit `f382538cba9c`) |
| Libreria | onnxruntime / onnxruntime-qnn |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en las pruebas) |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna del modelo base LFM3-1.7B ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es que la variante QC es una cuantizacion del checkpoint `f382538cba9c` de LiquidAI/LFM3-1.7B y que se compila como binarios de contexto QNN para la NPU Hexagon.

La innovacion tecnica de esta ficha es el pipeline de cuantizacion y compilacion: pesos en W4A16, gates de atencion y LM head en 8 bits, cache KV en UINT8 y contexto fijado en 1024 tokens. El binario medido en QCS6490 DragonWing ocupa 1.005,6 MB con `AR=1` y 747,6 MB con `AR=64`.

## Capacidades
- Generacion de texto autoregresiva en ingles, coreano, chino y japones.
- Ejecucion sobre NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Inferencia con cache KV cuantizada en 8 bits y ventana de 1024 tokens.
- Dos modos de ejecucion documentados en benchmarks: `AR=1` y `AR=64` (prellenado de 128 tokens y generacion de 32 tokens).
- Script de arranque rapido (`run_lfm3_qc.py`) con prompt por linea de comandos.
- Tool calling, agentes, vision, audio, modo thinking y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente local en dispositivo embebido: el modelo cabe en 747,6 MB a 1024 tokens de contexto y puede responder consultas de texto en ingles, coreano, chino o japones sin salir del dispositivo.
- Clasificacion y resumen de textos cortos en edge: con 227,44 tokens/s de prellenado en QCS6490, es viable procesar lotes de entradas breves en tiempo real.
- Generacion de respuestas en aplicaciones de voz o interfaz conversacional offline, donde la latencia de 10,51 tokens/s en generacion resulta suficiente para respuestas de pocas decenas de tokens.
- Prototipado de aplicaciones sobre Qualcomm Dragonwing: el repo incluye instrucciones de instalacion de `onnxruntime-qnn` y descarga del modelo para validar rapidamente la NPU.
- Integracion en pipelines industriales con QCS6490 u otros SoC con Hexagon HTP v68, usando los binarios QNN precompilados.
- Evaluacion comparativa de cuantizacion W4A16 en NPU frente a ejecucion en CPU o GPU, apoyandose en los benchmarks publicados y en `XylolabsInc/npu-benchmarks`.
- Uso como base para investigacion en despliegue de LLM en hardware Qualcomm con contexto limitado a 1024 tokens.

## Benchmarks y rendimiento
Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.005,6 MB / 747,6 MB | 227,44 | 10,51 | 244 MB / 59,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo principal: NPU Qualcomm Hexagon, concretamente HTP v68 en las pruebas publicadas (QCS6490 DragonWing).
- Memoria del binario: 1.005,6 MB con `AR=1` y 747,6 MB con `AR=64`.
- Memoria residente (RSS) medida: 244 MB; temperatura registrada: 59,0 °C.
- No es un formato ejecutable en GPU consumer (RTX, A100, H100): el repositorio contiene binarios de contexto QNN, no safetensors ni GGUF.
- Despliegue: `onnxruntime` y `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers<1` y `huggingface-hub`.
- vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados en la informacion disponible.
- Rendimiento medido: `pp128` de 227,44 tokens/s y `tg32` de 10,51 tokens/s en QCS6490.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-QC | 1,7B | 1024 tokens | Qualcomm Hexagon NPU (QNN) | lfm1.0 | Hugging Face (353 descargas) |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | generico | lfm1.0 | Hugging Face |
| Otras variantes cuantizadas de LFM3-1.7B | 1,7B | no disponible | no disponible | lfm1.0 | no disponible |

La comparativa directa de rendimiento con otros modelos equivalentes no esta disponible; el unico dato publicado es el benchmark sobre QCS6490 DragonWing.

## Limitaciones y advertencias
- Contexto maximo de 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Solo cubre ingles, coreano, chino y japones; no se declara soporte de espanol.
- Formato QNN especifico de NPU Hexagon: no se puede cargar en GPU ni en CPU con las herramientas habituales (transformers, llama.cpp, vLLM).
- Licencia LFM Open License v1.0 (lfm1.0): revisar el fichero LICENSE y NOTICE antes de uso comercial, ya que las condiciones no estan detalladas en la informacion disponible.
- No es un proyecto oficial de Qualcomm; la propia model card lo declara como proyecto comunitario independiente y aclara que Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- Riesgo de alucinacion no evaluado en la informacion disponible; los benchmarks publicados son de rendimiento, no de calidad.
- Sesgos conocidos no disponibles.
- Solo se publicado un punto de medicion (un unico hardware y una unica configuracion de precision).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/lfm3-1.7b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia para cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks citado en la model card: BENCHMARKS.md (dentro del repositorio)
- Licencia y aviso: LICENSE y NOTICE (dentro del repositorio)
