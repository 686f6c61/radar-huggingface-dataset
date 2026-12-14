# Rolaficus/muse-glimmer-30b-cuda-sdpg-v2

## Resumen

Muse-Glimmer-30B CUDA/Triton Kernel Agent es un adaptador LoRA de tipo SDPG (Stage 2) entrenado sobre el modelo base meta-models/Muse-Glimmer-30B (revision fijada 1297fd7d). Lo desarrolla el equipo liderado por @AhmadSaeedZaidi para la competicion White Circle Halo, en la pista ft-meta, cuyo objetivo es construir un agente de optimizacion de kernels CUDA/Triton para hardware Hopper. El repositorio contiene dos adaptadores: en la raiz el checkpoint-68 de la etapa 2 (SDPG v2) y en el subdirectorio sft-v2/ el checkpoint-45 de la etapa 1 (SFT v2).

El problema que aborda es la generacion automatica de kernels GPU correctos y rapidos a partir de especificaciones, evaluados con el benchmark KernelBench. El modelo base apenas compila codigo CUDA valido (2,5 % de exito), mientras que tras el post-entrenamiento el adaptador SDPG alcanza un 55,0 % de compile@1 y un 32,5 % de correct@1, lo que supone multiplicar por 13 la tasa de acierto del modelo base en correccion.

La relevancia actual radica en que demuestra que un ajuste fino ligero (LoRA, 0,8 GB de pesos) sobre un modelo de 30B puede convertir un modelo generico en un agente especializado en optimizacion de kernels, una tarea de alto valor para compiladores y bibliotecas de deep learning. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base Muse-Glimmer-30B); no se detalla la arquitectura interna del base |
| Parametros totales | 30B en el modelo base; el adaptador LoRA ocupa 0,8 GB en el repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador es LoRA) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA post-entrenado sobre Muse-Glimmer-30B mediante el framework Halo (whitecircle/halo). El entrenamiento se divide en dos etapas. La etapa 1 (SFT v2, subdirectorio sft-v2/) consistio en 45 pasos de supervised fine-tuning sobre 1 GPU H200, con eval_loss de 1,433. La etapa 2 (SDPG v2, raiz del repositorio) consistio en 68 pasos sobre 1 GPU H200 con una funcion de perdida reverse_kl implementada en Triton fusionado, con eval_loss de 1,028 y eval_opd_loss de 0,3923.

La innovacion tecnica destacable es el uso de SDPG (una variante de optimizacion por preferencias o destilacion, segun la nomenclatura del autor) con reverse_kl fusionado en Triton, que prioriza la compilabilidad y correccion del codigo generado sobre la velocidad bruta. Los datos de entrenamiento y evaluacion estan publicados en el dataset Rolaficus/muse-glimmer-30b-cuda-dataset. La evaluacion se realizo sobre ScalingIntelligence/KernelBench en la revision 423217d9, con n=40 y 0 % de solapamiento con el conjunto de entrenamiento, en Modal H100.

## Capacidades

- Generacion de kernels CUDA y Triton a partir de especificaciones, con una tasa de sintaxis valida del 100 % tras el post-entrenamiento.
- Optimizacion de rendimiento de kernels: la etapa SFT v2 alcanza un speedup geomean de 1,899x sobre kernels correctos.
- Razonamiento de codigo orientado a compilacion: el adaptador SDPG maximiza compile@1 (55,0 %) y correct@1 (32,5 %).
- Capacidad de agente de optimizacion en un solo paso (generacion de kernel y evaluacion), orientada a pipelines de KernelBench.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de kernels CUDA para operaciones personalizadas: el adaptador SDPG produce codigo que compila en el 55 % de los casos, lo que permite prototipar kernels de atencion o normalizacion sin partir de cero.
- Optimizacion de kernels existentes en bibliotecas de deep learning: la etapa SFT v2 logra un speedup geomean de 1,899x sobre kernels correctos, adecuada para tareas de tuning de rendimiento en produccion.
- Automatizacion de pipelines de compilacion: dado que el 100 % de las salidas tienen sintaxis valida, el modelo puede integrarse en un pipeline que genere, compile y evalue kernels de forma iterativa sin intervencion humana en la fase de sintaxis.
- Evaluacion comparativa de agentes de codigo GPU: el adaptador sirve como referencia en la pista ft-meta de la competicion White Circle Halo y en experimentos con KernelBench.
- Investigacion en post-entrenamiento con RL/preferencias: el par SFT + SDPG con reverse_kl en Triton es un caso reproducible para estudiar el efecto de la etapa 2 sobre compilabilidad frente a velocidad.
- Generacion de codigo Triton para hardware Hopper: el entrenamiento esta orientado a H200/H100, por lo que encaja en entornos de cluster con estas GPUs.
- Docencia y formacion en optimizacion de kernels: el modelo permite generar ejemplos de kernels CUDA/Triton con distintos niveles de optimizacion para material didactico.

