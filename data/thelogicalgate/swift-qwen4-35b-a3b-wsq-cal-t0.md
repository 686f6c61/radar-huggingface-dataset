# thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T0

## Resumen

Swift-Qwen4-35B-A3B-WSQ-Cal-T0 es una cuantización calibrada del modelo multimodal ukisai/Swift-Qwen4-35B-A3B, una variante de Qwen4 con arquitectura MoE (35B parámetros totales, 3B activos) y capacidad de visión, publicada por el usuario thelogicalgate. El modelo original lo desarrolla UkisAI como una versión "más rápida y con razonamiento más corto" del Qwen4-35B-A3B, e incorpora un codificador visual Qwen3-VL en BF16 y una cabeza MTP (multi-token prediction) para decodificación especulativa.

Esta ficha concreta aplica la técnica propietaria WSQ-Cal en su nivel T0, el más agresivo de la familia: comprime los 120 bancos de expertos MoE enrutados a 2,15 bits mientras mantiene en 8 bits (g64) el tronco denso, atención, GDN, expertos compartidos, lm_head y la cabeza MTP, y en BF16 la visión, embeddings, routers y normas. El resultado es un paquete de 27,4 GB que ocupa unos 15,4-15,5 GiB de RAM activa a 64K de contexto, pensado para ejecutarse en Macs con Apple Silicon mediante MLX-Serve.

La relevancia de este modelo radica en hacer viable un MoE multimodal de 35B en hardware de consumo Apple, a costa de una pérdida de calidad medida (KL medio de 0,179 frente a la referencia de 8 bits en 9.216 tokens retenidos). Requiere instalar un plugin nativo cerrado (wsq.dylib) para poder decodificar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE + vision encoder Qwen3-VL ViT) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 64K (contexto de referencia para las cifras de RAM) |
| Tipos de cuantizacion | WSQ-Cal T0: MoE enrutado a 2,15 bits, tronco denso/atención/MTP a 8 bits g64, visión/embeddings/routers/normas en BF16, ngram_table a 4 bits g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX), requiere plugin wsq.dylib |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, al que se añade un codificador visual Qwen3-VL ViT en BF16 y una cabeza MTP nativa de predicción multi-token para decodificación especulativa. La cuantización WSQ-Cal se aplica con calibración de activaciones específica del modelo sobre ukisai/Swift-Qwen4-35B-A3B, manteniendo las capas sensibles (atención densa, GDN, expertos compartidos, lm_head, MTP) en 8 bits g64 y comprimiendo los 120 bancos de expertos enrutados a 2,15 bits. El paquete resultante ocupa 27,4 GB: 13,8 GB de tronco LM, 0,89 GB de visión BF16 y 12,8 GB de tabla n-gram de 4 bits.

