# Xylolabs/flint-v1.1-MLX-4bit

## Resumen

Flint v1.1 MLX 4-bit es una conversión cuantizada del modelo RecursiveSI/flint-v1.1, un transformer decoder-only de tipo mixture-of-experts (MoE) desarrollado por Recursive para tareas de agentes de código. El modelo original cuenta con 39.800 millones de parámetros totales y aproximadamente 2.500 millones activos por token, e incluye la cabeza de salida en ese recuento. Esta versión, publicada por Xylolabs, aplica cuantización de 4 bits sobre los pesos y eleva a 6 bits las 167 proyecciones más sensibles a la cuantización, con el objetivo de preservar la precisión en el ecosistema MLX de Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 40.000 millones de parámetros en hardware de consumo de Apple (Mac Studio con memoria unificada), algo impensable en BF16 con ese tamaño. El modelo base está especializado en investigar bases de código, corregir errores, implementar funcionalidades y escribir tests, con soporte de razonamiento y uso de herramientas multi-turno. La versión MLX 4-bit ocupa 24,94 GB en disco y está pensada para macs con 48 GB de memoria unificada o más.

La licencia Apache 2.0 facilita el uso comercial, aunque el modelo es un derivado cuantizado de un checkpoint BF16 publicado por Recursive. La información disponible sobre idiomas soportados es limitada: la model card no especifica un listado de idiomas, aunque el modelo base se centra en código y texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts (MoE) |
| Parametros totales | 39,8 mil millones |
| Parametros activos | Aproximadamente 2,5 mil millones por token (incluye la cabeza de salida) |
| Longitud de contexto | 256K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits mixta (4-bit con 6-bit en 167 proyecciones sensibles) |
| Idiomas soportados | No disponible (la model card no especifica listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base Flint 1.1 es un transformer decoder-only de tipo MoE con 49 capas: 2 capas densas seguidas de 47 capas MoE. La atención combina 35 capas de ventana deslizante (sliding window de 513 tokens: el token actual y 512 precedentes) con 14 capas de atención completa, lo que reduce el coste computacional en secuencias largas manteniendo acceso global en capas clave. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica destacable de esta versión es la estrategia de cuantización mixta: 4 bits para la mayoría de pesos y 6 bits para las 167 proyecciones más sensibles, lo que según la model card preserva la precisión bajo cuantización de 4 bits. La model card del modelo base menciona una robustez de cuantización medida en NVFP4 simulado en BF16, con una caída de solo 1,2 puntos en la tasa de resolución de tareas frente a 3,4 puntos en la versión anterior Flint. No se detalla en la información disponible si hubo decodificación especulativa u otras técnicas de inferencia.

## Capacidades

- Generación de texto y razonamiento: el modelo soporta razonamiento multi-paso, con un modo de pensamiento implícito en el modelo base.
- Codificación y agentes: especializado en investigar bases de código, corregir errores, implementar funcionalidades y escribir tests.
- Uso de herramientas (tool calling / function calling): soporte multi-turno de herramientas, con una tasa de errores de llamada a herramientas inferior al 0,4 % en seis arneses de agentes de código según la model card.
- Generalización entre arneses: funciona con Pi, Mini-SWE-Agent, Claude Code, Cline y Codex, con tasas de resolución del 91,0 % al 93,5 % en 200 tareas por arnés.
- Capacidades multilingües: no disponible (la model card no especifica idiomas).
- Capacidad especial: preserva la precisión bajo cuantización de 4 bits, lo que permite ejecución en hardware Apple Silicon con memoria unificada.

## Casos de uso

- Reparación automática de errores en repositorios: el modelo puede analizar una base de código, localizar el fallo y proponer un parche, gracias a su entrenamiento específico en SWE-bench y su ventana de contexto de 256K tokens para examinar múltiples archivos.
- Implementación de funcionalidades en pipelines de CI/CD: integrado como agente que recibe una especificación, explora el repositorio, escribe el código y los tests, y valida el resultado con tool calling, reduciendo la intervención manual en tareas repetitivas.
- Asistente de código en local para desarrolladores: ejecutado con mlx-lm en un Mac Studio, permite chat interactivo y generación de código sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Generación de tests automatizados: el modelo puede inspeccionar una función y producir casos de prueba, usando su capacidad de razonamiento y su contexto largo para cubrir ramas y casos límite.
- Agente de búsqueda y recuperación de información en código: con soporte de tool calling, puede consultar índices, ejecutar comandos y encadenar pasos para responder preguntas sobre arquitectura o dependencias de un proyecto.
- Evaluación de calidad de parches en revisión de código: el modelo puede revisar un diff, señalar riesgos y sugerir mejoras, aprovechando su entrenamiento en arneses de agentes y su tolerancia a cuantización de 4 bits para despliegue en estaciones de trabajo Apple.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente al checkpoint BF16 en MLX (mlx-lm, commit 2d4df8d9), con chunks de 512 tokens de WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit mix | 24,94 GB | 0,812588 | 74,33 % | 0,611345 | 80,43 % | 0,765404 | 75,95 % |
| Xylolabs MLX 8-bit | 42,30 GB | 0,290489 | 87,07 % | 0,214646 | 89,98 % | 0,276756 | 87,82 % |

El modelo base Flint 1.1 reporta, según su model card: 64,5 % en Terminal-Bench 2.1, 91,5 % en SWE-bench Pro v2, 76,6 % en SWE-bench Verified, 66,8 % en MCP-Atlas (filtrado), 66,6 % en WideSearch y 96,2 % en IFEval. Estas métricas corresponden al checkpoint BF16, no a esta versión MLX 4-bit.

## Requisitos de hardware

- VRAM estimada: 24,94 GB de pesos en 4-bit mixto; se recomienda al menos 48 GB de memoria unificada en Apple Silicon para dejar margen a la caché KV y al contexto.
- GPU recomendadas: Mac Studio M5 Max con GPU de 40 núcleos y 48 GB de memoria unificada (contexto de 256K); Mac Studio M5 Ultra con 96 GB o más para contexto completo.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada de 48 GB o superior; no está pensado para GPUs NVIDIA de consumo en esta versión MLX.
- Opciones de despliegue: mlx-lm (a partir de la etiqueta v0.32.2, con commit 2d4df8d9 y MLX 0.32.5), mediante `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Flint v1.1 MLX 4-bit (esta ficha) | 39,8B | ~2,5B | 256K | Apache 2.0 | MLX safetensors 4-bit |
| Flint v1.1 MLX 8-bit | 39,8B | ~2,5B | 256K | Apache 2.0 | MLX safetensors 8-bit |
| Flint v1.1 BF16 (base) | 39,8B | ~2,5B | No disponible | Apache 2.0 | Safetensors BF16 |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una divergencia medible frente a BF16: KL de 0,812588 en WikiText-2 y una concordancia top-1 del 74,33 %, lo que puede degradar tareas sensibles a la precisión.
- El modelo está especializado en código y agentes; su rendimiento en tareas generales de texto o en idiomas distintos del inglés no está documentado.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en la generación de parches o llamadas a herramientas; se recomienda validación automática en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una conversión de un checkpoint de terceros (RecursiveSI/flint-v1.1); conviene revisar el NOTICE y las condiciones del modelo base.
- Esta versión MLX está orientada a Apple Silicon; no es directamente desplegable en vLLM, TGI o llama.cpp sin conversión adicional.
- La información sobre idiomas soportados y sesgos conocidos no está disponible en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Versión MLX 8-bit: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Repositorio de conversión y cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Documentación de Recursive: https://docs.recursive.com/getting-started
- Motor local de Recursive: https://github.com/recursive-oss/rec
- BENCHMARKS.md: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit/blob/main/BENCHMARKS.md
