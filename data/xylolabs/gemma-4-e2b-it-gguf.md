# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B IT GGUF es una conversión al formato GGUF del modelo google/gemma-4-E2B-it, publicada por Xylolabs para su uso con llama.cpp. El modelo base pertenece a la familia Gemma 4 de Google y está afinado para instrucciones (sufijo IT), con un total de 4.647.450.147 parámetros reales según los pesos en safetensors. Esta versión GGUF omite las torres de visión y audio del modelo original, de modo que el paquete principal es exclusivamente de texto, aunque se ofrecen proyectores multimodales (mmproj) separados para recuperar la entrada visual.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 4 en hardware de consumo mediante cuantización agresiva, con ficheros que van desde 2,33 GB (Q2_K) hasta 4,38 GB (Q6_K). El autor publica una tabla de fidelidad frente a BF16 con métricas de divergencia KL y acuerdo top-1, además de una medición de velocidad en un iPad con chip M4, lo que facilita la selección del fichero según el hardware disponible.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para inglés y coreano. Está pensado para generación de texto conversacional y admite un modo de razonamiento (etiquetas think) que puede desactivarse mediante argumentos de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), conversión GGUF; torres de visión y audio omitidas en los pesos principales |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K según la tabla de hardware del autor (ejemplos con `-c 8192` en la guía de ejecución) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, release b12531 o posterior); incluye fichero imatrix |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it, un transformer de la familia Gemma 4 con 4.647 millones de parámetros totales. Xylolabs realiza únicamente la conversión a GGUF y la cuantización, sin reentrenamiento; por tanto, los detalles de composición del dataset, número de tokens de entrenamiento y fases de alineación (RLHF/DPO) corresponden al modelo original de Google y no se detallan en la información disponible.

La conversión emplea una matriz de importancia (imatrix) para guiar la cuantización, lo que se refleja en los ficheros IQ y en la tabla de fidelidad publicada. Los pesos principales omiten las torres de visión y audio; para entrada multimodal se proporcionan proyectores separados (mmproj) en BF16 (0,987 GB) y Q8_0 (0,557 GB) que se cargan con `llama-mtmd-cli`. La ejecución requiere llama.cpp b12531 o superior y admite `--jinja` para el procesamiento de la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Modo de razonamiento explícito mediante etiquetas think, desactivable con `--chat-template-kwargs '{"enable_thinking":false}'`.
- Entrada multimodal (visión) si se carga el proyector mmproj correspondiente con `llama-mtmd-cli`.
- Soporte de tool calling y function calling a través de la plantilla de chat en llama.cpp (`--jinja`).
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con el fichero Q4_K_M (3,11 GB) se puede ejecutar en una GPU de consumo y mantener diálogos multi-turno con contexto amplio, útil para prototipos sin conexión.
- Despliegue en dispositivos Apple Silicon: la medición del autor en un iPad Air M4 (12 GB) con Q4_K_M reporta 1851,90 tok/s de procesamiento de prompt y 40,59 tok/s de generación, adecuado para asistentes embebidos.
- Análisis de documentos con entrada visual: cargando el mmproj Q8_0 junto al modelo de texto se pueden procesar capturas o páginas escaneadas y generar resúmenes o extracciones.
- Automatización de tareas con tool calling: integrado en `llama-server`, el modelo puede invocar funciones definidas por el desarrollador para consultar APIs o bases de datos en flujos de agentes.
- Generación de texto en coreano e inglés: útil para aplicaciones bilingües de atención al cliente o localización de contenidos en esos dos idiomas.
- Evaluación y experimentación en investigación: la tabla de fidelidad por cuantización (KL y top-1 frente a BF16) permite estudiar el impacto de la cuantización en la calidad de salida con datos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 2,325 GB | 0,110754 | 87,946% | 0,086295 | 91,814% | 0,112531 | 89,471% |
| IQ3_M | 2,373 GB | 0,099355 | 88,196% | 0,076995 | 92,255% | 0,099136 | 90,275% |
| IQ4_XS | 2,983 GB | 0,033687 | 93,103% | 0,024051 | 95,608% | 0,029111 | 94,657% |
| Q4_K_S | 3,044 GB | 0,029542 | 93,706% | 0,019518 | 96,284% | 0,024407 | 95,118% |
| Q4_K_M | 3,107 GB | 0,025646 | 94,147% | 0,016835 | 96,225% | 0,020722 | 95,569% |
| Q5_K_M | 3,356 GB | 0,014401 | 95,515% | 0,011227 | 97,118% | 0,013787 | 96,382% |
| Q6_K | 4,384 GB | 0,008152 | 96,76% | 0,005417 | 98,049% | 0,00721 | 97,422% |

Velocidad medida por el autor:

| Hardware | Runtime | Fichero | Prompt processing | Generación | Contexto |
|---|---|---|---:|---:|---:|
| iPad Air 13" M4, 12 GB | PocketPal 1.24.0 (llama.cpp b12292), Metal | Q4_K_M | 1851,90 tok/s | 40,59 tok/s | 128K |

## Requisitos de hardware

- VRAM estimada: entre 2,33 GB (Q2_K) y 4,38 GB (Q6_K) para los pesos de texto; sumar 0,557 GB (mmproj Q8_0) o 0,987 GB (mmproj BF16) si se usa entrada visual.
- GPU recomendadas según el autor: RTX 4090/3090 (24 GB) con Q6_K y contexto 128K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: sí, cualquier GPU con 4-6 GB libres puede ejecutar Q4_K_M o Q6_K; también en Apple Silicon con memoria unificada (Mac Studio M5 Max/Ultra, DGX Spark).
- Opciones de despliegue: llama.cpp (b12531 o superior), `llama-cli`, `llama-server`, `llama-mtmd-cli` para multimodal, PocketPal en iOS; el tag `endpoints_compatible` sugiere compatibilidad con servicios de inferencia tipo endpoint.
- Latencia y throughput: única medición publicada en iPad Air M4 con Q4_K_M (1851,90 tok/s de prompt y 40,59 tok/s de generación); no hay datos para GPU en la información disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables (otros GGUF de la familia Gemma 4 o de tamaño similar) más allá de las referencias internas del propio autor a "rivals" en BENCHMARKS.md, cuyo contenido no se detalla. Por tanto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 E2B IT GGUF (Xylolabs) | 4.647.450.147 | hasta 128K | Apache 2.0 | Hugging Face, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al derivar del modelo base de Google, hereda los sesgos de sus datos de entrenamiento, no especificados aquí.
- Riesgo de alucinación: inherente a los modelos generativos; no se publican evaluaciones de veracidad en esta ficha.
- Idiomas: solo se declaran inglés y coreano; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto: la tabla de hardware indica 128K, pero la guía de ejecución usa `-c 8192`; conviene validar el comportamiento real a contextos largos.
- Multimodalidad: los pesos principales omiten las torres de visión y audio; sin el mmproj no hay entrada visual, y el audio no se recupera con los ficheros publicados.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el fichero LICENSE y verificarse las condiciones del modelo base de Google.
- Producción: la única medición de velocidad es en un iPad; no hay datos de throughput en GPU, por lo que el dimensionamiento debe hacerse con pruebas propias.
- Cuantizaciones bajas (Q2_K, IQ3_M) muestran una degradación notable (top-1 del 87,9% y 88,2% en WikiText-2), por lo que no se recomiendan para tareas sensibles a la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/LICENSE
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (release b12531): https://github.com/ggml-org/llama.cpp/tree/b12531
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
