# Xylolabs/Qwen3.5-9B-GGUF

## Resumen
Xylolabs/Qwen3.5-9B-GGUF es una versión cuantizada a formato GGUF del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para su uso con llama.cpp. El modelo base tiene 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) y mantiene capacidades de imagen-texto-a-texto, es decir, entrada multimodal con procesamiento visual además de texto. La cuantización está orientada a inferencia local y despliegues ligeros, con ficheros que van desde 2,743 GB en IQ1_S hasta 9,515 GB en Q8_0.

La relevancia de esta publicación está en que ofrece múltiples niveles de compresión con métricas de degradación publicadas por cuantización, incluido el módulo de predicción multi-token que permite decodificación especulativa en llama.cpp. El autor declara que con Q4_K_M (5,58 GB) más el proyector visual Q8_0 (0,62 GB) cabe en GPUs de 12 GB o más y en Apple Silicon Macs con contextos de hasta 256K. La licencia Apache 2.0 permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | modelo base Qwen3.5-9B, convertido a GGUF; soporte multimodal imagen-texto-a-texto con mmproj |
| Parámetros totales | 8.953.803.264 (8,95B) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 256K según la model card (con hardware compatible) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj-Qwen3.5-9B-Q8_0.gguf` y `mmproj-Qwen3.5-9B-BF16.gguf` para visión |

## Arquitectura y entrenamiento
La model card no especifica en detalle la arquitectura interna del modelo base Qwen3.5-9B (si transformer denso, MoE o híbrido). Se indica que los pesos de referencia eran BF16 y que los ficheros GGUF se obtuvieron mediante conversión y cuantización, con una reconstrucción de los pesos Q4_K_M mediante block OBS/GPTQ el 2026-12-06. El modelo soporta entradas de imagen y texto mediante los ficheros mmproj suministrados.

Los ficheros GGUF incluyen el módulo de predicción multi-token (multi-token prediction), lo que habilita decodificación especulativa nativa en llama.cpp. La model card no proporciona número de tokens de entrenamiento, composición del dataset ni detalles sobre RLHF o DPO. La cuantización propia del autor publica métricas de fidelidad frente a los pesos BF16 (KL en WikiText-2 y held-out, y top-1), lo que permite evaluar la pérdida de precisión por nivel de compresión.

## Capacidades
- Generación de texto y conversación multiturno (etiqueta `conversational`).
- Entrada multimodal imagen-texto-a-texto: acepta imágenes vía `llama-mtmd-cli` junto con texto.
- Longitud de contexto de hasta 256K segons la card, útil para documentos largos.
- Compatible con llama.cpp en versiones b12343 o superiores y con `--jinja` para plantillas de chat.
- Uso con agentes y herramientas mediante el flujo indicado en la model card (prompt para agentes de código y ejecución con llama.cpp).
- Multilingüe limitado a inglés y coreano según los metadatos del repositorio.
- Módulo de predicción multi-token que permite decodificación especulativa, acelerando la generación.

## Casos de uso
- Inferencia local en equipos con GPU de 12 GB o más: usar `Qwen3.5-9B-Q4_K_M.gguf` (5,58 GB) junto con `mmproj-Qwen3.5-9B-Q8_0.gguf` (0,62 GB) en una GPU de 12 GB permite conversación multimodal y textos largos sin salir del equipo.
- Asistentes conversacionales con memoria amplia: el contexto declarado de hasta 256K permite arrastrar documentos extensos en el historial y mantener coherencia en sesiones largas.
- Procesamiento de documentos con imágenes: la etiqueta `image-text-to-text` y el proyector mmproj permiten incluir capturas, escaneos o diagramas junto con preguntas de texto en un flujo de análisis de documentos.
- Despliegue en Apple Silicon: la card indica compatibilidad hasta 256K en Macs con Apple Silicon usando Q4_K_M, lo que permite usar el modelo en portátiles sin GPU dedicada.
- Pipelines de agentes de código en llama.cpp: ejecutar con `llama-cli -hf Xylolabs/Qwen3.5-9B-GGUF:Q4_K_M --jinja` integra el modelo en flujos de agentes que pueden invocarse desde herramientas locales.
- Evaluación de compromisos precisión/tamaño: la tabla de KL y top-1 por cuantización permite elegir entre IQ2_M (3,607 GB) o Q3_K_M (4,624 GB) para entornos con poca memoria, a costa de una caída medible de la fidelidad.
- Prototipado con soporte de herramientas: la combinación de llama.cpp, plantilla Jinja y contexto largo permite montar prototipos de asistentes que combinan texto e imagen antes de pasar a un despliegue en servidor.

## Benchmarks y rendimiento
La model card publica métricas de fidelidad de cada cuantización frente a los pesos BF16 (WikiText-2 KL, top-1 y held-out KL, top-1). No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible, por lo que se presentan las métricas de cuantización que sí aparecen.

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,515 GB | 0,001223 | 98,441% | 0,000973 | 98,529% |
| Q6_K | 7,353 GB | 0,004740 | 97,304% | 0,002953 | 97,451% |
| Q5_K_M | 6,461 GB | 0,007396 | 96,363% | 0,005525 | 96,363% |
| Q4_K_M | 5,580 GB | 0,015133 | 94,603% | 0,014435 | 95,069% |
| IQ4_NL | 5,369 GB | 0,023495 | 93,093% | 0,022397 | 92,892% |
| Q4_K_S | 5,352 GB | 0,019286 | 93,534% | 0,019709 | 93,647% |
| IQ4_XS | 5,167 GB | 0,024019 | 93,098% | 0,022466 | 92,843% |
| Q3_K_M | 4,624 GB | 0,078510 | 87,858% | 0,081734 | 87,412% |
| IQ3_M | 4,415 GB | 0,078458 | 88,034% | 0,074766 | 88,020% |
| IQ3_S | 4,371 GB | 0,076383 | 87,779% | 0,076484 | 87,892% |
| IQ3_XXS | 3,938 GB | 0,115587 | 84,770% | 0,124171 | 84,941% |
| Q2_K | 3,827 GB | 0,190871 | 80,201% | 0,216730 | 79,843% |
| IQ2_M | 3,607 GB | 0,211201 | 79,525% | 0,227132 | 79,490% |
| IQ2_S | 3,428 GB | 0,295163 | 75,922% | 0,316992 | 75,637% |
| IQ2_XS | 3,285 GB | 0,331195 | 74,294% | 0,370119 | 73,392% |
| IQ2_XXS | 3,102 GB | 0,467896 | 70,152% | 0,532009 | 68,951% |
| IQ1_M | 2,877 GB | 0,895060 | 59,260% | 0,985890 | 58,667% |
| IQ1_S | 2,743 GB | 1,270193 | 52,907% | 1,470507 | 49,265% |

## Requisitos de hardware
- Según la card, el modelo cabe en GPUs de 12 GB o más usando Q4_K_M (5,6 GB) más el proyector visual Q8_0 (0,62 GB), con contexto de hasta 256K en el hardware compatible.
- Tamaños de fichero por cuantización: desde 2,743 GB (IQ1_S) hasta 9,515 GB (Q8_0). Para Q6_K se necesitan 7,353 GB de pesos, y para Q8_0, 9,515 GB.
- Compatible con Apple Silicon Macs según la model card, aunque no se detallan modelos concretos ni cantidades de memoria unificada.
- Despliegue con llama.cpp: `llama-cli -hf Xylolabs/Qwen3.5-9B-GGUF:Q4_K_M --jinja` y `llama-mtmd-cli` para entrada multimodal.
- Versión mínima recomendada de llama.cpp: build b12343 o superior.
- Latencia y throughput no disponibles en la información proporcionada; el repositorio incluye un módulo de predicción multi-token que habilita decodificación especulativa.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de benchmarks estándar en la información proporcionada que permitan comparar este modelo con alternativas de la misma categoría. Los datos disponibles solo permiten comparar niveles de cuantización del propio modelo.

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-9B-GGUF | 8,95B | hasta 256K | Apache 2.0 | GGUF | Cuantizaciones múltiples con métricas KL publicadas; multimodal |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible en la información | no disponible en la información | no disponible en la información | Modelo base del que procede; pesos BF16 de referencia |

No se dispone de información sobre modelos comparables adicionales (por ejemplo, otras cuantizaciones GGUF del mismo Qwen3.5-9B) en la documentación proporcionada.

## Limitaciones y advertencias
- Los idiomas soportados según los metadatos son únicamente inglés y coreano; no se documenta el rendimiento en castellano ni en otros idiomas.
- La fidelidad cae rápidamente en cuantizaciones bajas: IQ1_S tiene un top-1 en WikiText-2 de 52,907%, por lo que no es recomendable para aplicaciones de precisión.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que dificulta evaluar la calidad del modelo frente a otros de su tamaño.
- El uso de cuantizaciones muy bajas (IQ2, IQ1) implica pérdida significativa de precisión y un riesgo de alucinación mayor; la card no cuantifica ese riesgo por tarea.
- El modelo base es Qwen3.5-9B con entrada de imagen; los ficheros mmproj son necesarios para visión, y la card no documenta límites de resolución de imagen.
- La licencia Apache 2.0 permite uso comercial, pero la card indica que el autor simplemente convirtió y cuantizó los pesos; conviene verificar la licencia del modelo base Qwen/Qwen3.5-9B antes de producción.
- La model card no detalla sesgos conocidos del modelo base ni composición del dataset de entrenamiento.
- La longitud de contexto de 256K depende del hardware; en equipos con poca memoria el contexto efectivo puede ser menor.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Model zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama.cpp build b12343: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Repositorio de Xylolabs (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
