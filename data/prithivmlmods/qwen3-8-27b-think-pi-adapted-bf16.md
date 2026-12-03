# prithivMLmods/Qwen3.8-27B-think-pi-adapted-bf16

## Resumen

Qwen3.8-27B-think-pi-adapted-bf16 es un checkpoint autónomo en BF16 publicado por prithivMLmods que resulta de fusionar el adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` sobre el modelo base `Qwen/Qwen3.8-27B`. El objetivo del adaptador es convertir el modelo en la columna vertebral del agente de programación **pi**, especializado en tareas de ingeniería de software y operaciones de terminal, entrenado con aprendizaje por refuerzo AsyncGRPO en entornos Harbor/OpenEnv y con el modo de razonamiento activado (nivel `xhigh`). Al fusionar los pesos, el resultado puede servirse en cualquier motor de inferencia que no soporte LoRA de forma nativa.

El modelo conserva la arquitectura del Qwen3.8-27B original (transformer denso con soporte de decodificación multi-token, MTP) y sus 27.781.427.952 parámetros totales, empaquetados en 18 shards de safetensors que suman 55,6 GB en el repositorio. El adaptador original tiene rango r=32 y alpha=64, y afecta a las proyecciones q, k, v, o, gate, up y down; se entrenó durante 90 pasos. La fusión aplica la actualización estándar `W + (alpha/r)·B@A` en fp32 y vuelve a BF16, preservando el layout de shards, los nombres de tensores y todos los tensores MTP.

La relevancia de esta ficha radica en que combina un modelo denso de 27B con un ajuste fino orientado a agentes de terminal, con métricas declaradas de 76,5% en SWE-bench Pro (hard 51) y 57,5% en Terminal-Bench 2.1 para el adaptador sobre el base BF16, además de una reducción del 35-42% en tokens de salida y del 7-15% en llamadas a herramientas en tareas resueltas. No obstante, esas cifras no se han reevaluado sobre este checkpoint fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) con soporte de decodificacion multi-token (MTP) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (este checkpoint); existen variantes GGUF, NVFP4 y NVFP4-GGUF publicadas por el mismo autor |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, ~55,6 GB en total); incluye chat_template.jinja, config.json, generation_config.json y merges.txt |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de aproximadamente 27,8 mil millones de parámetros con soporte de decodificación multi-token (MTP), lo que permite predecir varios tokens por paso y mejorar el throughput en inferencia. Sobre esa base se entrenó un adaptador LoRA con rango r=32 y alpha=64 que modifica las proyecciones de atención (q, k, v, o) y las proyecciones del MLP (gate, up, down). El entrenamiento consistió en 90 pasos de aprendizaje por refuerzo AsyncGRPO en entornos Harbor/OpenEnv, con el modo de razonamiento activado en nivel `xhigh`, orientado a que el modelo actúe como backbone del agente de programación pi en tareas de ingeniería de software y terminal.

La fusión de este checkpoint se realizó aplicando la actualización `W + (alpha/r)·B@A` por tensor en fp32 y convirtiendo de nuevo a BF16, manteniendo intactos el layout de shards, los nombres de tensores y todos los tensores MTP del modelo base. Los conjuntos de datos empleados en el entrenamiento del adaptador son `harness-hub/scale800-harbor`, `harness-hub/harness-adapters`, `harness-hub/termgrade-train-harbor` y `ai-and/termgrade-environments`. No se especifica en la información disponible el número total de tokens de entrenamiento del modelo base ni la composición completa del dataset original de Qwen3.8-27B.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento explícito (etiquetas think), activado durante el entrenamiento del adaptador en nivel `xhigh`.
- Ejecución de tareas de ingeniería de software: resolución de issues, parcheo de código y navegación de repositorios, según las métricas declaradas en SWE-bench Pro.
- Operaciones de terminal y línea de comandos: el adaptador se entrenó específicamente para Terminal-Bench 2.1.
- Uso como backbone de agentes: integración con el agente pi y con el harness de adaptadores (tag `harness-adapter`).
- Soporte declarado de tool calling y function calling, coherente con su uso en entornos Harbor/OpenEnv y con la reducción de llamadas a herramientas reportada.
- Razonamiento multi-paso y planificación en entornos de agente (tags `agents`, `openenv`, `harbor`).
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado (`image-text-to-text`), heredada del modelo base.
- Capacidades multilingües limitadas al inglés según el campo `language` de la model card.

## Casos de uso

- Agente de resolución de issues en repositorios: el modelo puede recibir un issue, explorar el código, aplicar un parche y verificar la solución, apoyándose en el entrenamiento con refuerzo sobre entornos Harbor y en las métricas declaradas en SWE-bench Pro.
- Automatización de tareas de terminal: ejecución de comandos, diagnóstico de errores y corrección iterativa en sesiones de shell, adecuado por el entrenamiento específico en Terminal-Bench 2.1.
- Asistente de CI/CD con tool calling: integración en pipelines para interpretar fallos de build, proponer parches y lanzar comandos de verificación, aprovechando el soporte de function calling y la reducción de llamadas a herramientas.
- Backbone de agentes de coding en producción: servir el checkpoint fusionado en motores sin soporte LoRA (vLLM, TGI) para desplegar el comportamiento del agente pi sin gestión de adaptadores.
- Revisión de código automatizada: análisis de diffs y generación de comentarios técnicos con razonamiento explícito, útil por el modo de pensamiento y la ventana de contexto del base (no especificada).
- Migración y refactorización guiada: el modelo puede planificar cambios multi-archivo y ejecutar comandos de validación, escenario alineado con el entrenamiento en entornos de terminal.
- Evaluación comparativa de agentes: uso como referencia en harness de evaluación de agentes de software, dado que el autor publica variantes GGUF y NVFP4 para distintos presupuestos de hardware.

## Benchmarks y rendimiento

Los datos disponibles corresponden al adaptador evaluado sobre el modelo base BF16, no a este checkpoint fusionado, que no ha sido reevaluado según la model card.

| Benchmark | Resultado (adaptador sobre base BF16) | Notas |
|---|---|---|
| SWE-bench Pro | 76,5% | Configuración hard 51, con thinking on bajo pi |
| Terminal-Bench 2.1 | 57,5% | Con thinking on bajo pi |
| Tokens de salida | -35% a -42% | En tareas resueltas, frente al adaptador especialista de pi con thinking |
| Llamadas a herramientas | -7% a -15% | En tareas resueltas, misma comparación |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 64-80 GB para contexto moderado.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2×RTX 4090 24 GB con tensor parallelism no es viable en BF16 sin cuantización).
- Consumer GPU: no cabe en BF16 en una sola GPU de 24 GB; sí es viable mediante las variantes GGUF o NVFP4 publicadas por el mismo autor (por ejemplo, Q4 en una RTX 4090 o RTX 3090 con 24 GB).
- Opciones de despliegue: transformers (librería declarada), TGI (tag `text-generation-inference`), vLLM y llama.cpp/Ollama mediante las variantes GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el soporte MTP del modelo base puede mejorar el throughput en motores que lo exploten.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-bf16 (este) | 27,8B | no disponible | Agente de coding/terminal (pi) | Apache 2.0 | Hugging Face, variantes GGUF y NVFP4 |
| Qwen/Qwen3.8-27B (base) | 27,8B | no disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face |
| Adaptador original harness-hub/Qwen3.8-27B-think-pi-adapted | 27,8B + LoRA | no disponible | Agente de coding/terminal | Apache 2.0 | Requiere motor con soporte LoRA |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, especializaciones de agentes de coding sobre bases similares), por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Las métricas de SWE-bench Pro y Terminal-Bench 2.1 se midieron sobre el adaptador aplicado al base BF16 y no se han reevaluado en este checkpoint fusionado; pueden diferir.
- El modelo está declarado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La longitud de contexto no se especifica en la información disponible, lo que dificulta planificar tareas con repositorios extensos.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la generación de parches o comandos que parezcan plausibles pero sean incorrectos; se recomienda validación automática en entornos de agente.
- El ajuste con refuerzo sobre entornos específicos (Harbor/OpenEnv, harness de pi) puede introducir sesgos hacia formatos y convenciones de esos entornos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y de los datasets de entrenamiento citados.
- El checkpoint fusionado requiere motores sin soporte LoRA; si se necesita actualizar el adaptador, es preferible usar el adaptador original en lugar de este merge.
- El repositorio tiene muy pocas descargas (36) y un solo like en el momento de la consulta, lo que limita la validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-bf16
- Variante GGUF: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-GGUF
- Variante NVFP4: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4
- Variante NVFP4-GGUF: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset de adaptadores: https://huggingface.co/datasets/harness-hub/harness-adapters
- Dataset de terminal: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Entornos de evaluación: https://huggingface.co/datasets/ai-and/termgrade-environments
