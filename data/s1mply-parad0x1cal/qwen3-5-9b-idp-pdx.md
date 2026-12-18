# s1mply-parad0x1cal/Qwen3.5-9B-IDP-PDX

## Resumen

Qwen3.5-9B-IDP-PDX es un paquete de pesos cuantizados en formato propietario `.pdx v2` derivado del modelo base Qwen/Qwen3.5-9B de Qwen Team / Alibaba Cloud, publicado por el usuario s1mply-parad0x1cal. No es un modelo nuevo ni un fine-tune: es una compresión con pérdida (lossy) de los pesos originales BF16 (16,00 bpw) a 2,77-3,12 bpw mediante la técnica IDP-Trellis, empaquetada para el runtime Paradox Engine v2.

El objetivo del paquete es ejecutar el modelo completo con una ventana de contexto de 32.768 tokens dentro de una arena estática de GPU de 5,17 GB (5.169.451.008 bytes), sin derrame a GTT, en GPUs NVIDIA CUDA (sm_61 a sm_120) y AMD HIP Wave32 (gfx1030 a gfx1201). El repositorio ocupa 3,7 GB y el contenedor `.pdx` pesa 3,70 GB a 3,12 bpw.

Su relevancia radica en la eficiencia: el model card reporta 71,79 tok/s en una GTX 1070 FE (8 GiB) y 223,00 tok/s en una RX 6900 XT (16 GiB) con decodificación especulativa Hot K=6, además de telemetría de energía (1,92 J/tok en la GTX 1070). Es un artefacto de nicho para usuarios del runtime Paradox Engine, no un checkpoint estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida GDN + GQA (según el model card; arquitectura del modelo base Qwen3.5-9B) |
| Parametros totales | 9B (denominación del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IDP-Trellis con pérdida, 2,77-3,12 bpw (contenedor a 3,12 bpw); el checkpoint BF16 de referencia es 16,00 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pdx v2` (pdx_format_version 2), librería `paradox-engine`; no es GGUF, ni safetensors, ni checkpoint de Transformers o vLLM |
| Tamano del contenedor | 3,70 GB (3,12 bpw) |
| Arena estática de GPU | 5.169.451.008 bytes (5,17 GB), 0 B de derrame a GTT |
| Runtime requerido | `paradox-run` >= 0.5.1 (>= 0.5.3 para PDXE_HOST_Q4, --pdxe-demand-paged y --pdxe-vram) |
| Backends soportados | NVIDIA CUDA sm_61..sm_120; AMD HIP Wave32 gfx1030..gfx1201 |
| Inferencia en Transformers/vLLM | No (inference: false) |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento nuevo: hereda los pesos de Qwen/Qwen3.5-9B y aplica una compresión ahead-of-time IDP-Trellis a 2,77-3,12 bpw. El model card describe la arquitectura del modelo base como híbrida GDN + GQA. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica del paquete es el runtime Paradox Engine v2: una arena estática de 5,17 GB que aloja el contexto completo de 32.768 tokens con `alloc=1, free=1` y sin derrame a GTT, junto con decodificación especulativa Hot K=6. El autor aclara que "lossless" se refiere únicamente a la verificación especulativa Hot K=6 (paridad exacta con K=0 en greedy y en la distribución objetivo estocástica) y a la transcodificación `.pdx v1 -> v2` sin cambios de bits en pesos ni escalas; la compresión de pesos en sí es lossy frente al BF16. También se incluye un ajuste de potencia en reposo para CUDA: el worker `paradox-run --serve --coexist` baja de P2 a P8 (139/405 MHz) en 23,02 s y se estabiliza en 4,894 W medidos con `nvmlDeviceGetTotalEnergyConsumption` en una ventana de 180 s.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.5-9B.
- Generación de código: el model card reporta 81,71% pass@1 en HumanEval (134/164) en modo no-think, T=0.
- Matemáticas: 93,00% de exact match en GSM8K (test[0:100]) en modo no-think, T=0.
- Tool calling / function calling: 100% (24/24) en el benchmark Agentic ToolUse-24 (18 llamadas + 6 abstenciones).
- Decodificación especulativa Hot K=6 con verificación exacta (paridad greedy y estocástica frente a K=0).
- Modo estocástico con temperatura 0,6 y top_p 0,95.
- Capacidades multilingües: no disponibles en la información proporcionada (idiomas del modelo base no especificados).
- Visión, audio u otras modalidades: no disponibles.
- Modo thinking: el model card menciona evaluación en modo no-think, pero no detalla el comportamiento del modo thinking ni etiquetas think.

## Casos de uso

- Despliegue en GPUs de gama media con poca VRAM: el contenedor cabe en una arena estática de 5,17 GB, por lo que una GTX 1070 de 8 GiB puede ejecutar el modelo completo con 32.768 tokens de contexto a 71,79 tok/s con Hot K=6, algo inviable con el checkpoint BF16.
- Servicio de inferencia con bajo consumo energético: en la GTX 1070 FE el consumo es de 1,92 J/tok en modo estocástico Hot K=6 y 1,86 J/tok en greedy, con 4,894 W en reposo cargado; adecuado para despliegues con presupuesto energético ajustado.
- Generación de código en pipelines de CI/CD: el 81,71% de pass@1 en HumanEval y el soporte de tool calling permiten integrarlo como generador de parches o completado de funciones dentro de un flujo automatizado.
- Asistentes con tool calling: el 100% en ToolUse-24 (18 llamadas y 6 abstenciones) lo hace apto para agentes que deben decidir cuándo invocar herramientas y cuándo abstenerse.
- Razonamiento matemático en producción: el 93,00% de exact match en GSM8K (test[0:100]) permite usarlo en resolución de problemas aritméticos de varios pasos con temperatura 0.
- Evaluación de calidad de cuantización: el paquete incluye métricas reproducibles (KL de 0,01850 nats frente a BF16, 9,4818 de perplejidad en WikiText-2) y scripts en `docs/quality-evaluation.md`, útil para comparar esquemas de compresión.
- Despliegue en GPUs AMD: el soporte HIP Wave32 (gfx1030..gfx1201) permite ejecutarlo en una RX 6900 XT a 223,00 tok/s con Hot K=6, una alternativa para entornos sin NVIDIA.

## Benchmarks y rendimiento

| Benchmark / Metrica | Qwen3.5-9B-idp-v2 (3,70 GB, 3,12 bpw) | llama.cpp UD-IQ3_XXS.gguf (4,10 GB) | llama.cpp IQ3_M.gguf (4,42 GB) |
|---|---:|---:|---:|
| KL medio sellado 16.384 tokens (BF16 \|\| Modelo) | 0,01850 nats (0,01847 en sm_61) | — | 0,02755 nats |
| Flips de alta confianza (p > 0,90) | 4/13.182 (0,030%) | — | 19/13.182 (0,144%) |
| Perplejidad WikiText-2 (wiki.test.raw, ctx=512) | 9,4818 (gfx1030) · 9,4784 (sm_61) | 8,7007 | — |
| HumanEval pass@1 (164/164, T=0, no-think) | 81,71% (134/164 a 183,1 tok/s) | 85,37% (140/164 a 83,2 tok/s) | — |
| GSM8K test[0:100] exact match (T=0, no-think) | 93,00% (93/100 a 197,6 tok/s) | 95,00% (95/100 a 82,2 tok/s) | — |
| Agentic ToolUse-24 (18 llamadas + 6 abstenciones) | 100,00% (24/24) | 100,00% (24/24) | — |

| Backend / objetivo | Contexto | Greedy K=0 | Greedy Hot K=6 | Estocastico Hot K=6 (T=0,6, top_p=0,95) | Energia Hot K=6 |
|---|---:|---:|---:|---:|---:|
| GTX 1070 FE (cuda/sm_61, 8 GiB) | 32.768 | 28,66 tok/s | 71,79 tok/s | 72,11 tok/s (2,48x) | 1,9190 J/tok (1,8578 greedy) |
| RX 6900 XT (hip/gfx1030, 16 GiB) | 32.768 | 71,09 tok/s | 223,00 tok/s | 215,14 tok/s (3,11x) | 1,1562 J/tok (1,1175 greedy) |

## Requisitos de hardware

- VRAM estimada: arena estática de 5,17 GB (5.169.451.008 bytes) con 32.768 tokens de contexto y 0 B de derrame a GTT; el contenedor en disco ocupa 3,70 GB.
- GPU recomendadas: NVIDIA CUDA sm_61 a sm_120 (probado en GTX 1070 FE, 8 GiB) y AMD HIP Wave32 gfx1030 a gfx1201 (probado en RX 6900 XT, 16 GiB).
- Cabe en GPU de consumo: sí, en una GTX 1070 de 8 GiB con la arena completa de 5,17 GB.
- Opciones de despliegue: únicamente `paradox-run` (>= 0.5.1; >= 0.5.3 para PDXE_HOST_Q4, --pdxe-demand-paged y --pdxe-vram), con `--serve --coexist --ctx-size 32768`. No es compatible con llama.cpp, Ollama, LM Studio, Transformers ni vLLM.
- Verificación previa: `paradox-probe v0.2.2` con etapas stage0_inventory, stage3_operators y stage4_qualify, y comprobación de integridad con `sha256sum --strict -c SHA256SUMS`.
- Latencia y throughput: 28,66 tok/s (K=0) y 71,79-72,11 tok/s (Hot K=6) en GTX 1070 FE; 71,09 tok/s (K=0) y 215,14-223,00 tok/s (Hot K=6) en RX 6900 XT, siempre con contexto de 32.768 tokens.
- Consumo en reposo cargado: 4,894 W en GTX 1070 FE con driver NVIDIA 580.196.07 tras bajar P2 -> P5 -> P8; en drivers 590+ puede requerirse `CUDA_DISABLE_PERF_BOOST=1 CUDA_DROP_TO_IDLE=1000`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento destacado |
|---|---:|---:|---|---|---|
| Qwen3.5-9B-IDP-PDX | 9B (base) | 32.768 | `.pdx v2` (3,70 GB) | Apache 2.0 | HumanEval 81,71%, GSM8K 93,00%, KL 0,01850 nats |
| llama.cpp UD-IQ3_XXS.gguf | 9B (base) | No disponible | GGUF (4,10 GB) | Apache 2.0 (heredada) | HumanEval 85,37%, GSM8K 95,00%, WikiText-2 PPL 8,7007 |
| llama.cpp IQ3_M.gguf | 9B (base) | No disponible | GGUF (4,42 GB) | Apache 2.0 (heredada) | KL 0,02755 nats, flips 0,144% |
| Qwen/Qwen3.5-9B (BF16) | 9B | No disponible | Safetensors BF16 (16,00 bpw) | Apache 2.0 | Referencia de calidad (KL 0 por definición) |

La comparativa se limita a variantes del mismo modelo base porque el paquete es una recuantización de Qwen3.5-9B; no se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La compresión IDP-Trellis es lossy: el propio autor la califica así frente al BF16 de 16,00 bpw; el término "lossless" solo aplica a la verificación especulativa Hot K=6 y a la transcodificación v1 -> v2.
- Dependencia total del runtime Paradox Engine: no funciona en llama.cpp, Ollama, LM Studio, Transformers ni vLLM; requiere `paradox-run` >= 0.5.1 (>= 0.5.3 para ciertas funciones) y `paradox-probe` para la verificación.
- En los benchmarks publicados, la variante GGUF UD-IQ3_XXS obtiene mejor HumanEval (85,37% frente a 81,71%), mejor GSM8K (95,00% frente a 93,00%) y menor perplejidad en WikiText-2 (8,7007 frente a 9,4818), aunque con menor velocidad reportada (83,2 frente a 183,1 tok/s en HumanEval).
- Idiomas soportados no disponibles en la información; no se puede garantizar el comportamiento multilingüe sin consultar el model card del modelo base.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Repositorio sin descargas ni likes en el momento de la consulta (0 y 0), lo que limita la validación comunitaria del artefacto.
- Restricciones de licencia: Apache 2.0, heredada de Qwen/Qwen3.5-9B; se debe conservar LICENSE y NOTICE según el model card.
- En drivers NVIDIA 590+ (Ada/Blackwell) el estado de reposo cargado puede quedarse fijado por encima de P8 y requerir variables de entorno externas para bajar el consumo.
- El model card incluye un aviso explícito de que el contenedor no es un GGUF ni un checkpoint estándar; intentar cargarlo con herramientas convencionales fallará.

## Enlaces

- Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Qwen3.5-9B-IDP-PDX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio Paradox Engine: https://github.com/s1mply-parad0x1cal/paradox-engine
- Metodología de evaluación: https://github.com/s1mply-parad0x1cal/paradox-engine/blob/main/docs/quality-evaluation.md
- Ajuste de potencia: https://github.com/s1mply-parad0x1cal/paradox-engine/blob/main/docs/power-tuning.md
- Manifiesto de modelos: manifests/models.json (dentro del repositorio Paradox Engine)
