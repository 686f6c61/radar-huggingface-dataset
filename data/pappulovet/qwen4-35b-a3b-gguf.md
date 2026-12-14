# pappulovet/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen. Con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, está diseñado para inferencia eficiente en entornos locales y autoalojados, manteniendo capacidades de razonamiento y agentes de largo horizonte. La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens.

Esta ficha corresponde a la cuantización GGUF publicada por el usuario `pappulovet`, derivada de los GGUFs dinámicos v3.1 de Unsloth. El repositorio incluye todas las variantes de cuantización (el tamaño total del repo es de 744,4 GB), lo que lo hace adecuado para despliegue con llama.cpp o Unsloth Desktop en hardware de consumo y estaciones de trabajo. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

La relevancia actual del modelo radica en su combinación de contexto extremadamente largo (1M tokens), eficiencia MoE (3B activos) y soporte multimodal, con innovaciones como n-gram embeddings (Engram) y decodificación especulativa MTP integrada en cada cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention; MoE con 256 expertos |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP); 56.376.690.560 parámetros en pesos completos según metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF dinámico v3.1 de Unsloth (incluye 3-bit; resto de variantes no detalladas en la información disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 744,4 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo emplea un layout híbrido de 40 capas organizado como 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de key compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, con embedding de tokens de 248.320 (padded) y un n-gram embedding de 10.000.000 de bigramas/trigramas en la capa 2 (Engram), que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. El MoE tiene 256 expertos con dimensión intermedia de 512, activando 8 enrutados más 1 compartido. Incluye Gated Residual con 4 ramas y rango de cuello de botella 256.

El entrenamiento pasa por pre-entrenamiento y post-entrenamiento, aunque la información disponible no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Como innovaciones destacables, el modelo incorpora MTP (Multi-Token Prediction) de 1 capa entrenada con múltiples pasos, que actúa como decodificación especulativa opcional integrada en cada cuantización para acelerar la inferencia. El mecanismo Engram permite descargar n-gram embeddings a SSD, reduciendo el uso de RAM/VRAM (Unsloth indica que un GGUF de 3 bits puede ejecutarse con 18 GB de RAM).

## Capacidades

- Generación de texto, razonamiento y tareas de conocimiento general.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text` con vision encoder).
- Capacidades de codificación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de agentes de largo horizonte y razonamiento multi-paso, orientado a tareas de productividad sostenidas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Capacidades multilingües: no disponible (los idiomas no están listados en los metadatos).
- Modo de razonamiento con niveles de esfuerzo diferenciados (según la model card).
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Decodificación especulativa MTP opcional para acelerar la inferencia.

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el modelo puede mantener tareas prolongadas con entregables sostenidos gracias a su contexto nativo de 1M tokens y su entrenamiento orientado a flujos de trabajo de conocimiento.
- Análisis de documentos extensos y repositorios completos: la ventana de 1.048.576 tokens permite procesar libros, bases de código o expedientes completos en una sola pasada sin técnicas de chunking agresivas.
- Desarrollo frontend y prototipado visual: con entrada de imagen y texto, el modelo puede interpretar capturas o mockups y generar código de interfaz, aprovechando su especialización declarada en entregables visuales y creativos.
- Modelado 3D y desarrollo de videojuegos asistido: la model card destaca mejoras en el uso de software y herramientas profesionales para estas tareas, lo que lo hace adecuado como copiloto en pipelines creativos.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF dinámicas v3.1 y el offload de Engram a SSD permiten ejecutar el modelo en equipos con 18 GB de RAM en configuración de 3 bits, facilitando entornos autoalojados y con requisitos de privacidad.
- Agentes autónomos multi-paso: su arquitectura eficiente en secuencias largas y su reducción de rondas de interacción lo hacen apto para agentes que encadenan muchas llamadas a herramientas en tareas de automatización.
- Atención al cliente con contexto largo: conversaciones multi-turno extensas con historial completo gracias a la ventana de 1M tokens y la eficiencia de caché de la atención lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks de Qwen4-35B-A3B están siendo finalizados y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM/RAM estimada: Unsloth indica que un GGUF de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload de Engram a SSD. El resto de cuantizaciones no detalla requisitos exactos en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, al menos en configuración de 3 bits con 18 GB de RAM según la documentación de Unsloth; el resto de configuraciones no está detallado.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (aplicación oficial recomendada en la model card). Otras opciones como vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible. La model card menciona que MTP (opcional) está integrado en cada cuantización para acelerar la inferencia, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 35B (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | GGUF vía pappulovet / Unsloth |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship de la serie Qwen4 (blog) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Mencionado como predecesor de la arquitectura Qwen4 |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento y licencia de alternativas concretas de la misma categoría (MoE de ~35B con contexto largo). Los modelos citados (Qwen4-Max y Qwen3.8-Flash-Next) aparecen mencionados en la model card pero sin especificaciones detalladas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo, existe riesgo de alucinación, especialmente en tareas de conocimiento sin verificación.
- Limitaciones de contexto o idioma: los idiomas soportados no están listados en los metadatos, por lo que no se puede confirmar cobertura multilingüe. El contexto nativo es de 1.048.576 tokens, pero el rendimiento efectivo en el extremo de la ventana no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, con obligación de incluir aviso de licencia y atribución.
- Caveat de producción: los benchmarks no están publicados, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas. El repositorio GGUF es una cuantización de terceros (`pappulovet`), no la publicación oficial de Qwen; conviene verificar la integridad de los pesos antes de usarlos en producción. El tamaño del repo (744,4 GB) implica un coste de almacenamiento considerable si se descargan todas las variantes.
- El offload de Engram a SSD introduce dependencia de almacenamiento persistente y puede afectar a la latencia según el medio de almacenamiento.
- La decodificación especulativa MTP es opcional y su ganancia real de rendimiento no está cuantificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pappulovet/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (mix & match): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP (decodificación especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Blog Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
