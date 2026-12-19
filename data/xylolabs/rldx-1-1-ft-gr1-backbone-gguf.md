# Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF

## Resumen

RLDX-1.1-FT-GR1-Backbone-GGUF es una cuantización en formato GGUF del backbone (columna vertebral) del modelo RLWRLD/RLDX-1.1-FT-GR1, publicada por Xylolabs. Se trata de un recorte específico: conserva únicamente el decodificador Qwen3-VL de 18 capas y la torre de visión de 27 bloques, y elimina 183 tensores (2,66 GB) correspondientes a las cabezas de movimiento, MSAT, embodiment y acción. El resultado no es un modelo conversacional ni una política robótica completa, sino un extractor de características pensado para obtener embeddings de la capa 17 mediante llama.cpp.

La relevancia de esta publicación es práctica: permite ejecutar el backbone visual-lenguaje de un modelo robótico de ~4.730 millones de parámetros en hardware modesto, con cuantizaciones desde Q2_K (2,01 GB) hasta Q8_0 (5,035 GB), manteniendo una fidelidad muy alta en los embeddings de la capa 17 (coseno de 0,99997 en Q8_0 y 0,99976 en Q4_K_M frente al backbone en BF16). Es un caso claro de destilación de un componente de un sistema mayor para tareas de extracción de features, no para generación de texto ni control de robots.

El modelo hereda la licencia RLWRLD Model License v2.0 (no comercial sin permiso escrito), mientras que los componentes Qwen3-VL subyacentes permanecen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (decodificador de 18 capas + torre de visión de 27 bloques), backbone-only |
| Parametros totales | 4.732.314.112 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | RLWRLD Model License v2.0 (no comercial sin permiso escrito); componentes Qwen3-VL bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj en BF16 y Q8_0 e imatrix |

## Arquitectura y entrenamiento

El modelo base RLWRLD/RLDX-1.1-FT-GR1 es un modelo multimodal de tipo Qwen3-VL adaptado a robótica, con un decodificador de 18 capas y una torre de visión de 27 bloques. Esta publicación de Xylolabs extrae únicamente ese backbone y lo cuantiza a GGUF para su uso con llama.cpp en modo `--embeddings` con pooling medio. Se han omitido 183 tensores (2,66 GB) correspondientes a las cabezas de movimiento, MSAT, embodiment y acción, documentados en `OMITTED-TENSORS.tsv`.

