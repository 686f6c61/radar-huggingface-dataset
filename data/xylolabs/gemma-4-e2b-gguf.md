# Xylolabs/gemma-4-E2B-GGUF

## Resumen

Gemma-4-E2B-GGUF es una redistribución en formato GGUF del modelo google/gemma-4-E2B, publicada por Xylolabs para su uso con llama.cpp. Se trata de una cuantización del modelo base de Google orientada a inferencia local eficiente, con los torres de visión y audio omitidas en los ficheros principales (aunque se ofrecen proyectores multimodales `mmproj` separados). El repositorio incluye una batería de cuantizaciones que van desde Q8_0 (4,958 GB) hasta IQ1_S (2,348 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta aceleradores de centro de datos.

El modelo base cuenta con 4.647.450.147 parámetros totales (según los pesos safetensors), lo que lo sitúa en la categoría de modelos compactos. La model card del autor no detalla la arquitectura interna ni la longitud de contexto nativa del modelo original, pero las instrucciones de ejecución emplean una ventana de 8.192 tokens y la guía de hardware recomienda 32K de contexto. Los idiomas declarados son inglés y coreano.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de la familia Gemma 4 en local con licencia Apache 2.0, con métricas de fidelidad de cuantización publicadas (KL divergence y top-1 frente a BF16) que permiten elegir el compromiso adecuado entre tamaño y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de la familia Gemma 4; no detallada en la informacion) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en el ejemplo de ejecucion; 32K recomendado en la guia de hardware |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_XS, IQ2_S, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye proyectores multimodales mmproj en BF16 y Q8_0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E2B ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se documenta es el proceso de cuantización: Xylolabs genera los ficheros GGUF a partir de los pesos del modelo original y publica una matriz de importancia (`gemma-4-E2B.imatrix`, 5,66 MB) para las cuantizaciones IQ, lo que indica el uso de quantización con imatrix para mejorar la fidelidad en bits bajos.

Los ficheros principales omiten las torres de visión y audio; para entrada multimodal se proporcionan proyectores separados (`mmproj-gemma-4-E2B-BF16.gguf` de 0,987 GB y `mmproj-gemma-4-E2B-Q8_0.gguf` de 0,557 GB) que se pasan con `llama-mtmd-cli`. Se requiere llama.cpp `b8730` o superior.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Entrada multimodal (visión y audio) mediante los ficheros `mmproj` separados y `llama-mtmd-cli`.
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- Ejecución local con llama.cpp en CPUs, GPUs y Apple Silicon.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.
- Razonamiento multi-paso y agentes: no disponible en la informacion.

## Casos de uso

- Inferencia local en GPU de consumo: con Q4_K_M (3,427 GB) el modelo cabe en GPUs de 8 GB o menos, permitiendo generar texto conversacional en un portátil con RTX 4060 o similar.
- Despliegue en Apple Silicon: la guía de hardware confirma ejecución en Mac Studio M5 Max y M5 Ultra con contexto de 32K, útil para prototipado y desarrollo en local sin depender de la nube.
- Procesamiento multimodal con imágenes: usando `mmproj-gemma-4-E2B-Q8_0.gguf` junto con `llama-mtmd-cli` se pueden procesar entradas de imagen, por ejemplo para descripción de capturas o extracción de información visual.
- Transcripción y comprensión de audio: los proyectores multimodales permiten alimentar audio al modelo, adecuado para tareas de resumen de notas de voz.
- Atención al cliente en coreano e inglés: el modelo declara soporte para ambos idiomas, por lo que puede gestionar conversaciones multi-turno en esos mercados con una ventana de 8K-32K tokens.
- Entornos con memoria muy limitada: las cuantizaciones IQ1/IQ2 (desde 2,348 GB) permiten ejecutar el modelo en dispositivos con poca RAM, a costa de una pérdida notable de fidelidad (KL de 0,527 en Q2_K).
- Servicio en centro de datos: con Q8_0 (4,958 GB) y 32K de contexto, se puede desplegar en una H100 o B200 para servir múltiples peticiones con alta fidelidad respecto a BF16.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a los pesos BF16 (WikiText-2 KL divergence, top-1 agreement y held-out KL):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,958 GB | 0,001667 | 98,167% | 0,002171 | 97,706% | 6/7 |
| Q6_K | 3,840 GB | 0,004696 | 96,990% | 0,005515 | 95,745% | 6/7 |
| Q5_K_M | 3,627 GB | 0,011240 | 95,147% | 0,012424 | 93,961% | 6/7 |
| Q4_K_M | 3,427 GB | 0,040073 | 91,225% | 0,043000 | 88,922% | 6/7 |
| Q4_K_S | 3,365 GB | 0,043101 | 90,696% | 0,048305 | 88,216% | 7/7 |
| IQ4_XS | 3,303 GB | 0,048299 | 90,480% | 0,057354 | 88,000% | 6/7 |
| Q3_K_M | 3,200 GB | 0,177145 | 82,275% | 0,191855 | 78,745% | 6/7 |
| Q2_K | 2,987 GB | 0,526959 | 69,039% | 0,675012 | 62,902% | 5/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~2,3 GB (IQ1_S) hasta ~5,0 GB (Q8_0) para los pesos; añadir ~0,6-1,0 GB si se usa el proyector multimodal.
- GPU recomendadas: RTX 4090/3090 (24 GB) y RTX 5090 (32 GB) con Q8_0 y 32K de contexto; H100 (80 GB), B200 (192 GB) y B300 (288 GB) para despliegues de centro de datos.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB con Q4_K_M hasta 24 GB con Q8_0.
- Opciones de despliegue: llama.cpp (versión b8730 o superior), `llama-completion` y `llama-mtmd-cli` para multimodal; compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---:|---|---|---|
| Xylolabs/gemma-4-E2B-GGUF | 4,65B | 8K-32K | apache-2.0 | GGUF |
| google/gemma-4-E2B (base) | 4,65B | no disponible | apache-2.0 | safetensors |
| Jessylg27 (variante mencionada en BENCHMARKS.md) | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoría; la comparación se limita a tamaño, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado en la informacion.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ2, IQ1) degradan notablemente la calidad: Q2_K baja al 69% de top-1 y KL de 0,527; IQ1_S no tiene métricas publicadas.
- Idiomas limitados a inglés y coreano; no se declara soporte de castellano.
- La omisión de las torres de visión y audio en los ficheros principales implica que el multimodal requiere ficheros `mmproj` adicionales y el binario `llama-mtmd-cli`.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio.
- El repositorio ocupa 57,4 GB; descargar solo la cuantización necesaria.
- Requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Model card upstream (commit): https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de Google: https://blog.google/innovation-and-ai/technolog
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv:2607.02770): no disponible como URL directa en la informacion
