# yasutoshi-lab/Qwen4-35B-A3B-NVFP4-MTP

## Resumen

Qwen4-35B-A3B-NVFP4-MTP es una cuantización en NVFP4 del modelo multimodal Qwen4-35B-A3B desarrollada por el usuario yasutoshi-lab mediante NVIDIA Model-Optimizer. El modelo base, creado por el equipo Qwen, es un transformer causal con codificador de visión que combina atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) en una arquitectura MoE con 256 expertos. La cuantización reduce el peso de los expertos enrutados a 4 bits (NVFP4) mientras mantiene en BF16 la atención, el experto compartido, las conexiones hiper, los embeddings n-gram, la parte visual, el lm_head y las capas MTP, lo que da como resultado un repositorio de 72,7 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35B parámetros con 3B activos y ventana nativa de 1.048.576 tokens en hardware más modesto que la versión BF16, manteniendo las capacidades multimodales (image-text-to-text) y el módulo de predicción multi-token (MTP) para decodificación especulativa. El modelo está pensado para despliegues self-hosted con vLLM y para cargas de trabajo agénticas de largo horizonte.

El modelo se publicó el 7 de diciembre de 2026 bajo licencia Apache 2.0 y, en el momento de redactar esta ficha, acumula 48 descargas y 0 likes. No se dispone de información sobre idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE con 256 expertos, codificador de visión y MTP |
| Parametros totales | 56.823.261.843 (según safetensors; el modelo base declara 35B + 20B de embeddings n-gram + 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 (4 bits) en pesos e inputs de los expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, compatible con vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida con 40 capas organizadas en un patrón de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es 248320 (padded) y se añaden 10.000.000 de embeddings n-gram (bigramas y trigramas) en la capa 2. El MoE tiene 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. El residual con compuerta tiene 4 ramas y rango de cuello de botella 256. El módulo MTP consta de 1 capa entrenada con múltiples pasos.

El entrenamiento del modelo base incluye fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. La innovación técnica principal es la combinación de atención lineal y dispersa, que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas, habilitando la ventana de 1M tokens. Los embeddings n-gram mejoran la calidad sin coste adicional de cómputo ni memoria. La cuantización NVFP4 de yasutoshi-lab sigue el mismo alcance que la versión FP8 oficial de Qwen: solo se cuantizan los pesos e inputs de los expertos enrutados (40 capas × 256 expertos con gate, up y down), dejando el resto en BF16. La caché KV no se cuantiza.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable, con niveles de esfuerzo de razonamiento claramente separados según la model card.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión integrado.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento agéntico de largo horizonte: la model card destaca mejoras sustanciales en tareas que requieren entrega sostenida a lo largo del tiempo.
- Soporte de tool calling y function calling, con herramientas oficiales integradas en la API de Qwen Cloud.
- Decodificación especulativa mediante el módulo MTP, con configuración `num_speculative_tokens` en vLLM.
- Capacidades multilingües: no disponible en la información proporcionada.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.048.576 tokens, manteniendo el hilo de conversaciones extensas o historiales de cliente sin truncamiento.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto de 1M tokens, puede procesar informes, contratos o expedientes completos con figuras, tablas y diagramas en una sola pasada.
- Generación de código en producción: el soporte de tool calling y su integración con vLLM permiten incorporarlo a pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Agentes autónomos de largo horizonte: la arquitectura está optimizada para tareas agénticas sostenidas, como investigación web multi-paso, automatización de flujos de trabajo o gestión de incidencias, con menor coste por tarea gracias a la eficiencia de tokens.
- Desarrollo frontend y creativo: la model card menciona mejoras específicas en generación de código para entregables visuales, 3D y videojuegos, por lo que encaja en asistentes de diseño y prototipado con herramientas profesionales.
- Despliegue self-hosted con requisitos de privacidad: la cuantización NVFP4 reduce el peso a 72,7 GB, lo que permite servir el modelo en infraestructura propia con vLLM y decodificación especulativa MTP para mejorar el throughput.
- Procesamiento de bases de conocimiento internas: con 1M de tokens de contexto puede indexar y consultar corpus extensos de documentación técnica sin necesidad de fragmentación agresiva.

## Benchmarks y rendimiento

La model card del modelo base incluye una imagen de resultados de benchmarks (`score.png`) pero no presenta los valores numéricos en texto. No se han publicado resultados de benchmarks en la información disponible con cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 72,7 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos en BF16/NVFP4 mixto; con overhead de activaciones y caché KV conviene prever 80-96 GB.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para carga completa; configuraciones multi-GPU para contextos muy largos.
- Cabe en consumer GPU: no de forma holgada en una sola GPU de 24 GB; sería necesario repartir entre varias RTX 4090 (48 GB en total no bastan para los pesos completos) o usar cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: vLLM (versión main o nightly posterior al 2026-12-04 con soporte de `Qwen4MoeForConditionalGeneration`), SGLang, TokenSpeed y transformers. La model card solo documenta el despliegue con vLLM y decodificación especulativa MTP.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-MTP (esta ficha) | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog de Qwen |

La comparativa se limita a las variantes del mismo modelo base, ya que no se han proporcionado datos de benchmarks ni de otros modelos de la misma categoría. No disponible para modelos externos.

## Limitaciones y advertencias

- La cuantización NVFP4 solo afecta a los expertos enrutados; el resto permanece en BF16, por lo que el ahorro de memoria es parcial y el repositorio sigue ocupando 72,7 GB.
- Requiere una versión muy reciente de vLLM (main o nightly posterior al 2026-12-04) con soporte de `Qwen4MoeForConditionalGeneration`; versiones estables anteriores no funcionarán.
- El módulo MTP se actualizó el 2026-12-07 para mejorar la velocidad de generación; aunque la model card indica que la calidad no debería verse afectada, conviene validar el comportamiento en producción.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni idiomas soportados en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y de las dependencias (NVIDIA Model-Optimizer) antes de desplegar.
- El modelo tiene 0 likes y 48 descargas, lo que indica una validación comunitaria muy limitada; úsese con cautela en entornos críticos.
- La ventana de 1M tokens nativa implica un consumo de memoria considerable para la caché KV en contextos largos, aunque la arquitectura híbrida reduce su huella frente a atención completa.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/yasutoshi-lab/Qwen4-35B-A3B-NVFP4-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
