# Xylolabs/gemma-4-31B-GGUF

## Resumen

Xylolabs/gemma-4-31B-GGUF es una distribución de pesos cuantizados en formato GGUF del modelo google/gemma-4-31B, preparada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 30.697.345.596 parámetros (aproximadamente 30,7 mil millones) desarrollado por Google, y esta versión GGUF omite la torre de visión del modelo original, por lo que se orienta exclusivamente a generación de texto.

El repositorio ofrece ocho variantes de cuantización (desde Q8_0 de 32,64 GB hasta Q3_K_M de 15,29 GB), además de una importance matrix (imatrix) de 27,56 MB que se emplea para mejorar la calidad de las cuantizaciones de menor precisión. La model card incluye una tabla comparativa de precisión frente a los pesos BF16, medida mediante divergencia KL sobre WikiText-2 y texto retenido, así como comparaciones con cuantizaciones de terceros como mradermacher, ggml-org y axteam.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~31B parámetros en hardware de consumo (una RTX 4090 de 24 GB puede correr la variante Q3_K_M con contexto de 32K) manteniendo una fidelidad alta respecto a BF16: Q8_0 alcanza un 98,6 % de coincidencia top-1 con los pesos originales. La licencia Apache 2.0 facilita su uso comercial, aunque conviene revisar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-31B); pesos en formato GGUF para llama.cpp |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la guía de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M; incluye imatrix |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors como formato del modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-31B, un transformer de aproximadamente 30,7 mil millones de parámetros. Esta distribución GGUF conserva únicamente los pesos de texto y omite explícitamente la torre de visión del modelo original, según indica la model card. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica principal de esta distribución es el proceso de cuantización con importance matrix (imatrix), generada el 2026-11-29 y utilizada para calibrar las cuantizaciones de baja precisión. La model card documenta la fidelidad de cada variante mediante divergencia KL y coincidencia top-1 frente a los pesos BF16, lo que permite elegir el nivel de cuantización según el equilibrio deseado entre tamaño y calidad. Se requiere llama.cpp build b8730 o superior para ejecutar los ficheros.

## Capacidades

- Generación de texto en inglés y coreano (idiomas declarados en la model card).
- Razonamiento y respuesta a instrucciones heredados del modelo base gemma-4-31B.
- Ejecución local mediante llama.cpp en CPU, GPU o modo híbrido.
- Compatible con endpoints (tag endpoints_compatible), lo que permite servir el modelo mediante infraestructura compatible con llama.cpp.
- No incluye capacidades de visión: la torre de visión fue omitida en esta distribución.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües adicionales más allá de en y ko: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: usar Q3_K_M (15,3 GB) en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K para asistentes de texto privados sin conexión a servicios en la nube.
- Servicio de generación de texto en servidor único: con una H100 de 80 GB o una H200 de 141 GB se puede cargar Q8_0 (32,6 GB) y atender peticiones concurrentes con la máxima fidelidad respecto a BF16.
- Prototipado y evaluación de pipelines: la disponibilidad de ocho niveles de cuantización permite medir el impacto de la precisión en la calidad de salida antes de fijar una variante para producción.
- Procesamiento de documentos largos en inglés o coreano: la ventana de 32K permite resumir o extraer información de contratos, informes o hilos de conversación extensos.
- Entornos con memoria unificada (Mac Studio M5 Max/Ultra, DGX Spark): ejecutar Q8_0 en 128 GB o más de memoria unificada para desarrollo y pruebas sin GPU dedicada.
- Generación de texto en pipelines de CI o herramientas CLI: integración mediante llama-completion en scripts de automatización, pruebas de regresión o generación de documentación técnica.
- Investigación sobre cuantización: el repositorio incluye imatrix y tablas de divergencia KL que sirven como referencia para estudiar el efecto de distintas estrategias de cuantización (propias frente a mradermacher, ggml-org y axteam).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 61,413 GB | — | — | — | — | 5/7 |
| Q8_0 | 32,636 GB | 0,001502 | 98,647 % | 0,001466 | 98,843 % | 5/7 |
| Q6_K | 25,201 GB | 0,003033 | 97,765 % | 0,003066 | 98,078 % | 5/7 |
| Q5_K_M | 21,846 GB | 0,005631 | 97,078 % | 0,006455 | 96,941 % | 5/7 |
| Q4_K_M | 18,687 GB | 0,017493 | 94,775 % | 0,017948 | 95,098 % | 5/7 |
| IQ4_XS | 16,736 GB | 0,023972 | 93,588 % | 0,030353 | 93,333 % | 5/7 |
| Q3_K_M | 15,287 GB | 0,065676 | 90,039 % | 0,075044 | 90,020 % | 5/7 |

