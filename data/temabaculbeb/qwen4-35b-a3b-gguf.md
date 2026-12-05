# temabaculbeb/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, perteneciente a la familia Qwen4. Se distribuye como un modelo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, al que se suman 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (Multi-Token Prediction). La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de caché reducida.

El modelo está pensado para cargas de trabajo agénticas de largo horizonte, generación de código (incluido código visual como frontend, modelado 3D o desarrollo de videojuegos) y tareas de productividad sostenidas. Su diseño prioriza la eficiencia de tokens: menos rondas de interacción y razonamientos más concisos en cada nivel de esfuerzo. La versión aquí descrita es una cuantización GGUF publicada por el usuario `temabaculbeb` a partir del modelo base `Qwen/Qwen4-35B-A3B`, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs).

Esta ficha se refiere concretamente al repositorio GGUF, que ocupa 734,9 GB e incluye múltiples niveles de cuantización. El pipeline declarado es `image-text-to-text`, lo que confirma el soporte de entrada de imágenes. La licencia es Apache 2.0. No se han publicado aún resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE, embeddings n-gram y MTP |
| Parametros totales | 35B (LM) + 20B (embeddings n-gram) + 2B (MTP); 56.376.690.560 según safetensors del repo |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); niveles concretos no especificados en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con encoder de visión. El layout oculta 40 capas organizadas en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens es de 248.320 (con padding).

El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incluye un residual con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (bigramas y trigramas en la capa 2) suman 10.000.000 de entradas y mejoran la calidad sin coste adicional de cómputo o memoria de acelerador. El módulo MTP consta de 1 capa entrenada con múltiples pasos y habilita decodificación especulativa opcional integrada en cada cuantización. El modelo se entrenó en dos etapas (pre-entrenamiento y post-entrenamiento); no se detalla en la información disponible el volumen de tokens, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo de pensamiento claramente separados.
- Entrada de imágenes (pipeline `image-text-to-text`), lo que permite tareas de visión-lenguaje.
- Generación de código, incluido código para entregables visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y entrega de resultados a lo largo de múltiples rondas.
- Eficiencia de tokens: razonamientos más concisos y menos rondas de interacción por tarea.
- Decodificación especulativa mediante MTP opcional para acelerar la inferencia.
- Soporte de contexto extremadamente largo (1M tokens) gracias a la combinación de atención lineal y dispersa.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Desarrollo de frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones o capturas de imagen, apoyándose en su encoder de visión y en su contexto de 1M tokens para mantener todo el proyecto en memoria.
- Modelado 3D y desarrollo de videojuegos: generación de scripts y código de herramientas profesionales para pipelines creativos, donde el contexto largo permite razonar sobre varios ficheros y assets a la vez.
- Agentes autónomos de larga duración: tareas de productividad que requieren múltiples pasos e interacción sostenida, aprovechando la eficiencia de tokens y el bajo coste por tarea completada.
- Análisis de documentos extensos con imágenes: procesamiento de informes, manuales o contratos de cientos de miles de tokens junto con diagramas o figuras, gracias a la ventana nativa de 1M tokens.
- Asistente de conocimiento especializado: consultas sobre corpus muy grandes sin necesidad de trocear el contexto, con razonamiento conciso para reducir latencia y coste.
- Despliegue local en hardware de consumo: la cuantización de 3 bits con offload de Engram a SSD permite ejecutar el modelo con 18 GB de RAM mediante Unsloth Desktop o llama.cpp, adecuado para prototipado y uso personal.
- Automatización de tareas de oficina multi-turno: resúmenes, extracción de datos y redacción iterativa sobre conversaciones largas, donde el ahorro de rondas de interacción reduce el coste operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B se están finalizando y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio GGUF completo ocupa 734,9 GB, pero el peso efectivo en inferencia depende del nivel de cuantización elegido. La cuantización de 3 bits con offload de Engram a SSD puede ejecutarse con 18 GB de RAM según la documentación de Unsloth.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del modelo (35B totales, 3B activos) y los 20B adicionales de embeddings n-gram, se requiere gestión explícita de memoria; el offload a SSD es la vía documentada para hardware limitado.
- GPU de consumo: la ejecución en GPU de consumo no está confirmada; la vía soportada para hardware modesto es Unsloth Desktop con offload de Engram (18 GB de RAM en 3 bits).
- Opciones de despliegue: Unsloth Desktop y llama.cpp son las herramientas mencionadas explícitamente. vLLM, TGI y Ollama no se citan en la información disponible.
- Latencia y throughput: no disponibles. El módulo MTP opcional está integrado en cada cuantización para acelerar la inferencia mediante decodificación especulativa.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se han publicado benchmarks oficiales del modelo en la información disponible, por lo que su rendimiento real no puede verificarse todavía.
- La model card no detalla la composición del dataset de entrenamiento ni los procesos de alineación (RLHF/DPO), lo que dificulta evaluar sesgos conocidos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no cuantificado en la información disponible.
- Idiomas soportados no especificados; no se puede garantizar calidad fuera de los idiomas principales del modelo base.
- El repositorio GGUF es una cuantización de terceros (`temabaculbeb`), no una publicación oficial de Qwen; la fidelidad respecto al modelo base depende del proceso de cuantización de Unsloth.
- El tamaño del repositorio (734,9 GB) exige planificación de almacenamiento; el offload de Engram a SSD añade dependencia de la velocidad del disco.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de las herramientas de Unsloth.
- El soporte de tool calling y de agentes multi-paso no está confirmado explícitamente en la información disponible, aunque el modelo se posiciona para cargas agénticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/temabaculbeb/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
