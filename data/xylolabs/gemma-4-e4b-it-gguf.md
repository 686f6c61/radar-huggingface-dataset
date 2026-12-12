# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen

Gemma 4 E4B IT GGUF es la versión cuantizada en formato GGUF del modelo google/gemma-4-E4B-it, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de la familia Gemma 4 de Google, con 7.518.069.290 parámetros totales según los pesos en safetensors del modelo original. Esta distribución concreta elimina las torres de visión y audio del modelo base, por lo que se centra exclusivamente en generación de texto conversacional.

La relevancia de esta ficha radica en que ofrece un conjunto amplio de cuantizaciones (desde Q6_K hasta IQ1_S) con métricas de degradación publicadas frente a la referencia BF16, lo que permite elegir el equilibrio entre tamaño y fidelidad de forma informada. El repositorio incluye además el fichero imatrix empleado para las cuantizaciones IQ, y proyectores multimodales separados (mmproj) que, aunque las torres están omitidas en los pesos principales, permiten habilitar entrada multimodal en llama.cpp.

La licencia Apache-2.0 y la compatibilidad con llama.cpp (release b12531 o posterior) facilitan su despliegue tanto en entornos locales como en servidores. Los idiomas declarados son inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); torres de visión y audio omitidas en esta distribución |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye fichero imatrix y proyectores mmproj en BF16 y Q8_0 |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un transformer de la familia Gemma 4 con 7.518.069.290 parámetros totales. Esta publicación es una cuantización GGUF: no se ha reentrenado ni fine-tuneado el modelo, sino que se han convertido los pesos originales a formatos de precisión reducida para llama.cpp. Las torres de visión y audio del modelo base se han omitido en los pesos principales, aunque el repositorio incluye proyectores multimodales (`mmproj-gemma-4-E4B-it-BF16.gguf` y `mmproj-gemma-4-E4B-it-Q8_0.gguf`) para su uso con `llama-mtmd-cli`.

Las cuantizaciones IQ se han generado empleando un fichero imatrix (`gemma-4-E4B-it.imatrix`, 8,89 MB), lo que permite asignar bits de forma más eficiente a las capas sensibles. El autor publica métricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, conversaciones retenidas con la plantilla de chat del modelo y un conjunto held-out adicional. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni sobre procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Modo thinking configurable: se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'` para respuestas directas.
- Soporte multimodal (visión y audio) al cargar los ficheros mmproj con `llama-mtmd-cli`, aunque las torres no están en los pesos principales.
- Compatibilidad con la plantilla de chat Jinja (`--jinja`).
- Idiomas: inglés y coreano.
- Integración con llama.cpp (CLI y servidor).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni razonamiento multi-paso agéntico.

## Casos de uso

- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (4,98 GB) o Q5_K_M (5,48 GB) el modelo cabe en GPUs de consumo con 8 GB de VRAM, permitiendo asistentes conversacionales privados sin conexión.
- Servicio de chat en servidor: `llama-server` con la cuantización Q6_K (7,07 GB) ofrece la mayor fidelidad frente a BF16 (KL de 0,005638 en WikiText-2) para atender conversaciones multi-turno con plantilla Jinja.
- Procesamiento de documentos con imágenes: cargando `mmproj-gemma-4-E4B-it-Q8_0.gguf` con `llama-mtmd-cli` se habilita la entrada visual para tareas de descripción o extracción de información de capturas e imágenes.
- Entornos con memoria muy limitada: las cuantizaciones IQ2_XXS (3,15 GB) o IQ1_S (2,93 GB) permiten ejecutar el modelo en hardware con poca VRAM o en CPU, aceptando la degradación documentada (top-1 del 85,1 % para IQ2_M en WikiText-2).
- Traducción y asistencia bilingüe inglés-coreano: el modelo declara soporte de ambos idiomas, adecuado para herramientas internas de atención en esas lenguas.
- Prototipado e investigación: el conjunto de cuantizaciones con métricas KL y top-1 publicadas permite estudiar el impacto de la precisión reducida en la calidad de salida de forma reproducible.
- Respuestas directas sin razonamiento extendido: desactivando el modo thinking se obtienen salidas más rápidas para tareas de clasificación o resumen simple.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) para cada cuantización:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 3,643 GB | 0,116908 | 86,627 % | 0,097999 | 90,284 % | 0,114853 | 88,618 % |
| IQ3_M | 3,717 GB | 0,101507 | 87,417 % | 0,086792 | 90,873 % | 0,104041 | 89,147 % |
| Q3_K_M | 4,058 GB | 0,064535 | 89,745 % | 0,061062 | 91,863 % | 0,061970 | 91,382 % |
| IQ4_XS | 4,715 GB | 0,027604 | 93,299 % | 0,027729 | 94,676 % | 0,026384 | 94,304 % |
| Q4_K_S | 4,845 GB | 0,027684 | 93,275 % | 0,023422 | 95,078 % | 0,024669 | 94,627 % |
| Q4_K_M | 4,977 GB | 0,022757 | 94,020 % | 0,020117 | 95,412 % | 0,019967 | 95,020 % |
| Q5_K_M | 5,482 GB | 0,013250 | 95,319 % | 0,010749 | 96,578 % | 0,011395 | 96,255 % |
| Q5_K_S | 5,405 GB | 0,014282 | 95,020 % | 0,011529 | 96,343 % | 0,012316 | 96,098 % |
| Q6_K | 7,073 GB | 0,005638 | 96,961 % | 0,004307 | 98,108 % | 0,004469 | 97,549 % |
| IQ2_M | 3,545 GB | 0,145291 | 85,123 % | 0,120633 | 88,990 % | 0,138921 | 87,559 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a BENCHMARKS.md para comparativas con cuantizaciones rivales.