Comparación con cuantizaciones de terceros (extracto):

| Origen | Cuantizacion | WikiText-2 KL | Top-1 | Answer check |
|---|---|---:|---:|---:|
| mradermacher | Q8_0 | 0,001502 | 98,647 % | 5/7 |
| mradermacher | Q4_K_M | 0,032388 | 93,157 % | 5/7 |
| mradermacher | Q3_K_M | 0,115788 | 87,990 % | 4/7 |
| mradermacher | Q2_K | 1,463573 | 57,520 % | 4/7 |
| axteam | Q4_K_M | 0,032388 | 93,157 % | 5/7 |

Las cuantizaciones propias de Xylolabs con imatrix muestran menor divergencia KL que las de mradermacher en los mismos niveles (por ejemplo, Q4_K_M: 0,017493 frente a 0,032388). La variante Q2_K de mradermacher degrada gravemente la calidad (top-1 del 57,5 %), por lo que no se recomienda.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,3 GB (Q3_K_M), 16,7 GB (IQ4_XS), 18,7 GB (Q4_K_M), 21,8 GB (Q5_K_M), 25,2 GB (Q6_K), 32,6 GB (Q8_0); hay que sumar la memoria para el contexto KV.
- GPU recomendadas según la model card: RTX 4090/3090 (24 GB) con Q3_K_M y 32K de contexto; RTX 5090 (32 GB) con Q5_K_M; RTX 6000 Ada o 2×24 GB con Q8_0; H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con Q8_0.
- Cabe en GPU de consumo: sí, la RTX 4090/3090 puede ejecutar Q3_K_M con 32K de contexto; la RTX 5090 puede con Q5_K_M.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256/512 GB) pueden cargar Q8_0 con 32K de contexto.
- Opciones de despliegue: llama.cpp (build b8730 o superior), con binario llama-completion; el tag endpoints_compatible sugiere compatibilidad con servidores de inferencia basados en llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-GGUF | ~30,7B | 32K | Apache 2.0 | GGUF (7 cuantizaciones + imatrix) | Distribución cuantizada con tabla de fidelidad KL |
| mradermacher (gemma-4-31B) | ~30,7B | no disponible | Apache 2.0 (heredada) | GGUF (incluye Q2_K e i1-*) | Mayor divergencia KL en niveles equivalentes |
| ggml-org (gemma-4-31B) | ~30,7B | no disponible | Apache 2.0 (heredada) | GGUF (Q8_0 en la tabla) | Solo Q8_0 documentado en la comparativa |
| axteam (gemma-4-31B) | ~30,7B | no disponible | Apache 2.0 (heredada) | GGUF (Q8_0, Q4_K_M) | Resultados idénticos a mradermacher en Q4_K_M |

No se dispone de comparación con modelos de otros proveedores del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión del modelo base fue omitida, por lo que no puede procesar imágenes.
- Idiomas limitados a inglés y coreano según la model card; el rendimiento en castellano no está documentado.
- Las cuantizaciones bajas degradan la calidad de forma notable: Q3_K_M baja al 90 % de top-1 y Q2_K (de terceros) al 57,5 %.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de veracidad en esta distribución.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, pero conviene verificar las condiciones del modelo base google/gemma-4-31B antes de uso comercial, ya que la model card remite a los ficheros LICENSE y NOTICE.
- Requiere llama.cpp build b8730 o superior; versiones anteriores pueden no cargar los pesos correctamente.
- El tamaño del repositorio (148,2 GB) implica una descarga considerable si se quieren todas las variantes.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en producción sin validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
