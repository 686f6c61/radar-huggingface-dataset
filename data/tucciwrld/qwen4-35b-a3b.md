# TucciWrld/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el equipo Qwen bajo licencia Apache 2.0. Forma parte de la serie abierta Qwen4, que hereda la arquitectura presentada con Qwen3.8-Flash-Next y las técnicas de entrenamiento del modelo insignia Qwen4-Max. El nombre indica su diseño: 35B de parámetros en el modelo principal con 3B activados por token (MoE), a los que se suman 20B de embeddings n-gram y 2B del módulo MTP, alcanzando 56.823.261.843 parámetros totales según los safetensors del repositorio.

El modelo está pensado para cargas de trabajo agénticas de largo horizonte y para contextos muy extensos: incorpora una ventana nativa de 1.048.576 tokens gracias a una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention). Esta combinación reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas, lo que lo hace relevante para despliegues autoalojados con requisitos de contexto masivo.

Su interés actual reside en que traslada a la comunidad abierta las mejoras de eficiencia y de capacidad agéntica de la familia Qwen4, con soporte declarado para Transformers, vLLM, SGLang y TokenSpeed, y con un pipeline image-text-to-text que habilita tareas multimodales. El repositorio ocupa 113,7 GB, coherente con pesos en precisión alta más el encoder de visión y los módulos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión |
| Parametros totales | 56.823.261.843 (35B del LM + 20B de embeddings n-gram + 2B de MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimensión intermedia 512 y activa 8 enrutados más 1 compartido. Incorpora además un residual con puerta de 4 ramas y rango de cuello de botella 256.

El vocabulario de salida y de embeddings es de 248.320 entradas (con padding), y se añaden 10.000.000 de embeddings n-gram (bigramas y trigramas) inyectados en la capa 2, una técnica que mejora la calidad sin coste adicional de cómputo ni de memoria del acelerador. El módulo MTP consta de una capa entrenada con múltiples pasos, actualizada el 2026/12/07 para mejorar la velocidad de generación sin alterar los pesos principales. El modelo ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con distintos niveles de esfuerzo de pensamiento, claramente separados entre sí.
- Comprensión de imágenes gracias al encoder de visión (pipeline image-text-to-text).
- Capacidades de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de varios pasos y entrega de trabajo prolongado.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en cada ronda.
- Contexto ultralargo nativo de 1.048.576 tokens para documentos y trayectorias agénticas extensas.
- Capacidades multilingües: no especificadas en la información disponible.

## Casos de uso

- Asistentes de conocimiento profesional: el modelo puede gestionar flujos de trabajo de industrias y profesiones diversas con contexto de hasta 1M de tokens, lo que permite cargar documentación extensa y mantener coherencia a lo largo de sesiones largas.
- Agentes autónomos de largo horizonte: su entrenamiento orientado a tareas sostenidas y su bajo coste por tarea (3B activos) lo hacen adecuado para pipelines que encadenan decenas de pasos con herramientas.
- Desarrollo frontend y creativo: generación de código para interfaces, modelado 3D y prototipos de juego, aprovechando su soporte de herramientas profesionales y su capacidad de visión para interpretar capturas o mockups.
- Análisis de documentos multimodales: extracción y razonamiento sobre PDFs, informes con gráficos o capturas, combinando el encoder de visión con el contexto largo.
- Automatización de procesos con tool calling: integración en orquestadores que invocan APIs externas, con el módulo MTP acelerando la generación en producción.
- Despliegue autoalojado de bajo coste: con 3B activos y atención híbrida, es viable en infraestructura propia para equipos que necesitan privacidad y no pueden usar la API gestionada.
- Evaluación de flujos industriales: la model card menciona Work360, un benchmark propio para flujos profesionales e industriales, lo que sugiere uso en entornos de productividad empresarial.

## Benchmarks y rendimiento

La model card publica una imagen con resultados de benchmarks, pero no incluye los valores numéricos en texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 113,7 GB en precisión alta; en cuantizaciones de 8 bits o 4 bits el requisito baja sustancialmente, pero no se proporcionan cifras oficiales.
- GPU recomendadas: para servir en precisión alta se necesitan GPUs de datacenter con memoria agregada suficiente (A100 80GB, H100 80GB o múltiples unidades); el contexto de 1M tokens exige planificación de memoria de caché KV aunque la atención híbrida la reduzca.
- GPU de consumo: no disponible confirmación oficial; con 3B activos y cuantización agresiva podría caber en GPUs de consumo de gama alta, pero no hay datos verificados.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed; la model card recomienda SGLang, vLLM y TokenSpeed para producción y alta concurrencia.
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Pesos abiertos en HF |
| Qwen4-Max | no disponible | no disponible | no disponible | Modelo insignia de la serie Qwen4 |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Referencia arquitectónica citada en la model card |

No se dispone de datos de rendimiento comparativo numérico en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo generativo, requiere verificación en producción.
- Idiomas soportados: no especificados, lo que impide garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del servicio Qwen Cloud si se usa la API gestionada.
- Benchmarks sin cifras: la model card publica solo una imagen, sin valores numéricos verificables en texto.
- Requisitos de memoria: el contexto de 1M tokens y el tamaño del repositorio (113,7 GB) exigen infraestructura considerable.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.
- Dependencia de frameworks: el rendimiento varía entre motores de inferencia y se recomienda usar versiones recientes.

## Enlaces

- Hugging Face: https://huggingface.co/TucciWrld/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
