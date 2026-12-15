# QUASAR-QAT/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la colección de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por QUASAR-QAT mediante entrenamiento consciente de cuantización (QAT, quantization-aware training). El modelo base es un Mixture-of-Experts (MoE) multimodal de Qwen, con 56.376.690.560 parámetros totales según los metadatos del Hub (la nomenclatura "35B-A3B" indica aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, aunque los metadatos del repositorio registran 56,38 mil millones de pesos completos). El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto.

La publicación incluye 12 cuantizaciones que abarcan desde 9,74 GB (IQ1_S) hasta 38,61 GB, todas con tipos GGML estándar y sin kernels personalizados, lo que permite ejecución nativa en llama.cpp, Ollama, LM Studio y Strata sobre Apple Silicon Metal, NVIDIA CUDA, Vulkan y CPU. Cada cuantización se acompaña de una cabeza de borrador especulativo MTP (multi-token prediction) actualizada el 7 de diciembre, un proyector multimodal `mmproj` en BF16 (903 MB) y Q8_0 (614 MB), y una tabla n-gram PLE de 20,5 mil millones de parámetros almacenada en SSD que no consume VRAM.

La relevancia actual reside en que el autor reporta que Q4_K_M (21,54 GB, 3,1 veces más pequeño que el BF16 de 67,4 GB) iguala el rendimiento de razonamiento del BF16 en GPQA-Diamond (81,8 % en ambos) y lo supera en AIME 2025 (79,2 % frente a 75,0 %), mientras que Q2_K_XL (14,00 GB) conserva el 97,5 % del rendimiento BF16 en GPQA-Diamond. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer; el repositorio es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B-A3B |
| Parametros activos | Aproximadamente 3B según la nomenclatura "A3B" (dato no desglosado en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (tamaños de 9,74 GB a 38,61 GB) |
| Idiomas soportados | Inglés (en) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards `-00001-of-00002.gguf` / `-00002-of-00002.gguf`), más `mmproj` BF16 y Q8_0, y tablas n-gram PLE en BF16, Q8_0 e IQ4_NL |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, con capacidad multimodal (image-text-to-text) y modo de razonamiento con etiquetas think. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO sobre el modelo base.

La contribución específica de esta publicación es el proceso de QAT (quantization-aware training) aplicado por QUASAR-QAT, documentado en el paper arXiv:2608.13966. Las cuantizaciones se generaron con el método Quasar, que el autor compara con GSQ-RCO de ISTA-DASLab y con Unsloth Dynamic v3.1. Cada archivo incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa, que según el autor alcanza un 83,1 % de aceptación de borradores (media de 3,46 tokens por paso, 176,3 tok/s con `--spec-type draft-mtp --spec-draft-n-max 3`). La tabla n-gram PLE de 20,5 mil millones de parámetros se mantiene en SSD y se consulta mediante particiones emparejadas, de modo que no ocupa VRAM. Todas las cuantizaciones usan tipos GGML estándar, sin kernels personalizados.

## Capacidades

