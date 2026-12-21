# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES

## Resumen
MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, preparado por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100). El modelo original es un modelo agéntico de 9B desarrollado por Xiaomi MiMo mediante SFT supervisado sobre Qwen3.5-9B con datos generados por MiMo, cubriendo código, tareas agénticas generales, codificación visual y ciberseguridad.

Esta variante concreta aplica cuantización W8A16 con esquema Global8 (8 núcleos en prefill por lotes con M=64) y se distribuye como un único archivo `mimo_v26_9b_w8a16o16_global8.mxqpack` de 10,08 GB, con 7,43 GiB de DRAM en NPU. Su relevancia radica en ofrecer una ruta de despliegue en hardware NPU de bajo consumo (25 W activos, 3,423 J/token) manteniendo una fidelidad alta respecto al modelo FP32 (KL 0,0012 en WikiText-2 y 0,0024 en chat EN+KO).

El paquete está pensado para desarrolladores que despliegan inferencia local sobre MLA100 mediante el runtime `aries-open-runtime` y el driver `aries-open-driver`, no para ejecución en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (tag `qwen3_5`), con componentes GDN (tag `gdn`) |
| Parametros totales | 9B (según nomenclatura del modelo base) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (esquema Global8) |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), multilingüe |
| Licencia | MIT |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint ARIES); el modelo base usa safetensors |

## Arquitectura y entrenamiento
El modelo base MiMo-V2.6-Distill-Qwen-9B parte de Qwen3.5-9B y se obtiene mediante fine-tuning supervisado (SFT) sobre datos generados por MiMo. La mezcla de datos SFT suma 77,4B tokens totales, con 27,2B tokens con pérdida (loss-bearing), repartidos en cuatro dominios: código (23,2B tokens, 29,9%), ciberseguridad (11,0B, 14,2%), general (22,0B, 28,5%) y visual (21,2B, 27,4%). No se indica en la información disponible el uso de RLHF o DPO en este checkpoint; de hecho, se publica como punto de partida para investigación abierta en RL agéntico.

La innovación destacable de esta variante es la cuantización W8A16 con Global8 y el empaquetado `.mxqpack` para la NPU MLA100, compilado con `aries-open-compiler` (commit `ce5b43b`) y compatible con `aries-open-runtime` (>= `2933c50`) y `aries-open-driver` (`13c3856`). El modelo base soporta modo de razonamiento con etiquetas think, activable mediante `enable_thinking` en el chat template y el parser `mimo` de SGLang.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento explícito (etiquetas think).
- Programación y tareas de ingeniería de software: SWE Verified, SWE Pro y benchmark interno MiMo Code.
- Ciberseguridad: evaluación en MiMo Cyber (mini).
- Tareas agénticas generales: automatización (AutomationBench), terminal (Terminal Bench 2.1), uso de herramientas (Toolathlon-Verified), OfficeQA y JobBench.
- Codificación visual: MiMo Visual Coding (mini).
- Soporte multilingüe en inglés, chino y coreano.
- Integración con servidores compatibles con OpenAI vía SGLang con parser de razonamiento `mimo`.

## Casos de uso
- Despliegue en NPU MLA100 para inferencia local de bajo consumo: el paquete `.mxqpack` se carga con `aries-rt pack-llm` sobre `/dev/aries0`, con 25 W activos y 3,423 J/token, adecuado para entornos con restricciones energéticas.
- Asistencia de programación en entornos aislados: el modelo obtiene 61,1 en SWE Verified y 44,6 en SWE Pro, por lo que puede resolver tareas de reparación de código en pipelines internos sin salida a la nube.
- Automatización de flujos agénticos con herramientas: Toolathlon-Verified (35,2) y Terminal Bench 2.1 (37,1) indican capacidad para encadenar llamadas a herramientas y comandos de terminal en agentes multi-paso.
- Evaluación de ciberseguridad defensiva: MiMo Cyber (mini) sube de 5,7 en Qwen3.5-9B a 31,3 tras el SFT, útil para análisis de vulnerabilidades y tareas de auditoría asistida.
- Procesamiento documental y ofimático: OfficeQA (19,5) y JobBench (18,3) permiten tareas de extracción y razonamiento sobre documentos en inglés, chino y coreano.
- Investigación en RL agéntico: el checkpoint se publica explícitamente como base para experimentos de reinforcement learning en agentes, con datos y benchmarks internos documentados.
- Codificación visual: MiMo Visual Coding (mini) alcanza 64,0, adecuado para tareas que combinan imagen y código en entornos de diseño o UI.

