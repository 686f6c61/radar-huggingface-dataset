# Xylolabs/Nanbeige4.3-3B-MLX-4bit

## Resumen
Nanbeige4.3-3B-MLX-4bit es la versión cuantizada a 4 bits en formato MLX del modelo Nanbeige4.3-3B, un modelo de lenguaje compacto de tipo agéntico desarrollado por Nanbeige y empaquetado por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon (y, según la propia model card, también sobre MLX CUDA). El modelo base es un transformer con arquitectura Looped Transformer de 3.000 millones de parámetros no-embedding, pensado para tareas de programación, uso de herramientas, trabajo de oficina, investigación profunda y razonamiento. El paquete de Xylolabs aplica cuantización de 4 bits mediante OBS (Optimized Brain Surgeon / método de cuantización con compensación de error) sobre el modelo original en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B diseñado para agentes en equipos con memoria unificada de Apple (o en GPUs compatibles con MLX) con un peso de repositorio de 2,5 GB, manteniendo, según los datos del autor de la cuantización, una fidelidad top-1 del 84,17% en WikiText-2 y del 87,32% en datos de chat frente al modelo BF16. La licencia Apache 2.0 y la disponibilidad de formatos GGUF y NVFP4 del mismo base facilitan su integración en distintos despliegues.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (3B parametros no-embedding, segun model card del base) |
| Parametros totales | 3B (no-embedding; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX, cuantizado con OBS); el repo ofrece tambien 8 bits, 6 bits, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B de parámetros no-embedding, construida sobre Nanbeige4.2-3B. Según la model card, el entrenamiento incorpora On-Policy Distillation (OPD) desde el modelo de mayor escala Nanbeige4.3-33B, situada entre la fase de SFT y la de RL. La OPD combina alineamiento denso a nivel de token con ponderación de recompensa a nivel de respuesta, centrando la curación de datos en turnos críticos, difíciles y propensos a error donde el profesor destaca y el estudiante aún falla. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como DPO o decodificación especulativa.

La versión publicada por Xylolabs no modifica el entrenamiento: convierte los pesos del modelo base (revisión 3c941ac5 de Nanbeige) a MLX y los cuantiza a 4 bits con OBS. La calibración se realizó con la revisión e46ac262, cuyos pesos, tokenizador y configuración son idénticos byte a byte a los de la revisión usada para el paquete.

## Capacidades
- Generación de texto y razonamiento general, con modo Non-Thinking para respuestas rápidas y modo de razonamiento extendido (etiquetas think) según la model card del base.
- Programación y generación de código.
- Uso de herramientas (tool use) y soporte para agentes, con generalización declarada entre distintos arneses de agente.
- Trabajo profesional de oficina y tareas de investigación profunda.
- Razonamiento matemático y multi-paso (mencionado en el alcance del base, sin detalles de benchmarks en la información disponible).
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).
- Visión y audio: no disponible.

