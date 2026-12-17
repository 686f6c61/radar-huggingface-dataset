# Xylolabs/Hy4-GGUF

## Resumen

Hy4-GGUF es la colección de cuantizaciones en formato GGUF del modelo multimodal Hy4 de Tencent, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidad de procesamiento image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto como salida. Los pesos completos del modelo base suman aproximadamente 770.000 millones de parámetros según los metadatos del Hub.

La relevancia de esta publicación radica en que permite ejecutar un modelo MoE multimodal de gran escala en hardware de consumo y estaciones de trabajo con memoria unificada, mediante cuantizaciones que van desde IQ2_XXS (219,4 GB) hasta Q8_0 (818,5 GB). El repositorio incluye además proyectores de visión (mmproj) en BF16 y Q8_0, una matriz de importancia (imatrix) para cuantización, y los archivos divididos en 13 partes para cada cuantización.

El soporte para Hy4 en llama.cpp se encuentra en un pull request abierto (#32517), por lo que la ejecución requiere compilar esa rama específica. La licencia es la Tencent Hy License, Version 1.0, que no es una licencia open source estándar y debe revisarse antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text) |
| Parámetros totales | 769.907.408.797 (~770B) |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens según configuración de hardware (32K en GPU única con offload, 256K en 2xH200, 512K en Mac Studio 512 GB, 1M en 8xH200/B200) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ3_S, IQ2_XXS; proyectores de visión en BF16 y Q8_0 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other", no open source estándar) |
| Formato de pesos | GGUF (dividido en 13 partes por cuantización), más mmproj-Hy4-BF16.gguf, mmproj-Hy4-Q8_0.gguf y Hy4.imatrix.gguf |

## Arquitectura y entrenamiento

Hy4 es un modelo de arquitectura Mixture of Experts (MoE) con capacidades multimodales de tipo image-text-to-text, según las etiquetas del repositorio. El modelo base fue desarrollado por Tencent y los pesos completos alcanzan aproximadamente 770.000 millones de parámetros. La model card no proporciona detalles sobre el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación es el proceso de cuantización realizado por Xylolabs, que incluye una matriz de importancia (Hy4.imatrix.gguf, 2,4 GB) para cuantizaciones de baja precisión como IQ3_S e IQ2_XXS. Los proyectores de visión se distribuyen por separado (mmproj-Hy4-BF16.gguf de 2,7 GB y mmproj-Hy4-Q8_0.gguf de 1,6 GB), lo que permite elegir la precisión del codificador visual de forma independiente al modelo de lenguaje. La cuantización Q8_0 mantiene una divergencia KL media de 0,0373 frente al modelo BF16 en WikiText-2, con un 94,6% de acuerdo top-1.

## Capacidades

- Generación de texto conversacional con soporte multi-turno (etiqueta "conversational" en el repositorio).
- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada.
- Razonamiento y generación de código: capacidades inferidas de la categoría del modelo, sin datos específicos en la model card.
- Soporte multilingüe limitado a inglés y chino.
- Ejecución mediante llama.cpp con soporte de tool calling a través de la opción `--jinja` (plantillas Jinja para chat).
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Modo de razonamiento (thinking): no disponible en la información proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede procesar capturas de pantalla, diagramas o páginas escaneadas junto con instrucciones en texto, extrayendo información estructurada gracias a su capacidad image-text-to-text y a contextos de hasta 256K tokens en configuraciones multi-GPU.
- Asistentes conversacionales multilingües (inglés/chino): adecuado para aplicaciones de atención al cliente en mercados anglófonos y sinófonos, con conversaciones multi-turno y contexto largo que permite mantener el historial completo de la sesión.
- Investigación en modelos MoE de gran escala: el repositorio ofrece cuantizaciones con métricas de divergencia KL documentadas, lo que permite a investigadores evaluar el impacto de la cuantización en un modelo de ~770B parámetros sin necesidad de infraestructura de precisión completa.
- Despliegue en estaciones de trabajo con memoria unificada: en un Mac Studio M5 Ultra con 256 GB o 512 GB de memoria unificada se pueden ejecutar las cuantizaciones IQ2_XXS (219,4 GB) e IQ3_S (328,0 GB) respectivamente, con contextos de 64K y 512K tokens.
- Procesamiento de imágenes en pipelines de visión por computador: el proyector de visión separado (mmproj) permite integrar el modelo en flujos donde se necesita describir, clasificar o razonar sobre imágenes en inglés o chino.
- Evaluación comparativa de cuantizaciones: los datos de KL divergence y top-1 agreement publicados permiten seleccionar la cuantización óptima según el presupuesto de memoria y la tolerancia a pérdida de precisión en producción.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente al modelo BF16) sobre WikiText-2, chat y texto reservado (held-out):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 818,5 GB | 0,0373 | 94,6% | 0,1187 | 93,3% | 0,0173 | 96,0% |
| Q6_K | 638,3 GB | 0,0431 | 93,8% | 0,1235 | 92,8% | 0,0188 | 95,5% |
| Q4_K_M | 464,1 GB | 0,0920 | 90,8% | 0,1590 | 91,3% | 0,0408 | 93,8% |
| IQ3_S | 328,0 GB | 0,3237 | 82,8% | 0,2851 | 87,3% | 0,1535 | 88,1% |
| IQ2_XXS | 219,4 GB | 0,8881 | 70,1% | 0,5610 | 80,7% | 0,4522 | 80,3% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores miden únicamente la fidelidad de la cuantización respecto al modelo BF16, no el rendimiento absoluto del modelo.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia según cuantización: IQ2_XXS 219,4 GB; IQ3_S 328,0 GB; Q4_K_M 464,1 GB; Q6_K 638,3 GB; Q8_0 818,5 GB. Añadir ~1,6-2,7 GB para el proyector de visión.
- GPU recomendadas según la model card:
  - GPU única de 32-192 GB: offload con `--n-cpu-moe 78`, contexto de 32K.
  - 2 x H200 o 1 x B300 (282-288 GB): IQ2_XXS, contexto de 256K.
  - 4 x NVIDIA H200 (564 GB): Q4_K_M, contexto de 256K.
  - 4 x B200 (768 GB): Q6_K, contexto de 64K.
  - 8 x H200 o 8 x B200 (1.128-1.536 GB): Q8_0, contexto de 1M.
