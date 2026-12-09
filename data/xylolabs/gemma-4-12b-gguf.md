# Xylolabs/gemma-4-12B-GGUF

## Resumen

Xylolabs/gemma-4-12B-GGUF es una compilación de pesos cuantizados en formato GGUF del modelo google/gemma-4-12B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 11.907.350.576 parámetros (aproximadamente 11,9 mil millones) desarrollado por Google, y esta versión se distribuye con licencia Apache 2.0. El repositorio contiene ocho cuantizaciones (desde Q8_0 hasta Q2_K) junto con dos proyecciones multimodales (mmproj) en BF16 y Q8_0, además de un fichero imatrix.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 12B en hardware de consumo y estaciones de trabajo con un equilibrio medido entre tamaño y fidelidad respecto a los pesos BF16 originales. El autor publica métricas de divergencia KL y de coincidencia top-1 frente a BF16, así como velocidades medidas en un MacBook Pro con M5 Max, lo que facilita la selección de la cuantización adecuada según el hardware disponible.

La model card indica que las proyecciones de entrada de visión y audio fueron omitidas en los pesos de texto, aunque se incluyen ficheros mmproj para entrada multimodal con llama-mtmd-cli. El contexto recomendado en las tablas de hardware es de 32K tokens. Los idiomas declarados en los tags son inglés (en) y coreano (ko).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B); cuantizacion GGUF para llama.cpp |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (contexto recomendado en las tablas de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero imatrix incluido |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B, un transformer de 11,9B parámetros. Esta publicación no entrena el modelo: cuantiza los pesos originales a GGUF para su ejecución con llama.cpp (versión b8730 o superior). Las proyecciones de entrada de visión y audio fueron omitidas de los pesos de texto, pero se distribuyen ficheros mmproj (BF16 de 0,175 GB y Q8_0 de 0,159 GB) para entrada multimodal mediante llama-mtmd-cli.

El autor incluye un fichero imatrix (15,00 MB) que se emplea en el proceso de cuantización para preservar la fidelidad de los pesos. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineamiento), por lo que esos aspectos deben consultarse en la model card upstream de google/gemma-4-12B. La model card referencia un informe técnico en arXiv (2607.02770).

## Capacidades

- Generación de texto: pipeline text-generation con pesos cuantizados para llama.cpp.
- Entrada multimodal: soporte de visión y audio mediante los ficheros mmproj y llama-mtmd-cli (las proyecciones de entrada no están en los pesos de texto).
- Idiomas: inglés (en) y coreano (ko) declarados en los tags.
- Ejecución local: compatible con llama.cpp b8730 o superior y con endpoints compatibles (tag endpoints_compatible).
- Cuantización con imatrix: fichero imatrix incluido para preservar fidelidad en la cuantización.
- Modo de generación determinista: el ejemplo de la model card usa --temp 0.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo: con la cuantización Q8_0 (12,670 GB) se puede ejecutar el modelo con contexto de 32K en GPUs de 24 GB o más, como RTX 4090 o RTX 3090, según la tabla de hardware del autor.
- Despliegue en GPU de consumo: la cuantización Q4_K_M (7,381 GB) permite ejecutar el modelo en tarjetas con 8-12 GB de VRAM, manteniendo una coincidencia top-1 del 92,907% respecto a BF16 según las métricas publicadas.
- Generación de texto en Mac con memoria unificada: el autor mide 52,44 tok/s de generación y 1715,66 tok/s de procesamiento de prompt con Q4_K_M en un MacBook Pro M5 Max de 128 GB, lo que lo hace adecuado para asistentes locales en portátiles de gama alta.
- Procesamiento multimodal local: usando los ficheros mmproj con llama-mtmd-cli se puede pasar imagen o audio al modelo para tareas de descripción o respuesta a consultas multimodales, siempre que el runtime lo soporte.
- Prototipado y evaluación de cuantizaciones: la tabla de accuracy (KL y top-1 frente a BF16) permite elegir la cuantización según el compromiso tamaño/fidelidad, útil para pipelines de evaluación reproducibles.
- Aplicaciones en inglés y coreano: los idiomas declarados permiten su uso en tareas de generación de texto en esos dos idiomas, aunque no se detallan evaluaciones por idioma.
- Servicio compatible con endpoints: el tag endpoints_compatible sugiere integración con APIs compatibles, útil para desplegar el modelo detrás de una interfaz HTTP en entornos de desarrollo.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a los pesos BF16 (WikiText-2 y texto crudo reservado), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | KL WikiText-2 | top-1 WikiText-2 | KL held-out | top-1 held-out | KL medio | top-1 medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 12,670 GB | 0,002641 | 98,196% | 0,004226 | 98,078% | 0,0034335 | 98,137% | 5/7 |
| Q6_K | 9,786 GB | 0,006105 | 97,069% | 0,008533 | 96,569% | 0,007319 | 96,819% | 4/7 |
| Q5_K_M | 8,547 GB | 0,012492 | 95,824% | 0,017216 | 95,412% | 0,014854 | 95,618% | 5/7 |
| Q4_K_M | 7,381 GB | 0,036705 | 93,363% | 0,048709 | 92,451% | 0,042707 | 92,907% | 5/7 |
| Q4_K_S | 7,024 GB | 0,042997 | 92,794% | 0,057802 | 91,490% | 0,0503995 | 92,142% | 5/7 |
| IQ4_XS | 6,635 GB | 0,051350 | 92,078% | 0,069030 | 89,000% | 0,060190 | 90,539% | 4/7 |
| Q3_K_M | 6,087 GB | 0,127171 | 86,873% | 0,174189 | 83,843% | 0,150680 | 85,358% | 5/7 |
| Q2_K | 4,830 GB | 0,436462 | 76,696% | 0,607151 | 69,804% | 0,5218065 | 73,250% | 6/7 |

