# QUASAR-QAT/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una colección de cuantizaciones GGUF de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, publicada por QUASAR-QAT. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (texto e imagen), razonamiento con modo thinking y decodificación especulativa mediante una cabeza MTP (multi-token prediction). La cuantización la firma QUASAR-QAT, un proyecto de investigación centrado en quantization-aware training (QAT) aplicado a la generación de GGUF.

La relevancia de esta publicación reside en que demuestra que es posible comprimir un modelo de 67,4 GB en BF16 hasta 21,54 GB (Q4_K_M) manteniendo el rendimiento de razonamiento prácticamente intacto: 81,8% en GPQA-Diamond (idéntico al BF16) y 79,2% en AIME 2025 avg@4 (frente a 75,0% del BF16). Además, la versión Q2_K_XL de 14,00 GB conserva el 97,5% del rendimiento BF16 en GPQA-Diamond, lo que permite ejecutar el modelo en GPUs de 16 GB o Macs de 24 GB.

El paquete incluye el proyector multimodal `mmproj` para visión, una tabla n-gram PLE de 20,5B parámetros alojada en SSD (que no consume VRAM) y cabezas de borrador especulativo MTP integradas en cada cuantización. Todo ello con tipos de cuantización GGML estándar, sin kernels personalizados, lo que garantiza compatibilidad nativa con llama.cpp, LM Studio, Ollama y Apple Silicon Metal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal con MTP y decodificación especulativa |
| Parámetros totales | 56.376.690.560 (56,4B) según safetensors del modelo base |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ2_XXS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (todos GGML estándar) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dividido en dos partes `-00001-of-00002` y `-00002-of-00002`), más `mmproj` en BF16 y Q8_0, y tablas n-gram en BF16, Q8_0 e IQ4_NL |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,4B parámetros totales y aproximadamente 3B parámetros activos por token, lo que le confiere una eficiencia computacional propia de un modelo pequeño con la capacidad de uno grande. Incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa, actualizada el 7 de diciembre según la model card, con una tasa de aceptación de borradores del 83,1% y una media de 3,46 tokens por paso. Dispone de un proyector multimodal (`mmproj`) que habilita la entrada de imágenes, y soporta modo thinking con `reasoning_effort=high`.

La innovación principal de esta publicación no está en el modelo base sino en el proceso de cuantización: QUASAR-QAT aplica quantization-aware training para generar GGUF de alta fidelidad, evaluados con divergencia KL de vocabulario completo (`llama-perplexity --kl-divergence`) contra el BF16 en los mismos fragmentos. Los resultados superan a ISTA-DASLab GSQ-RCO en las cuatro tallas comparables y en los tres benchmarks KLD (Wiki-2048, Wiki-512 y Chat), con mejoras del 6,5% al 27,6% en Wiki-2048. También superan a Unsloth Dynamic v3.1 en el rango de 4 a 8 bits y en 1 bit: Q6_K mejora un 15,1% a UD-Q6_K_XL y un 9,0% a Q8_0 de Unsloth siendo 7,62 GB más pequeño. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento avanzado con modo thinking y `reasoning_effort=high`.
- Razonamiento matemático (evaluado en AIME 2025).
- Razonamiento científico de nivel experto (evaluado en GPQA-Diamond).
- Comprensión de imágenes mediante el proyector multimodal `mmproj` (pipeline image-text-to-text).
- Decodificación especulativa integrada mediante cabeza MTP, con 83,1% de aceptación de borradores.
- Soporte multilingüe (etiqueta `multilingual`, con inglés como idioma principal declarado).
- Compatibilidad con tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.

## Casos de uso