- Memoria unificada: Mac Studio M5 Ultra con 256 GB (IQ2_XXS, 64K de contexto, requiere elevar el límite de memoria GPU de macOS) o 512 GB (IQ3_S, 512K de contexto).
- No cabe en GPU de consumo convencional (RTX 4090 de 24 GB) sin offload masivo a RAM del sistema, lo que degradaría severamente el rendimiento.
- Opciones de despliegue: llama.cpp (rama del PR #32517), con `llama-cli` y `llama-server`; soporte de `--n-cpu-moe` para mantener los pesos de expertos en RAM del sistema. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Restricción conocida: mantener `--ubatch-size` en 8192 o inferior; valores superiores pueden producir salidas incorrectas en esta build de llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4 (Tencent) | ~770B (MoE) | Hasta 1M (según hardware) | Sí (image-text-to-text) | Tencent Hy License 1.0 | Pesos GGUF en este repo; base en tencent/Hy4 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE multimodal de ~770B parámetros) en la documentación proporcionada. La model card menciona "rivals" en BENCHMARKS.md, pero los datos concretos de esos rivales no están incluidos en la información disponible.

## Limitaciones y advertencias

- Licencia restrictiva: la Tencent Hy License, Version 1.0, no es una licencia open source estándar; es obligatorio revisar sus términos antes de cualquier uso comercial o redistribución.
- Idiomas limitados: solo inglés y chino; no hay soporte declarado para español ni otros idiomas.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de lenguaje de gran escala, existe riesgo, especialmente en las cuantizaciones más agresivas (IQ2_XXS muestra un 70,1% de acuerdo top-1 en WikiText-2, lo que indica pérdida significativa de fidelidad).
- Degradación por cuantización: IQ2_XXS e IQ3_S presentan divergencias KL notablemente superiores (0,8881 y 0,3237 en WikiText-2) frente a Q8_0 (0,0373); para tareas sensibles a la precisión se recomienda Q4_K_M o superior.
- Dependencia de una rama no fusionada de llama.cpp: el soporte está en el PR #32517; hasta su fusión, la ejecución requiere compilar esa rama específica, lo que implica riesgo de cambios incompatibles.
- Bug conocido: `--ubatch-size` superior a 8192 puede producir salidas incorrectas en la build actual.
- Tamaño del repositorio: 2.474,9 GB en total; la descarga de una sola cuantización implica decenas o cientos de GB y 13 archivos que deben mantenerse en la misma carpeta.
- Parámetros activos no documentados: al ser MoE, el coste computacional real por token depende de los parámetros activos, dato que no se proporciona.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval, GSM8K ni similares que permitan evaluar la calidad absoluta del modelo.
- Contexto efectivo variable: el contexto máximo de 1M solo es alcanzable con 8 x H200/B200; en configuraciones menores se reduce a 32K-512K según el hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4
- Pull request de llama.cpp con soporte Hy4: https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/BENCHMARKS.md
- Licencia (LICENSE en el repo): https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/LICENSE
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
