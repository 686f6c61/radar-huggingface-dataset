# Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo Qwen3-4B-Thinking-2507, desarrollado originalmente por el equipo Qwen (Alibaba) y convertido por Xylolabs para su ejecución en hardware Apple Silicon mediante el framework MLX. El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin contar los embeddings) con 36 capas y atención GQA (32 cabezas de consulta, 8 de clave-valor), especializado exclusivamente en modo de razonamiento (thinking).

La relevancia de esta versión reside en que permite ejecutar localmente en un Mac con Apple Silicon un modelo de razonamiento de última generación con una ventana de contexto nativa de 262.144 tokens, a cambio de un peso en disco de 3,27 GB. La cuantización a 6 bits ofrece un equilibrio entre fidelidad respecto a la referencia BF16 (KL de 0,003970 en WikiText-2, top-1 de 96,81 %) y tamaño reducido, lo que lo hace viable en equipos con memoria unificada moderada.

El modelo está pensado para tareas de razonamiento complejo: matemáticas, lógica, ciencia, programación y uso de herramientas, así como comprensión de contextos largos. Al ser una cuantización del modelo oficial bajo licencia Apache 2.0, hereda tanto las capacidades como las restricciones de licencia del original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parámetros totales | 4,0B (3,6B sin embeddings) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | 6 bits (MLX); el autor publica también versiones 4-bit y 8-bit |
| Idiomas soportados | No disponible en la model card; el modelo base reporta métricas multilingües (MultiIF, MMLU-ProX, INCLUDE, PolyMATH) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 3,27 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 4.000 millones de parámetros con 36 capas y atención con query grouping (GQA) de 32 cabezas de consulta y 8 de clave-valor. La versión 2507 es una actualización del Qwen3-4B-Thinking original centrada en escalar la capacidad de razonamiento: aumenta la longitud de los razonamientos generados y mejora el rendimiento en tareas lógicas, matemáticas, científicas y de programación. El modelo funciona únicamente en modo de razonamiento (no dispone de modo instruct sin thinking), y la plantilla de chat por defecto inyecta la etiqueta think de apertura, por lo que es normal que la salida contenga la etiqueta de cierre sin la de apertura explícita.

La cuantización a 6 bits la realiza Xylolabs mediante su pipeline de cuantización MLX (referenciado en el repositorio tensix-bfp-gptq), partiendo de los pesos BF16 del modelo oficial. El autor publica métricas de fidelidad frente a la referencia BF16: KL de 0,003970 en WikiText-2 (top-1 del 96,81 %), KL de 0,004281 en Chat (top-1 del 97,10 %) y KL de 0,004056 en held-out (top-1 del 96,84 %), además de una verificación de respuestas de 7/7. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Razonamiento lógico y matemático avanzado (AIME25, HMMT25, GPQA, SuperGPQA).
- Generación de código y resolución de problemas de programación (LiveCodeBench v6, CFEval, OJBench).
- Modo de razonamiento obligatorio: el modelo piensa antes de responder y no ofrece modo instruct directo.
- Uso de herramientas y function calling (BFCL-v3, TAU1/TAU2 en dominios Retail, Airline y Telecom).
- Comportamiento agéntico multi-paso, con mejora notable en TAU1 y TAU2 respecto a la versión anterior.
- Comprensión de contexto largo de hasta 262.144 tokens.
- Capacidades multilingües evaluadas en MultiIF, MMLU-ProX, INCLUDE y PolyMATH.
- Instrucciones complejas y alineación con preferencias humanas (IFEval, Arena-Hard v2, WritingBench).
- Generación de texto creativo y escritura (Creative Writing v3, WritingBench).

## Casos de uso

