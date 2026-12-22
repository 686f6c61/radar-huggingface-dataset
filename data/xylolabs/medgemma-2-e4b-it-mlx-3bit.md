# Xylolabs/medgemma-2-E4B-it-MLX-3bit

## Resumen

MedGemma 2 E4B-it es la variante compacta multimodal de la colección MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 y orientada a comprender texto e imágenes médicas. Con 4B parámetros efectivos y una ventana de contexto de hasta 128K tokens, está diseñada para despliegues en el borde, móviles y entornos locales de desarrollador. Esta ficha concreta corresponde a la cuantización MLX de 3 bits publicada por Xylolabs a partir del checkpoint oficial `google/medgemma-2-E4B-it`.

La relevancia de esta versión reside en su huella reducida: 4,568 GB en disco, lo que permite ejecutar un modelo médico multimodal en hardware Apple Silicon mediante `mlx-lm` y `mlx-vlm`. Frente a las cuantizaciones de 4, 6 y 8 bits del mismo autor, la variante de 3 bits sacrifica fidelidad (KL de 0,342 en WikiText-2 frente a 0,015 en 8 bits) a cambio de un tamaño notablemente menor.

El modelo base pasa de responder preguntas multimodales de forma pasiva a incorporar razonamiento orientado a flujos clínicos reales, según indica la model card oficial. La licencia es la Health AI Developer Foundations Terms of Use de Google, no una licencia open source estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B densa), multimodal con codificadores de visión y audio |
| Parametros totales | 4B efectivos (variante E4B); recuento exacto no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | 3 bits (esta versión); el autor publica además 4, 6 y 8 bits. Codificadores de visión y audio en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | MLX (safetensors), para `mlx-lm` y `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura decoder-only de Gemma 4 en su diseño E4B denso, sin modificaciones estructurales respecto al modelo base. Es un modelo multimodal de tipo image-text-to-text: los codificadores de visión y audio se mantienen en BF16 en esta cuantización, mientras que el componente lingüístico se cuantiza a 3 bits mediante un método de cuantización OBS (Optimal Brain Surgeon) en dos pasadas con reajuste de escalas y sesgos. El proceso de cuantización se midió en una NVIDIA H200 con PyTorch frente al modelo en BF16.

El post-entrenamiento del LLM parte de Gemma 4 y utiliza un conjunto diverso de datos médicos desidentificados y con licencia, según la model card upstream (el detalle completo del dataset no está disponible en la información proporcionada). La model card menciona que MedGemma 2 incorpora capacidad de razonamiento, aunque no se especifican los métodos concretos de alineación (RLHF, DPO u otros) ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multimodal sobre entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes médicas: la model card cita ejemplos como resumir hallazgos de imagen en neumonía.
- Procesamiento de audio mediante codificador dedicado (mantenido en BF16 en esta cuantización).
- Razonamiento orientado a flujos clínicos, con capacidad de razonamiento multi-paso según la model card.
- Conversación multi-turno en formato instruction-tuned.
- Ventana de contexto de hasta 128K tokens, adecuada para historiales clínicos extensos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente clínico local en dispositivos Apple Silicon: con 4,568 GB de pesos y codificadores en BF16, el modelo puede ejecutarse íntegramente en un Mac con memoria unificada, permitiendo prototipos de asistencia médica sin enviar datos a la nube.
- Resumen de hallazgos de imagen: el modelo acepta imagen y texto y puede generar resúmenes estructurados de estudios, como el ejemplo de neumonía citado en la model card, útil para triaje preliminar.
- Documentación clínica con contexto largo: sus 128K tokens permiten procesar historiales, notas de evolución y resultados de laboratorio en una sola ventana para generar resúmenes o extraer entidades.
- Investigación y educación médica: análisis de casos con imágenes de apoyo en entornos de formación, con la ventaja de ejecución local y privacidad de los datos.
- Procesamiento de audio clínico: el codificador de audio permite transcribir o analizar grabaciones de consulta, siempre que la aplicación respete los términos de la licencia HAI-DEF.
- Evaluación comparativa de cuantizaciones: esta versión de 3 bits sirve para medir el compromiso entre tamaño y fidelidad (KL de 0,342 en WikiText-2) frente a las variantes de 4, 6 y 8 bits del mismo autor.
- Integración en pipelines de investigación con `mlx-vlm`: la API de línea de comandos permite generar respuestas sobre imágenes médicas en scripts reproducibles.

## Benchmarks y rendimiento

La model card del cuantizador publica métricas de divergencia KL y acuerdo Top-1 frente al modelo BF16, medidas en NVIDIA H200 con PyTorch sobre WikiText-2, chat y texto reservado:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3bit | 4.568 GB | 0.342485 (76.84%) | 0.341373 (79.71%) | 0.334280 (77.44%) |
| Xylolabs MLX 4-bit | 5.139 GB | 0.161905 (84.03%) | 0.122656 (88.15%) | 0.160928 (84.60%) |
| Xylolabs MLX 6-bit | 7.021 GB | 0.034923 (93.37%) | 0.013198 (96.60%) | 0.023754 (94.56%) |
| Xylolabs MLX 8-bit | 8.887 GB | 0.015266 (95.88%) | 0.005897 (98.12%) | 0.012237 (96.51%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño en disco de esta cuantización: 4,568 GB (repo de 4,6 GB), con codificadores de visión y audio en BF16.
- VRAM/memoria unificada estimada para inferencia: no disponible de forma explícita; el tamaño de pesos de 4,568 GB más overhead de contexto y activaciones sugiere que encaja en equipos Apple Silicon con 8 GB o más de memoria unificada, aunque el dato exacto no está publicado.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1 a M4). La cuantización se midió en NVIDIA H200 con PyTorch, pero los pesos publicados son MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA consumer en su formato actual.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `python -m mlx_vlm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it MLX 3bit (esta ficha) | 4B efectivos | 128K | 3 bits, 4,568 GB | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-E4B-it MLX 4bit | 4B efectivos | 128K | 4 bits, 5,139 GB | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-E4B-it MLX 8bit | 4B efectivos | 128K | 8 bits, 8,887 GB | HAI-DEF | Hugging Face |
| google/medgemma-2-E4B-it (base) | 4B efectivos | 128K | BF16 | HAI-DEF | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, otros modelos médicos multimodales) no está disponible en la información proporcionada. Dentro de la misma familia, la versión de 3 bits es la más pequeña pero también la de mayor divergencia KL; la de 4 bits ofrece un equilibrio sustancialmente mejor (KL 0,162 frente a 0,342) por 571 MB adicionales.

## Limitaciones y advertencias

- La cuantización de 3 bits presenta una divergencia KL notablemente mayor que las variantes de 4, 6 y 8 bits: acuerdo Top-1 de 76,84% en WikiText-2 frente a 95,88% en 8 bits. Para aplicaciones sensibles a la precisión, las versiones superiores son preferibles.
- Riesgo de alucinación inherente a modelos de lenguaje médicos; la model card no publica tasas de alucinación.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- La licencia HAI-DEF Terms of Use no es open source estándar e impone restricciones específicas para uso comercial y clínico; es obligatorio revisar los términos antes de producción.
- El modelo es una herramienta de apoyo y no sustituye el juicio clínico profesional; la model card no incluye advertencias adicionales detalladas en la información disponible.
- Al ser una cuantización de terceros (Xylolabs) sobre el checkpoint oficial, la responsabilidad de validación clínica recae en el integrador.
- El formato MLX limita el despliegue a ecosistema Apple; no hay pesos GGUF ni safetensors estándar para otras plataformas en esta publicación.
- Soporte de tool calling y agentes no confirmado en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Repositorio GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
