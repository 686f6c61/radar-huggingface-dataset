# Xylolabs/Qwen3.6-35B-A3B-MLX-3bit

## Resumen

Xylolabs/Qwen3.6-35B-A3B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por Xylolabs. Se trata de una versión optimizada para memoria que reduce el peso del modelo original de aproximadamente 70 GB en BF16 a unos 16,5 GB, manteniendo una calidad razonable para entornos con recursos limitados. Está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX.

El modelo base Qwen3.6-35B-A3B es un transformer causal con arquitectura MoE (Mixture of Experts) que combina capas de atención lineal Gated DeltaNet con capas de atención con compuertas (Gated Attention). Cuenta con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que le permite un rendimiento computacional eficiente. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000 tokens.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desarrolladores que necesitan ejecutar un modelo de gran tamaño en equipos con memoria unificada limitada, como Macs con 32 GB o 64 GB de RAM. La cuantización utiliza técnicas avanzadas de calibración como Full-Hessian Block-OBS, GPTQ intra-bloque y reconstrucción por bloques, con un tamaño efectivo de 3,82 bits por peso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder (MoE híbrido: Gated DeltaNet + Gated Attention) |
| Parámetros totales | 34.660.608.768 (aproximadamente 35B) |
| Parámetros activos | Aproximadamente 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 tokens |
| Tipos de cuantización | 3 bits (3,82 bits efectivos por peso), con capas selectivas en 6 bits, 8 bits y bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 archivos shard |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida de 40 capas con un layout de 10 bloques que alternan 3 capas de Gated DeltaNet (atención lineal) con 1 capa de Gated Attention (atención completa). La dimensión oculta es de 2048, con 32 cabezas de atención lineal para V y 16 para QK en las capas DeltaNet, y 16 cabezas para Q y 2 para KV en las capas de atención completa. El componente MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido por token, con una dimensión intermedia de experto de 512. Incluye una cabeza MTP (Multi-Token Prediction) entrenada con múltiples pasos.

El entrenamiento del modelo base incluye fases de pre-entrenamiento y post-entrenamiento, aunque no se especifican el número de tokens ni la composición exacta del dataset en la información proporcionada. La model card del modelo base menciona mejoras en codificación agéntica y una nueva opción de "Thinking Preservation" para retener contexto de razonamiento en mensajes históricos. La cuantización de Xylolabs aplica una calibración específica: los embeddings y la cabeza de salida se mantienen en 8 bits afines (g64), las proyecciones de atención, GDN, experto compartido y proyecciones sensibles en 6 bits (g64), los expertos enrutados en 3 bits (g64, con OBS MoE de 2 pasadas), y las normas y compuertas del router MoE en bfloat16. El encoder de visión y la cabeza MTP se omiten en esta versión cuantizada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Capacidades de codificación agéntica, incluyendo flujos de trabajo frontend y razonamiento a nivel de repositorio.
- Soporte de tool calling y function calling (heredado del modelo base).
- Razonamiento multi-paso y agentes autónomos.
- Modo de pensamiento (etiquetas think) con opción de preservación de contexto de razonamiento histórico.
- Capacidades multilingües (aunque los idiomas específicos no están detallados).
- Procesamiento de visión (el modelo base incluye un encoder de visión, aunque esta cuantización lo omite explícitamente).
- Predicción multi-token (MTP) en el modelo base, omitida en esta cuantización.

## Casos de uso

- Asistencia de codificación en local para desarrolladores con Mac: el modelo puede ejecutarse en Apple Silicon con 32-64 GB de memoria unificada, permitiendo autocompletado, generación de código y razonamiento sobre repositorios sin depender de la nube, gracias a sus 262.000 tokens de contexto.
- Prototipado de agentes autónomos en entornos con recursos limitados: con 3B de parámetros activos y soporte de tool calling, es adecuado para construir agentes que ejecutan tareas multi-paso en portátiles, reduciendo costes de inferencia.
- Análisis de documentos largos: la ventana de contexto de 262.000 tokens permite procesar informes extensos, contratos o documentación técnica en una sola pasada, útil para tareas de resumen y extracción de información en equipos de desarrollo.
- Generación de código en pipelines de CI/CD: el modelo puede integrarse en flujos de revisión automatizada de código o generación de pruebas unitarias, ejecutándose en hardware local para evitar enviar código propietario a servicios externos.
- Chatbot de atención al cliente con contexto extendido: la capacidad de mantener conversaciones multi-turno con contexto largo permite gestionar historiales de cliente completos sin truncamiento, adecuado para despliegues en entornos con requisitos de privacidad.
- Investigación y experimentación con modelos MoE cuantizados: sirve como banco de pruebas para estudiar el impacto de la cuantización agresiva (3 bits) en modelos de mezcla de expertos, con métricas de KL y top-1 disponibles para evaluar la degradación.
- Educación y demostraciones técnicas: al caber en equipos de consumo, permite a estudiantes e investigadores ejecutar un modelo de 35B en local para experimentar con técnicas de razonamiento y generación de código sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Los datos de benchmarks corresponden a métricas de fidelidad de la cuantización respecto al modelo BF16 de referencia, no a benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,828 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 28,795 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 20,722 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 16,530 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta cuantización específica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,5 GB para los pesos en 3 bits, más overhead de contexto y caché KV. Se recomienda un mínimo de 24 GB de memoria unificada para contexto moderado, y 32 GB o más para contexto largo.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con memoria unificada de 32 GB o superior. No es compatible con GPUs NVIDIA de forma nativa, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con 32 GB de RAM unificada o superior. En GPUs NVIDIA de consumo no es directamente utilizable sin conversión.
- Opciones de despliegue: mlx-lm (librería oficial de MLX), con comandos como `mlx_lm.generate`. No es compatible con vLLM, llama.cpp o TGI de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Tamaño en disco |
|---|---:|---|---|---|---:|
| Xylolabs/Qwen3.6-35B-A3B-MLX-3bit | 35B (3B activos) | 262.144 tokens | Apache 2.0 | MLX safetensors | 16,5 GB |
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 35B (3B activos) | 262.144 tokens | Apache 2.0 | MLX safetensors | 20,7 GB |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B (3B activos) | 262.144 tokens | Apache 2.0 | safetensors | ~70 GB (estimado) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación medible: el KL de WikiText-2 es de 0,049861 frente a 0,004650 del 8-bit, y el top-1 cae al 90,91 % frente al 97,48 %. Para tareas que requieren alta fidelidad, se recomienda la versión de 4 bits o superior.
- El encoder de visión y la cabeza MTP se han omitido, por lo que esta versión no soporta entrada de imágenes ni predicción multi-token.
- El modelo está diseñado exclusivamente para MLX y Apple Silicon; no es directamente compatible con ecosistemas CUDA como vLLM o TGI.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente exacerbado por la cuantización agresiva.
- No se especifican los idiomas soportados ni sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen3.6-35B-A3B.
- El tamaño del repositorio es de 16,6 GB, lo que requiere espacio en disco considerable y una descarga inicial significativa.
- Para producción con requisitos de alta precisión, se recomienda evaluar la versión de 4 bits (20,7 GB) o el modelo base en BF16.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3.6-35B-A3B-MLX-3bit](https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit)
- [Modelo base: Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- [Blog de Qwen3.6-35B-A3B](https://qwen.ai/blog?id=qwen3.6-35b-a3b)
- [Qwen Chat](https://chat.qwen.ai)
- [Repositorio de Xylolabs (tensix-bfp-gptq)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md (comparativa completa)](https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit/blob/main/BENCHMARKS.md)
