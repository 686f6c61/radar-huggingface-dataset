# Soulfate24/NeoHorse-1-4B-MTP-Paretrix-GGUF

## Resumen

NeoHorse-1-4B-MTP-Paretrix-GGUF es un repositorio de cuantizaciones GGUF del modelo base TokenRhythm/NeoHorse-1-4B, publicado por el usuario Soulfate24 bajo el ecosistema de su suite de cuantización Paretrix. El modelo base es un transformer de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), orientado a tareas agénticas, uso de herramientas, generación de código, razonamiento y seguimiento de instrucciones. El repositorio ofrece trece variantes de cuantización con distintos compromisos entre tamaño en disco y fidelidad respecto a los logits BF16, además de una versión con capa MTP (multi-token prediction) para decodificación especulativa.

La propuesta técnica de Paretrix consiste en una cuantización consciente de activaciones que planifica cada nivel (rung) mediante una mochila exacta sobre mediciones por clase tensorial, en lugar de aplicar una única familia de bits a toda la red. El resultado son variantes como Quality-36pc, que con 2.940 MiB obtiene un KLD de 0,0153 frente a los 0,0196 de Q5_K_M-imx con 2.948 MiB, o Mini-30pc, marcada como recomendada, con 2.482 MiB y un KLD de 0,0366.

El repositorio es relevante para desarrolladores que quieran desplegar un modelo de 4B con capacidades agénticas en hardware modesto, incluyendo GPU de consumo de 8 GB, y para quienes necesiten decodificación especulativa con un borrador MTP ligero de 32.000 tokens de vocabulario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base TokenRhythm/NeoHorse-1-4B); no se detalla la variante exacta |
| Parámetros totales | 4.205.751.296 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; el borrador MTP lite32K se evalúa con prefijo de 16.000 tokens (`-c 16384`) |
| Tipos de cuantización | GGUF: Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Q5_K_M-imx, Quality-36pc, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, IQ3_M-imx, Pico-24pc, Femto-21pc, más MTP lite32K (Balanced y BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); el repo base declara `transformers` |
| Tamaño del repositorio | 153,1 GB |
| Pipeline | text-generation |
| Descargas / likes | 11.420 descargas, 2 likes |
| Fecha de creación / actualización | 2026-10-08 / 2026-12-16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 4,2 mil millones de parámetros según los metadatos del Hub. La model card no documenta la arquitectura interna del base (número de capas, dimensión, tipo de atención), ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el contexto nativo del modelo.

La innovación destacable del repositorio es el método de cuantización Paretrix. Cada nivel se planifica partiendo de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure): se mueve cada clase tensorial de forma individual a cada tipo disponible y se mide frente a los logits BF16; después, una mochila exacta planifica el nivel a partir de esas celdas y un duelo en el régimen de veredicto (contexto 4096 × 2) decide si el plan sustituye al campeón. La model card reporta 33 dominaciones estrictas de Pareto y un motor basado en llama.cpp y gguf-py (build 12420 como referencia de la suite).