## Casos de uso
- Asistente de programación local en Mac: integrado con `mlx-lm` y el arnés de agente recomendado en la model card, el modelo puede ejecutarse en un Mac con Apple Silicon para autocompletar, refactorizar y explicar código sin depender de la nube, gracias a su tamaño de 2,49 GB en 4 bits.
- Agente de automatización de tareas de oficina: el modelo base está orientado a trabajo profesional de oficina y uso de herramientas, por lo que puede encadenar llamadas a APIs de calendario, correo o documentos en un flujo multi-paso.
- Investigación profunda asistida: el modelo está entrenado para tareas de deep research y puede orquestar búsquedas y síntesis de resultados en un pipeline de agente con múltiples iteraciones.
- Chatbot de atención al cliente en local: con modo Non-Thinking para baja latencia y despliegue en hardware consumer, es adecuado para conversaciones multi-turno en aplicaciones donde la privacidad exige inferencia local.
- Evaluación y prototipado rápido de agentes: su reducido tamaño permite iterar sobre prompts y arneses de agente en una estación de trabajo antes de escalar a modelos mayores, comparando el comportamiento con la versión 33B del mismo linaje.
- Generación de código en pipelines de CI/CD: puede integrarse como paso de revisión o generación de parches en un flujo de integración continua que corra en runners con MLX o, mediante los formatos GGUF/NVFP4 del mismo base, en GPUs NVIDIA.
- Educación y experimentación con cuantización: el paquete incluye métricas de fidelidad (KL y top-1) frente a BF16 para tres niveles de cuantización, lo que lo convierte en un caso práctico para estudiar el impacto de la cuantización en modelos de 3B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: el repositorio ocupa 2,5 GB y el archivo cuantizado a 4 bits pesa 2,49 GB, por lo que se necesita aproximadamente esa cantidad de memoria unificada o VRAM más el espacio para el contexto y el búfer KV.
- GPU recomendadas: hardware Apple Silicon con Metal para MLX (la model card indica compatibilidad con `mlx-lm` y que las métricas se midieron con MLX CUDA en H200).
- Cabe en GPU consumer: sí, en equipos Apple Silicon con al menos ~4 GB de memoria unificada disponible; en GPUs NVIDIA consumer sería necesario recurrir a las versiones GGUF o NVFP4 del mismo base, no incluidas en este repositorio.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), y para otros entornos las variantes GGUF (compatible con llama.cpp, Ollama y similares) y NVFP4 publicadas por el mismo autor.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-MLX-4bit | 3B (no-embedding) | no disponible | Fidelidad 4-bit: top-1 84,17% WikiText-2 / 87,32% chat frente a BF16 | Apache 2.0 | Hugging Face, mlx-lm |
| Xylolabs/Nanbeige4.3-3B-MLX-6bit | 3B (no-embedding) | no disponible | Fidelidad 6-bit: top-1 94,32% WikiText-2 / 96,18% chat | Apache 2.0 | Hugging Face, mlx-lm |
| Xylolabs/Nanbeige4.3-3B-MLX-8bit | 3B (no-embedding) | no disponible | Fidelidad 8-bit: top-1 97,07% WikiText-2 / 97,74% chat | Apache 2.0 | Hugging Face, mlx-lm |
| Nanbeige/Nanbeige4.3-3B (BF16) | 3B (no-embedding) | no disponible | Referencia de fidelidad; la model card del base declara superioridad frente a modelos ≤4B y líder frente a modelos de 9B-15B en su conjunto | Apache 2.0 (según licencia del paquete) | Hugging Face |

No se dispone en la información proporcionada de resultados numéricos de benchmarks que permitan comparar con modelos de otras familias del mismo tamaño (por ejemplo, Qwen, Llama o Gemma en el rango 3B-4B).

## Limitaciones y advertencias
- La cuantización a 4 bits degrada notablemente la fidelidad respecto a BF16: top-1 del 84,17% en WikiText-2 y del 82,04% en held-out, frente a más del 97% en 8 bits. Para tareas sensibles a precisión conviene usar las variantes de 6 u 8 bits.
- Riesgo de alucinación inherente a modelos de 3B; no se han publicado evaluaciones de veracidad en la información disponible.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingüe sin verificación previa.
- Longitud de contexto no disponible; el diseño de pipelines con ventanas largas requiere consultar la model card del base.
- La licencia Apache 2.0 permite uso comercial, pero el paquete es una modificación de Xylolabs sobre el modelo de Nanbeige; deben revisarse los archivos LICENSE y NOTICE del repositorio.
- El recuento de parámetros del repositorio está sin verificar según la propia plataforma; el tamaño de 3B proviene de la model card del base, no de una auditoría independiente.
- El formato MLX está orientado a Apple Silicon; en GPUs NVIDIA o entornos CPU conviene usar las variantes GGUF o NVFP4.
- Las métricas de cuantización se midieron con MLX CUDA sobre H200; el rendimiento en Apple Silicon puede diferir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión upstream usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Modelo profesor 33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo predecesor 4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Twitter de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
