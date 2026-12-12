# Xylolabs/gemma-4-12B-it-GGUF

## Resumen

Xylolabs/gemma-4-12B-it-GGUF es una colección de cuantizaciones GGUF del modelo google/gemma-4-12B-it, publicada por Xylolabs para su uso con llama.cpp y otros runtimes compatibles con el formato GGUF. El modelo base es un transformer decoder-only de 11.907.350.576 parámetros (aproximadamente 12B) desarrollado por Google, e incluye capacidades multimodales de visión y audio, tal como evidencia la presencia de ficheros proyector mmproj en el repositorio. Esta ficha describe la versión cuantizada, no el modelo original de Google.

El interés de esta publicación reside en la metodología de cuantización: los pesos se generan con Full-Hessian Block-OBS combinado con GPTQ intra-bloque, y se publican métricas objetivas de degradación (KL medio frente al BF16 del mismo modelo) para varias cuantizaciones. Se ofrecen 18 variantes de cuantización, desde IQ1_S (2,984 GB) hasta Q8_0 (12,655 GB), lo que permite desplegar el modelo desde GPUs de gama consumer con 4 GB de VRAM hasta entornos con 16 GB o más.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar las condiciones del modelo base de Google. El repositorio acumula más de 20.000 descargas y está etiquetado como compatible con endpoints, lo que sugiere su uso en servicios de inferencia gestionados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base gemma-4-12B-it); cuantización GGUF para llama.cpp |
| Parámetros totales | 11.907.350.576 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M-imat, IQ4_NL, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores multimodales mmproj en BF16 y Q8_0 |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer decoder-only de aproximadamente 12B parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa ni innovaciones de atención (atención lineal, decodificación especulativa, etc.). La model card del repositorio cuantizado se centra exclusivamente en el proceso de cuantización y no reproduce los detalles de entrenamiento del modelo original.

La innovación técnica de esta publicación es el pipeline de cuantización: Full-Hessian Block-OBS (Optimal Brain Surgeon por bloques con Hessiano completo) combinado con GPTQ intra-bloque, con calibración sobre un dataset denominado "Gemma-4-chat CLEAN". Las cuantizaciones Q5_K_M, IQ4_XS y Q3_K_M-imat fueron actualizadas el 2026-12-07 con un proceso de dos pasadas. Se publican métricas de KL medio frente al BF16 del mismo modelo evaluadas sobre tres particiones de texto equiponderadas (wiki, chat, held). Los proyectores multimodales (mmproj) se distribuyen en BF16 y Q8_0 para habilitar entrada de visión y audio con llama-mtmd-cli.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Capacidades multimodales de visión y audio, habilitadas mediante los ficheros proyector mmproj (BF16 o Q8_0) y el binario llama-mtmd-cli.
- Soporte multilingüe limitado a inglés y coreano según la model card.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Inferencia con llama.cpp mediante llama-cli y llama-mtmd-cli.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking ni matemáticas avanzadas.

## Casos de uso

- Despliegue en GPUs consumer: las cuantizaciones IQ2_XXS (3,568 GB) o IQ1_S (2,984 GB) permiten ejecutar el modelo en GPUs con 4 GB de VRAM, útil para prototipado local y pruebas de concepto sin infraestructura dedicada.
- Inferencia en estaciones de trabajo con 8 GB de VRAM: Q4_K_S (6,765 GB) o IQ4_XS (6,376 GB) caben en GPUs como RTX 3060 Ti o RTX 4060, con una degradación de KL medio de 0,746 para IQ4_XS, adecuada para tareas de generación de texto general.
- Servicios de chat multilingüe inglés-coreano: el modelo soporta ambos idiomas y puede integrarse en backends de atención al cliente para esos mercados, usando Q5_K_M (8,414 GB) en GPUs de 12 GB para mayor fidelidad.
- Procesamiento de documentos con imágenes: con el proyector mmproj-BF16 o Q8_0 y llama-mtmd-cli, el modelo puede recibir entradas de visión (y audio según la model card) para tareas de descripción o extracción de información de imágenes.
- Evaluación comparativa de cuantizaciones: las métricas KL publicadas (Q5_K_M con 0,334839; IQ4_XS con 0,746079; Q3_K_M-imat con 1,057277) permiten seleccionar la cuantización óptima según el presupuesto de memoria y la tolerancia a degradación, algo útil en pipelines de investigación sobre compresión de modelos.
- Despliegue en entornos con restricciones de memoria: las variantes Q2_K, IQ2_M e inferiores (por debajo de 4,5 bits por peso) están etiquetadas explícitamente para uso con memoria limitada, apropiadas para dispositivos edge o contenedores con RAM restringida.
- Integración en servicios compatibles con endpoints: la etiqueta endpoints_compatible sugiere que el modelo puede servirse a través de plataformas de inferencia gestionada que acepten GGUF.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (KL medio y coincidencia top-1 frente al BF16 del mismo modelo), no benchmarks de tareas estándar como MMLU o HumanEval. Los datos disponibles son:

