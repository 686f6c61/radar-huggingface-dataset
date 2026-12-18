# powwow573865/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, publicado en el Hub bajo el identificador `powwow573865/Qwen4-35B-A3B` y atribuido en su model card a la serie abierta Qwen4. Se trata de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, al que se añaden un módulo de embeddings de n-gramas de 20.000 millones de parámetros y un módulo de Multi-Token Prediction (MTP) de 2.000 millones. El pipeline declarado es `image-text-to-text`, por lo que admite entradas de imagen y texto.

Su relevancia técnica reside en la arquitectura híbrida: combina capas de atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un patrón de 40 capas, lo que reduce el coste de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a cargas de trabajo agénticas de largo horizonte, generación de código y tareas profesionales sostenidas, y se distribuye con licencia Apache 2.0 en formato Transformers (safetensors), con compatibilidad declarada con vLLM, SGLang y TokenSpeed.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con capas MoE intercaladas |
| Parámetros totales | 35B en el LM + 20B de embeddings de n-gramas + 2B de MTP (56.823.261.843 parámetros en los metadatos del Hub) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en safetensors; el ecosistema Transformers/vLLM/SGLang admite cuantizaciones estándar, pero no se detallan en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048 y el vocabulario de tokens es 248.320 (con padding). Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Se añade un Gated Residual de 4 ramas con rango de cuello de botella 256.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. Sí se documenta la incorporación de embeddings de n-gramas (10.000.000 de bigramas/trigramas en la capa 2), que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador, y un módulo MTP de 1 capa entrenado con múltiples pasos para acelerar la generación (actualizado el 7 de diciembre de 2026 sin modificar los pesos principales). La combinación de atención lineal y dispersa reduce drásticamente la huella de caché KV en secuencias largas.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de visión integrado.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multi-paso y uso de herramientas.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales.
- Soporte de tool calling / function calling (la model card menciona herramientas integradas en el servicio oficial Qwen Cloud).
- Modos de "thinking" con niveles de esfuerzo diferenciados y razonamiento más conciso por ronda.
- Multilingüismo: no se especifican los idiomas soportados en la información disponible.
- Compatibilidad con decodificación especulativa mediante el módulo MTP.

## Casos de uso

- Atención al cliente automatizada: la ventana nativa de 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar contexto, reduciendo la pérdida de información en sesiones largas.
- Agentes autónomos de tareas profesionales: el modelo está diseñado para flujos de trabajo de conocimiento con entregas sostenidas en el tiempo, encadenando llamadas a herramientas y manteniendo estado a lo largo de muchas iteraciones gracias a su contexto largo y su bajo coste de caché.
- Generación de código en producción: con soporte de tool calling puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y automatización de tareas de desarrollo, incluyendo entregables visuales como frontend.
- Desarrollo de frontend y creativos visuales: la combinación de codificador de visión y generación de código permite iterar sobre interfaces a partir de capturas o maquetas, y generar componentes de UI con contexto de diseño.
- Modelado 3D y desarrollo de videojuegos: el modelo puede asistir en la generación de scripts y assets para herramientas profesionales, un escenario que la model card destaca explícitamente.
- Análisis de documentos extensos con imagen: al aceptar entrada image-text-to-text y contexto de un millón de tokens, es adecuado para extraer información de informes largos con figuras, tablas o diagramas.
- Despliegue self-hosted eficiente: con 3B parámetros activos por token, es viable servir el modelo en infraestructura propia con vLLM, SGLang o TokenSpeed para cargas de alta concurrencia donde el coste por token es crítico.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, el repositorio ocupa 113,7 GB en safetensors (pesos completos en precisión de entrenamiento); con cuantización a 8 bits o 4 bits el requisito se reduciría sustancialmente, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible. La model card recomienda motores de serving de producción (SGLang, vLLM, TokenSpeed) para cargas de alto rendimiento, lo que sugiere despliegue en GPU de centro de datos.
- ¿Cabe en GPU de consumo? No disponible. Con 35B parámetros totales y 3B activos, el modelo completo en precisión nativa no cabe en GPU de consumo; con cuantización agresiva podría ser posible, pero no hay datos confirmados.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed; también existe servicio gestionado vía Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 tokens | Apache 2.0 | Hugging Face (repo `powwow573865/Qwen4-35B-A3B`) y Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | Servicio Qwen (flagship de la serie Qwen4) |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento y licencia de alternativas concretas de la misma categoría (MoE de ~35B con visión y contexto largo). La model card menciona Qwen4-Max como el modelo flagship de la serie y Qwen3.8-Flash-Next como la generación anterior que introdujo la arquitectura Qwen4, pero sin especificaciones detalladas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación en la información proporcionada; como todo modelo generativo, existe riesgo en tareas factuales.
- Limitaciones de contexto o idioma: la ventana de 1.048.576 tokens es nativa, pero no se especifican los idiomas soportados ni su cobertura.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene revisar las condiciones del servicio Qwen Cloud si se usa la API oficial.
- El repositorio aparece bajo el autor `powwow573865` con 0 descargas y 0 likes y fecha de creación 2026-12-18, mientras que la model card referencia la serie oficial Qwen4 y Qwen Cloud; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en producción.
- El tamaño del repositorio (113,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- La eficiencia de inferencia y el throughput varían significativamente entre frameworks; la model card recomienda versiones recientes de SGLang, vLLM o TokenSpeed para producción.
- La actualización del módulo MTP (2026/12/07) no modifica los pesos principales, pero requiere frameworks actualizados para aprovechar la aceleración.

## Enlaces

- Hugging Face: https://huggingface.co/powwow573865/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (URL truncada en la model card)
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