El repositorio incluye además una variante MTP (multi-token prediction) con la capa MTP de Qwen3.5-4B, el embedding propio del modelo y una cabeza de vocabulario recortada a los 32.768 tokens más generados mediante una tabla `d2t`, soportada por llama.cpp PR #29143 (build b13009 en adelante). El borrador `mtp-lite32K-Paretrix-Balanced.gguf` pesa 654 MiB, mantiene el embedding (497 MiB) en memoria de host y ocupa unos 155 MiB de VRAM. En pruebas con RTX 4060 de 8 GB, con `n_max` 5 y KV q8_0, se reportan 121,6 t/s (×2,03) frente a los 97,6 t/s (×1,60) de la cabeza fusionada `mtp/`.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones (etiquetas del Hub: `conversational`, `instruction-following`).
- Razonamiento y tareas de código (etiquetas `reasoning` y `coding`).
- Uso de herramientas y function calling (etiquetas `tool-use`, `agentic`).
- Flujos agénticos y razonamiento multi-paso (etiqueta `agentic`).
- Capacidades de visión declaradas en las etiquetas (`vision`), aunque la model card no detalla el soporte ni los formatos aceptados.
- Decodificación especulativa mediante la variante MTP y el borrador `mtp-lite32K`, con configuración recomendada de KV cache `q5_1` y draft cache `q8_0`.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente de código en local: con 4,2B parámetros y variantes desde 1.794 MiB (Femto-21pc) hasta 4.275 MiB (Q8_0), el modelo puede ejecutarse en un portátil con GPU de 8 GB y usarse para autocompletado, explicación de código y generación de tests en un flujo de desarrollo sin conexión.
- Agentes con uso de herramientas: las etiquetas `tool-use` y `agentic` indican soporte para function calling, lo que permite integrarlo en un orquestador que llame a APIs externas, bases de datos o sistemas de ficheros en tareas de varios pasos.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto ampliado mediante el borrador MTP lite32K, que en las pruebas se evaluó con prefijos de 16.000 tokens y acelera la generación hasta ×2,03 en una RTX 4060.
- Despliegue en servidor con llama.cpp: la variante recomendada Mini-30pc (2.482 MiB) permite servir el modelo con `llama-server` en una máquina con poca VRAM, usando cuantizaciones GGUF estándar sin necesidad de conversión.
- Decodificación especulativa en producción: emparejando cualquier nivel plano con `mtp-lite32K-Paretrix-Balanced.gguf` mediante `--spec-type draft-mtp --spec-draft-n-max 5`, se reduce la latencia en cargas con contexto largo manteniendo la calidad del objetivo.
- Evaluación de cuantizaciones: el repositorio sirve como banco de pruebas para comparar fidelidad (PPL, KLD, RMS Δp) frente a tamaño en disco entre métodos uniformes (Q5_K_M-imx, IQ4_XS-imx) y planificados por Pareto.
- Procesamiento de documentos con visión: la etiqueta `vision` sugiere capacidad de entrada multimodal, aunque la model card no documenta el pipeline concreto; conviene validarla antes de usarla en producción.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (PPL, ΔPPL, KLD, RMS Δp, top-p y dominancia Pareto) medidas frente a los logits BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Nivel | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p | Pareto |
|---|---:|---:|---:|---:|---:|---:|---|
| Q8_0 (stock) | 4275 | 9,1250† | −0,0031 | 0,0041 | 1,69% | 98,2% | ★ |
| Fidelity-48pc | 3865 | 9,1030† | −0,0251 | 0,0044 | 1,91% | 97,9% | ★ |
| Precision-42pc | 3393 | 9,1072† | −0,0209 | 0,0064 | 2,15% | 96,9% | ★ |
| Q6_K-imx (stock) | 3304 | 9,2024 | +0,0742 | 0,0095 | 2,88% | 96,8% | ★ |
| Q5_K_M-imx (stock) | 2948 | 9,2892 | +0,1611 | 0,0196 | 3,64% | 95,3% | < Quality-36pc |
| Quality-36pc | 2940 | 9,0807† | −0,0474 | 0,0153 | 3,29% | 95,5% | ★ |
| Compact-33pc | 2709 | 9,1196† | −0,0085 | 0,0239 | 4,18% | 94,7% | ★ |
| Mini-30pc ⭐ | 2482 | 9,2070 | +0,0789 | 0,0366 | 5,23% | 92,2% | ★ |
| IQ4_XS-imx (stock) | 2435 | 9,5070 | +0,3789 | 0,0570 | 6,25% | 90,9% | < Nano-27pc |
| Nano-27pc | 2253 | 9,2727 | +0,1445 | 0,0523 | 6,12% | 90,5% | ★ |
| IQ3_M-imx (stock) | 2095 | 9,5645 | +0,4364 | 0,1372 | 10,22% | 85,6% | < Pico-24pc |
| Pico-24pc | 2024 | 9,5943 | +0,4662 | 0,0970 | 8,21% | 86,5% | ★ |
| Femto-21pc | 1794 | 9,7033 | +0,5751 | 0,1639 | 11,17% | 83,1% | ★ |