Velocidad medida (MacBook Pro 14 pulgadas, M5 Max, 128 GB, llama-bench b12110, Metal, Q4_K_M):

| Profundidad | Prompt processing | Generacion | Contexto configurado |
|---|---:|---:|---:|
| 0 tokens | 1715,66 tok/s | 52,44 tok/s | 32K |
| 4096 tokens | 1311,36 tok/s | 49,29 tok/s | 32K |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,830 GB (Q2_K) y 12,670 GB (Q8_0) para los pesos; el contexto adicional consume memoria según el runtime y la longitud de contexto.
- GPU recomendadas: el autor propone Q8_0 con 32K de contexto en RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB) y B300 (288 GB).
- Cabe en GPU de consumo: sí; Q4_K_M (7,381 GB) y Q4_K_S (7,024 GB) son adecuadas para tarjetas de 8-12 GB, e IQ4_XS (6,635 GB) para 8 GB.
- Opciones de despliegue: llama.cpp (b8730 o superior), llama-completion, llama-mtmd-cli para multimodal, llama-bench para medición; el tag endpoints_compatible sugiere compatibilidad con endpoints.
- Latencia y throughput: en MacBook Pro M5 Max con Q4_K_M, 52,44 tok/s de generación a profundidad 0 y 49,29 tok/s a profundidad 4096; prompt processing de 1715,66 tok/s y 1311,36 tok/s respectivamente.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de tareas de modelos comparables, por lo que la comparación se limita a aspectos de formato y licencia.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-12B-GGUF | 11,9B | 32K (recomendado) | GGUF | apache-2.0 | Hugging Face, llama.cpp |
| google/gemma-4-12B (BF16) | 11,9B | no disponible | safetensors (presumible) | no disponible en la informacion | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 11,9B | no disponible | GGUF | según autor | no disponible |

No se han encontrado en la información disponible modelos comparables con datos de benchmarks para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Las proyecciones de entrada de visión y audio fueron omitidas de los pesos de texto; el uso multimodal requiere los ficheros mmproj y un runtime compatible (llama-mtmd-cli).
- La cuantización introduce degradación: Q2_K presenta un top-1 medio del 73,250% y Q3_K_M del 85,358% frente a BF16, lo que puede ser insuficiente para tareas sensibles a la fidelidad.
- Idiomas declarados limitados a inglés y coreano; no se detalla cobertura de otros idiomas.
- El contexto recomendado en las tablas de hardware es de 32K; no se especifica si el modelo soporta longitudes mayores.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad en la información proporcionada.
- La licencia es Apache 2.0 según los metadatos y la model card; deben revisarse los ficheros LICENSE y NOTICE del repositorio para conocer los avisos aplicables.
- El modelo base es de Google; deben consultarse los términos del modelo upstream para usos derivados.
- Requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar los ficheros correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Model card upstream (commit referenciado): https://huggingface.co/google/gemma-4-12B/blob/1a2c7729392586f5ecddae8807ee2ef741eabb9a/README.md
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