- Razonamiento científico en GPUs de consumo: la cuantización Q2_K_XL de 14,00 GB conserva el 97,5% del rendimiento BF16 en GPQA-Diamond (79,8%) y cabe en una GPU de 16 GB o un Mac de 24 GB, lo que permite ejecutar evaluaciones de nivel experto en estaciones de trabajo modestas.
- Despliegue de razonamiento matemático en producción: Q4_K_M (21,54 GB) alcanza 79,2% en AIME 2025 avg@4, superando al BF16 (75,0%), por lo que se puede servir en una GPU de 24 GB con calidad igual o superior al modelo completo.
- Asistente multimodal con imágenes: el `mmproj` incluido (903 MB en BF16 o 614 MB en Q8_0) permite procesar entradas de imagen junto con texto, adecuado para tareas de descripción, extracción de información o respuesta a preguntas sobre documentos escaneados.
- Servicio de inferencia de alta velocidad: con la cabeza MTP integrada se alcanzan 176,3 tok/s en serving en vivo con 83,1% de aceptación de borradores, útil para aplicaciones interactivas que requieren baja latencia.
- Despliegue en Apple Silicon: los formatos GGML estándar y la compatibilidad con Metal permiten ejecutar el modelo en Macs de 24 a 64 GB según la cuantización, sin kernels personalizados ni dependencias adicionales.
- Sustitución de BF16 en pipelines existentes: al mantener el rendimiento de razonamiento con un tamaño 3,1 veces menor (Q4_K_M frente a 67,4 GB BF16), se reduce el coste de VRAM y de almacenamiento sin reentrenar ni recalibrar.
- Inferencia en CPU: la disponibilidad de cuantizaciones de 1 y 2 bits (IQ1_S de 9,74 GB, IQ2_XXS de 11,86 GB) permite ejecutar el modelo en entornos sin GPU, con velocidades de prefill de 4.168 a 4.651 tok/s medidas en RTX 6000 Ada.

## Benchmarks y rendimiento

Resultados de razonamiento (llama-server, temp=1.0, top_p=0.95, top_k=20, reasoning_effort=high; AIME 2025 avg@4 sobre 30 problemas = 120 ejecuciones, GPQA-Diamond 198 problemas, 0 errores):

| Benchmark | BF16 | Q4_K_M (21,54 GB) | Q2_K_XL (14,00 GB) |
|---|---:|---:|---:|
| GPQA-Diamond | 81,8% | 81,8% | 79,8% |
| AIME 2025 avg@4 | 75,0% | 79,2% | no disponible |

Divergencia KL y velocidades por cuantización (llama-bench, `-p 512 -n 128 -ngl 99`, NVIDIA RTX 6000 Ada Generation):

| Cuantización | Tamaño | Wiki-512 KLD | Wiki-2048 KLD | Chat KLD | Chat top-1 | Decode tok/s | Prefill tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 9,74 GB | 0,3594 | 0,2854 | 0,2410 | 85,36% | 170,7 | 4.168 |
| IQ2_XXS | 11,86 GB | 0,2621 | 0,2029 | 0,1728 | 87,57% | 165,4 | 4.651 |
| IQ2_S | 13,38 GB | 0,1898 | 0,1460 | 0,1230 | 89,63% | 161,8 | 4.607 |
| Q2_K_XL | 14,00 GB | 0,1738 | 0,1320 | 0,1126 | 89,94% | 160,4 | 4.669 |
| IQ3_XXS | 15,52 GB | 0,1328 | 0,0982 | 0,0862 | 91,26% | 155,6 | 3.507 |
| IQ3_S | 16,59 GB | 0,1152 | 0,0848 | 0,0759 | 91,92% | 161,1 | 4.785 |
| Q3_K_XL | 19,35 GB | 0,0708 | 0,0514 | 0,0469 | 93,72% | 157,0 | 5.219 |
| Q4_K_M | 21,54 GB | 0,0554 | 0,0367 | 0,0345 | 94,76% | 150,2 | 3.652 |
| Q4_K_XL | 23,59 GB | 0,0462 | 0,0312 | 0,0290 | 95,18% | 153,6 | 5.770 |
| Q5_K_M | 25,78 GB | 0,0384 | 0,0252 | 0,0231 | 95,69% | 145,6 | 5.168 |
| Q6_K | 30,61 GB | 0,0264 | 0,0183 | 0,0171 | 96,36% | 139,4 | 5.477 |
| Q8_0 | 38,61 GB | 0,0236 | 0,0159 | 0,0144 | 96,56% | 128,6 | 2.506 |

