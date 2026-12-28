# Xylolabs/Qwen3.6-35B-A3B-MLX-6bit

## Resumen

Qwen3.6-35B-A3B-MLX-6bit es una cuantización de 6 bits en formato MLX de los pesos de Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. El modelo base es un modelo de lenguaje causal de tipo MoE (mixture of experts) desarrollado por el equipo Qwen (Alibaba), con 35.000 millones de parámetros totales y 3.000 millones activos por token, pensado para ejecución eficiente en hardware Apple Silicon mediante la librería mlx-lm. Esta variante cuantizada reduce el tamaño de los pesos a 29,7 GB, manteniendo una fidelidad alta frente a BF16 según las métricas publicadas por el autor de la cuantización.

El modelo resuelve tareas de generación de texto, razonamiento, código y flujos agénticos, con una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens. La arquitectura combina capas de atención lineal (Gated DeltaNet) con capas de atención con compuerta (Gated Attention) y bloques MoE con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. Incluye además un módulo MTP (multi-token prediction) entrenado para decodificación especulativa.

La relevancia de esta ficha radica en que permite evaluar el modelo en un formato concreto de cuantización (6-bit MLX) y comprobar el compromiso entre tamaño de pesos y precisión, algo crítico para equipos que despliegan modelos MoE grandes en portátiles o estaciones Mac sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Gated DeltaNet + Gated Attention) con MoE |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | 6-bit MLX (affine g64); repo disponible en 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-lm |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un modelo de lenguaje causal con 40 capas y dimensión oculta de 2048. El diseño intercala bloques de atención lineal (Gated DeltaNet, 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y bloques de atención con compuerta (Gated Attention, 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64) en un patrón de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)). Cada bloque MoE contiene 256 expertos con dimensión intermedia de 512, de los que se activan 8 enrutados y 1 compartido por token. El vocabulario está rellenado a 248.320 tokens.

El entrenamiento pasa por fases de pre-entrenamiento y post-entrenamiento, con un módulo MTP entrenado en múltiples pasos para decodificación especulativa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas específicas de RLHF o DPO.

La cuantización de Xylolabs aplica un mapa de precisión diferenciado: `embed_tokens` y `lm_head` en 8-bit affine (g64), las capas `linear_attn`, `self_attn`, `shared_expert` y `routed switch_mlp` (40 capas) en 6-bit affine (g64, con OBS de dos pasadas para MoE), y las normas y compuertas del router MoE en bfloat16. El autor reporta métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con mlx-lm: KL de 0,005390 en WikiText-2 (top-1 97,17 %), KL de 0,005816 en chat (top-1 98,02 %) y KL de 0,008581 en texto reservado (top-1 96,85 %).

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno.
- Codificación agéntica: el modelo base prioriza flujos de frontend y razonamiento a nivel de repositorio.
- Soporte de tool calling y function calling (según el modelo base Qwen3.6).
- Razonamiento multi-paso y uso en agentes, con la opción de preservación de "thinking" para retener contexto de razonamiento entre turnos.
- Capacidades multilingües: no detalladas en la información disponible.
- Decodificación especulativa mediante MTP (multi-token prediction) en oMLX >= 0.8.6rc1.
- El modelo base es de tipo "Causal Language Model with Vision Encoder", pero esta cuantización se anuncia como text-only; no se confirma soporte de visión en los pesos MLX.

## Casos de uso

- Asistencia de código en local para desarrolladores en Mac: el modelo puede ejecutarse con mlx-lm en Apple Silicon y usarse como copiloto de código en editores o terminales, aprovechando la ventana de 262.144 tokens para incluir contexto de repositorio completo.
- Agentes de programación multi-paso: con soporte de tool calling y preservación de contexto de razonamiento, el modelo puede orquestar tareas como refactorizaciones, generación de tests o corrección de errores en pipelines de CI/CD.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo permiten mantener el historial de un cliente durante sesiones extensas sin truncar información.
- Análisis de documentos largos: la extensión hasta 1.010.000 tokens permite resumir o consultar contratos, informes o bases de código extensas en una sola pasada.
- Generación de código en producción: integrado en pipelines de CI/CD para revisión automática de pull requests, generación de documentación técnica o migración de código entre lenguajes.
- Prototipado de investigación en NLP: al ser un MoE con solo 3B parámetros activos, permite experimentar con arquitecturas híbridas y decodificación especulativa MTP con un coste computacional moderado.
- Evaluación de cuantizaciones: este repositorio sirve como referencia para comparar 6-bit frente a 4-bit y 8-bit en tareas de generación y chat, con métricas de KL y top-1 publicadas.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano pesos (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 37,734 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 |
| MLX 6-bit | 29,700 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 |
| MLX 4-bit | 21,627 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 |
| MLX 3-bit | 17,435 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 |

Los resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) del modelo base se publican en el blog de Qwen, pero no se incluyen con cifras en la información proporcionada; por tanto, no se reproducen aquí.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: el repositorio ocupa 29,7 GB en disco; en Apple Silicon la memoria unificada debe cubrir al menos ese tamaño más overhead de contexto y KV cache.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente). El autor midió fidelidad en NVIDIA H200 con mlx-lm, pero el despliegue típico es en Mac.
- Cabe en GPU de consumo: en Mac con 32 GB o más de memoria unificada es viable; en GPU NVIDIA de consumo no está soportado de forma nativa por MLX.
- Opciones de despliegue: mlx-lm (línea de comandos y librería), oMLX >= 0.8.6rc1 para decodificación especulativa MTP. El modelo base Qwen3.6-35B-A3B es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers en su formato original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-MLX-6bit (esta ficha) | 35B totales / 3B activos | 262.144 (extensible a 1.010.000) | Apache 2.0 | MLX, safetensors |
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 (extensible a 1.010.000) | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |
| Xylolabs Qwen3.6-35B-A3B-MLX-8bit | 35B totales / 3B activos | 262.144 | Apache 2.0 | MLX, safetensors |
| Xylolabs Qwen3.6-35B-A3B-MLX-4bit | 35B totales / 3B activos | 262.144 | Apache 2.0 | MLX, safetensors |

La diferencia entre las variantes MLX es el compromiso entre tamaño de pesos y fidelidad: 8-bit ofrece la mayor fidelidad (KL 0,004650 en WikiText-2) con 37,7 GB, mientras que 6-bit reduce a 29,7 GB con un aumento moderado de KL (0,005390); 4-bit baja a 21,6 GB pero el KL sube a 0,018223.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base Qwen3.6 no detalla sesgos en la documentación accesible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan métricas específicas de calibración o tasas de alucinación.
- Limitaciones de contexto o idioma: la ventana nativa es de 262.144 tokens, pero la extensión a 1.010.000 tokens requiere configuración adicional y puede degradar la precisión; no se detallan los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio para atribuciones.
- Caveats para producción: esta es una cuantización de 6 bits con pérdida de fidelidad frente a BF16 (KL 0,005390 en WikiText-2); el modelo base es "Causal Language Model with Vision Encoder" pero esta variante se anuncia como text-only, por lo que no debe asumirse soporte de visión. El despliegue está atado a MLX y Apple Silicon; para GPUs NVIDIA conviene usar el modelo base en Transformers o vLLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
