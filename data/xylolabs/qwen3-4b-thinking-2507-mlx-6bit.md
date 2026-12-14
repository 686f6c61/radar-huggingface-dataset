# Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo Qwen3-4B-Thinking-2507, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión y cuantización la firma Xylolabs, que publica tres variantes (4, 6 y 8 bits) orientadas a la inferencia eficiente en hardware Apple Silicon mediante el framework MLX. El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin contar embeddings) con 36 capas y atención GQA (32 cabezas de consulta, 8 de clave-valor), diseñado específicamente para razonamiento en modo thinking.

La relevancia de esta ficha reside en dos factores. Primero, el modelo base 2507 supone una mejora sustancial frente al Qwen3-4B-Thinking original en tareas de razonamiento, matemáticas, código y uso de herramientas, con contexto nativo de 262.144 tokens. Segundo, la cuantización a 6 bits reduce el peso del repositorio a 3,3 GB manteniendo una divergencia KL frente a BF16 de solo 0,003970 en WikiText-2 y una coincidencia top-1 del 96,81%, lo que lo convierte en un compromiso atractivo entre calidad y huella de memoria para equipos con memoria unificada limitada.

El modelo solo funciona en modo thinking: el chat template inyecta automáticamente la etiqueta de apertura think, por lo que las respuestas incluyen cadenas de razonamiento largas. Está pensado para tareas complejas donde el coste computacional del razonamiento se justifica, no para respuestas rápidas de baja latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA |
| Parámetros totales | 4.0B (3.6B sin embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | 6 bits (MLX); el autor publica también 4 y 8 bits |
| Idiomas soportados | No disponible (la model card base no detalla lista; los benchmarks multilingües sugieren cobertura amplia) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Capas | 36 |
| Cabezas de atención | 32 Q / 8 KV (GQA) |
| Tamaño del repositorio | 3,3 GB |
| Librería | mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only con 36 capas y atención con query/key-value agrupadas (GQA), lo que reduce el coste de memoria de la caché KV durante la inferencia en contextos largos. Qwen no detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset. Sí se indica que el modelo pasó por fases de preentrenamiento y post-entrenamiento, y que la versión 2507 se centró en escalar la capacidad de razonamiento del Qwen3-4B original, mejorando la profundidad y calidad de las cadenas de pensamiento.

La innovación principal de esta variante es la cuantización MLX a 6 bits realizada por Xylolabs, que convierte los pesos BF16 originales a un formato optimizado para Apple Silicon. La model card reporta métricas de fidelidad frente a la referencia BF16: divergencia KL de 0,003970 en WikiText-2, 0,004281 en datos de chat y 0,004056 en un conjunto held-out, con coincidencias top-1 del 96,81%, 97,10% y 96,84% respectivamente. El modelo solo opera en modo thinking, con la etiqueta de apertura think inyectada por el chat template.

## Capacidades

- Generación de texto y razonamiento profundo en modo thinking, con cadenas de pensamiento extendidas.
- Razonamiento matemático y científico de nivel competitivo (AIME25, HMMT25, GPQA).
- Generación y razonamiento sobre código (LiveCodeBench, CFEval, OJBench).
- Uso de herramientas y function calling (BFCL-v3, benchmarks TAU).
- Razonamiento agéntico multi-paso con contexto largo.
- Comprensión de contexto largo de hasta 262.144 tokens.
- Capacidades multilingües (MultiIF, MMLU-ProX, INCLUDE, PolyMATH).
- Alineación con preferencias humanas e instrucciones (IFEval, Arena-Hard v2).
- Escritura creativa (Creative Writing v3, WritingBench).
- No soporta modo no-thinking: siempre razona antes de responder.

## Casos de uso

- Razonamiento matemático asistido: resolución de problemas de competición y demostraciones paso a paso, aprovechando su rendimiento en AIME25 (81,3) y HMMT25 (55,5). Adecuado para herramientas educativas o de investigación que toleran latencia alta a cambio de precisión.
- Generación de código en local: integración en editores o pipelines sobre Mac con MLX, usando el modelo para completar funciones, explicar código o detectar errores en un contexto de hasta 262K tokens que permite cargar repositorios enteros.
- Agentes autónomos con tool calling: el rendimiento en BFCL-v3 (71,2) y TAU2 (53,5 en Retail, 58,0 en Airline) lo hace viable para orquestar llamadas a APIs en flujos multi-paso, aunque con supervisión en producción.
- Análisis de documentos largos: contratos, informes o papers de decenas de miles de tokens que requieren razonamiento sobre el conjunto completo, gracias al contexto nativo de 262.144 tokens.
- Asistente de investigación científica: preguntas de nivel GPQA (65,8) y SuperGPQA (47,8) para apoyo en dominios técnicos, con la cautela de verificar respuestas por riesgo de alucinación.
- Prototipado en Apple Silicon: desarrolladores que quieren evaluar el comportamiento de Qwen3-4B-Thinking sin GPU dedicada, usando los 3,3 GB del checkpoint de 6 bits en un Mac con memoria unificada.
- Generación de contenido multilingüe: tareas de escritura y reescritura en varios idiomas, apoyándose en MultiIF (77,3) y WritingBench (83,3).

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 reportados por Qwen, comparados con Qwen3-4B-Thinking y Qwen3-30B-A3B Thinking:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Fidelidad de la cuantización 6 bits frente a BF16 (medida por Xylolabs):

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,003970 | 96,81% |
| Chat | 0,004281 | 97,10% |
| Held-out | 0,004056 | 96,84% |
| Answer check | — | 7/7 |

Comparación de variantes de cuantización del mismo autor:

| Variante | Tamaño | WikiText-2 KL | Top-1 |
|---|---:|---:|---:|
| 4 bits | 2,32 GB | 0,055407 | 88,86% |
| 6 bits | 3,27 GB | 0,003970 | 96,81% |
| 8 bits | 4,27 GB | 0,001442 | 98,28% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint de 6 bits ocupa 3,3 GB; con caché KV para contexto largo (262K tokens) el consumo crece de forma significativa. Para uso práctico con contextos moderados, reservar al menos 8-10 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPU NVIDIA ni CUDA.
- En consumer GPU: no aplica directamente, ya que el formato MLX es específico de Apple. Para NVIDIA habría que usar la versión original en transformers o una cuantización GGUF/AWQ alternativa.
- Opciones de despliegue: `mlx_lm.generate` (CLI) y la librería `mlx-lm` en Python. No es compatible con vLLM, TGI ni llama.cpp en este formato.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de razonamiento con cadenas de pensamiento largas, la latencia por respuesta será notablemente superior a la de un modelo instruct equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/plataforma |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-MLX-6bit | 4.0B | 262.144 | Apache 2.0 | MLX, Apple Silicon |
| Qwen3-4B-Thinking-2507 (original) | 4.0B | 262.144 | Apache 2.0 | safetensors BF16, GPU/CPU |
| Qwen3-4B-Thinking (versión anterior) | 4.0B | 32.768 (según versión) | Apache 2.0 | safetensors, GGUF |
| Qwen3-30B-A3B Thinking | 30B (3B activos, MoE) | 262.144 | Apache 2.0 | safetensors, GGUF |

Frente al original BF16, esta variante sacrifica una fracción mínima de fidelidad (KL ~0,004) a cambio de reducir el peso de 8 GB aproximados a 3,3 GB. Frente a la versión anterior Qwen3-4B-Thinking, la 2507 mejora de forma clara en razonamiento (AIME25 de 65,6 a 81,3), agentes (TAU2-Airline de 28,0 a 58,0) y alineación (Arena-Hard v2 de 13,7 a 34,9), aunque retrocede ligeramente en multilingüismo (MMLU-ProX de 61,0 a 64,2 es mejora; INCLUDE de 61,8 a 64,4 también). El Qwen3-30B-A3B Thinking sigue siendo superior en conocimiento general y algunas tareas, pero requiere hardware muy superior.

## Limitaciones y advertencias

- Solo modo thinking: no permite respuestas directas sin cadena de razonamiento, lo que incrementa latencia y consumo de tokens en todas las interacciones.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en dominios especializados; los benchmarks de conocimiento (MMLU-Pro 74,0, SuperGPQA 47,8) quedan por debajo de modelos mayores.
- La cuantización a 6 bits introduce una pérdida de fidelidad medible (KL ~0,004, top-1 ~96,8%); para aplicaciones sensibles a la precisión, considerar la variante de 8 bits.
- Formato MLX exclusivo de Apple Silicon: no desplegable en infraestructura NVIDIA/CUDA sin reconvertir a otro formato.
- Idiomas soportados no documentados explícitamente en la información disponible; el rendimiento multilingüe es inferior al de modelos especializados.
- Sesgos conocidos del modelo base no detallados en la información proporcionada; aplicar las precauciones habituales de evaluación de sesgo antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen y las condiciones de la conversión de Xylolabs.
- Contexto de 262K tokens: la caché KV en contextos muy largos puede agotar la memoria unificada de equipos con menos de 16 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Qwen Chat: https://chat.qwen.ai/
- Paper de referencia (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
