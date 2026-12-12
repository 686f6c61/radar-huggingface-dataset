# personnanongratta/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) con 256 expertos. El modelo activa aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones, lo que lo convierte en un modelo ultra-disperso orientado a la eficiencia en inferencia. Esta ficha documenta la cuantización GGUF publicada por el usuario personnanongratta, derivada del modelo base Qwen/Qwen4-35B-A3B.

La relevancia de este modelo radica en su ventana de contexto nativa de 1.048.576 tokens, combinada con un diseño arquitectónico que reduce drásticamente la huella de caché mediante atención lineal y dispersa. Además, incorpora embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo, y una capa MTP (Multi-Token Prediction) que habilita decodificación especulativa. El modelo está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales y creativos, y flujos de trabajo de productividad profesional.

La cuantización GGUF aquí descrita emplea el formato Unsloth Dynamic v3.1, que según la model card logra una precisión superior para inferencia local. El repositorio tiene un tamaño de 744,4 GB y, según la información disponible, no registra descargas ni likes en el momento de la consulta. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con MoE |
| Parámetros totales | 35B (modelo base) + 20B de embeddings n-gram + 2B de MTP; 56.376.690.560 parámetros reales en safetensors |
| Parámetros activos | 3B activados (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | GGUF (Unsloth Dynamic v3.1); se menciona un GGUF de 3 bits que funciona con 18 GB de RAM |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors (modelo base) |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B se organiza en 40 capas con una disposición oculta de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La dimensión oculta es de 2048. El componente Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention utiliza 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, dimensión de RoPE de 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. El residual con compuerta tiene 4 ramas con rango de cuello de botella de 256. El embedding de tokens es de 248.320 (con padding) y el embedding n-gram es de 10.000.000 (bigramas y trigramas en la capa 2). La capa MTP es de 1 capa, entrenada con múltiples pasos.

El entrenamiento comprende fases de preentrenamiento y postentrenamiento. La model card no especifica el número de tokens de entrenamiento ni la composición del dataset, ni detalla si se emplearon técnicas de RLHF o DPO. La innovación técnica principal es la combinación de atención lineal y dispersa para reducir la huella de caché y acelerar la inferencia en secuencias largas, junto con los embeddings n-gram que mejoran la calidad sin sobrecarga de cómputo o memoria del acelerador. La capa MTP integrada en cada cuantización permite decodificación especulativa opcional para acelerar la inferencia. El modelo también incorpora un mecanismo de "Engram" que descarga a SSD para reducir el uso de RAM/VRAM, y Unsloth Desktop automatiza este proceso.

## Capacidades

- Generación de texto y razonamiento en tareas de conocimiento profesional y productividad.
- Capacidades de visión: el modelo es de tipo image-text-to-text, con codificador de visión integrado.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de múltiples pasos con ventana de contexto de 1M de tokens.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso en todos los niveles de esfuerzo, con niveles claramente diferenciados.
- Decodificación especulativa mediante MTP (opcional) integrada en cada cuantización.
- Soporte de tool calling / function calling: no se menciona explícitamente en la información disponible.
- Capacidades multilingües: no se detallan en la información disponible.
- Modo de pensamiento (thinking): la model card menciona niveles de esfuerzo de pensamiento, lo que implica un modo de razonamiento configurable con etiquetas think.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y revisar código de interfaces web, aprovechando su capacidad de codificación para entregables visuales y su contexto de 1M de tokens para mantener coherencia en proyectos de gran envergadura.
- Modelado 3D y desarrollo de videojuegos: Qwen4 está optimizado para software y herramientas profesionales de creación, por lo que puede asistir en la generación de scripts, assets procedurales y lógica de juego dentro de pipelines existentes.
- Asistencia agéntica de largo horizonte: con 1.048.576 tokens de contexto nativo, el modelo puede mantener el estado de tareas prolongadas de conocimiento profesional, como investigación documental multi-fuente o gestión de proyectos, sin perder el hilo entre interacciones.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto para extraer información estructurada o responder preguntas sobre el contenido visual.
- Despliegue local en estaciones de trabajo: la cuantización GGUF de 3 bits, según la model card, funciona con 18 GB de RAM, lo que permite ejecutar el modelo en equipos de consumo mediante llama.cpp o Unsloth Desktop, con descarga del Engram a SSD para aliviar la memoria.
- Automatización de flujos de productividad con decodificación especulativa: la capa MTP integrada permite acelerar la generación en producción, reduciendo la latencia en tareas de completado y resumen dentro de aplicaciones de ofimática o correo.
- Procesamiento de repositorios de código completos: la ventana de contexto de 1M tokens permite ingerir bases de código extensas para revisión, refactorización o generación de documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks para Qwen4-35B-A3B "se están finalizando y se actualizarán en esta sección".

## Requisitos de hardware

- VRAM estimada para inferencia: según la model card, un GGUF de 3 bits puede ejecutarse con 18 GB de RAM gracias a la descarga del Engram a SSD. El repositorio completo ocupa 744,4 GB, por lo que las cuantizaciones de mayor precisión requieren mucha más memoria.
- GPU recomendadas: no se especifican en la información disponible. Dado el tamaño del repositorio y los parámetros totales reales (56.376.690.560), las cuantizaciones altas probablemente requieran GPUs de centro de datos (A100, H100) o múltiples GPUs, aunque este dato no está confirmado.
- ¿Cabe en GPU de consumo? La cuantización de 3 bits con 18 GB de RAM sugiere que puede ejecutarse en equipos con 24 GB de VRAM/RAM (por ejemplo, RTX 3090/4090) o incluso en configuraciones con 18 GB, aunque no se confirma qué GPU concretas son compatibles.
- Opciones de despliegue: llama.cpp y Unsloth Desktop son las opciones mencionadas explícitamente. El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card menciona que la arquitectura híbrida ofrece inferencia más rápida y menor huella de caché en secuencias largas, y que MTP acelera la inferencia, pero sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoría que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica en la información disponible; como modelo generativo, es susceptible de producir contenido inexacto, especialmente en tareas de conocimiento especializado.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 1M de tokens, no se especifican los idiomas soportados ni posibles degradaciones en contextos muy largos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Caveat para producción: la model card advierte de que los benchmarks aún no están finalizados, por lo que no hay validación pública de rendimiento. El repositorio no registra descargas ni likes, lo que indica que la cuantización es reciente y no ha sido ampliamente validada por la comunidad.
- El uso del Engram con descarga a SSD introduce dependencia de almacenamiento y puede afectar la latencia según la velocidad del disco.
- La cuantización GGUF de 3 bits, aunque funcione con 18 GB de RAM, puede presentar degradación de calidad frente a precisiones mayores; la model card afirma precisión superior para Unsloth Dynamic v3.1, pero no aporta métricas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/personnanongratta/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
