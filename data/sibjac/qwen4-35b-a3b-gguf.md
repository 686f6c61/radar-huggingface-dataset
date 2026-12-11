# sibjac/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) con 256 expertos, de los cuales se activan 8 enrutados por token. El modelo declara 35.000 millones de parámetros activos de 3.000 millones, a los que se suman 20.000 millones en embeddings n-gram y 2.000 millones en un módulo MTP (Multi-Token Prediction) para decodificación especulativa.

La propuesta central del modelo es la eficiencia en secuencias largas: la combinación de atención lineal y atención dispersa reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.000.000 de tokens. Además, incorpora embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador. El modelo está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo de conocimiento profesional.

Esta ficha corresponde a la cuantización GGUF publicada por el usuario sibjac, derivada del modelo base Qwen/Qwen4-35B-A3B y generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs). El repositorio tiene un tamaño de 743,7 GB, lo que refleja la inclusión de múltiples variantes de cuantización. La licencia es Apache 2.0. Cabe señalar que el pipeline declarado es image-text-to-text, coherente con la presencia de un codificador de visión en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de vision; hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con MoE |
| Parametros totales | 56.376.690.560 (dato real de safetensors); la model card declara 35B con 3B activados, mas 20B de embeddings n-gram y 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados de 256) |
| Longitud de contexto | 1.000.000 de tokens (nativa) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona una variante de 3 bits que corre con 18 GB de RAM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); el modelo base emplea safetensors |

Otros datos tecnicos declarados: dimension oculta 2048, 40 capas, embedding de tokens de 248.320 (con padding), 10.000.000 de embeddings n-gram (bigramas/trigramas en la capa 2). Layout: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). Gated DeltaNet: 32 cabezas de atencion lineal para V y 16 para QK, dimension de cabeza 128. Qwen Sparse Attention: 16 cabezas para Q y 2 para KV, dimension de cabeza 256, dimension RoPE 64, indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, dimension de cabeza del indexador 128, presupuesto de 512 bloques o 2048 tokens.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer hibrida que alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Qwen Sparse Attention (atención dispersa con indexador MQA y un presupuesto fijo de 512 bloques o 2048 tokens). Cada bloque va seguido de una capa MoE con 256 expertos y 8 expertos enrutados activados por token. Esta combinación reduce el coste de atención en secuencias largas y disminuye la huella de caché KV, lo que hace viable el contexto nativo de 1.000.000 de tokens.

Sobre la base del transformer se añaden dos componentes diferenciadores. Por un lado, una tabla de 10.000.000 de embeddings n-gram (bigramas y trigramas) aplicada en la capa 2, que aporta calidad adicional sin coste computacional ni de memoria del acelerador. Por otro, un módulo MTP (Multi-Token Prediction) de 2.000 millones de parámetros integrado en todas las cuantizaciones, que habilita decodificación especulativa para acelerar la inferencia. El modelo también incorpora un codificador de visión, lo que lo convierte en un modelo multimodal image-text-to-text.

El entrenamiento consta de preentrenamiento y postentrenamiento, según la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card menciona niveles de esfuerzo de razonamiento ("effort levels") claramente separados y una mayor concisión del pensamiento, lo que sugiere un postentrenamiento orientado a controlar la longitud del razonamiento, pero no se detalla la metodología.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables ("effort levels"), con un pensamiento más conciso que generaciones anteriores.
- Capacidades multimodales de imagen a texto gracias al codificador de visión integrado (pipeline image-text-to-text).
- Generación de código, con énfasis declarado en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: tareas sostenidas y de múltiples pasos orientadas a flujos de trabajo de conocimiento profesional.
- Decodificación especulativa mediante el módulo MTP integrado en todas las cuantizaciones, para acelerar la inferencia.
- Contexto nativo de 1.000.000 de tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones o capturas de pantalla, aprovechando su codificador de visión y su contexto de 1.000.000 de tokens para mantener coherencia en proyectos grandes.
- Modelado 3D y desarrollo de videojuegos: la model card destaca el rendimiento en software profesional de creación; se usaría para generar scripts, configuraciones y lógica de juego dentro de pipelines existentes.
- Agentes de conocimiento de largo horizonte: tareas que requieren múltiples rondas de interacción y seguimiento de estado durante horas, beneficiadas por el contexto largo y la reducción de rondas necesarias por la mayor eficiencia de tokens.
- Análisis de documentos extensos: con 1.000.000 de tokens de contexto, el modelo puede procesar manuales, expedientes o bases de código completas en una sola pasada, reduciendo la necesidad de fragmentación.
- Asistente de atención al cliente multi-turno: la ventana de contexto larga y la eficiencia de caché permiten mantener historiales extensos por sesión con menor coste de memoria.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF de Unsloth, con una variante de 3 bits que corre con 18 GB de RAM mediante offload del Engram a SSD, permiten ejecutar el modelo en equipos sin GPU de datacenter.
- Procesamiento de imágenes con salida textual: descripción, extracción de información o respuesta a preguntas sobre imágenes en flujos documentales, gracias al codificador de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog oficial de Qwen4-35B-A3B para más detalles, pero no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada por cuantización. La model card indica que una variante de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload del Engram a SSD.
- El repositorio GGUF ocupa 743,7 GB, lo que sugiere la presencia de múltiples variantes de cuantización en el mismo repo; conviene descargar solo la variante deseada.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño declarado (35B con 3B activos más componentes adicionales), se requiere hardware con memoria suficiente para la variante elegida; no se confirma compatibilidad con GPU de consumo concretas.
- Cabe en GPU de consumo: parcialmente, según la variante de cuantización y el uso de offload del Engram a SSD descrito por Unsloth. No se detallan modelos concretos.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia, aunque no se detalla.
- Latencia y throughput estimados: no disponibles. La model card afirma que el MTP integrado acelera la inferencia y que la arquitectura reduce el coste en secuencias largas, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. Se indica a continuación lo que puede contrastarse con la información disponible:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.000.000 tokens | Apache 2.0 | GGUF / safetensors | Hibrido atencion lineal + dispersa, vision, MTP |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia de la serie, ultra-disperso para agentes de largo horizonte; mencionado en la model card sin especificaciones |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de modelos comparables |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos comparables no puede verificarse con datos.
- La model card no detalla la composición del dataset de entrenamiento ni las técnicas de alineación (RLHF/DPO), lo que dificulta evaluar sesgos conocidos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Idiomas soportados no disponibles: no se puede confirmar la cobertura multilingüe ni la calidad por idioma.
- El soporte de tool calling / function calling no está confirmado explícitamente en la model card.
- El repositorio GGUF tiene 743,7 GB; es necesario seleccionar cuidadosamente la variante de cuantización para evitar descargas innecesarias.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que las condiciones del modelo base Qwen/Qwen4-35B-A3B sean compatibles; la model card del derivado declara Apache 2.0.
- El uso del offload del Engram a SSD introduce dependencia del almacenamiento y puede afectar a la latencia en producción.
- El contexto de 1.000.000 de tokens es nativo según la model card, pero no se documentan degradaciones de calidad a longitudes extremas.
- La fecha de creación del repositorio (2026-12-11) y el reducido número de descargas y likes (0) indican que se trata de una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sibjac/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog oficial Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.0 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram (mezcla de n-gramas): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Banner promocional de Ablit Models (incluido en la model card): https://ablitmodels.com