## Benchmarks y rendimiento

Resultados del checkpoint SFT del modelo base, según el informe técnico de MiMo-V2.6:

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

Métricas de la variante cuantizada en MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, Global8 con prefill M=64):

| Metrica | Valor |
|---|---|
| Tamano del archivo | 10,08 GB |
| DRAM en NPU | 7,43 GiB |
| WikiText-2 KL (256 tokens) | 0,0012 (98,05% top-1) |
| Chat EN+KO KL | 0,0024 (96,88% top-1) |
| Throughput `tg128` | 7,30 tok/s |
| TTFT@12 | 441,2 ms |
| Consumo activo | 25,00 W |
| Eficiencia | 3,423 J/token |

## Requisitos de hardware
- NPU Mobilint MLA100 con conexión PCIe 4.0 x8, firmware 1.2.8 y 7,43 GiB de DRAM en NPU.
- Host de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- No es ejecutable en GPU consumer convencionales (RTX 4090, etc.) en este formato `.mxqpack`; requiere el runtime `aries-open-runtime` (>= `2933c50`) y `aries-open-driver` (`13c3856`) sobre `/dev/aries0`.
- El modelo base puede desplegarse en GPU con SGLang (build reciente con soporte Qwen3.5), pero no se proporcionan requisitos de VRAM para esa ruta.
- Throughput medido en MLA100: 7,30 tok/s en `tg128`; TTFT@12 de 441,2 ms; consumo 25 W activos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES | 9B (W8A16) | No disponible | SWE Verified 61,1; SWE Pro 44,6; Toolathlon 35,2 | MIT | Hugging Face (Xylolabs) |
| Qwen3.5-9B (base) | 9B | No disponible | SWE Verified 60,0; SWE Pro 32,0; Toolathlon 25,9 | No disponible en la información | Hugging Face (Qwen) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | No disponible | Idénticos al paquete cuantizado (es el modelo base) | MIT | Hugging Face (XiaomiMiMo) |

## Limitaciones y advertencias
- El paquete `.mxqpack` está ligado a hardware Mobilint MLA100 y al runtime `aries-open-runtime`; no es portable a GPU sin reconvertir al modelo base.
- El throughput de 7,30 tok/s en MLA100 es bajo para cargas interactivas de alta concurrencia.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc. Mobilint y ARIES son marcas de Mobilint.
- Los benchmarks internos (MiMo Code, MiMo Cyber, MiMo General, MiMo Visual Coding) no son públicos y no permiten comparación externa directa.
- La información disponible no detalla sesgos conocidos, longitud de contexto ni riesgos específicos de alucinación del modelo base.
- Aunque la licencia es MIT, el uso del modelo base está sujeto a las restricciones de uso de XiaomiMiMo, que el usuario debe revisar; el autor declara responsabilidad exclusiva del usuario sobre salidas y consecuencias.
- El modelo está orientado a inglés, chino y coreano; el rendimiento en castellano no está documentado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-Mobilint-ARIES
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- aries-open-compiler: https://github.com/XylolabsInc/aries-open-compiler
- aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- npu-benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- SGLang (instalación): https://docs.sglang.io/get_started/install.html
- MiMo-V2.6-Pro-RL (referencia de citación): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