Comparación con otras cuantizaciones (según la model card): QUASAR-QAT supera a ISTA-DASLab GSQ-RCO en las cuatro tallas comparables y los tres benchmarks KLD, con mejoras del 6,5% al 27,6% en Wiki-2048; IQ2_S de 13,38 GB supera al Q2_K_XL de 14,46 GB de ISTA siendo 1,08 GB más pequeño. Frente a Unsloth Dynamic v3.1: Q4_K_M mejora un 9,2%, Q4_K_XL un 4,5%, Q5_K_M un 7,2%, Q6_K un 15,1% frente a UD-Q6_K_XL, Q8_0 un 21,3% e IQ1_S un 1,6% en Wiki-2048.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 8,94 GB (IQ1_S) hasta 37,56 GB (Q8_0) en GPU, según la tabla de la model card.
- GPUs recomendadas: NVIDIA RTX 6000 Ada Generation (mediciones oficiales), A100/H100 para las cuantizaciones mayores, RTX 4090 para Q4_K_M en adelante.
- Cabe en GPU de consumo: sí, desde 12 GB (IQ1_S), 16 GB (IQ2_XXS, IQ2_S, Q2_K_XL), 20 GB (IQ3_XXS, IQ3_S, Q3_K_XL), 24 GB (Q4_K_M), 32 GB (Q4_K_XL, Q5_K_M, Q6_K) y 48 GB (Q8_0).
- En Apple Silicon: desde 16 GB (IQ1_S) hasta 64 GB (Q8_0) de memoria unificada, con soporte nativo Metal.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, `llama-server -hf`, Strata; todos con tipos GGML estándar sin kernels personalizados.
- La tabla n-gram PLE de 20,5B parámetros reside en SSD y no consume VRAM.
- Latencia y throughput: 128,6 a 170,7 tok/s de decodificación y 2.506 a 5.770 tok/s de prefill en RTX 6000 Ada; 176,3 tok/s en serving en vivo con MTP y 83,1% de aceptación de borradores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (QUASAR-QAT) | 56,4B totales, 3B activos | no disponible | GPQA-Diamond 81,8% (Q4_K_M); AIME 2025 79,2% (Q4_K_M) | apache-2.0 | Hugging Face |
| ISTA-DASLab GSQ-RCO (Qwen4-35B-A3B) | 56,4B totales, 3B activos | no disponible | KLD Wiki-2048 peor entre 6,5% y 27,6% que QUASAR-QAT | no disponible | Hugging Face |
| Unsloth Dynamic v3.1 (Qwen4-35B-A3B) | 56,4B totales, 3B activos | no disponible | KLD Wiki-2048 peor entre 1,6% y 21,3% que QUASAR-QAT según talla | no disponible | Hugging Face |
| Qwen4-35B-A3B BF16 (modelo base) | 56,4B totales, 3B activos | no disponible | GPQA-Diamond 81,8%; AIME 2025 75,0% | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo base puede presentar sesgos propios de los datos de entrenamiento; no se detalla en la información disponible qué sesgos concretos se han evaluado.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de alucinación en la información disponible.
- La longitud de contexto no se especifica en la información proporcionada; conviene verificarla en la model card del modelo base antes de desplegarlo en producción.
- El idioma principal declarado es el inglés, con soporte multilingüe genérico; el rendimiento en castellano no está documentado.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ2_XXS, IQ2_S) presentan divergencias KL notables (0,28 a 0,36 en Wiki-512) y una caída del top-1 de chat hasta el 85,36%; no son adecuadas para tareas que exijan alta fidelidad.
- El repositorio ocupa 316,3 GB y los pesos están divididos en dos partes; es necesario descargar ambas (`-00001-of-00002` y `-00002-of-00002`) para que funcione.
- La decodificación especulativa MTP requiere flags específicas (`--spec-type draft-mtp --spec-draft-n-max 3`) y una versión de llama.cpp compatible con la cabeza de borrador del 7 de diciembre.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si añaden restricciones adicionales.
- El modelo tiene 0 descargas en el momento de la ficha y 15 likes; la validación comunitaria es aún muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del proyecto: https://quasar-qat.github.io/
- Paper: https://arxiv.org/abs/2608.13966
- Código: https://github.com/vincentcounathe/quasar-qat
- Colección: https://huggingface.co/collections/QUASAR-QAT/qwen4-35b-a3b-gguf-quasar-qat-6b1c74d3317a016b75dc527d
