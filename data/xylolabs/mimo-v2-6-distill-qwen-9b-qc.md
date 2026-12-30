# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-QC

## Resumen

MiMo-V2.6-Distill-Qwen-9B-QC es una compilación cuantizada para NPU Qualcomm Hexagon del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por Xylolabs. El modelo base es un ajuste fino supervisado (SFT) de Qwen3.5-9B realizado por Xiaomi MiMo sobre datos generados por MiMo, orientado a tareas agénticas: programación, tareas generales de agente, programación visual y ciberseguridad. Esta variante QC entrega binarios de contexto QNN listos para ejecutarse en la NPU Hexagon mediante ONNX Runtime QNN, sin necesidad de recompilar el grafo.

La relevancia de esta ficha es de nicho: permite ejecutar un modelo de 9B en hardware Qualcomm de gama de borde (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) con 4,5 GB de binarios y 574 MB de RSS, a cambio de una ventana de contexto fijada en 1024 tokens y un throughput de unos 2,3-2,7 tokens por segundo. El autor advierte explícitamente de que esta build responde con menos precisión que el original (74 de 88 preguntas correctas frente a 85 del original) y que será sustituida por una versión corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido de 32 capas: 24 capas Gated DeltaNet y 8 capas GQA con Partial-RoPE (herencia de Qwen3.5) |
| Parametros totales | 9B (según el nombre del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | GPTQ W4A16 con protección W8 por canal en proyecciones sensibles; LM head en W8A16 en dos partes; estado recurrente y KV cache en UINT16 |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), multilingüe |
| Licencia | MIT (heredada de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B); el modelo upstream Qwen3.5-9B es Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm) para ONNX Runtime QNN; 8 contextos con pesos compartidos AR=8/AR=1 y LM head en 2 partes, distribuidos en 4 dominios de protección FastRPC |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B: un decodificador híbrido de 32 capas que combina 24 capas de Gated DeltaNet (atención lineal recurrente) con 8 capas de Grouped Query Attention con Partial-RoPE. Sobre esa base, Xiaomi MiMo aplicó un ajuste fino supervisado con una mezcla ponderada de 77,4B tokens totales, de los cuales 27,2B son tokens con pérdida. La composición por dominio es: código 23,2B (29,9 %), ciberseguridad 11,0B (14,2 %), general 22,0B (28,5 %) y visual 21,2B (27,4 %).

En esta variante QC, Xylolabs cuantiza el modelo con GPTQ a W4A16, aplicando protección W8 por canal en las proyecciones sensibles, y compila los binarios para la NPU Hexagon con 8 contextos de pesos compartidos (AR=8 y AR=1) y la LM head en W8A16 partida en dos. El estado recurrente y la KV cache se almacenan en UINT16, lo que encaja con la naturaleza híbrida (recurrente + atención) del decodificador. No se documenta en la información disponible el uso de RLHF o DPO en el checkpoint SFT publicado.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento explícito (etiquetas think), activable mediante el parser de razonamiento `mimo` en SGLang o equivalente en el runtime QNN.
- Programación y tareas de agente de software: el modelo base reporta mejoras frente a Qwen3.5-9B en SWE Verified, SWE Pro y MiMo Code.
- Tareas de ciberseguridad (MiMo Cyber) y automatización general de agentes (AutomationBench, Terminal Bench, Toolathlon, OfficeQA, JobBench).
- Programación visual (MiMo Visual Coding), según los datos de evaluación del checkpoint base.
- Soporte multilingüe limitado a inglés, chino y coreano, más etiqueta multilingüe genérica.
- En la variante QC, las capacidades quedan restringidas por la ventana de 1024 tokens y por la degradación de precisión reportada por el autor.

## Casos de uso

- Asistentes de código en dispositivos de borde: integrar el modelo en un portátil o placa con NPU Qualcomm para autocompletado y generación de fragmentos de código con contexto de 1024 tokens, aprovechando el bajo consumo (52 °C de temperatura reportada en QCS6490).
- Automatización de terminal y agentes locales: ejecutar tareas de tipo Terminal Bench (37,1 avg@1 en el modelo base) en un equipo sin GPU dedicada, usando el modelo como planificador de comandos.
- Procesamiento de documentos cortos en el dispositivo: resúmenes y extracción de campos sobre consultas de hasta 1024 tokens, con el modelo residente en 574 MB de RSS.
- Prototipado de agentes en hardware Qualcomm antes de desplegar en servidor: usar esta build QC para validar integración con FastRPC y QNN antes de pasar a SGLang con el checkpoint completo.
- Evaluación de cuantización GPTQ W4A16 sobre arquitecturas híbridas DeltaNet: comparar la precisión de la build QC (74/88) frente al original (85/88) para calibrar esquemas de cuantización.
- Educación e investigación en inferencia en NPU: reproducir el pipeline de compilación QNN y los benchmarks publicados en XylolabsInc/npu-benchmarks en placas QCS6490 DragonWing.
- Filtrado y clasificación de contenido de ciberseguridad en entornos aislados: aprovechar el ajuste en el dominio Cyber del modelo base para triaje de alertas con contexto corto.

