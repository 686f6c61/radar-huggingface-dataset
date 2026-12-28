# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-GGUF es la version cuantizada en formato GGUF del modelo MiMo-V2.6-Distill-Qwen-9B, desarrollado por Xiaomi MiMo. Se trata de un ajuste fino supervisado (SFT) de Qwen3.5-9B con datos generados por MiMo, orientado a tareas agénticas: programación, tareas generales de agente, codificación visual y ciberseguridad. El checkpoint se publica como punto de partida para investigación abierta en aprendizaje por refuerzo agéntico.

La versión GGUF la publica Xylolabs con cuantización asistida por matriz de importancia (imatrix), con 10 ficheros que van desde Q8_0 (9,53 GB) hasta Q2_K (3,92 GB), con métricas de divergencia KL frente a BF16 medidas en llama.cpp. El modelo base tiene 8.953.803.264 parámetros y licencia MIT, y el repo acumula 6.080 descargas desde su creación el 20 de diciembre de 2026.

Su relevancia actual radica en que permite ejecutar un modelo agéntico de 9B en hardware de consumo (Q8_0 cabe en una GPU de 12 GB con 32K de contexto) sin depender de APIs externas, con cuantizaciones calibradas y métricas de degradación publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B, ajustado via SFT) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona soporte de 32K de contexto en Q8_0 para GPU de 12 GB) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 58,8 GB con todos los ficheros) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Distill-Qwen-9B es un ajuste fino supervisado (SFT) de Qwen3.5-9B desarrollado por Xiaomi MiMo sobre datos generados por MiMo. No es un modelo MoE: tiene ~9B de parámetros densos. El entrenamiento SFT utilizó una mezcla ponderada de 77,4B tokens totales, de los cuales 27,2B son tokens con pérdida (loss-bearing): código (23,2B totales, 7,3B con pérdida, 29,9% del share), ciberseguridad (11,0B, 4,8B, 14,2%), general (22,0B, 5,7B, 28,5%) y visual (21,2B, 9,4B, 27,4%). El checkpoint se libera como punto de partida para investigación en RL agéntico; no se mencionan fases de RLHF o DPO en la información disponible.

La versión GGUF de Xylolabs aplica cuantización con matriz de importancia (imatrix) sobre el checkpoint `4ebd504350`. Se publican métricas de divergencia KL frente a BF16 en WikiText-2, chat y texto reservado, con el mejor resultado en Q8_0 (KL medio 0,00242, Top-1 98,25%) y degradación progresiva hasta Q2_K (KL medio 0,24778, Top-1 79,52%). Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q3_K_S, Q2_K) están marcadas como destinadas a entornos con memoria limitada.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia de MiMo v2.6.
- Razonamiento con modo de pensamiento explícito: la model card del modelo base muestra `enable_thinking` en el ejemplo de SGLang, que activa las etiquetas think en la salida.
- Programación: el modelo base reporta resultados en SWE Verified (61,1 avg@3) y SWE Pro (44,6 avg@3) frente a 60,0 y 32,0 de Qwen3.5-9B.
- Tareas agénticas generales: AutomationBench v1.0.6 (30,3), Terminal Bench 2.1 (37,1), Toolathlon-Verified (35,2), OfficeQA (19,5) y JobBench (18,3), todos avg@1.
- Ciberseguridad: MiMo Cyber (mini) con 31,3 avg@3 frente a 5,7 de Qwen3.5-9B.
- Codificación visual: MiMo Visual Coding (mini) con 64,0 avg@1 frente a 61,7.
- Las capacidades de tool calling y function calling no se detallan explícitamente en la información disponible, aunque los benchmarks de agente (Toolathlon, Terminal Bench) sugieren soporte.
- Idiomas soportados no disponibles en los metadatos del Hub.

## Casos de uso

- Asistente de programación en local: el modelo puede ejecutarse con `llama-cli -hf Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF:Q4_K_M` y generar o revisar código en un equipo con GPU de consumo, aprovechando los 61,1 de SWE Verified del modelo base.
- Agente de terminal y automatización de tareas: con 37,1 en Terminal Bench 2.1, es adecuado para flujos agénticos de varios pasos en entornos de línea de comandos, ejecutado sobre llama.cpp sin API externa.
- Análisis de seguridad y triaje de vulnerabilidades: el modelo base mejora de 5,7 a 31,3 en MiMo Cyber (mini), por lo que puede usarse en revisión de código y auditorías internas con datos que no deben salir de la organización.
- Investigación en RL agéntico: el checkpoint SFT se publica explícitamente como punto de partida para RL; con licencia MIT y pesos GGUF se puede montar un entorno de entrenamiento reproducible.
- Prototipado de agentes de oficina: con 19,5 en OfficeQA y 18,3 en JobBench, puede aplicarse a tareas de extracción documental y gestión de correo en intranet con contexto de 32K.
- Ejecución en estaciones de trabajo sin conexión: al ofrecer cuantizaciones desde 3,92 GB (Q2_K) hasta 9,53 GB (Q8_0), permite desplegar un agente 9B en portátiles con 8-16 GB de VRAM o en CPU.
- Generación de contenido asistida en entornos con memoria restringida: las variantes Q4_K_S (5,36 GB) permiten ejecutar el modelo en GPUs de 8 GB con contexto reducido.

