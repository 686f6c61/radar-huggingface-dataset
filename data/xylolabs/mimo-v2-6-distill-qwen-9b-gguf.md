# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-GGUF es la version cuantizada en formato GGUF del modelo MiMo-V2.6-Distill-Qwen-9B, desarrollado por Xiaomi MiMo mediante ajuste supervisado (SFT) sobre el modelo base Qwen3.5-9B de Alibaba Cloud. Esta publicacion concreta la mantiene Xylolabs y ofrece pesos cuantizados con imatrix listos para ejecutarse en llama.cpp y en cualquier runtime compatible con GGUF.

El modelo original es un modelo agentico de 9B parametros orientado a tareas de codigo, agentes generales, codigo visual y ciberseguridad. Xiaomi lo publica como punto de partida para investigacion abierta en aprendizaje por refuerzo agentico. La version GGUF de Xylolabs anade cuantizaciones desde Q2_K hasta Q8_0 con metricas de divergencia KL frente a BF16, lo que permite elegir el equilibrio entre tamano y fidelidad.

Su relevancia actual radica en que permite ejecutar un modelo agentico de 9B en GPUs de consumo (Q8_0 cabe en una GPU de 12 GB con contexto de 32K) y en que la licencia MIT del paquete de cuantizacion facilita su uso comercial, siempre que se respeten las condiciones de la licencia Apache 2.0 del modelo upstream Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, no disponible el detalle interno) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K mencionado en la seccion de hardware; no se especifica el maximo oficial |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete GGUF); modelo base Qwen3.5-9B bajo Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Distill-Qwen-9B parte de Qwen3.5-9B y se obtiene mediante SFT sobre datos generados por MiMo. La mezcla de datos de entrenamiento ponderada contiene 77.4B tokens totales, de los cuales 27.2B son tokens con perdida (loss-bearing). La distribucion por dominio es: codigo 23.2B tokens (29.9%, 7.3B con perdida), ciberseguridad 11.0B (14.2%, 4.8B con perdida), general 22.0B (28.5%, 5.7B con perdida) y visual 21.2B (27.4%, 9.4B con perdida).

La cuantizacion GGUF de Xylolabs emplea imatrix y se evalua frente a BF16 en WikiText-2, chat y texto reservado (held-out), midiendo divergencia KL y acuerdo Top-1. El checkpoint incluye tokenizer y plantilla de chat MiMo v2.6. Para el modelo original se recomienda SGLang con soporte Qwen3.5 y el parser de razonamiento `mimo`; no se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento (etiquetas think gestionadas mediante el parser `mimo`).
- Codigo: resolucion de tareas de ingenieria de software (SWE Verified, SWE Pro) y coding visual.
- Tareas agenticas generales: automatizacion, uso de terminal, tool calling y flujos multi-paso.
- Ciberseguridad: evaluacion en MiMo Cyber (mini).
- Capacidades visuales de codigo (MiMo Visual Coding).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Compatible con endpoints y runtimes GGUF (llama.cpp, entre otros).

## Casos de uso

- Agentes de codigo en local: el modelo resuelve tareas de SWE (61.1 en SWE Verified) y puede integrarse en flujos de edicion de repositorio ejecutados en una GPU de consumo con la cuantizacion Q4_K_M o Q5_K_M.
- Automatizacion de terminal y tareas de sistema: con 37.1 en Terminal Bench 2.1, es adecuado para agentes que ejecutan comandos y encadenan pasos en entornos controlados.
- Tool calling en pipelines internos: el soporte de function calling y agentes permite orquestar APIs en backends propios servidos con llama.cpp o SGLang.
- Asistencia de ciberseguridad defensiva: el entrenamiento especifico en dominio cyber (31.3 en MiMo Cyber mini) lo hace util para analisis de configuraciones y tareas de auditoria en entornos aislados.
- Generacion de codigo visual: tareas que combinan capturas o diagramas con codigo (64.0 en MiMo Visual Coding mini) para prototipado de interfaces.
- Despliegue en equipos sin GPU dedicada de gama alta: las cuantizaciones Q3_K_M o IQ4_XS (4.68 GB y 5.26 GB) permiten inferencia en memorias limitadas con perdida de fidelidad acotada (KL medio 0.11 y 0.037 respectivamente).
- Investigacion en RL agentico: al ser un checkpoint SFT publicado explicitamente como punto de partida, sirve para experimentos de refuerzo sobre tareas de codigo y agentes.

## Benchmarks y rendimiento