- Razonamiento matemático y científico en local: el modelo puede resolver problemas de nivel competición (AIME25 con 81,3 puntos) ejecutándose en un Mac con Apple Silicon gracias a la cuantización MLX de 6 bits, sin depender de la nube.
- Asistente de programación con verificación de razonamiento: al soportar tool calling y razonamiento multi-paso, puede integrarse en flujos donde el modelo planifica, ejecuta herramientas y corrige errores antes de entregar el código.
- Agentes de atención al cliente multi-turno: las mejoras en TAU1-Retail (66,1) y TAU2-Retail (53,5) lo hacen adecuado para diálogos con herramientas de consulta de pedidos o reservas, manteniendo contexto largo entre turnos.
- Análisis de documentos extensos: con 262.144 tokens de contexto nativo, puede procesar contratos, informes o repositorios completos y razonar sobre ellos en una sola pasada.
- Automatización de tareas de oficina con function calling: el soporte de BFCL-v3 (71,2) permite conectarlo a APIs internas para generar informes, clasificar tickets o ejecutar acciones estructuradas.
- Prototipado de investigación en razonamiento: investigadores que necesiten reproducir experimentos de razonamiento o evaluar modelos en local pueden usar esta versión sin GPU dedicada, con métricas de fidelidad publicadas frente a BF16.
- Generación de contenido técnico y escritura asistida: WritingBench (83,3) y Creative Writing v3 (75,6) lo respaldan para redacción técnica con razonamiento previo.

## Benchmarks y rendimiento

Los datos de benchmarks del modelo base (Qwen3-4B-Thinking-2507) publicados en la model card son los siguientes, comparados con Qwen3-4B-Thinking y Qwen3-30B-A3B Thinking:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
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

Para las tareas de razonamiento y programación se usó una longitud de salida de 81.920 tokens. Arena-Hard v2 se evaluó con GPT-4.1 como juez.

Métricas de fidelidad de la cuantización 6-bit frente a BF16 (publicadas por Xylolabs):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---|---|---|---|---|---|---|---|
| MLX 6-bit | 3,27 GB | 0,003970 | 96,81 % | 0,004281 | 97,10 % | 0,004056 | 96,84 % | 7/7 |
| MLX 8-bit | 4,27 GB | 0,001442 | 98,28 % | 0,002618 | 98,65 % | 0,001809 | 97,86 % | No disponible |
| MLX 4-bit | 2,32 GB | 0,055407 | 88,86 % | 0,061059 | 89,20 % | 0,067007 | 87,63 % | No disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 3,3 GB de pesos en 6 bits, más overhead de KV cache y runtime; el contexto de 262.144 tokens exige memoria adicional significativa.
- GPU recomendadas: hardware Apple Silicon con MLX (series M1, M2, M3, M4); no está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer GPU: sí, en Mac con memoria unificada de 8 GB o superior para contextos cortos; para contextos muy largos se recomienda 16 GB o más.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), integración con `ml-explore/mlx-lm`; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-MLX-6bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | Cuantización 6-bit para Apple Silicon |
| Qwen3-4B-Thinking-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | Safetensors | Referencia sin cuantizar, mayor tamaño |
| Xylolabs MLX 8-bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | 4,27 GB, mayor fidelidad (KL 0,001442) |
| Xylolabs MLX 4-bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors | 2,32 GB, menor fidelidad (KL 0,055407) |
| Qwen3-4B-Thinking (versión anterior) | 4,0B | No disponible | Apache 2.0 | Safetensors | Peor rendimiento en razonamiento y agentes |

## Limitaciones y advertencias

- Solo modo thinking: no dispone de modo instruct directo; la plantilla de chat inyecta la etiqueta think de apertura automáticamente, lo que puede sorprender a integraciones que esperen control explícito.
- Longitud de razonamiento incrementada: el modelo genera cadenas de pensamiento más largas, lo que aumenta latencia y consumo de tokens en tareas simples.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en conocimiento factual fuera de los benchmarks.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Idiomas: la model card del cuantizado no lista idiomas soportados; el modelo base reporta métricas multilingües, pero la cobertura exacta por idioma no está detallada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los avisos del modelo base y del repositorio de cuantización.
- Compatibilidad limitada: al ser formato MLX, no se puede cargar en stacks estándar de GPU NVIDIA (vLLM, TGI) sin reconversión.
- El repositorio tiene 268 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún limitada; conviene validar la cuantización en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Versión 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Versión 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado: https://arxiv.org/abs/2505.09388
