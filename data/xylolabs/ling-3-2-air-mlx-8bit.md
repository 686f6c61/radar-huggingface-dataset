# Xylolabs/Ling-3.2-air-MLX-8bit

## Resumen

Ling-3.2-air-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo inclusionAI/Ling-3.2-air, realizada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon (y tambien en backend CUDA sobre GPU NVIDIA). Se trata de una conversion de pesos de tipo texto, sin cambios en la arquitectura del modelo base, que pesa 134,287 GB en disco (8,42 bits por parametro) y se distribuye bajo licencia MIT.

El modelo base, Ling-3.2-air, es un MoE hibrido de 124.000 millones de parametros totales con 5.500 millones activos, desarrollado por inclusionAI (Alipay/Ant Group), con 35 capas KDA (kernelized/linear attention) y 7 capas Gated MLA en proporcion 5:1, 512 expertos enrutados y 1 compartido, y ventana de contexto no publicada en la informacion disponible. Su relevancia radica en el salto de rendimiento en automatizacion de flujos de trabajo y razonamiento sobre documentos profesionales frente al modelo anterior.

Esta ficha se centra en la variante MLX 8-bit de Xylolabs, orientada a usuarios que necesitan ejecutar el modelo base con una fidelidad numerica cercana a BF16 (KL media de 0,013633 frente a BF16 en WikiText-2, chat y texto reservado) y con decodificacion especulativa opcional via cabecera MTP incluida. El repositorio tiene 267 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, proporcion 5:1; 2 capas densas) |
| Parametros totales | 124B (modelo base); la variante MLX 8-bit ocupa 134,287 GB en disco |
| Parametros activos | 5,5B (8 expertos enrutados de 512, mas 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (8,42 bpw); Xylolabs ofrece tambien 3-bit, 4-bit y 6-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` de 3,29 GB para decodificacion especulativa |
| Head size | no disponible |
| Cabezas de atencion | 32 |
| Hidden size | 2560 |
| Tamanos intermedios | 768 (experto), 6144 (capa densa) |
| Vocabulario | 157.184 tokens |
| Libreria | mlx (requiere `mlx-lm` >= 0.32.2) |
| Modelo base | inclusionAI/Ling-3.2-air (commit `d2c0f18ceafe`) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air emplea una arquitectura MoE hibrida: 35 capas con KDA (kernelized linear attention, atencion lineal) y 7 capas Gated MLA (multi-head latent attention con compuerta), intercaladas en proporcion 5:1, ademas de 2 capas densas. Cada capa MoE dispone de 512 expertos enrutados y 1 experto compartido, de los que se activan 8 por token, con un tamano de experto de 768 y hidden size de 2560. El vocabulario es de 157.184 tokens.

Los detalles concretos del entrenamiento (numero de tokens, composicion del dataset, fases de SFT/RLHF/DPO) no se especifican en la informacion proporcionada. La model card del modelo base menciona que comparte arquitectura multimodal nativa con Ling-3.0-flash-VL, si bien esta conversion MLX es solo de texto. Una innovacion tecnica relevante de la adaptacion de Xylolabs es la inclusion de la cabecera MTP (Multi-Token Prediction) de la capa 42 en `model-mtp.safetensors` (3,29 GB), que habilita decodificacion especulativa (Lightning MTP) en oMLX. Ademas, el codigo personalizado `bailing_moe_v3_clamped.py` aplica clamps SwiGLU en las capas 34 a 41, por lo que es necesario cargar con `--trust-remote-code`.

## Capacidades

- Generacion de texto conversacional en modo text-generation (pipeline declarado).
- Razonamiento sobre documentos profesionales y datos cuantitativos (el modelo base reporta 61% en AutomationBench-AA y 87,7% de tasa de paso de criterios en Harvey LAB-AA v1.1).
- Automatizacion de flujos de trabajo y tareas agente en terminal (27% de tasa de paso en Terminal-Bench 4.0 para el modelo base).
- Razonamiento multi-paso y seguimiento de instrucciones complejas (23 puntos en Artificial Analysis Intelligence Index v5.0.1).
- Decodificacion especulativa mediante cabecera MTP incluida en el repositorio (a traves de oMLX).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades multilingues: no disponible (campo de idiomas vacio en la model card).
- Vision: el modelo base es nativo multimodal, pero esta conversion MLX 8bit es explicitamente "text-only" (solo texto).
- Modo thinking: no disponible.

## Casos de uso

- Analisis de documentos legales y financieros: el modelo base destaca en razonamiento sobre documentos profesionales (Harvey LAB-AA v1.1), por lo que puede usarse para extraer y contrastar clausulas, validar criterios y resumir expedientes extensos. La variante 8-bit mantiene una fidelidad de 96,11% de top-1 en WikiText-2 frente a BF16, adecuada para entornos de analisis con requisitos de precision.
- Automatizacion de procesos administrativos: con un rendimiento de 61% en AutomationBench-AA del modelo base, puede orquestar tareas estructuradas de back-office (formularios, extraccion de campos, validaciones) dentro de un pipeline MLX.
- Asistentes conversacionales en local sobre Apple Silicon: el formato MLX y el peso de 134 GB permiten desplegar un MoE de 124B/5,5B activos en estaciones Mac Studio de gran memoria unificada, manteniendo conversaciones en local sin salida a la nube.
- Agentes de terminal y automatizacion de infraestructura: el modelo base obtiene 27% en Terminal-Bench 4.0 y la cabecera MTP acelera la generacion, lo que lo hace apto para agentes que ejecutan comandos y corrigen errores en bucle.
- Evaluacion y comparacion de cuantizaciones: los valores KL y top-1 publicados frente a BF16 (0,013633 de KL media y 96,11% de top-1) permiten usar esta variante como referencia de calidad en experimentos de cuantizacion.
- Generacion asistida con decodificacion especulativa en produccion: el archivo `model-mtp.safetensors` puede integrarse en oMLX para acelerar la latencia de generacion manteniendo la precision del 8-bit.
- Prototipado rapido con `mlx-lm`: la carga directa con `mlx_lm.generate --model Xylolabs/Ling-3.2-air-MLX-8bit` facilita evaluaciones internas sin infraestructura dedicada.

## Benchmarks y rendimiento

La ficha del repositorio publica metricas de fidelidad de cuantizacion frente a BF16, medidas en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm 0.32.3.dev27+g7b35ab571`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **Xylolabs MLX 8-bit** | 134,287 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 | 40/40 |
| Xylolabs MLX 6-bit | 104,717 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 | 40/40 |
| Xylolabs MLX 4-bit | 74,518 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 | 40/40 |
| Xylolabs MLX 3-bit | 59,418 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 | 40/40 |

El modelo base (Ling-3.2-air) reporta los siguientes resultados en la model card: 61% en AutomationBench-AA (frente a 15,7% del modelo anterior), 16% de tasa all-pass en GDP.pdf (frente a 8,4%), Elo de 1340 en AA-Briefcase v1.1 (frente a 987), 27% de tasa de paso en Terminal-Bench 4.0 (frente a 0%) y 23 en Artificial Analysis Intelligence Index v5.0.1. En Harvey LAB-AA v1.1: 87,7% de tasa de paso de criterios y 8,3% de all-pass antes de la comprobacion de alucinacion de material, reducida a 0,8% despues.

No se publican MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el peso de 134,287 GB exige al menos ~134 GB de memoria unificada o VRAM en 8-bit. No cabe en ninguna GPU de consumo (RTX 4090 con 24 GB), ni en A100 80 GB, ni en H100 80 GB en una sola tarjeta; se requiere configuracion multi-GPU o una Mac con memoria unificada >= 160 GB (por ejemplo Mac Studio 192 GB o Mac Pro).
- Si priorizas hardware mas ligero, las cuantizaciones 4-bit (74,518 GB) y 3-bit (59,418 GB) de Xylolabs reducen los requisitos, pero con perdida de fidelidad (Mean KL 0,041219 y 0,102960 respectivamente).
- Backend MLX: ejecucion nativa en Apple Silicon (memoria unificada) y via backend CUDA de MLX en NVIDIA (la medicion del autor usa H200).
- Modelo base alternativo: para servidores x86 con GPU NVIDIA, la model card del base recomienda SGLang (`docker pull lmsysorg/sglang:dev-Ling-3.0-flash-VL`), con soporte MTP y optimizaciones de decode en Hopper.
- La ficha no publica estimaciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.2-air-MLX-8bit | 124B (peso 134,287 GB) | 5,5B | no disponible | MIT | MLX safetensors 8-bit | HF (Xylolabs) |
| Ling-3.2-air (base) | 124B | 5,5B | no disponible | MIT | safetensors | HF (inclusionAI), ModelScope |
| Ling-3.2-air-MLX-4bit | 124B (peso 74,518 GB) | 5,5B | no disponible | MIT | MLX safetensors 4-bit | HF (Xylolabs) |
| Ling-3.2-air-MLX-3bit | 124B (peso 59,418 GB) | 5,5B | no disponible | MIT | MLX safetensors 3-bit | HF (Xylolabs) |

No se han identificado en la informacion disponible modelos comparables de la misma categoria y tamano con datos de rendimiento citados.

## Limitaciones y advertencias

- El modelo base presenta un riesgo de alucinacion de material relevante en el dominio legal: la tasa all-pass de Harvey LAB-AA v1.1 cae del 8,3% al 0,8% tras la comprobacion de alucinacion de material.
- Esta conversion es solo de texto: no conserva las capacidades multimodales (vision) del modelo base.
- La carga requiere `--trust-remote-code` y `mlx-lm` >= 0.32.2 para aplicar correctamente el codigo `bailing_moe_v3_clamped.py`; omitirlo puede degradar los resultados.
- La longitud de contexto del modelo no esta publicada en la informacion disponible, por lo que no se puede garantizar su comportamiento en contextos largos sin verificacion.
- Los idiomas soportados no se especifican en la model card; la cobertura linguistica es, por tanto, un dato sin confirmar.
- Licencia MIT: permisiva para uso comercial, sin restricciones conocidas mas alla de mantener el aviso de licencia y el NOTICE del repositorio.
- El peso de 134,287 GB impide su despliegue en una unica GPU de 80 GB; es imprescindible planificar memoria unificada o sharding multi-GPU.
- Los datos de fidelidad de cuantizacion se midieron con `mlx` 0.32.5 y `mlx-lm` 0.32.3.dev; pequenas diferencias de version pueden alterar la calidad.
- El repositorio tiene muy poca traccion (267 descargas, 0 likes) y no hay garantias de mantenimiento continuo por parte del autor de la conversion.

## Enlaces

- Hugging Face (variante MLX 8-bit): https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Modelo relacionado multimodal: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- oMLX (decodificacion especulativa Lightning MTP): https://github.com/jundot/omlx
- Imagen SGLang recomendada para el modelo base: `lmsysorg/sglang:dev-Ling-3.0-flash-VL`
