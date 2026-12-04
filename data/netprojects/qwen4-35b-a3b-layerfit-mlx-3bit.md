# netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-3bit es una compilación cuantizada a 3 bits del modelo Qwen4-35B-A3B, un modelo de lenguaje y visión con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba Group. Esta versión concreta la publica NetProjects, un tercero no afiliado a Alibaba, y está empaquetada específicamente para ejecutarse en Apple Silicon mediante la librería MLX. El objetivo es hacer viable un modelo de gran tamaño en hardware de consumo de Apple, reduciendo los pesos a 30,9 GB en 7 fragmentos.

El modelo base combina 35.000 millones de parámetros totales con 3.000 millones activos por token, e incorpora además una tabla de embeddings n-gram de 20.000 millones de parámetros y una cabeza MTP (multi-token prediction) nativa. Es un modelo multimodal de tipo image-text-to-text, lo que significa que acepta tanto texto como imágenes como entrada y admite tool calling estructurado.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización selectiva por capas (LayerFit) que preserva las rutas críticas en mayor precisión mientras comprime los expertos enrutados, manteniendo una fidelidad medible frente al modelo BF16 original. Es una pieza útil para quienes quieren evaluar modelos MoE multimodales en equipos Mac sin infraestructura de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención lineal, mezcladores de hiperconexión y cabeza MTP; multimodal image-text-to-text |
| Parámetros totales | 56.823.261.843 (según safetensors); la model card indica 35B del modelo base más 20B de embeddings n-gram |
| Parámetros activos | 3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | LayerFit 3-bit: rutas críticas a 5-8 bits, expertos enrutados a 3 bits (grupo 64), tabla n-gram a 4 bits afín (grupo 32), cabeza de salida a 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 fragmentos, 30,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención lineal y mezcladores de hiperconexión, más una cabeza de predicción multi-token (MTP) nativa. Emplea 256 expertos enrutados de los que solo 8 se activan por token, lo que explica la diferencia entre los 35B totales y los 3B activos. Adicionalmente incorpora una tabla de embeddings n-gram de 20B parámetros, que en esta compilación se cuantiza a 4 bits afín con grupo 32 y puede mapearse en memoria.

La cuantización LayerFit, aplicada por NetProjects con la herramienta oMLX 0.8.5 (modo `oq`, calibración en streaming), asigna precisión de forma selectiva según la sensibilidad medida de cada capa. Las rutas siempre activas (expertos compartidos, proyecciones de atención lineal y tabla de embeddings) se mantienen a 8 bits; la atención y los mezcladores de hiperconexión entre 5 y 8 bits según sensibilidad; la cabeza de salida a 6 bits; y los expertos enrutados a 3 bits. El redondeo usa una matriz de importancia construida con 1.024 muestras de calibración de 512 tokens sobre los pesos BF16 originales, capa a capa. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text): responde preguntas sobre el contenido visual.
- Tool calling / function calling estructurado, verificado por el autor con una llamada a herramienta y uso de su resultado.
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Razonamiento de varios pasos y uso de agentes: no confirmado explícitamente en la documentación.

## Casos de uso

- Asistente local en Mac: desplegar un modelo multimodal de 35B en un equipo Apple Silicon con 32 GB o más de memoria unificada, sirviéndolo con oMLX para conversaciones de texto e imagen sin conexión a la nube.
- Análisis de imágenes en escritorio: usar el runner incluido `run_qwen4.py` para responder preguntas sobre capturas, diagramas o fotografías, aprovechando la entrada image-text-to-text del modelo.
- Automatización con herramientas: integrar el tool calling estructurado en flujos donde el modelo debe invocar funciones (consultas a APIs, operaciones de ficheros) y consumir sus resultados, algo que el autor valida en la model card.
- Prototipado de agentes en local: emplear la cabeza MTP y el contexto conversacional para experimentar con razonamiento multi-paso en un entorno de desarrollo sin GPU dedicada.
- Evaluación de cuantización: usar esta compilación como referencia para medir el impacto de la cuantización selectiva comparando su fidelidad (85,5% de coincidencia top-1 en texto y código) frente a las variantes de 2,5, 4 y 5 bits del mismo autor.
- Investigación en hardware de consumo: estudiar el rendimiento de un MoE multimodal de 35B en Apple Silicon, con la tabla n-gram mapeada en memoria para reducir la presión sobre la RAM.
- Generación de código asistida: aunque no hay benchmarks específicos, el modelo base es de propósito general y la compilación preserva las rutas de atención a mayor precisión, lo que la hace apta para tareas de código en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad frente al modelo BF16 original:

| Conjunto de prueba | Posiciones | Coincidencia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 85,5% | 0,104 |
| Respuestas de chat (12 prompts) | 451 | 91,1% | 0,153 |

## Requisitos de hardware

- Memoria: los pesos ocupan 30,9 GB, por lo que se recomienda un Mac con al menos 32 GB de memoria unificada; 36 GB o 48 GB dejan margen para el contexto y el procesador.
- GPU: exclusivamente Apple Silicon (MLX). No está pensado para GPU NVIDIA ni AMD.
- Cabe en hardware de consumo Apple (MacBook Pro, Mac Studio) con memoria unificada suficiente; no cabe en GPUs de consumo tipo RTX 4090 por falta de soporte MLX y por el tamaño.
- Despliegue: oMLX 0.8.5 (instalación Homebrew) o el runner offline `run_qwen4.py` incluido. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el soporte de Qwen4 no está todavía en `mlx-lm` / `mlx-vlm` estándar.
- Dependencias: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2.
- Latencia y throughput: no disponibles; el runner offline usa decodificación greedy y procesa una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-3bit | 35B (3B activos) + 20B n-gram | no disponible | MLX safetensors | Apache 2.0 | Hugging Face (NetProjects) |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | 35B (3B activos) + 20B n-gram | no disponible | MLX safetensors | Apache 2.0 | Hugging Face (NetProjects) |
| Qwen4-35B-A3B-LayerFit-MLX-5bit | 35B (3B activos) + 20B n-gram | no disponible | MLX safetensors | Apache 2.0 | Hugging Face (NetProjects) |
| Qwen4-35B-A3B (BF16 original) | 35B (3B activos) + 20B n-gram | no disponible | safetensors | Apache 2.0 | Hugging Face (Qwen) |

Las variantes de 4 y 5 bits ofrecen mayor fidelidad a costa de más memoria; la de 2,5 bits reduce el tamaño a cambio de menor precisión. No se dispone de datos de benchmarks para comparar el rendimiento absoluto frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo cuantizado: la coincidencia top-1 frente al BF16 es del 85,5% en texto y código, por lo que puede divergir del original en tareas sensibles a la precisión.
- Soporte limitado: requiere oMLX 0.8.5 o el runner incluido; no funciona con las herramientas estándar de MLX ni con otros motores de inferencia.
- Exclusivo para Apple Silicon: no es desplegable en GPU NVIDIA, AMD ni en CPU convencional.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar el uso en escenarios de contexto largo sin verificación previa.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado específicamente en esta compilación.
- Sesgos: no documentados en la información proporcionada; heredados del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no está afiliado a Alibaba Group ni al equipo Qwen; conviene revisar la licencia del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta: poca validación comunitaria.
- El runner offline procesa una petición a la vez, lo que limita su uso en producción concurrente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Variante 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Variante 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Perfil del autor: https://huggingface.co/netprojects
- Sitio web del autor: https://netprojects.com