## Requisitos de hardware

- VRAM estimada: entre ~3 GB (IQ1_S, 2,93 GB) y ~8 GB (Q8_0, 8,03 GB) para los pesos; añadir espacio para el contexto KV según la longitud configurada (el ejemplo oficial usa 8192 tokens).
- Cuantizaciones Q4_K_M (4,98 GB) y Q5_K_M (5,48 GB): aptas para GPUs de consumo con 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070).
- Q6_K (7,07 GB) y Q8_0 (8,03 GB): recomendables en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) o superiores.
- Cuantizaciones IQ2/IQ1 (2,9-3,6 GB): viables en GPUs de 4-6 GB o incluso en CPU, con degradación documentada.
- Para entrada multimodal, sumar el tamaño del proyector: 0,560 GB (Q8_0) o 0,992 GB (BF16).
- Despliegue: llama.cpp release b12531 o posterior (`llama-cli`, `llama-server`, `llama-mtmd-cli`). El autor indica compilación con `-DGGML_CUDA=ON` para GPUs NVIDIA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-GGUF | 7.518.069.290 | no disponible | Apache-2.0 | GGUF | Cuantizaciones con métricas KL/top-1 publicadas; sin torres de visión/audio en pesos |
| google/gemma-4-E4B-it | 7.518.069.290 | no disponible | Apache-2.0 | safetensors | Modelo base original, incluye visión y audio |
| Otras cuantizaciones GGUF de gemma-4-E4B-it | 7.518.069.290 | no disponible | Apache-2.0 | GGUF | El autor publica comparativa en BENCHMARKS.md; datos concretos no disponibles en esta información |

No se dispone de información sobre modelos alternativos de otros desarrolladores con los que comparar directamente en la documentación proporcionada.

## Limitaciones y advertencias

- Esta distribución omite las torres de visión y audio de los pesos principales; la multimodalidad requiere cargar los ficheros mmproj y usar `llama-mtmd-cli`, no `llama-cli` estándar.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_S, IQ3_XXS, IQ2_*, IQ1_*) están marcadas por el autor como "for memory-limited use" y presentan degradación notable (top-1 del 85,1 % en IQ2_M frente a BF16 en WikiText-2).
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- No se documenta soporte de tool calling ni de flujos agénticos; verificar antes de usarlo en pipelines que dependan de function calling.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se publican evaluaciones de factualidad en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base google/gemma-4-E4B-it por si imponen condiciones adicionales.
- Requiere llama.cpp b12531 o posterior; versiones anteriores pueden no cargar correctamente los pesos o la plantilla de chat.
- Los ficheros marcados como "pending" (IQ4_NL, Q8_0, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) pueden no estar disponibles o estar en proceso de publicación en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF/blob/main/LICENSE
- llama.cpp (rama b12531): https://github.com/ggml-org/llama.cpp/tree/b12531
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF/blob/main/BENCHMARKS.md
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
