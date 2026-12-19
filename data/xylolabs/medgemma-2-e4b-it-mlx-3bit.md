# Xylolabs/medgemma-2-E4B-it-MLX-3bit

## Resumen

medgemma-2-E4B-it-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo google/medgemma-2-E4B-it, publicada por Xylolabs. Se trata de un checkpoint multimodal de tipo imagen-texto-a-texto orientado a aplicaciones sanitarias, derivado de la familia MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones estructurales del decodificador. El modelo original es la variante compacta de 4B parámetros efectivos, pensada para despliegue en dispositivos locales, edge y móvil, con una ventana de contexto de hasta 128K tokens.

La relevancia de esta ficha concreta es que reduce el peso del modelo base a 4,568 GB manteniendo los codificadores de visión y audio en BF16 sin cuantizar, lo que permite ejecutar un modelo médico multimodal en hardware Apple Silicon con memoria unificada moderada. La cuantización se ha realizado con OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos, y el autor publica métricas de divergencia KL frente a BF16 en WikiText-2, chat y texto reservado.

Es un modelo de instrucciones (it) con capacidad de razonamiento y comprensión de imágenes médicas 2D y 3D, radiología, histopatología, oftalmología y dermatología, además de datos EHR basados en FHIR durante el post-entrenamiento. La licencia es Health AI Developer Foundations (HAI-DEF) de Google, con términos específicos para uso sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B dense), multimodal con codificadores de visión y audio |
| Parametros totales | 4B efectivos (variante E4B); recuento exacto no disponible |
| Parametros activos | No aplica (modelo denso; la variante MoE A4B es otro checkpoint) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | 3 bits (pesos LLM); codificadores de visión y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF), license: other |
| Formato de pesos | MLX safetensors (repo de 4,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 E4B dense, un transformer decoder-only sin modificaciones respecto al diseño base de Gemma 4. El componente LLM se post-entrena desde Gemma 4 utilizando datos médicos desidentificados y con licencia: texto médico, pares de pregunta-respuesta clínicos, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología y dermatología. El modelo original está orientado a razonamiento clínico y flujos de trabajo reales, no solo a respuesta pasiva de preguntas.

La cuantización de esta ficha es específica de Xylolabs: 3 bits con OBS en dos pasadas y reajuste de escalas y sesgos, preservando los codificadores de visión y audio en BF16 sin cuantizar. El pipeline es `image-text-to-text` y se ejecuta con `mlx-vlm` y `mlx-lm`. Las métricas de fidelidad frente a BF16 publicadas por el autor son: WikiText-2 KL 0,342485 (Top-1 76,84%), Chat KL 0,341373 (Top-1 79,71%) y Held-out KL 0,334280 (Top-1 77,44%).

## Capacidades

- Generación de texto y razonamiento clínico en instrucciones médicas.
- Comprensión de imagen médica: radiología 2D y 3D, histopatología, oftalmología y dermatología.
- Entrada multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Capacidad de audio según los codificadores preservados en BF16 (soporte exacto no disponible).
- Razonamiento multi-paso orientado a flujos clínicos.
- Modo de instrucciones (it) para conversación multi-turno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Triaje radiológico asistido: el modelo puede recibir una imagen de radiografía junto con una consulta textual y devolver hallazgos estructurados, aprovechando el codificador de visión en BF16 y la ventana de 128K tokens para incluir historial clínico extenso en el mismo prompt.
- Documentación clínica automática: resumen de notas y registros EHR basados en FHIR, con contexto largo para agregar múltiples episodios del paciente en una sola pasada.
- Apoyo a la decisión en histopatología y dermatología: clasificación y descripción de imágenes de biopsias o lesiones cutáneas en entornos con recursos limitados, ejecutando el modelo en un portátil Apple Silicon.
- Asistente conversacional para profesionales sanitarios: conversaciones multi-turno con razonamiento clínico, adecuado para consultas de referencia rápida en consulta o guardia.
- Despliegue en edge y dispositivos móviles: al ocupar 4,568 GB en 3 bits, cabe en equipos con memoria unificada de 8-16 GB, lo que permite prototipos locales sin infraestructura cloud.
- Investigación médica reproducible: ejecución local de un modelo médico multimodal con licencia HAI-DEF para experimentos de evaluación sin enviar datos a servicios externos.
- Procesamiento de imágenes oftalmológicas: análisis de retinografías en campañas de cribado con hardware de bajo coste.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16 (divergencia KL y acuerdo Top-1), no benchmarks de tareas médicas estándar como MMLU o MedQA.

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3bit (esta ficha) | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |
| Xylolabs MLX 4-bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| Xylolabs MLX 6-bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| Xylolabs MLX 8-bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |

Medido en NVIDIA H200 (PyTorch) frente a BF16. No se han publicado resultados de benchmarks de tareas médicas (MedQA, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: alrededor de 4,6 GB de pesos en 3 bits, más overhead de activaciones y KV cache; con contexto de 128K tokens el consumo de KV cache puede ser sustancial y no está cuantificado en la información disponible.
- GPU recomendadas: el formato MLX está optimizado para Apple Silicon (M1/M2/M3/M4 con memoria unificada); no está pensado para GPUs NVIDIA. Las métricas del autor se midieron en H200 pero ejecutando PyTorch BF16, no el formato MLX.
- Cabe en consumer GPU: en Apple Silicon con 8 GB de memoria unificada o superior es viable para contextos cortos; para contextos largos se recomienda 16 GB o más.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`). No disponible para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-MLX-3bit (esta ficha) | 4B efectivos | 128K | MLX 3-bit | HAI-DEF | 4,568 GB, Top-1 ~77% frente a BF16 |
| Xylolabs/medgemma-2-E4B-it-MLX-4bit | 4B efectivos | 128K | MLX 4-bit | HAI-DEF | 5,139 GB, Top-1 ~84-88% |
| Xylolabs/medgemma-2-E4B-it-MLX-6bit | 4B efectivos | 128K | MLX 6-bit | HAI-DEF | 7,021 GB, Top-1 ~93-96% |
| Xylolabs/medgemma-2-E4B-it-MLX-8bit | 4B efectivos | 128K | MLX 8-bit | HAI-DEF | 8,887 GB, Top-1 ~95-98% |
| google/medgemma-2-E4B-it (base) | 4B efectivos | 128K | Safetensors BF16 | HAI-DEF | Referencia de fidelidad |
| google/medgemma-2-26B-A4B-it | 26B MoE (~4B activos) | 256K | Safetensors | HAI-DEF | Variante servidor, no edge |

La comparativa natural es entre las distintas cuantizaciones del mismo modelo base: la versión 3-bit es la más ligera (4,568 GB) a costa de una caída notable de fidelidad (Top-1 ~77% frente a ~96% del 8-bit). El 4-bit ofrece un equilibrio razonable con 5,139 GB y Top-1 ~84-88%.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la fidelidad de forma apreciable: la divergencia KL es aproximadamente el doble que en 4 bits y el acuerdo Top-1 cae por debajo del 80% en todos los conjuntos evaluados. No es recomendable para tareas clínicas sensibles sin validación específica.
- Riesgo de alucinación inherente a modelos de lenguaje médico; la cuantización agresiva puede amplificarlo.
- El modelo no sustituye el juicio clínico y debe usarse como herramienta de apoyo con supervisión profesional.
- Licencia HAI-DEF con términos específicos: revisar restricciones de uso comercial y sanitario antes de desplegar en producción.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá del inglés.
- Formato MLX restringe el despliegue a Apple Silicon; no es portable a GPUs NVIDIA sin reconversión.
- El contexto de 128K tokens puede consumir memoria significativa en KV cache, no cuantificada en la información disponible.
- No hay benchmarks de tareas médicas publicados para esta cuantización; las métricas disponibles solo miden fidelidad frente a BF16.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Benchmark completo: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit/blob/main/BENCHMARKS.md
- Cuantización 4-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Cuantización 6-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Cuantización 8-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Gemma 4: https://gemma.ai/models/gemma-4/
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
