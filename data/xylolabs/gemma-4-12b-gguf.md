# Xylolabs/gemma-4-12B-GGUF

## Resumen

`Xylolabs/gemma-4-12B-GGUF` es una colección de pesos cuantizados en formato GGUF del modelo `google/gemma-4-12B`, publicada por Xylolabs para su uso con `llama.cpp` y derivados. El modelo base tiene 11.907.350.576 parámetros (aproximadamente 12B) y está orientado a generación de texto conversacional en inglés y coreano. La cuantización cubre un rango amplio, desde Q8_0 (12,670 GB) hasta IQ1_S (2,984 GB), lo que permite desplegar el modelo en equipos con muy distintos presupuestos de memoria.

La relevancia de este repositorio reside en que ofrece variantes cuantizadas con métricas de fidelidad publicadas (divergencia KL y acuerdo top-1 frente a los pesos BF16) y una tabla explícita de recomendación de fichero según hardware, además de proyecciones multimodales (`mmproj`) para entrada de visión y audio mediante `llama-mtmd-cli`. El repositorio acumula 26.636 descargas y está publicado bajo licencia Apache 2.0.

El modelo base pertenece a la familia Gemma 4 de Google y está etiquetado con el identificador arXiv `2607.02770` en los metadatos del Hub, aunque la información disponible no detalla el contenido del artículo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4; la model card no detalla la arquitectura interna) |
| Parámetros totales | 11.907.350.576 (aproximadamente 12B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la tabla de recomendación de hardware de la model card) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, Q3_K_M, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, Q2_K, IQ1_M, IQ1_S |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros `mmproj` GGUF para visión y audio) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `google/gemma-4-12B`: no se especifica si es un transformer denso, MoE o híbrido, ni el número de capas, cabezas de atención o dimensión de embedding. Tampoco se detalla el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO).