La cuantización se ha calibrado con un fichero imatrix (`RLDX-1.1-FT-GR1-Backbone.imatrix.gguf`) y se acompaña de sidecars de proyección multimodal `mmproj-RLDX-1.1-FT-GR1-Backbone-BF16.gguf` (1,16 GB) y `mmproj-RLDX-1.1-FT-GR1-Backbone-Q8_0.gguf` (0,75 GB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Extracción de características (feature extraction): genera embeddings de la capa 17 del decodificador, aptos para downstream tasks de visión-lenguaje.
- Procesamiento multimodal: incluye torre de visión de 27 bloques y sidecars mmproj para entrada de imagen junto con texto.
- Compatibilidad con llama.cpp mediante el soporte `qwen3vl` y el modo `--embeddings --pooling mean`.
- Integración con endpoints compatibles (tag `endpoints_compatible`).
- No soporta generación de acciones robóticas ni chat: las cabezas de acción y movimiento fueron eliminadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no disponibles (el modelo está recortado a backbone).

## Casos de uso

- Extracción de embeddings visuales para búsqueda y recuperación: usar el backbone con `--embeddings --pooling mean` para indexar imágenes y texto en un espacio común de 18 capas, aprovechando la fidelidad de la capa 17 (coseno 0,99976 en Q4_K_M).
- Clasificación downstream sobre representaciones preentrenadas: congelar el backbone y entrenar cabezas ligeras (clasificación de escenas, detección de objetos, atributos) sobre los embeddings de la capa 17, reduciendo coste de entrenamiento frente a un VLM completo.
- Prototipado de pipelines robóticos sin GPU de datacenter: emplear la versión Q4_K_M (2,957 GB) o IQ4_XS (2,714 GB) en equipos con 8-12 GB de VRAM para validar representaciones antes de desplegar la política completa en Tenstorrent Tensix.
- Servidor de features para sistemas de recomendación visual: desplegar `llama-server` con pooling medio y consumir los embeddings por HTTP desde un microservicio, con latencia baja al caber en GPU consumer.
- Investigación en representaciones multimodales: comparar la capa 17 del backbone cuantizado frente a BF16 usando los probes publicados (12 probes de embedding de capa 17) para estudiar el efecto de la cuantización en tareas downstream.
- Evaluación de cuantizaciones en entornos limitados: utilizar las variantes Q2_K (2,010 GB) e IQ3_XXS (2,044 GB) para medir el compromiso entre tamaño y calidad (KL medio de 0,42 y 0,38 respectivamente) en dispositivos con poca memoria.
- Análisis de similitud semántica imagen-texto: alimentar pares imagen-texto y calcular similitud coseno entre embeddings para tareas de alineamiento o filtrado de datos.

## Benchmarks y rendimiento

Los datos publicados comparan cada cuantización frente al backbone en BF16, medidos en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat, texto reservado y 12 probes de embedding de capa 17.

| Cuantizacion | Tamano | KL medio | Coseno emb. capa 17 (nRMSE) |
|---|---:|---:|---:|
| Q8_0 | 5,035 GB | 0,00789 | 0,99997 (0,0081) |
| Q6_K | 3,888 GB | 0,01063 | 0,99997 (0,0078) |
| Q5_K_M | 3,409 GB | 0,01758 | 0,99993 (0,0115) |
| Q4_K_M | 2,957 GB | 0,04786 | 0,99976 (0,0212) |
| IQ4_NL | 2,840 GB | 0,05968 | 0,99967 (0,0245) |
| IQ4_XS* | 2,714 GB | 0,06125 | 0,99968 (0,0243) |
| Q3_K_M* | 2,464 GB | 0,14137 | 0,99924 (0,0373) |
| IQ3_M* | 2,349 GB | 0,20126 | 0,99889 (0,0451) |
| IQ3_XXS* | 2,044 GB | 0,38057 | 0,99785 (0,0631) |
| Q2_K* | 2,010 GB | 0,42027 | 0,99728 (0,0718) |

Las variantes marcadas con asterisco están por debajo de 4,5 bpw y están pensadas para entornos con memoria limitada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,0 GB (Q2_K) y ~5,0 GB (Q8_0) para los pesos del backbone, más 0,75-1,16 GB del sidecar mmproj si se procesan imágenes.
- GPU recomendadas: el autor reporta mediciones en NVIDIA H200 con `-ngl 99`; cualquier GPU con 6-8 GB de VRAM puede ejecutar Q4_K_M o inferiores.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en GPUs de 4-6 GB conviene usar Q3_K_M o IQ3_M.
- Opciones de despliegue: llama.cpp (requiere soporte `qwen3vl`), `llama-server` con `--embeddings --pooling mean`, y endpoints compatibles con la API de llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| RLDX-1.1-FT-GR1-Backbone-GGUF | 4,73 B | no disponible | GGUF | RLWRLD v2.0 (no comercial) | Feature extraction (capa 17) |
| RLWRLD/RLDX-1.1-FT-GR1 (base) | no disponible | no disponible | no disponible | RLWRLD v2.0 | Política robótica completa |
| Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix | no disponible | no disponible | no disponible | RLWRLD v2.0 | Política robótica completa en Tensix |
| Qwen3-VL (componente subyacente) | no disponible | no disponible | no disponible | Apache-2.0 | VLM generalista |

La comparativa con alternativas de la misma categoría (backbones GGUF para feature extraction) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera acciones robóticas ni conversación: las cabezas de movimiento, MSAT, embodiment y acción fueron eliminadas (183 tensores, 2,66 GB). Usarlo para chat o control de robots produce resultados inválidos.
- Licencia RLWRLD Model License v2.0: uso no comercial sin permiso escrito; revisar `LICENSE.md` antes de cualquier despliegue comercial. Los componentes Qwen3-VL mantienen Apache-2.0.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, IQ3_XXS, Q2_K) degradan notablemente la KL media (hasta 0,42 en Q2_K) y están destinadas solo a entornos con memoria limitada.
- Requiere una versión de llama.cpp con soporte `qwen3vl`; versiones anteriores no cargarán el modelo correctamente.
- Riesgo de alucinación: no aplica directamente al ser un extractor de features, pero los embeddings cuantizados pueden introducir sesgos sutiles en tareas downstream.
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1/tree/f239edbf3330573660af136295a5476c0db6df6c
- Política completa en Tensix: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensores omitidos: OMITTED-TENSORS.tsv (en el repo del modelo)
- Benchmarks: BENCHMARKS.md y accuracy-by-size.csv (en el repo del modelo)
- Licencia: LICENSE.md (en el repo del modelo)