Resultados del checkpoint SFT original (informe tecnico MiMo-V2.6), comparados con Qwen3.5-9B:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---:|---:|
| Codigo | SWE Verified | avg@3 | 60.0 | 61.1 |
| Codigo | SWE Pro | avg@3 | 32.0 | 44.6 |
| Codigo | MiMo Code (mini) | avg@3 | 19.5 | 51.6 |
| Cyber | MiMo Cyber (mini) | avg@3 | 5.7 | 31.3 |
| General | AutomationBench v1.0.6 | avg@1 | 5.0 | 30.3 |
| General | Terminal Bench 2.1 | avg@1 | 27.0 | 37.1 |
| General | Toolathlon-Verified | avg@1 | 25.9 | 35.2 |
| General | OfficeQA | avg@1 | 9.0 | 19.5 |
| General | JobBench | avg@1 | 2.6 | 18.3 |
| General | MiMo General (mini) | avg@1 | 28.5 | 62.2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61.7 | 64.0 |

Los conjuntos marcados como (mini) son evaluaciones internas.

Fidelidad de las cuantizaciones GGUF frente a BF16 (llama.cpp b13270, `-ngl 99`, GPU NVIDIA CUDA):

| Quant | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9.53 GB | 0.00364 | 0.00200 | 0.00162 | 0.00242 | 98.25% |
| Q6_K | 7.36 GB | 0.00932 | 0.00445 | 0.00479 | 0.00619 | 96.97% |
| Q5_K_M | 6.49 GB | 0.01089 | 0.00715 | 0.00878 | 0.00894 | 95.95% |
| Q5_K_S | 6.31 GB | 0.01335 | 0.00839 | 0.01025 | 0.01066 | 95.68% |
| Q4_K_M | 5.68 GB | 0.02819 | 0.02576 | 0.02675 | 0.02690 | 93.38% |
| Q4_K_S | 5.36 GB | 0.03180 | 0.02926 | 0.03014 | 0.03040 | 92.85% |
| IQ4_XS | 5.26 GB | 0.04318 | 0.03019 | 0.03797 | 0.03712 | 92.29% |
| Q3_K_M | 4.68 GB | 0.12275 | 0.09863 | 0.10798 | 0.10978 | 86.50% |
| Q3_K_S | 4.26 GB | 0.19613 | 0.17566 | 0.18663 | 0.18614 | 82.29% |
| Q2_K | 3.92 GB | 0.27284 | 0.21752 | 0.25297 | 0.24778 | 79.52% |

Las cuantizaciones por debajo de 4.5 bpw estan pensadas para entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 9.53 GB de pesos y, segun la model card, cabe en una GPU de 12 GB con contexto de 32K. Q4_K_M (5.68 GB) y Q5_K_M (6.49 GB) encajan en GPUs de 8-10 GB con contexto moderado. Q3_K_M (4.68 GB) y Q2_K (3.92 GB) permiten ejecucion en GPUs de 6-8 GB o en CPU con RAM suficiente.
- GPUs recomendadas: cualquier GPU NVIDIA con soporte CUDA (la evaluacion se hizo con `-ngl 99`); el modelo original se sirve con SGLang, lo que favorece A100/H100 o GPUs de datacenter para produccion.
- GPU de consumo: si, Q8_0 en 12 GB (p. ej. RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); Q4_K_M y Q5_K_M en GPUs de 8 GB (RTX 3060 Ti, RTX 4060 Ti 8 GB) con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), runtimes GGUF compatibles con endpoints; el modelo original con SGLang y `--reasoning-parser mimo`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-GGUF (este) | ~9B | 32K (mencionado) | MIT (GGUF); Apache 2.0 upstream | GGUF cuantizado | SFT agentico sobre Qwen3.5-9B, con evaluaciones en codigo, cyber y agentes |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | safetensors (checkpoint SFT) | Modelo original sin cuantizar; requiere SGLang con soporte Qwen3.5 |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Apache 2.0 | safetensors | Modelo base; peor rendimiento en los benchmarks agenticos reportados (p. ej. SWE Pro 32.0 frente a 44.6) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo de 9B en tareas agenticas, conviene validar salidas en produccion.
- Sesgos conocidos: no disponibles.
- Idiomas: no se especifica la cobertura linguistica; la model card del paquete GGUF no lista idiomas.
- Cuantizaciones agresivas: por debajo de 4.5 bpw (IQ4_XS, Q3_K_M, Q3_K_S, Q2_K) la divergencia KL crece de forma notable (hasta 0.248 en Q2_K, con Top-1 del 79.52%); no recomendadas para tareas sensibles a precision.
- Licencia: el paquete GGUF es MIT, pero el modelo deriva de Qwen3.5-9B bajo Apache 2.0; deben respetarse ambas licencias y las notas de NOTICE y UPSTREAM_QWEN_LICENSE.
- Contexto: el unico dato de contexto es el mencionado para Q8_0 en 12 GB (32K); no se confirma el maximo oficial del modelo.
- Uso de modo de pensamiento: requiere parser `mimo` en SGLang o plantilla de chat compatible para gestionar las etiquetas think correctamente.
- El checkpoint es un SFT, no un modelo final con RL; Xiaomi lo publica como base para investigacion, por lo que su comportamiento en produccion puede requerir ajuste adicional.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo Qwen3.5-9B upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/mimo-v2.6-distill-qwen-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/accuracy-by-size.csv