## Benchmarks y rendimiento

Resultados verificados en Modal H100 sobre ScalingIntelligence/KernelBench@423217d9, n=40, 0 % de solapamiento:

| Etapa | Sintaxis OK | compile@1 | correct@1 | fast_1 (>=1,0x) | fast_1.2 (>=1,2x) | Speedup geomean (correctos) |
|---|---:|---:|---:|---:|---:|---:|
| Base (Muse-Glimmer-30B) | 2,5 % (1/40) | 2,5 % (1/40) | 2,5 % (1/40) | 2,5 % (1/40) | 2,5 % (1/40) | 2,289x |
| Etapa 1: SFT v2 (sft-v2/) | 100 % (40/40) | 45,0 % (18/40) | 27,5 % (11/40) | 22,5 % (9/40) | 15,0 % (6/40) | 1,899x |
| Etapa 2: SDPG v2 (raiz) | 100 % (40/40) | 55,0 % (22/40) | 32,5 % (13/40) | 15,0 % (6/40) | 2,5 % (1/40) | 0,955x |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 30B, la VRAM depende de la cuantizacion del modelo base, que no se detalla.
- GPU utilizadas en entrenamiento: 1x H200 por etapa.
- GPU utilizadas en evaluacion: Modal H100.
- Cabe en GPU de consumo: no disponible; el modelo base de 30B requiere cuantizacion agresiva para caber en GPUs de 24 GB, pero no se documenta.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | compile@1 (KernelBench) | correct@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-30B CUDA/Triton Kernel Agent (SDPG v2) | 30B (LoRA) | no disponible | 55,0 % | 32,5 % | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | no disponible | 2,5 % | 2,5 % | no disponible | Hugging Face (meta-models) |
| Muse-Glimmer-30B CUDA/Triton Kernel Agent (SFT v2) | 30B (LoRA) | no disponible | 45,0 % | 27,5 % | Apache 2.0 | Hugging Face (subdirectorio sft-v2/) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador SDPG v2 mejora la compilabilidad y correccion, pero su speedup geomean sobre kernels correctos (0,955x) es inferior al del modelo base (2,289x) y al de SFT v2 (1,899x); no es adecuado si el objetivo principal es velocidad.
- La tasa de correccion es del 32,5 %, por lo que dos de cada tres kernels generados no son correctos funcionalmente.
- El entrenamiento y la evaluacion se limitan a hardware Hopper (H200/H100) y a KernelBench; el rendimiento en otras arquitecturas GPU no esta documentado.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos.
- El repositorio no incluye el modelo base completo, solo los adaptadores LoRA; es necesario descargar Muse-Glimmer-30B por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado el 2026-12-14, por lo que su validacion por la comunidad es practicamente nula.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en esta informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rolaficus/muse-glimmer-30b-cuda-sdpg-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Write-up publico: https://huggingface.co/spaces/Rolaficus/muse-glimmer-cuda-writeup
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Rolaficus/muse-glimmer-30b-cuda-dataset
- Framework Halo: https://huggingface.co/whitecircle/halo
- Benchmark KernelBench: https://github.com/ScalingIntelligence/KernelBench