## Benchmarks y rendimiento

Rendimiento de la build QC medido por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128` / `tg32`, `ctx_len=1024`, 4 dominios de protección con pesos compartidos AR=8/AR=1):

| Hardware | Precision | Binarios (shards + head) | Prefill (pp128, AR=1) | Decode (tg32) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 4.543,3 MB | 2,67 tok/s | 2,31 tok/s | 574 MB / 52,0 °C |

Precisión cualitativa reportada por el autor: 74 de 88 preguntas de test correctas frente a 85 del original, con el mismo formato de prompt.

Resultados del checkpoint base (MiMo-V2.6-Distill-Qwen-9B SFT) frente a Qwen3.5-9B, según el informe técnico de MiMo:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B |
|---|---|---:|---:|---:|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

Los conjuntos marcados (mini) son evaluaciones internas. No hay benchmarks MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- NPU objetivo: Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing); el runtime es onnxruntime-qnn con soporte FastRPC (probado con fastrpc 1.0.7 en la placa).
- Almacenamiento: 6,6 GB de repositorio; los binarios cargados en ejecución suman 4.543,3 MB entre shards y LM head.
- Memoria: 574 MB de RSS medidos en ejecución; estado recurrente y KV cache en UINT16.
- GPU: no aplica a esta build, que está compilada exclusivamente para NPU Hexagon.
- Despliegue: `onnxruntime` + `onnxruntime-qnn` + `numpy` + `tokenizers<1` + `huggingface-hub`; script `run_qwen3_5_qcs6490.py` con soporte de benchmark (`--bench`) y módulo `qnn_multipd.py` para los 4 dominios de protección.
- Rendimiento: prefill 2,67 tok/s y decode 2,31 tok/s en la placa citada, con 52 °C de temperatura.
- Para el checkpoint base completo, el autor recomienda SGLang con soporte Qwen3.5 y `--reasoning-parser mimo`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formatos | Licencia | Notas |
|---|---|---|---|---|---|
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | No disponible en la información (el despliegue SGLang no fija límite) | SFT con thinking; safetensors (no confirmado) | MIT (upstream Qwen3.5-9B Apache 2.0) | Checkpoint de referencia; 85/88 en el test del autor |
| Xylolabs/MiMo-V2.6-Distill-Qwen-9B-QC | 9B | 1024 tokens | GPTQ W4A16 + W8 head; binarios QNN | MIT | 74/88; 2,3-2,7 tok/s en QCS6490 |
| Qwen/Qwen3.5-9B | 9B | No disponible | Base de MiMo; licencia Apache 2.0 | Apache 2.0 | 60,0 SWE Verified y 27,0 Terminal Bench 2.1 |

## Limitaciones y advertencias

- El autor reconoce una pérdida de precisión: 74 de 88 frente a 85 del original, y anuncia una build corregida.
- La ventana de contexto está fijada en 1024 tokens, insuficiente para tareas agénticas de largo alcance que sí puede abordar el checkpoint base.
- Exclusiva de NPU Hexagon: no puede cargarse en GPU, CPU estándar ni en vLLM, llama.cpp, Ollama o TGI, que no aparecen soportados en la información disponible.
- Throughput bajo: 2,31 tok/s en decode, lo que descarta uso interactivo exigente.
- Actualización del 29-12-2026: `run_qwen3_5_qcs6490.py` y `qnn_multipd.py` fueron reemplazados porque las versiones anteriores podían colgar la placa cuando la NPU rechazaba un archivo de pesos; los pesos no cambiaron.
- Licencia MIT con atribución a Xiaomi MiMo y cumplimiento de Apache 2.0 de Qwen3.5-9B mediante los archivos LICENSE, NOTICE y UPSTREAM_QWEN_LICENSE.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Riesgo de alucinación no evaluado en la información disponible; el modelo base es un checkpoint SFT sin RLHF o DPO documentado, orientado a investigación.
- Idiomas soportados limitados a inglés, chino y coreano; no hay indicación de soporte de español.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-QC
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Revisión referenciada del modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B/tree/4ebd5043501b
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/mimo-v2.6-distill-qwen-9b-qc/
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de SGLang: https://docs.sglang.io/get_started/install.html
- Fichero de benchmarks local: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencias locales: LICENSE, NOTICE y UPSTREAM_QWEN_LICENSE (en el repositorio de Hugging Face)