Las celdas marcadas con ★ indican dominancia Pareto estricta; las marcadas con `>` indican que el nivel planificado domina al stock. La estrella ⭐ designa Mini-30pc como nivel recomendado según la regla de la escalera mod 3 de Paretrix 3.4.0 (entre los niveles con KLD inferior a 0,045, el que tiene un top-p más cercano al 91,5%).

Rendimiento del borrador MTP lite32K (RTX 4060 8 GB, prefijo de 16.000 tokens, plantilla de chat, KV q8_0, `n_max` 5):

| Objetivo | Módulo MTP | Módulo (MiB) | n_max | Velocidad | Aceleración |
|---|---|---:|---:|---:|---:|
| Quality-36pc | cabeza fusionada (`mtp/`) | 90 | 5 | 97,6 t/s | ×1,60 |
| Quality-36pc | `mtp-lite32K` | 654 | 5 | 121,6 t/s | ×2,03 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.794 MiB (Femto-21pc) y 4.275 MiB (Q8_0) solo para los pesos, más el overhead de KV cache. La model card recomienda KV cache `q5_1` y draft cache `q8_0` para la variante MTP.
- GPU recomendadas: la model card reporta pruebas en una RTX 4060 de 8 GB; los niveles más pequeños (hasta Mini-30pc, 2.482 MiB) caben con holgura en GPU de consumo de 8 GB. Los niveles mayores (Q8_0, Fidelity-48pc) requieren 8 GB o más según el contexto.
- Cabe en GPU de consumo: sí, en la mayoría de niveles (Femto-21pc a Mini-30pc) en tarjetas de 8 GB; Q8_0 y Fidelity-48pc necesitan al menos 8 GB y contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server`, builds b13009+ para el borrador MTP lite32K, b13024 como build de referencia en las pruebas); compatible con el formato GGUF estándar. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: 97,6 t/s con la cabeza MTP fusionada y 121,6 t/s con `mtp-lite32K` en RTX 4060 8 GB con prefijo de 16.000 tokens y `n_max` 5 (aceleración ×1,60 y ×2,03 respectivamente frente al objetivo solo).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. La model card únicamente compara los distintos niveles de cuantización del propio modelo entre sí y frente a cuantizaciones estándar (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx) del mismo modelo base. El modelo base TokenRhythm/NeoHorse-1-4B no incluye en la información proporcionada datos de comparación con alternativas como Llama 3.2 3B, Qwen2.5 3B o Phi-3.5-mini.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo base; al ser un modelo de 4,2B sin documentación de dataset, el riesgo de sesgos y de alucinación es difícil de acotar.
- La model card no documenta el contexto nativo del modelo ni los idiomas soportados; el borrador MTP lite32K se ha probado con 16.000 tokens de prefijo, pero no se garantiza un contexto mayor.
- La capacidad de visión aparece solo como etiqueta del Hub; no hay documentación del pipeline multimodal ni de los formatos de imagen aceptados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base TokenRhythm/NeoHorse-1-4B, ya que la model card no reproduce su licencia.
- El repositorio ocupa 153,1 GB; descargar todos los niveles no es necesario, pero conviene seleccionar un único fichero GGUF.
- La variante MTP no debe ejecutarse simultáneamente con un borrador DFlash o DSpark; la model card lo advierte explícitamente.
- Los builds de llama.cpp anteriores a b13009 no aceptan la cabeza de 32K del borrador `mtp-lite32K`; para esos builds debe usarse la cabeza fusionada `mtp/`.
- Los niveles por debajo de Mini-30pc (Nano-27pc, Pico-24pc, Femto-21pc) degradan notablemente la fidelidad (KLD de 0,0523 a 0,1639) y deben usarse solo cuando el espacio sea crítico.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K); no es posible validar el rendimiento agéntico o de código con datos objetivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/NeoHorse-1-4B-MTP-Paretrix-GGUF
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Regla de la escalera mod 3: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-the-mod-3-ladder
- Benchmarks de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
