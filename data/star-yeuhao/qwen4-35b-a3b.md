# Star-yeuhao/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se distribuye en el repositorio de Hugging Face `Star-yeuhao/Qwen4-35B-A3B` con un total de 56.823.261.843 parámetros almacenados en safetensors (113,7 GB), si bien el modelo activa únicamente 3B de sus 35B de parámetros de lenguaje por token gracias a una arquitectura Mixture of Experts (MoE) de 256 expertos. Incluye además 20B de parámetros de n-gram embeddings y 2B de un módulo MTP (Multi-Token Prediction).

La arquitectura Qwen4 combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un layout híbrido de 40 capas, lo que reduce drásticamente el footprint de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a aplicaciones agénticas de largo horizonte, generación de código y tareas que combinan imagen y texto (pipeline `image-text-to-text`).

Es relevante ahora porque representa la apertura de la serie Qwen4 al ecosistema self-hosted, con compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed, y porque introduce innovaciones como n-gram embeddings y decodificación especulativa vía MTP para abaratar el coste por tarea completada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa), con MoE y n-gram embeddings |
| Parametros totales | 56.823.261.843 (35B lenguaje + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout oculto de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas con MoE. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 de clave compartida; el presupuesto de atención dispersa es de 512 bloques o 2.048 tokens. La dimensión oculta es 2.048, con embedding de tokens de 248.320 (padded) y n-gram embedding de 10.000.000 (bigramas/trigramas en la capa 2).

El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora gated residual con 4 ramas y rango de cuello de botella 256. El módulo MTP consta de 1 capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento; la model card no detalla el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de conocimiento y flujos de trabajo profesionales.
- Modo de pensamiento con niveles de esfuerzo (effort levels) claramente separados y razonamiento más conciso.
- Tool calling y function calling, con herramientas integradas en la API oficial Qwen Cloud.
- Decodificación especulativa mediante módulo MTP para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana de 1.048.576 tokens, sin truncar el contexto de interacciones previas.
- Generación de código en producción: su soporte de tool calling y su entrenamiento en código frontend y de videojuegos lo hacen adecuado para pipelines de CI/CD que requieran generación y revisión de parches.
- Agentes autónomos de largo horizonte: tareas que exigen decenas de pasos de razonamiento y uso de herramientas, donde el bajo número de parámetros activos (3B) reduce el coste por iteración.
- Análisis de documentos extensos con imagen: informes escaneados, contratos o manuales técnicos con gráficos, procesados en una sola pasada gracias al contexto de un millón de tokens y al codificador de visión.
- Asistencia en desarrollo de videojuegos y 3D: generación de código de shaders, scripts de motor y lógica de juego con herramientas profesionales integradas.
- Automatización de flujos de trabajo profesionales: clasificación, extracción y resumen de información en pipelines de conocimiento (benchmark interno Work360) con despliegue self-hosted sobre vLLM o SGLang.
- Despliegue en infraestructura propia con coste contenido: al activar solo 3B de parámetros por token, es viable servirlo en GPUs de gama alta consumer o en nodos únicos con cuantización, manteniendo contexto largo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 113,7 GB en safetensors (probablemente en BF16). En cuantización de 8 bits se estiman ~57 GB; en 4 bits, ~28-30 GB. Estas cifras son estimaciones a partir del tamaño del repo, no datos oficiales.
- GPU recomendadas: para BF16 completo, múltiples A100 80GB o H100 80GB; para 8 bits, una A100 80GB o H100; para 4 bits, una RTX 4090 (24 GB) podría ser insuficiente por el overhead de contexto largo, siendo más segura una RTX 5090 o una GPU de 32 GB o más.
- Cabe en GPU consumer: sí, en cuantizaciones de 4 bits y con contexto moderado, en GPUs de 24-32 GB; el contexto de 1M tokens dispara el uso de memoria y requiere GPUs de datacenter.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (35B LM + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud / blog |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar los sesgos típicos de los datos de pre-entrenamiento web, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la model card; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de conocimiento especializado.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 1M tokens, el rendimiento efectivo en ventanas extremas no está documentado; los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que los pesos pueden no haber sido validados por la comunidad; verificar la integridad de los pesos antes de desplegar. El módulo MTP se actualizó el 2026/12/07 y la model card afirma que los pesos principales no cambian, pero conviene validar la salida.
- El uso de la API oficial Qwen Cloud introduce dependencia de un proveedor externo y posibles costes; el despliegue self-hosted requiere infraestructura considerable por el tamaño del repo (113,7 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Star-yeuhao/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
