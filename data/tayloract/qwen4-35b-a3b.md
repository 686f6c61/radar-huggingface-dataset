# Tayloract/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, publicado por Tayloract bajo licencia Apache 2.0 y distribuido en formato Transformers. Se trata de un modelo de arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con mezcla de expertos (MoE) y una ventana de contexto nativa de 1.048.576 tokens. Según la model card, el modelo base declara 35B de parámetros con 3B activos, más 20B de embeddings n-gram y 2B de MTP; sin embargo, los pesos reales en safetensors suman 56.823.261.843 parámetros, lo que refleja esa suma de componentes.

El modelo está orientado a cargas de trabajo agénticas de largo horizonte, generación de código visual y creativo (frontend, modelado 3D, desarrollo de videojuegos) y tareas profesionales que requieren contexto muy largo. Incorpora un codificador de visión, por lo que su pipeline es image-text-to-text, y declara compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

Su relevancia actual radica en la combinación de una ventana de contexto de un millón de tokens con una arquitectura que reduce la huella de caché y acelera la inferencia en secuencias largas, además de un modo de razonamiento con niveles de esfuerzo separados y decodificación especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE, embeddings n-gram y MTP |
| Parametros totales | 56.823.261.843 (dato real de safetensors); la model card declara 35B + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un layout de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048, con un embedding de tokens de 248.320 (con padding) y un embedding n-gram de 10.000.000 de bigramas y trigramas en la capa 2. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 enrutados y 1 compartido activos, con dimensión intermedia de experto 512. Incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos para decodificación especulativa. El modelo se entrena en dos fases, preentrenamiento y postentrenamiento, e incluye un codificador de visión. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo de pensamiento claramente separados y más concisos que en versiones anteriores.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, con énfasis en entregables visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de múltiples pasos y menor número de rondas de interacción.
- Procesamiento de contexto muy largo gracias a la ventana nativa de 1.048.576 tokens.
- Compatibilidad con motores de servicio de producción como vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes agénticos de productividad: el modelo puede mantener tareas de largo horizonte con entregables sostenidos en el tiempo, apoyándose en su contexto de un millón de tokens para conservar el estado de la tarea entre rondas.
- Análisis de repositorios completos: con 1.048.576 tokens de contexto puede ingerir bases de código extensas y responder preguntas transversales sin trocear el código en fragmentos que pierdan dependencias.
- Desarrollo frontend asistido: genera componentes y maquetas a partir de capturas o especificaciones visuales, gracias a su codificador de visión y a su entrenamiento en entregables creativos.
- Modelado 3D y prototipado de videojuegos: puede producir scripts y configuraciones para herramientas profesionales dentro de flujos de trabajo agénticos.
- Automatización documental multimodal: procesa documentos con imágenes y texto en una sola pasada, adecuado para extracción y resumen de informes extensos.
- Despliegue autoalojado de alto rendimiento: al ser un MoE con solo 3B de parámetros activos, es viable servirlo con vLLM o SGLang en infraestructura propia, con menor coste por token que un modelo denso de tamaño equivalente.
- Evaluación de flujos industriales y profesionales: la model card cita un benchmark interno (Work360) orientado a flujos de trabajo sectoriales, lo que sugiere uso en asistentes especializados por dominio.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numéricos en texto. Cita las siguientes evaluaciones: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 113,7 GB en safetensors, lo que en precisión completa exige más de 113 GB de VRAM o memoria unificada.
- Con cuantización a 8 bits se estima un requisito en torno a 57 GB; a 4 bits, en torno a 28-30 GB. Estas cifras son estimaciones a partir del tamaño de los pesos, no datos publicados.
- GPU de centro de datos recomendadas: A100 80 GB, H100 80 GB o H200 para servir el modelo sin cuantizar; varias GPU en tensor parallel para producción de alta concurrencia.
- En GPU de consumo: posible con cuantización agresiva en tarjetas de 24 GB o más (RTX 4090, RTX 3090) para inferencia de un solo usuario, sujeto a la disponibilidad de pesos cuantizados, que la información disponible no confirma.
- Motores de despliegue recomendados por el autor: vLLM, SGLang y TokenSpeed; también Transformers. La model card menciona un cookbook de SGLang y una receta de vLLM.
- Latencia y throughput: no disponible. La arquitectura híbrida y los 3B de parámetros activos apuntan a una inferencia más rápida y una caché mucho menor que un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (pesos reales) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Transformers |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni resultados de evaluaciones de seguridad.
- Riesgo de alucinación inherente a los modelos generativos; no se aportan métricas de fidelidad.
- Idiomas soportados no declarados: el rendimiento fuera de los idiomas principales de entrenamiento es incierto.
- El recuento de parámetros de la model card (35B + 20B n-gram + 2B MTP) no coincide con el total real de safetensors (56,8B), lo que complica el dimensionamiento de memoria.
- No se confirma soporte explícito de tool calling ni de function calling en la información disponible.
- No hay datos publicados de benchmarks numéricos, latencia ni throughput, lo que limita la comparación objetiva con alternativas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos de los componentes derivados y de los servicios en la nube citados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tayloract/Qwen4-35B-A3B
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM: https://vllm.ai/
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