| Cuantización | Tamaño (GB) | KL medio | Respuestas correctas |
|---|---:|---:|---:|
| Q3_K_M-imat | 6,023 | 1,057277 | 7/7 |
| IQ4_XS | 6,376 | 0,746079 | 7/7 |
| Q5_K_M | 8,414 | 0,334839 | 7/7 |
| Q8_0 | 12,655 | pendiente | pendiente |
| IQ3_XXS | 4,640 | pendiente | pendiente |
| IQ3_S | 5,528 | pendiente | pendiente |
| Q6_K | 9,786 | pendiente | pendiente |
| Q4_K_M | 7,122 | pendiente | pendiente |
| Q4_K_S | 6,765 | pendiente | pendiente |
| IQ4_NL | 6,716 | pendiente | pendiente |
| IQ3_M | 5,734 | pendiente | pendiente |
| Q2_K | 4,661 | pendiente | pendiente |
| IQ2_M | 4,213 | pendiente | pendiente |
| IQ2_S | 4,080 | pendiente | pendiente |
| IQ2_XS | 3,888 | pendiente | pendiente |
| IQ2_XXS | 3,568 | pendiente | pendiente |
| IQ1_M | 3,203 | pendiente | pendiente |
| IQ1_S | 2,984 | pendiente | pendiente |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 3 GB (IQ1_S, 2,984 GB de pesos) hasta aproximadamente 13 GB (Q8_0, 12,655 GB de pesos), más overhead del runtime y del contexto.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 Ti para Q5_K_M y Q6_K; RTX 4090 o A100 para Q8_0 con contexto largo; GPUs de 4-6 GB para las variantes IQ1 e IQ2.
- Cabe en GPU consumer: sí, desde GPUs de 4 GB (IQ1_S, IQ2_XXS) hasta 12-16 GB (Q5_K_M, Q6_K, Q8_0).
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), y runtimes compatibles con GGUF; la etiqueta endpoints_compatible indica soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-GGUF | 11,9B | No disponible | Apache 2.0 | GGUF | Hugging Face, 18 cuantizaciones |
| google/gemma-4-12B-it (base) | 11,9B | No disponible | No disponible en esta ficha | safetensors (presumible) | Hugging Face |
| Otras cuantizaciones GGUF de gemma-4-12B-it | 11,9B | No disponible | Apache 2.0 (según autor) | GGUF | No disponible en la información |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M-imat, IQ4_XS, IQ3_XXS, IQ3_S, Q4_K_S, IQ4_NL, IQ3_M, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) están etiquetadas por el autor para uso con memoria limitada y presentan mayor degradación de fidelidad.
- Solo se han publicado métricas KL para tres cuantizaciones (Q3_K_M-imat, IQ4_XS, Q5_K_M); el resto figuran como pendientes, por lo que su calidad no está verificada en la model card.
- Idiomas soportados limitados a inglés y coreano según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 se declara para el repositorio cuantizado; conviene verificar las condiciones del modelo base google/gemma-4-12B-it antes de uso comercial.
- Las cuantizaciones Q8_0, IQ3_XXS, IQ3_S, Q6_K, Q4_K_M, Q4_K_S, IQ4_NL, IQ3_M, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S figuran como "pending" en la model card, con tipos de tensor ajustados al tamaño de cuantizaciones públicas, lo que puede implicar menor optimización que las versiones actualizadas.
- No se documentan capacidades de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del pipeline de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- accuracy-by-size.csv (referenciado en la model card, dentro del repositorio)
