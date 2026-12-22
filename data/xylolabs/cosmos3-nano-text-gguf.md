# Xylolabs/Cosmos3-Nano-Text-GGUF

## Resumen

Cosmos3-Nano-Text-GGUF es una colección de cuantizaciones en formato GGUF del modelo de texto extraído de nvidia/Cosmos3-Nano, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El trabajo de Xylolabs consiste en aislar la torre de texto del modelo multimodal original de NVIDIA (que parte de Qwen3-VL-8B), convertirla a GGUF y cuantizarla con calibración imatrix, ofreciendo versiones desde Q8_0 (8,71 GB) hasta IQ4_XS (4,56 GB) con métricas de fidelidad frente a BF16.

El modelo cuenta con 8.190.735.360 parámetros y está orientado a generación de texto conversacional en inglés y coreano. Su relevancia práctica reside en que permite ejecutar en hardware de consumo (GPU de 16 GB o más, o Apple Silicon) un modelo de 8B con contexto de hasta 64K tokens, manteniendo una alta fidelidad respecto al original en BF16 (97,84 % de coincidencia top-1 con Q8_0).

La licencia es OpenMDW-1.1, con la Apache License 2.0 de Qwen incluida en el repositorio por la procedencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto extraída de Qwen3-VL-8B, según la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64K tokens en Q8_0 según la model card; ejemplo de ejecución con `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS (cuantización con imatrix) |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | OpenMDW-1.1 (incluye Apache License 2.0 de Qwen en `APACHE_LICENSE`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de Qwen3-VL-8B: Xylolabs extrajo la torre de texto, la convirtió a GGUF y la cuantizó. No se proporcionan detalles sobre la arquitectura interna del modelo base de NVIDIA (número de capas, dimensiones, mecanismos de atención) ni sobre el proceso de entrenamiento de Cosmos3-Nano (tokens de entrenamiento, composición del dataset, RLHF/DPO). Para esos datos, la model card remite al informe técnico de Cosmos 3 y a la model card original de nvidia/Cosmos3-Nano.

La aportación técnica de esta publicación es la cuantización con imatrix y la evaluación de fidelidad frente a BF16 en texto en inglés y coreano, medida con divergencia KL y coincidencia top-1:

| Cuantizacion | Tamano | KL media vs BF16 | Coincidencia top-1 vs BF16 |
|---|---|---|---|
| Xylolabs Q8_0 | 8,71 GB | 0,0013 | 97,84 % |
| Xylolabs Q6_K | 6,73 GB | 0,0044 | 96,10 % |
| Xylolabs Q5_K_M | 5,85 GB | 0,0090 | 94,79 % |
| Xylolabs IQ4_XS | 4,56 GB | 0,0222 | 92,26 % |

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Razonamiento y generación de texto general en inglés y coreano.
- Compatible con plantillas de chat mediante `--jinja` en llama.cpp.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de contexto largo: hasta 64K tokens en Q8_0 según la model card.
- Capacidades de visión, audio, tool calling o modo de razonamiento extendido: no disponible en la información proporcionada (esta publicación contiene únicamente la torre de texto).

## Casos de uso

- Asistente conversacional local en inglés o coreano: con Q8_0 (8,71 GB) se puede desplegar en una GPU de 16 GB o en un Mac con Apple Silicon y gestionar conversaciones multi-turno con hasta 64K tokens de contexto.
- Procesamiento de documentos largos en local: el contexto de 64K permite resumir o extraer información de contratos, informes o artículos sin dividirlos en fragmentos, manteniendo los datos en la máquina.
- Servidor de inferencia ligero con `llama-server`: los mismos flags de `llama-cli` permiten exponer una API compatible con endpoints en CUDA, Metal o CPU, adecuada para prototipos y entornos sin acceso a la nube.
- Aplicaciones de escritorio o embebidas sin GPU dedicada: las variantes IQ4_XS (4,56 GB) y Q5_K_M (5,85 GB) permiten ejecutar el modelo en CPU con llama.cpp, con pérdidas de fidelidad acotadas (92,26 % y 94,79 % de coincidencia top-1 respectivamente).
- Atención al cliente o chat en coreano: es uno de los pocos modelos de 8B con soporte declarado de coreano, útil para despliegues bilingües inglés-coreano en local.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye métricas KL y top-1 frente a BF16, lo que facilita elegir el equilibrio tamaño-fidelidad en pipelines de investigación.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento disponibles son las métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | KL media vs BF16 | Coincidencia top-1 vs BF16 |
|---|---|---|---|
| Xylolabs Q8_0 | 8,71 GB | 0,0013 | 97,84 % |
| Xylolabs Q6_K | 6,73 GB | 0,0044 | 96,10 % |
| Xylolabs Q5_K_M | 5,85 GB | 0,0090 | 94,79 % |
| Xylolabs IQ4_XS | 4,56 GB | 0,0222 | 92,26 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,56 GB (IQ4_XS) y 8,71 GB (Q8_0) de pesos, más la memoria para la caché KV según el contexto.
- Según la model card, cabe en GPU de 16 GB o más y en Apple Silicon Macs con hasta 64K de contexto usando Q8_0 (8,7 GB).
- GPU recomendadas: no se especifican modelos concretos; la model card indica ejecución en CUDA, Metal o CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la información disponible. Como referencia estructural, el propio repositorio indica que el modelo parte de Qwen3-VL-8B, por lo que las cuantizaciones GGUF de la torre de texto de Qwen3-VL-8B serían el punto de comparación natural, pero no hay métricas publicadas en esta ficha para establecer la comparación.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-GGUF | 8.190.735.360 | Hasta 64K (Q8_0) | OpenMDW-1.1 | GGUF | Solo fidelidad de cuantización vs BF16 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se ha publicado la torre de texto del modelo base: las capacidades multimodales de nvidia/Cosmos3-Nano (si las tiene) no están presentes en esta publicación.
- Idiomas limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad o tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial; el repositorio incluye además la Apache License 2.0 de Qwen por la procedencia del modelo. No se detallan restricciones adicionales en la información proporcionada.
- Requiere una versión concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) para funcionar correctamente.
- Las cuantizaciones de menor tamaño (IQ4_XS, Q5_K_M) introducen pérdidas medibles de fidelidad (92,26 % y 94,79 % de coincidencia top-1 frente a BF16), que pueden afectar a tareas sensibles a la precisión.
- El contexto máximo de 64K está declarado para Q8_0; no se especifica el contexto máximo para las demás cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/cosmos3-nano-text-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: ./BENCHMARKS.md (relativo al repositorio de Hugging Face)