La innovación principal es el esquema WSQ-Cal, que mantiene compatibilidad total con el plugin wsq.dylib (sin cambios de formato ni sobrecarga en tiempo de ejecución) y ofrece tres niveles de compresión (T0, T1, T2). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento más corto que el Qwen4-35B-A3B original (variante "Swift").
- Generación de código, verificado en generación de código Python a 265,5 tok/s.
- Capacidades multimodales de imagen a texto: OCR de imágenes verificado sin errores.
- Recuperación en contexto largo (needle retrieval) verificado a 64K.
- Salida JSON estricta verificada.
- Decodificación especulativa mediante cabeza MTP nativa en 8 bits.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local para Mac: el modelo genera código Python a 265,5 tok/s y cabe en unos 15,5 GiB de RAM activa, lo que permite integrarlo en flujos de trabajo de desarrollo sobre Apple Silicon sin GPU dedicada.
- Procesamiento de documentos con OCR: la inclusión del codificador visual Qwen3-VL en BF16 permite extraer texto de imágenes y digitalizar documentos, con la opción de desactivar la visión con --no-vision en equipos con poca memoria.
- Análisis de repositorios y contexto largo: con 64K de contexto y recuperación de aguja verificada, es adecuado para responder preguntas sobre bases de código o documentación extensas.
- Generación de salidas estructuradas: la verificación de JSON estricto lo hace apto para pipelines que alimentan APIs o bases de datos con respuestas parseables.
- Prototipado de agentes multimodales en local: la combinación de visión, contexto largo y razonamiento permite construir asistentes que interpretan capturas de pantalla o diagramas sin enviar datos a la nube.
- Investigación y experimentación con cuantización extrema: sirve para estudiar el equilibrio entre compresión (2,15 bits en MoE) y calidad (KL 0,179) en entornos MLX, comparando con los niveles T1 y T2 del mismo autor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio en 40 capas retenidas (vs 8 bits) | 0,17933 |
| Tokens evaluados | 9.216 (prosa, código, STEM) |
| Perplejidad prosa (KL) | 9,245 (0,3171) |
| Perplejidad código (KL) | 2,157 (0,0492) |
| Perplejidad STEM (KL) | 3,463 (0,1717) |
| Throughput generación de código | 265,5 tok/s (MLX-Serve v26.12.4 + wsq.dylib v1.0.3) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM activa estimada: 15,4-15,5 GiB a 64K de contexto para el LM, más 0,83 GiB adicionales si se activa la visión.
- La tabla n-gram de 4 bits (11,9 GiB) se mapea desde CPU bajo demanda y no consume VRAM de GPU salvo que se active --ple-gpu.
- Hardware objetivo: Macs con Apple Silicon (M1 a M5 según el plugin MSL 3.0+); no está pensado para GPUs NVIDIA.
- Despliegue: exclusivamente mediante MLX-Serve v26.12.4 o v26.12.2 con el plugin wsq.dylib v1.0.3 instalado; sin el plugin no se pueden decodificar los bancos de expertos WSQ.
- Throughput medido: 265,5 tok/s en generación de código Python.
- No cabe en GPUs de consumo convencionales por el formato MLX y la dependencia del plugin nativo.

## Comparativa con modelos similares

| Modelo | MoE | Tronco efectivo | Disco | RAM activa @ 64K | KL retenido |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-WSQ-Cal-T2 | 3,15 bits | 4,05 bpw | 31,5 GB | ~19,5 GiB | 0,067 |
| Swift-Qwen4-35B-A3B-WSQ-Cal-T1 | 2,65 bits | 3,59 bpw | 29,5 GB | ~17,4-18,7 GiB | 0,110 |
| Swift-Qwen4-35B-A3B-WSQ-Cal-T0 (este) | 2,15 bits | 3,13 bpw | 27,4 GB | ~15,4-15,5 GiB | 0,179 |

Los tres niveles comparten licencia Apache-2.0 y el mismo plugin, diferenciándose en el equilibrio entre tamaño, RAM y fidelidad. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización T0 es la más agresiva de la familia y presenta la mayor degradación de calidad (KL 0,179 frente a 0,067 de T2), especialmente en prosa (perplejidad 9,245).
- Requiere un plugin nativo cerrado y precompilado (wsq.dylib) que se ejecuta en proceso con mlx-serve bajo los permisos del usuario; el propio autor advierte de instalarlo bajo responsabilidad propia y recomienda verificar el SHA-256.
- Dependencia estricta de la versión de MLX-Serve (v26.12.4 o v26.12.2) y del plugin correspondiente; sin coincidencia exacta no se decodifican los pesos.
- Exclusivo para Apple Silicon; no hay soporte para CUDA, ROCm ni otros backends.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos conocidos.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia de un binario cerrado puede condicionar la auditoría y el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T0
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante T1: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T1
- Variante T2: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T2
- Variante sin calibración (WSQ-T0): https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v1.0.3 para MLX-Serve 26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v1.0.3 para MLX-Serve 26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve (proyecto base): https://github.com/ddalcu/mlx-serve
- Informe VirusTotal de wsq.dylib v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
