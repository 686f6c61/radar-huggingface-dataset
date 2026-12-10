# Xylolabs/Qwen3.6-35B-A3B-Strata

## Resumen

Qwen3.6-35B-A3B-Strata es una distribución cuantizada del modelo multimodal Qwen3.6-35B-A3B desarrollado por el equipo Qwen de Alibaba. La publica Xylolabs, un proyecto independiente que aplica su propio formato de compresión propietario denominado Strata (versión `.strata` v1.2) sobre el checkpoint original. El resultado es un conjunto de pesos que reduce drásticamente el espacio en disco y la VRAM necesaria para inferencia, manteniendo una fidelidad medible frente al modelo en BF16.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con capacidad de entrada imagen-texto (pipeline `image-text-to-text`). La cuantización Strata ofrece tres niveles —Compact, Balanced y Ultra— que ocupan entre 11,49 GB y 28,08 GB, además de dos sidecars opcionales: un drafter MTP para decodificación especulativa y una torre de visión sin pérdida en BF16.

Su relevancia radica en que permite ejecutar un modelo multimodal de 35B en GPUs de consumo (12-16 GB para el tier Compact) o en una sola GPU de 24 GB para el tier Balanced, con pérdidas de calidad cuantificadas en términos de KL y top-1 frente al BF16. La licencia Apache 2.0 facilita su uso comercial, aunque el runtime necesario es un fork parcheado de Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (imagen-texto), modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata `.strata` v1.2 en tres tiers: Compact (menos de 4,5 bits por peso, S8_K/S6_K trunk, expertos 1-5 bits), Balanced (S8_K trunk, expertos 3-8 bits), Ultra (S8_K trunk, expertos 4-8 bits); MTP en S4_K; torre de visión en BF16 sin pérdida |
| Idiomas soportados | no disponible (la model card cita pruebas en coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (formato propietario, requiere runtime `strata-q4-lite` parcheado); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 35B parámetros totales con unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Incluye una torre de visión para entrada de imágenes (pipeline image-text-to-text) y un módulo MTP (Multi-Token Prediction) que actúa como drafter para decodificación especulativa. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no están recogidos en la información proporcionada.

La innovación de esta distribución es el proceso de cuantización Strata, que combina rotación FWHT-128, Block-OBS con Hessiano completo, SmoothQuant por experto con escalas `S_xd` en FP16 y asignación global de slabs mediante un problema de mochila múltiple (MCKP) con multiplicadores de Lagrange. Cada experto enrutado recibe una asignación asimétrica de codec `(gate_up, down)` entre 1 y 8 bits. El trunk (capas lineales densas, embeddings y LM head) se cuantiza en S8_K o S6_K, mientras que normas, router y `conv1d` permanecen en BF16/FP32. La torre de visión se mantiene en BF16 sin pérdida y el drafter MTP usa trunk BF16/FP32 con expertos S4_K.

## Capacidades

- Generación de texto y razonamiento multi-turno, con modo de razonamiento (thinking) activable, según las pruebas citadas con preguntas de razonamiento y thinking on/off.
- Comprensión de imágenes: la torre de visión BF16 permite entrada image-text-to-text (probada con un prompt de imagen a través de `Vision.strata`).
- Generación de código: la model card menciona chunks de evaluación de código entre los textos de held-out.
- Capacidades multilingües: se citan pruebas en coreano además de inglés; el listado completo de idiomas no está disponible.
- Decodificación especulativa mediante el drafter MTP, con salida idéntica a la decodificación greedy simple según las mediciones del autor.
- Servido como API mediante el flag `--serve` del runtime `strata-q4-lite`, con ambos sidecars cargados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: el tier Compact (11,49 GB) permite ejecutar un MoE multimodal de 35B en GPUs con 12-16 GB de VRAM, útil para prototipado local y demos sin infraestructura de centro de datos.
- Inferencia en una sola GPU de 24 GB: el tier Balanced (22,63 GB) ofrece un KL medio de 0,011363 y top-1 del 95,06% en WikiText-2, adecuado para entornos de producción con una RTX 4090 o L4.
- Servicio de API multimodal: con `--serve` y los sidecars MTP y Vision cargados, se puede exponer un endpoint image-text-to-text para aplicaciones de análisis de imágenes con descripción textual.
- Aceleración de latencia con decodificación especulativa: el drafter MTP (0,33 GB) permite generar varios tokens por paso manteniendo la misma salida que la decodificación greedy, útil en aplicaciones interactivas donde la latencia importa.
- Evaluación de calidad de cuantización: los tres tiers permiten a un equipo medir el compromiso entre VRAM y fidelidad (KL de 0,159 en Compact frente a 0,0058 en Ultra) antes de fijar un despliegue.
- Procesamiento de documentos con imágenes: la torre de visión sin pérdida en BF16 permite tareas de extracción de información de capturas, formularios o gráficos combinadas con generación de texto.
- Investigación en compresión de modelos: el formato Strata y sus métricas publicadas (KL, top-1 por dominio) sirven como referencia para estudiar técnicas de cuantización post-entrenamiento en MoE.

## Benchmarks y rendimiento

Mediciones del autor dentro de `strata-q4-lite` (`--kv fp16`) frente a log-probabilidades exactas en PyTorch BF16 del mismo checkpoint, sobre 64 chunks de 512 tokens (WikiText-2 32, chat 16, held-out 16):

| Tier | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Aciertos en 40 respuestas |
|---|---:|---:|---|---|---|---:|
| Compact | 11,49 GB | 0,159488 | 0,197386 / 82,01% | 0,144731 / 83,84% | 0,136346 / 81,14% | 39/40 |
| Balanced | 22,63 GB | 0,011363 | 0,012759 / 95,06% | 0,013395 / 95,96% | 0,007934 / 95,06% | 39/40 |
| Ultra | 28,08 GB | 0,005813 | 0,006714 / 96,28% | 0,005688 / 96,60% | 0,005036 / 96,17% | 39/40 |
| BF16 (referencia) | no disponible | 0 | no disponible | no disponible | no disponible | 39/40 |

Las 40 respuestas corresponden a 33 preguntas cortas con thinking off y 7 preguntas de razonamiento con thinking on, comparadas ítem por ítem con el modelo BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12-16 GB para Compact, 24 GB para Balanced, 32 GB o más para Ultra, según la tabla del autor.
- GPU recomendadas: el build de referencia usa `Q4LITE_CUDA_ARCH=90` (Hopper), con mediciones realizadas en una NVIDIA H200. Para el tier Balanced encaja una RTX 4090 (24 GB); para Compact, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: sí, Compact en 12-16 GB y Balanced en 24 GB.
- Opciones de despliegue: exclusivamente el runtime `strata-q4-lite` del repositorio Strata (`Niko1221/Strata`), aplicando el parche `runtime/Strata-qwen35.patch` sobre el commit `f73230dbdb1834a02c9aca7eb00b7eb1f5c150a0` y compilando con CMake. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan safetensors o GGUF.
- Latencia y throughput: no disponibles de forma numérica; el autor confirma que la decodificación especulativa con MTP produce salida idéntica a la greedy simple, pero no publica cifras de tokens por segundo.
- Nota: el autor indica que el formato no se ha verificado en Apple Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | safetensors (Transformers, vLLM, SGLang) | Apache 2.0 | Hugging Face oficial |
| Qwen3.6-35B-A3B-Strata Compact | 35B totales, 3B activos | no disponible | `.strata` (11,49 GB) | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen3.6-35B-A3B-Strata Balanced | 35B totales, 3B activos | no disponible | `.strata` (22,63 GB) | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen3.6-35B-A3B-Strata Ultra | 35B totales, 3B activos | no disponible | `.strata` (28,08 GB) | Apache 2.0 | Hugging Face (Xylolabs) |

La comparación principal es contra el propio modelo base: Strata reduce el tamaño de 63,4 GB del repo original a 11,49-28,08 GB por tier, a cambio de requerir un runtime no estándar. No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría (por ejemplo, otros MoE multimodales de 30-40B); no disponible.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los pesos solo cargan con `strata-q4-lite` parcheado; no funcionan con Transformers, vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el soporte comunitario.
- El parche está fijado a un commit concreto de Strata (`f73230db...`); actualizaciones del runtime pueden romper la compatibilidad.
- El tier Compact opera por debajo de 4,5 bits por peso y su top-1 en WikiText-2 cae al 82,01%, con KL medio de 0,159; no es adecuado para tareas que exijan alta fidelidad.
- El autor no ha verificado el formato en Apple Metal; solo hay mediciones en NVIDIA H200 con CUDA.
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas en esta distribución.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas: el listado oficial no está disponible; las pruebas citadas cubren inglés y coreano, por lo que el comportamiento en castellano no está verificado.
- Longitud de contexto: no disponible en la model card.
- Licencia Apache 2.0 en los pesos, pero el runtime Strata es MIT con su propio aviso en `NOTICE`; conviene revisar ambos para uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validación independiente de las métricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime Strata: https://github.com/Niko1221/Strata
- Repositorio del proceso de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Parche de runtime: `runtime/Strata-qwen35.patch` dentro del repositorio de Hugging Face