- Generación de texto conversacional y modo de razonamiento con etiquetas think.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj` incluido.
- Decodificación especulativa integrada mediante la cabeza MTP, con hasta 3 tokens borrador por paso.
- Soporte multilingüe (etiquetas en y multilingual; el conjunto exacto de idiomas no está detallado).
- Ejecución nativa en llama.cpp, Ollama, LM Studio y Strata, con detección automática del proyector por parte de LM Studio y `llama-server -hf`.
- Aceleración en Apple Silicon Metal, NVIDIA CUDA, Vulkan y CPU.
- Compatibilidad con endpoints (etiqueta endpoints_compatible del Hub).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Inferencia local en equipos de consumo: la cuantización Q2_K_XL (14,00 GB, 13,20 GB en GPU) cabe en una GPU de 16 GB o en un Mac de 24 GB y conserva el 97,5 % del rendimiento BF16 en GPQA-Diamond, lo que permite ejecutar razonamiento de nivel Qwen4 en portátiles y estaciones de trabajo sin GPU de datacenter.
- Servicio de razonamiento con presupuesto de VRAM ajustado: Q4_K_M (21,54 GB, 20,61 GB en GPU) cabe en una GPU de 24 GB y, según el autor, iguala el BF16 en GPQA-Diamond (81,8 %) y lo supera en AIME 2025 (79,2 % frente a 75,0 %), por lo que es una opción razonable para tareas matemáticas y de razonamiento en producción con una sola RTX 4090 o similar.
- Despliegue de alto rendimiento en servidor: con Q4_K_M o Q4_K_XL sobre una NVIDIA RTX 6000 Ada Generation, `llama-bench` reporta 150,2–153,6 tok/s de decodificación y 3.652–5.770 tok/s de prefill; con la cabeza MTP activada se alcanzan 176,3 tok/s en servicio en vivo, adecuado para atención al cliente automatizada o asistentes interactivos con baja latencia.
- Análisis de documentos con imágenes: el proyector `mmproj` BF16 (903 MB) o Q8_0 (614 MB) permite pasar capturas, diagramas o páginas escaneadas junto con texto al modelo para extracción de información y resúmenes, aprovechando el pipeline image-text-to-text.
- Evaluación y experimentación en investigación: la disponibilidad de 12 niveles de cuantización con KLD medido frente al BF16 (Wiki-512, Wiki-2048 y Chat) permite estudiar la degradación por cuantización en un MoE multimodal y comparar métodos (Quasar frente a GSQ-RCO y Unsloth Dynamic v3.1) con datos reproducibles.
- Integración en flujos de trabajo con LM Studio u Ollama: los archivos están preemparejados con su segunda partición y con las tablas n-gram PLE, de modo que un usuario puede cargar el modelo con un clic en LM Studio o con `llama-server -hf` sin configurar manualmente el proyector ni la tabla PLE.
- Prototipado en Apple Silicon: las cuantizaciones de 9,74 GB a 19,35 GB caben en Macs de 16 a 32 GB y se ejecutan con Metal; IQ1_S (9,74 GB) y IQ2_XXS (11,86 GB) permiten probar el modelo en equipos de 16 GB de memoria unificada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (KLD exacta sobre vocabulario completo frente al BF16 con `llama-perplexity --kl-divergence`; velocidades medidas con `llama-bench -p 512 -n 128 -ngl 99` en NVIDIA RTX 6000 Ada Generation):

| Tier | Tamano | En GPU | Wiki-512 KLD | Wiki-2048 KLD | Chat KLD | Chat top-1 | Decode tok/s | Prefill tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 9,74 GB | 8,94 GB | 0,3594 | 0,2854 | 0,2410 | 85,36 % | 170,7 | 4168 |
| IQ2_XXS | 11,86 GB | 11,06 GB | 0,2621 | 0,2029 | 0,1728 | 87,57 % | 165,4 | 4651 |
| IQ2_S | 13,38 GB | 12,58 GB | 0,1898 | 0,1460 | 0,1230 | 89,63 % | 161,8 | 4607 |
| Q2_K_XL | 14,00 GB | 13,20 GB | 0,1738 | 0,1320 | 0,1126 | 89,94 % | 160,4 | 4669 |
| IQ3_XXS | 15,52 GB | 14,73 GB | 0,1328 | 0,0982 | 0,0862 | 91,26 % | 155,6 | 3507 |
| IQ3_S | 16,59 GB | 15,80 GB | 0,1152 | 0,0848 | 0,0759 | 91,92 % | 161,1 | 4785 |
| Q3_K_XL | 19,35 GB | 18,42 GB | 0,0708 | 0,0514 | 0,0469 | 93,72 % | 157,0 | 5219 |
| Q4_K_M | 21,54 GB | 20,61 GB | 0,0554 | 0,0367 | 0,0345 | 94,76 % | 150,2 | 3652 |
| Q4_K_XL | 23,59 GB | 22,66 GB | 0,0462 | 0,0312 | 0,0290 | 95,18 % | 153,6 | 5770 |
| Q5_K_M | 25,78 GB | 24,73 GB | 0,0384 | 0,0252 | 0,0231 | 95,69 % | 145,6 | 5168 |

Rendimiento en tareas de razonamiento (según el autor):

| Modelo | GPQA-Diamond | AIME 2025 avg@4 |
|---|---:|---:|
| BF16 (67,4 GB) | 81,8 % | 75,0 % |
| Q4_K_M (21,54 GB) | 81,8 % | 79,2 % |
| Q2_K_XL (14,00 GB) | 79,8 % (97,5 % del BF16) | No disponible |

Comparaciones declaradas por el autor: Q4_K_M supera a Unsloth `UD-IQ4_NL` del mismo tamaño en +5,8 pp en AIME 2025 y +5,6 pp en GPQA-Diamond, con -11,4 % en KLD de cola p99.9; Q6_K (30,61 GB) supera a Unsloth `Q8_0` (7,6 GB más grande) en AIME, KLD media y KLD de cola; Q8_0 reduce el error de cola p99.9 en -35,5 %. Frente a ISTA-DASLab GSQ-RCO, el autor reporta mejoras del 6,5 % al 27,6 % en Wiki-2048 en los cuatro tamaños comparables. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según la tabla del autor): 8,94 GB (IQ1_S), 11,06 GB (IQ2_XXS), 12,58 GB (IQ2_S), 13,20 GB (Q2_K_XL), 14,73 GB (IQ3_XXS), 15,80 GB (IQ3_S), 18,42 GB (Q3_K_XL), 20,61 GB (Q4_K_M), 22,66 GB (Q4_K_XL) y 24,73 GB (Q5_K_M). La tabla n-gram PLE reside en SSD y no consume VRAM.
- Encaje por GPU: IQ1_S en GPU de 12 GB; IQ2_XXS a Q2_K_XL en GPU de 16 GB; IQ3_XXS y Q3_K_XL en GPU de 20 GB; Q4_K_M en GPU de 24 GB; Q4_K_XL y Q5_K_M en GPU de 32 GB.
- Encaje en Mac (memoria unificada): IQ1_S en 16 GB; IQ2_XXS a IQ3_XXS en 24 GB; IQ3_S y Q3_K_XL en 32 GB; Q4_K_M y Q4_K_XL en 36 GB; Q5_K_M en 48 GB.
- GPU de referencia en las mediciones: NVIDIA RTX 6000 Ada Generation. No se proporcionan datos específicos para A100, H100 ni RTX 4090.
- Opciones de despliegue: llama.cpp (incluido `llama-server -hf`), Ollama, LM Studio y Strata; aceleración en Metal, CUDA, Vulkan y CPU.
- Latencia y throughput: 128,6–170,7 tok/s de decodificación y 2.506–5.770 tok/s de prefill en RTX 6000 Ada Generation; 176,3 tok/s en servicio con MTP (83,1 % de aceptación de borradores, 3,46 tokens por paso).
- El repositorio completo ocupa 316,3 GB, por lo que conviene descargar solo la cuantización y los archivos auxiliares necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de referencia | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| QUASAR-QAT Qwen4-35B-A3B (Q4_K_M) | 56,38B totales (metadatos Hub), ~3B activos | 21,54 GB | No disponible | Apache 2.0 | GPQA-Diamond 81,8 %; AIME 2025 79,2 % |
| Qwen/Qwen4-35B-A3B BF16 (base) | 56,38B totales, ~3B activos | 67,4 GB | No disponible | Apache 2.0 | GPQA-Diamond 81,8 %; AIME 2025 75,0 % |
| Unsloth Dynamic v3.1 (UD-IQ4_NL) | Mismo modelo base | Tamaño comparable a Q4_K_M | No disponible | Apache 2.0 (heredada del base) | Según el autor, -5,8 pp en AIME 2025 y -5,6 pp en GPQA-Diamond frente a Q4_K_M |
| ISTA-DASLab GSQ-RCO | Mismo modelo base | 13,38–14,46 GB en los tamaños comparados | No disponible | Apache 2.0 (heredada del base) | Según el autor, IQ2_S de Quasar (13,38 GB) supera a Q2_K_XL de ISTA (14,46 GB) con 1,08 GB menos |

No se dispone de datos de contexto ni de comparaciones con modelos de otros laboratorios en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks, KLD y velocidades proceden exclusivamente de la model card del autor; no se han verificado de forma independiente en la información disponible.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ2_XXS, IQ2_S, Q2_K_XL) presentan KLD notablemente superior al BF16 (0,1126–0,2854 en Wiki-2048 frente a 0,0312–0,0367 en Q4_K_XL), con riesgo de degradación en tareas de razonamiento y en colas de distribución.
- El modelo base es un MoE, por lo que el rendimiento real depende de que el runtime soporte correctamente la arquitectura y la cabeza MTP; el uso de MTP requiere los parámetros `--spec-type draft-mtp` y `--spec-draft-n-max` en llama.cpp.
- La tabla n-gram PLE se consulta desde SSD: un almacenamiento lento puede afectar la latencia, y las particiones `-00002-of-00002.gguf` deben descargarse junto con la primera para el funcionamiento previsto.
- La información sobre idiomas es genérica (en, multilingual); no se detalla la cobertura real por idioma ni el rendimiento en castellano.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del paper asociado antes de desplegarlo en producción.
- La longitud de contexto no está indicada, por lo que no se puede garantizar el comportamiento en ventanas largas sin consultar la model card del modelo base.
- La fecha de creación (11 de diciembre de 2026) y la referencia arXiv:2608.13966 son los datos tal como aparecen en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del proyecto: https://quasar-qat.github.io/
- Paper: https://arxiv.org/abs/2608.13966
- Código: https://github.com/vincentcounathe/quasar-qat
- Variante Swift-Qwen4 GGUF: https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF
- Colección: https://huggingface.co/collections/QUASAR-QAT/qwen4-35b-a3b-gguf-quasar-qat-6b1c74d3317a016b75dc527d