## Benchmarks y rendimiento

Resultados del checkpoint SFT base reportados en el informe técnico de MiMo-V2.6, comparados con Qwen3.5-9B. Todos los benchmarks son del modelo base en BF16; la versión GGUF añade métricas de degradación por cuantización.

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

Métricas de cuantización GGUF frente a BF16 (llama.cpp b13270, CUDA, `-ngl 99`):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,00364 | 0,00200 | 0,00162 | 0,00242 | 98,25% |
| Q6_K | 7,36 GB | 0,00932 | 0,00445 | 0,00479 | 0,00619 | 96,97% |
| Q5_K_M | 6,49 GB | 0,01089 | 0,00715 | 0,00878 | 0,00894 | 95,95% |
| Q5_K_S | 6,31 GB | 0,01335 | 0,00839 | 0,01025 | 0,01066 | 95,68% |
| Q4_K_M | 5,68 GB | 0,02819 | 0,02576 | 0,02675 | 0,02690 | 93,38% |
| Q4_K_S | 5,36 GB | 0,03180 | 0,02926 | 0,03014 | 0,03040 | 92,85% |
| IQ4_XS | 5,26 GB | 0,04318 | 0,03019 | 0,03797 | 0,03712 | 92,29% |
| Q3_K_M | 4,68 GB | 0,12275 | 0,09863 | 0,10798 | 0,10978 | 86,50% |
| Q3_K_S | 4,26 GB | 0,19613 | 0,17566 | 0,18663 | 0,18614 | 82,29% |
| Q2_K | 3,92 GB | 0,27284 | 0,21752 | 0,25297 | 0,24778 | 79,52% |

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 ocupa 9,53 GB y, segun la model card, cabe en una GPU de 12 GB con contexto de 32K. Q6_K requiere ~7,4 GB, Q5_K_M ~6,5 GB, Q4_K_M ~5,7 GB y Q2_K ~3,9 GB.
- GPU recomendadas: el modelo base se sirve con SGLang sobre GPU de datacenter (A100, H100) con soporte CUDA; la versión GGUF se ha medido con llama.cpp y `-ngl 99` sobre NVIDIA CUDA.
- Consumer GPU: sí cabe en GPUs de consumo; la model card confirma Q8_0 en 12 GB (RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080, RTX 4090) con 32K de contexto. Las variantes Q4/Q5 permiten GPUs de 8 GB con contexto menor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y SGLang con `--reasoning-parser mimo` para el modelo base (documentación de la model card). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; solo se publican métricas de calidad de cuantización, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B (base, BF16) | ~9B densos | No disponible (soporte 32K en GGUF Q8_0) | SWE Verified 61,1; Terminal Bench 2.1 37,1 | MIT | Hugging Face |
| MiMo-V2.6-Distill-Qwen-9B-GGUF (esta ficha) | ~9B densos | No disponible | Mismos benchmarks con KL medio 0,00242 en Q8_0 | MIT | Hugging Face |
| Qwen3.5-9B | ~9B densos | No disponible | SWE Verified 60,0; Terminal Bench 2.1 27,0 | No disponible en esta ficha | Hugging Face |

No se dispone de comparativas frente a otros modelos GGUF de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: es un modelo SFT sin fase post-entrenamiento de alineamiento descrita (RLHF/DPO no mencionados); en tareas agénticas como OfficeQA (19,5) o JobBench (18,3), los resultados absolutos son bajos, lo que indica margen amplio de error en tareas de razonamiento documental.
- Cuantizaciones agresivas: por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q3_K_S, Q2_K) la divergencia KL crece hasta 0,24778 en Q2_K con Top-1 del 79,52%, lo que degrada de forma sustancial la calidad. La model card las restringe a setups con memoria limitada.
- Sesgos: no disponibles en la información proporcionada.
- Idioma: los metadatos del Hub y la model card no listan los idiomas soportados; el modelo base se sirve con su propia plantilla de chat MiMo v2.6, lo que puede introducir incompatibilidades con clientes que esperan la plantilla de Qwen3.5.
- Contexto: la longitud máxima de contexto del modelo base no se indica explícitamente; solo se mencionan 32K de contexto en Q8_0 dentro de una GPU de 12 GB, lo que limita su uso en escenarios que exijan ventanas más largas.
- Modo pensamiento: el modelo base recomienda invocar `enable_thinking=True` explícitamente en el ejemplo de SGLang; si el cliente no maneja las etiquetas think, las salidas pueden contaminarse con trazas de razonamiento.
- Licencia MIT: permisiva para uso comercial, pero el repo incluye avisos en `LICENSE` y `NOTICE` que conviene revisar antes de redistribuir.
- Dependencias de runtime: para el modelo base se recomienda una build reciente de SGLang con soporte de Qwen3.5; la versión GGUF está pensada para llama.cpp reciente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/mimo-v2.6-distill-qwen-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de instalación de SGLang: https://docs.sglang.io/get_started/install.html
- Repositorio de Xylolabs tensix-bfp-gptq (activos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/accuracy-by-size.csv
