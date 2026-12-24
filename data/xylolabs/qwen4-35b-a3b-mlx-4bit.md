# Xylolabs/Qwen4-35B-A3B-MLX-4bit

## Resumen
Qwen4-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo base Qwen/Qwen4-35B-A3B, realizada por Xylolabs para su uso con la libreria MLX de Apple (mlx-lm y oMLX). El modelo original es un MoE (mixture-of-experts) de 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por Qwen, disenado para inferencia eficiente en despliegue local y autoalojado. Su arquitectura combina atencion lineal y atencion dispersa, con ventana de contexto nativa de 1.000.000 de tokens.

La version cuantizada reduce el repo a 35,7 GB e incluye un drafter MTP (multi-token prediction) de 8 bits de 913 MB para decodificacion especulativa en oMLX, lo que mejora el rendimiento en generacion. Segun la model card, el modelo original esta post-entrenado y orientado a tareas agenticas de largo horizonte, con enfasis en flujos de trabajo prolongados y generacion de codigo para entregables visuales (frontend, modelado 3D, desarrollo de juegos).

Esta ficha se centra en el artefacto cuantizado y en los datos disponibles para el modelo base Qwen4-35B-A3B. Muchas especificaciones del base no figuran en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con hibrido de atencion lineal y atencion dispersa, mas n-gram embeddings |
| Parametros totales | 35.000 millones (35B) segun nombre del modelo; no verificado en la model card |
| Parametros activos | 3.000 millones (3B) segun nombre del modelo (MoE, sufijo A3B) |
| Longitud de contexto | Hasta 1.000.000 de tokens en el base, segun la model card; en MLX-4bit se indica 32K, 128K o 256K segun memoria unificada del Mac |
| Tipos de cuantizacion | 4-bit (este repo); el autor publica tambien 3-bit, 6-bit y 8-bit para MLX |
| Idiomas soportados | No disponible (no consta lista de idiomas en la informacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors; incluye `model-mtp.safetensors` (drafter 8-bit, 913 MB) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un MoE de arquitectura Qwen4 que combina capas de atencion lineal con capas de atencion dispersa. Segun la model card, esta combinacion permite inferencia mas rapida en secuencias largas y una huella de cache drasticamente reducida, habilitando una ventana de contexto nativa de 1.000.000 de tokens. Ademas incorpora n-gram embeddings, que mejoran la calidad del modelo sin coste adicional de computo ni de memoria.

El modelo original esta post-entrenado y el repositorio base en Transformers es compatible con vLLM, SGLang y TokenSpeed. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La cuantizacion de Xylolabs convierte los pesos de texto a formato MLX y aplica cuantizacion de 4 bits; el drafter MTP de 8 bits anade 76 tensores `mtp.*` procedentes del checkpoint base.

## Capacidades
- Generacion de texto y conversacion multirrondo (`conversational`).
- Modelo multimodal de tipo image-text-to-text segun el pipeline declarado en el repositorio; el artefacto se describe como cuantizacion de texto, por lo que el soporte de vision debe verificarse en la implementacion concreta.
- Capacidades agenticas de largo horizonte, segun la model card del base.
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de juegos.
- Decodificacion especulativa mediante drafter MTP de 8 bits en oMLX (`mtp_enabled = true`).
- Soporte de tool calling y function calling: no disponible como dato explicito en la informacion proporcionada (la model card menciona herramientas integradas en el servicio Qwen Cloud, no necesariamente en el modelo abierto).
- Idiomas: no disponible.

## Casos de uso
- Asistente de codigo en entorno local en macOS: usar mlx-lm u oMLX sobre un Mac con 64 GB de memoria unificada o mas para mantener conversaciones de desarrollo de hasta 32K-128K tokens, aprovechando el formato MLX y el drafter MTP.
- Desarrollo frontend asistido: el modelo base declara capacidad reforzada en entregables visuales como frontend, 3D y juegos, lo que permite generar componentes y prototipos en un flujo iterativo.
- Agentes de largo horizonte en autoalojamiento: la arquitectura Qwen4 esta disenada para tareas agenticas sostenidas con contexto largo; en el cuantizado, el contexto maximo practico depende de la memoria del Mac (32K con 64 GB, 128K con 128 GB, 256K con 256 GB).
- Procesamiento de documentos largos en local: con 128K o 256K de contexto en Mac Studio, resumir o consultar documentos extensos sin enviar datos a la nube.
- Evaluacion y experimentacion MLX: el repo incluye metricas de divergencia KL y top-1 frente a la referencia BF16, lo que lo hace util para investigar el impacto de la cuantizacion en tareas de investigacion locales.
- Generacion de codigo en pipelines de desarrollo: integracion via `mlx_lm.generate` o servidor `omlx serve` para tareas de autocompletado o generacion de tests en un entorno de desarrollo interno.
- Atencion al cliente o chat multi-turno en dispositivos Apple: despliegue con oMLX Server y memoria gestionada de forma local, sin dependencia de APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en mlx-lm:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

## Requisitos de hardware
- Inferencia en Apple Silicon unicamente (formato MLX): no es compatible con GPU NVIDIA via CUDA.
- Mac con 48 GB de memoria unificada: cabe el archivo de 35,7 GB, pero es necesario elevar el limite de memoria de la GPU en macOS.
- Mac con 64 GB: 32K de contexto.
- Mac Studio M5 Max de 128 GB: 128K de contexto.
- Mac Studio M5 Ultra de 256 GB: 256K de contexto.
- Opciones de despliegue: `mlx-lm` (requiere mlx >= 0.32.5 y el soporte de Qwen4 de la PR #2140) y oMLX >= 0.8.6rc1 con el drafter MTP activado. No aplica vLLM, llama.cpp, Ollama ni TGI para este artefacto MLX concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El modelo base en formato Transformers si puede servirse con vLLM, SGLang y TokenSpeed, segun la model card; el requisito de VRAM para ese formato no esta disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de modelos comparables de la misma categoria en la informacion proporcionada. La comparacion posible dentro del mismo repositorio es entre cuantizaciones del propio modelo:

| Version | Tamano | Licencia | Despliegue |
|---|---:|---|---|
| MLX-8bit | 60,26 GB | Apache 2.0 | MLX / oMLX |
| MLX-6bit | 47,09 GB | Apache 2.0 | MLX / oMLX |
| MLX-4bit (este) | 35,73 GB | Apache 2.0 | MLX / oMLX |
| MLX-3bit | 28,67 GB | Apache 2.0 | MLX / oMLX |
| Qwen4-35B-A3B base (Transformers) | no disponible | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al ser un modelo post-entrenado conviene auditar sesgos antes de uso en produccion.
- La cuantizacion 4-bit introduce degradacion medible: top-1 del 90,36% en WikiText-2 frente al 93,37% de la version 8-bit, y una divergencia KL mayor (0,053613 frente a 0,026875). En tareas sensibles, considerar 6 u 8 bits.
- El repo es una cuantizacion de solo texto aunque el pipeline declarado sea image-text-to-text: la model card indica explicitamente "Text-only MLX 4-bit quantization", por lo que las capacidades de vision del modelo base no estan garantizadas en este artefacto.
- Requiere elevar el limite de memoria de la GPU en macOS para usar el archivo en equipos de 48 GB; sin ese ajuste, la carga puede fallar.
- Compatibilidad frágil: necesita mlx >= 0.32.5 y una version de mlx-lm con la PR #2140, o oMLX >= 0.8.6rc1. Otras versiones no estan soportadas.
- El modelo base esta orientado a contexto nativo de hasta 1.000.000 de tokens, pero en la version 4-bit el contexto practico se limita segun la memoria unificada (32K a 256K segun configuración).
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones de atribucion y avisos correspondientes.
- Riesgo de alucinacion: no cuantificado en la informacion; como en todo LLM, aplicar verificacion en produccion.
- No apto para entornos con GPU NVIDIA: el formato MLX solo corre en Apple Silicon.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de soporte Qwen4 en mlx-lm (#2140): https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Pagina de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/blob/main/accuracy-by-size.csv