Lo que sí documenta la model card es el proceso de cuantización realizado por Xylolabs: se generan pesos GGUF de texto a partir del modelo base, omitiendo las proyecciones de entrada de visión y audio en los ficheros principales, que se distribuyen por separado como `mmproj-gemma-4-12B-BF16.gguf` (0,175 GB) y `mmproj-gemma-4-12B-Q8_0.gguf` (0,159 GB). Se incluye un fichero `gemma-4-12B.imatrix` (15,00 MB) para la cuantización con importance matrix. Las variantes por debajo de 4,5 bpw están marcadas como pendientes y destinadas a entornos con memoria limitada. La model card indica que se requiere `llama.cpp` b8730 o superior.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Entrada multimodal de visión y audio mediante los ficheros `mmproj` y `llama-mtmd-cli` (las proyecciones se distribuyen aparte de los pesos de texto).
- Ejecución local con `llama.cpp` y herramientas compatibles (se menciona `llama-completion` y `llama-mtmd-cli`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Soporte de cuantización con importance matrix (`imatrix`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo de razonamiento extendido ni otros modos especiales.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de consumo: con `gemma-4-12B-Q4_K_M.gguf` (7,381 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K, según la tabla del autor, lo que permite asistentes conversacionales privados sin conexión a la nube.
- Despliegue en equipos con memoria unificada (Mac Studio M5 Max/Ultra, DGX Spark): la variante Q8_0 (12,670 GB) se recomienda para estos sistemas con contexto de 32K, adecuada para prototipado e investigación local.
- Aplicaciones multilingües inglés-coreano: el modelo declara soporte para ambos idiomas, por lo que es apto para atención al cliente o generación de contenido en esos dos mercados.
- Procesamiento de documentos con entrada visual: usando `mmproj-gemma-4-12B-BF16.gguf` junto con `llama-mtmd-cli` se puede alimentar el modelo con imágenes para tareas de descripción o extracción de información, siempre que el caso no requiera audio de alta fidelidad.
- Entornos con restricciones severas de memoria: las variantes IQ2/IQ1 (desde 2,984 GB en IQ1_S) permiten ejecutar el modelo en hardware muy limitado, a costa de una degradación notable de fidelidad (top-1 del 73,250% en Q2_K frente al 98,137% de Q8_0).
- Evaluación comparativa de cuantizaciones: la model card publica métricas de divergencia KL y acuerdo top-1 por cuantización, útil para equipos que necesitan justificar la elección de un fichero concreto en producción.
- Integración en pipelines de generación de texto con `llama.cpp`: la compatibilidad con la versión b8730 o superior permite usar el modelo en servicios que ya emplean esta librería.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de la cuantización frente a los pesos BF16, promediando WikiText-2 y texto crudo reservado:

| Cuantización | Tamaño | KL WikiText-2 | top-1 WikiText-2 | KL held-out | top-1 held-out | KL medio | top-1 medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 12,670 GB | 0,002641 | 98,196% | 0,004226 | 98,078% | 0,0034335 | 98,137% | 5/7 |
| Q6_K | 9,786 GB | 0,006105 | 97,069% | 0,008533 | 96,569% | 0,007319 | 96,819% | 4/7 |
| Q5_K_M | 8,547 GB | 0,012492 | 95,824% | 0,017216 | 95,412% | 0,014854 | 95,618% | 5/7 |
| Q4_K_M | 7,381 GB | 0,036705 | 93,363% | 0,048709 | 92,451% | 0,042707 | 92,907% | 5/7 |
| Q4_K_S | 7,024 GB | 0,042997 | 92,794% | 0,057802 | 91,490% | 0,0503995 | 92,142% | 5/7 |
| IQ4_XS | 6,635 GB | 0,051350 | 92,078% | 0,069030 | 89,000% | 0,060190 | 90,539% | 4/7 |
| Q3_K_M | 6,087 GB | 0,127171 | 86,873% | 0,174189 | 83,843% | 0,150680 | 85,358% | 5/7 |
| Q2_K | 4,830 GB | 0,436462 | 76,696% | 0,607151 | 69,804% | 0,5218065 | 73,250% | 6/7 |

No se han publicado resultados de benchmarks de tareas (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 2,984 GB (IQ1_S) hasta 12,670 GB (Q8_0) solo en pesos; hay que añadir el contexto KV cache para 32K de ventana.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB, Q8_0 con 32K), RTX 5090 (32 GB, Q8_0), RTX 6000 Ada o 2 x 24 GB (48 GB, Q8_0), H100 (80 GB, Q8_0), RTX PRO 6000 Blackwell GDDR7 (96 GB, Q8_0), DGX Spark (128 GB unificada, Q8_0), Mac Studio M5 Max (128 GB unificada, Q8_0), GPU de centro de datos de 141 GB (Q8_0), B200 (192 GB, Q8_0), Mac Studio M5 Ultra (256 GB y 512 GB unificadas, Q8_0) y B300 HBM3e (288 GB, Q8_0).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q8_0 a 32K de contexto; las variantes Q4 y Q5 permiten además dejar margen para contexto más amplio o batching.
- Opciones de despliegue: `llama.cpp` b8730 o superior (`llama-completion`, `llama-mtmd-cli` para multimodal); el Hub marca el repositorio como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Las alternativas de la misma categoría (cuantizaciones GGUF de modelos de ~12B para `llama.cpp`) no aparecen documentadas en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo entrenado por Google con datos no detallados en la información disponible, no se pueden evaluar sesgos específicos.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual en la información disponible.
- Idiomas: solo se declaran inglés y coreano; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Las cuantizaciones por debajo de 4,5 bpw (IQ3, IQ2, IQ1) están marcadas como pendientes y destinadas a entornos con memoria limitada; la fidelidad cae drásticamente (top-1 del 73,250% en Q2_K frente al 98,137% en Q8_0), por lo que no son recomendables para producción sensible a la calidad.
- Licencia Apache 2.0: permite uso comercial, pero es necesario revisar los ficheros `LICENSE` y `NOTICE` del repositorio y la licencia del modelo base `google/gemma-4-12B` (no detallada en la información disponible).
- Las proyecciones de visión y audio se distribuyen en ficheros `mmproj` separados; sin ellos, el modelo GGUF principal solo procesa texto.
- Requiere `llama.cpp` b8730 o superior; versiones anteriores pueden no cargar correctamente los pesos.
- El repositorio ocupa 108,5 GB en total, por lo que descargar todas las variantes no es práctico en discos pequeños.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Model card del modelo base (commit referenciado): https://huggingface.co/google/gemma-4-12B/blob/1a2c7729392586f5ecddae8807ee2ef741eabb9a/README.md
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Referencia arXiv en metadatos: arxiv:2607.02770 (contenido no disponible en la información proporcionada)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
