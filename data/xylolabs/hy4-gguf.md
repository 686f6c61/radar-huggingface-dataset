# Xylolabs/Hy4-GGUF

## Resumen

Hy4 GGUF es la versión cuantizada en formato GGUF del modelo multimodal Hy4 de Tencent, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidad image-text-to-text, es decir, acepta texto e imágenes como entrada y genera texto. Los pesos completos declarados en los metadatos del Hub suman 769.907.408.797 parámetros, lo que lo sitúa en la categoría de modelos de escala muy grande, solo viable en infraestructura de servidor.

La relevancia de esta publicación radica en que ofrece cuantizaciones calibradas con imatrix (Q8_0, Q6_K, Q4_K_M, IQ3_S e IQ2_XXS) y proyectores de visión en BF16 y Q8_0, con métricas de fidelidad frente al modelo BF16 original (divergencia KL y acuerdo top-1 sobre WikiText-2, chat y texto held-out). Esto permite desplegar el modelo en configuraciones de memoria muy diversas, desde un B300 de 288 GB en una sola GPU hasta hosts con 256 GB de RAM y GPUs consumer de 24 o 32 GB mediante descarga parcial de capas.

El repositorio ocupa 2.474,9 GB y se distribuye en 13 shards; la cuantización más pequeña (IQ2_XXS) pesa 219,36 GB, por lo que no es un modelo apto para equipos de consumo convencionales sin una planificación cuidadosa de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 769.907.408.797 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ3_S, IQ2_XXS; proyectores de visión en BF16 y Q8_0 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | GGUF (llama.cpp), 13 shards; calibración imatrix (`Hy4.imatrix.gguf`) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4` emplea una arquitectura Mixture of Experts con soporte multimodal (image-text-to-text), según las etiquetas del repositorio (`moe`, `multimodal`, `image-text-to-text`). La model card de esta publicación no detalla el número de expertos, la dimensión de las capas ni el esquema de enrutamiento; tampoco se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Todos esos datos figuran como no disponibles en la información proporcionada.

La innovación técnica destacable de esta ficha es el proceso de cuantización: Xylolabs publica cuantizaciones calibradas con un fichero imatrix y evalúa la fidelidad de cada nivel de compresión frente al modelo BF16 mediante divergencia KL media y acuerdo top-1 en tres conjuntos (WikiText-2, chat y texto held-out). Además, mantiene los proyectores de visión en BF16 y Q8_0 para preservar la calidad de la rama multimodal. El build de llama.cpp necesario para la parte de visión está en el PR 32517 del repositorio ggml-org/llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés y chino, con pipeline image-text-to-text.
- Procesamiento de imágenes como entrada (visión) mediante `llama-mtmd-cli` y el fichero `mmproj-Hy4-Q8_0.gguf`.
- Razonamiento y generación de código: no se documentan capacidades específicas ni benchmarks en la información disponible.
- Tool calling / function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: la model card incluye un apartado "Quickstart with agents", pero no detalla mecanismos de agente.
- Capacidades multilingües limitadas a inglés y chino según el campo `language`.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Asistente multimodal de atención al cliente en inglés o chino: el modelo acepta imágenes (capturas, fotos de producto) junto con texto, lo que permite resolver consultas que requieren interpretar una imagen adjunta y responder en conversación multi-turno.
- Análisis documental con imágenes: extracción de información de capturas, formularios o diagramas combinando la rama de visión con la generación de texto, siempre que el host tenga memoria suficiente para el shard elegido.
- Despliegue en servidor con GPUs de gran memoria: con IQ2_XXS (219,36 GB) cabe en un B300 de 288 GB en una sola GPU o en dos H200 de 141 GB, lo que permite servir el modelo como endpoint compatible con la API de endpoints.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten elegir el nivel de compresión según el presupuesto de memoria y la tolerancia a pérdida de calidad (Q8_0 con 94,6 % top-1 en WikiText-2 frente a IQ2_XXS con 70,1 %).
- Investigación sobre modelos MoE multimodales de gran escala: el repositorio sirve como referencia reproducible para estudiar el efecto de la cuantización en modelos de casi 770.000 millones de parámetros.
- Inferencia en estaciones de trabajo con memoria unificada: en un Mac Studio de 512 GB con IQ3_S (328,03 GB) o de 256 GB con IQ2_XXS (219,36 GB) se puede ejecutar el modelo sin GPU dedicada.
- Integración en pipelines de llama.cpp: el ejemplo de arranque con `--jinja` y `-c 8192` permite incorporar el modelo a flujos existentes basados en llama-cli o llama-mtmd-cli.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente al modelo BF16), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 818,5 GB | 0,0373 | 94,6 % | 0,1187 | 93,3 % | 0,0173 | 96,0 % |
| Xylolabs Q6_K | 638,3 GB | 0,0431 | 93,8 % | 0,1235 | 92,8 % | 0,0188 | 95,5 % |
| Xylolabs Q4_K_M | 464,1 GB | 0,0920 | 90,8 % | 0,1590 | 91,3 % | 0,0408 | 93,8 % |
| Xylolabs IQ3_S | 328,0 GB | 0,3237 | 82,8 % | 0,2851 | 87,3 % | 0,1535 | 88,1 % |
| Xylolabs IQ2_XXS | 219,4 GB | 0,8881 | 70,1 % | 0,5610 | 80,7 % | 0,4522 | 80,3 % |

La model card advierte que, en la columna de chat, la calibración solapa con el texto de prueba, por lo que recomienda comparar las columnas de WikiText-2 y held-out. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización; IQ2_XXS ocupa 219,36 GB, IQ3_S 328,03 GB, Q4_K_M 464,1 GB, Q6_K 638,3 GB y Q8_0 818,5 GB.
- GPU recomendadas según la model card:
  - B300 (288 GB): IQ2_XXS en una sola GPU.
  - B200 (180 GB): IQ3_S en dos GPUs.
  - H200 (141 GB): IQ2_XXS en dos GPUs.
  - H100 (80 GB): IQ2_XXS en tres GPUs.
  - RTX PRO 6000 (96 GB): IQ2_XXS con `-ngl 30`, 86,2 GB en GPU y 133,1 GB en RAM, host de 192 GB.
- GPU consumer: con 24 GB se usa IQ2_XXS con `-ngl 5` (17,5 GB en GPU y 201,9 GB en RAM, host de 256 GB); con 32 GB, IQ2_XXS con `-ngl 8` (25,7 GB en GPU y 193,6 GB en RAM, host de 256 GB). No cabe íntegro en ninguna GPU consumer.
- Memoria unificada: Mac Studio de 256 GB con IQ2_XXS; Mac Studio de 512 GB con IQ3_S. Un host de 128 GB o 192 GB no es suficiente para IQ2_XXS (219,36 GB).
- Opciones de despliegue: llama.cpp con el build del PR 32517 (objetivos `llama-cli` y `llama-mtmd-cli`), con `-DGGML_CUDA=ON` para CUDA. El repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada. La model card enlaza un presupuesto de memoria para texto de 8K en `BENCHMARKS.md#memory-budget`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no se incluyen parámetros, contexto, rendimiento ni licencia de alternativas de la misma categoría). La única referencia directa es el modelo base `tencent/Hy4` en BF16, frente al cual se miden las métricas de fidelidad de cuantización de la tabla anterior.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de tareas que permitan estimarlo.
- Limitaciones de idioma: solo inglés y chino según el campo `language`; no se declara soporte de español.
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card; el ejemplo de arranque emplea 8192 tokens y el build de llama.cpp recomienda `--ubatch-size` de 8192 o inferior.
- Restricciones de licencia: Tencent Hy License, Version 1.0; es una licencia "other" distinta de las licencias permisivas habituales, por lo que conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Caveat de producción: el soporte de visión requiere un build específico de llama.cpp (PR 32517) y los 13 shards deben mantenerse juntos, cargando el primero; el modelo no cabe en equipos de consumo sin descarga parcial de capas y RAM del host.
- Caveat de evaluación: las métricas de chat de la tabla de fidelidad tienen solapamiento entre calibración y prueba, según advierte la propia model card.
- La cuantización IQ2_XXS reduce el acuerdo top-1 a 70,1 % en WikiText-2, una pérdida sustancial frente a Q8_0 (94,6 %).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4
- Build de llama.cpp con soporte de visión (PR 32517): https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks de cuantización: BENCHMARKS.md (en el repositorio)
- CSV de precisión por tamano: accuracy-by-size.csv (en el repositorio)
- Manifiesto de ficheros y hashes: MANIFEST (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Avisos: NOTICE (en el repositorio)
