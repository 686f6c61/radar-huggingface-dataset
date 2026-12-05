# prithivMLmods/Qwen3.8-27B-pi-adapted-bf16

## Resumen

Qwen3.8-27B-pi-adapted-bf16 es un checkpoint autónomo en BF16 publicado por prithivMLmods que resulta de fusionar el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` sobre el modelo base `Qwen/Qwen3.8-27B`. El objetivo del adaptador es convertir al modelo en la columna vertebral del agente de programación "pi", especializado en tareas de ingeniería de software y operaciones de terminal. Al fusionar los pesos, se elimina la dependencia de soporte LoRA en el motor de inferencia, de modo que el checkpoint puede servirse en cualquier stack compatible con transformers.

El modelo cuenta con 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) y se distribuye en 18 shards de safetensors que suman 55,6 GB en el repositorio. La arquitectura declarada es `qwen3_5` y el pipeline es `image-text-to-text`, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla la composición de visión. Incluye tensores MTP (multi-token prediction), lo que permite decodificación especulativa nativa.

La relevancia de esta ficha radica en que documenta un caso de ajuste por RL (AsyncGRPO) orientado a agentes de código, con métricas declaradas de mejora en Terminal-Bench 2.1 y SWE-bench Pro. No obstante, esas cifras fueron medidas sobre el adaptador con el base BF16, no reevaluadas sobre este checkpoint fusionado, lo que constituye una advertencia importante para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5` con tensores MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, 55,6 GB total) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de ~27,8 B de parámetros según el recuento de safetensors. Sobre él se entrenó un adaptador LoRA con r = 32 y alpha = 64 aplicado a las proyecciones q, k, v, o, gate, up y down. El entrenamiento del adaptador se realizó con AsyncGRPO (una variante asíncrona de GRPO, optimización de política por gradiente con recompensas grupales) dentro de entornos Harbor/OpenEnv, con el objetivo de que el modelo actuara como backbone del agente de código "pi" en tareas de ingeniería de software y terminal. El entrenamiento se hizo con el modo de razonamiento desactivado (thinking off).

La fusión aplicada es la actualización estándar `W + (alpha/r)·B@A`, realizada tensor a tensor en fp32 y convertida de nuevo a BF16, preservando el layout de shards, los nombres de tensores y todos los tensores MTP del modelo base. Los datasets empleados, según las etiquetas, son `harness-hub/scale800-harbor` y `harness-hub/termgrade-train-harbor`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases adicionales de RLHF o DPO más allá del AsyncGRPO descrito.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat Jinja incluida.
- Razonamiento orientado a agentes de software: resolución de tareas de terminal, edición de código y ejecución de comandos.
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado (`image-text-to-text`), aunque la model card no detalla su alcance.
- Soporte de tool calling y uso de herramientas de terminal, implícito en su entrenamiento como backbone del agente pi.
- Razonamiento multi-paso y ejecución de tareas agénticas dentro de entornos Harbor/OpenEnv.
- Decodificación especulativa mediante tensores MTP preservados en la fusión.
- Modo de razonamiento desactivable (thinking off), que es el régimen con el que fue entrenado el adaptador.
- Capacidades multilingües limitadas al inglés según el campo `language` de la model card.

## Casos de uso

- Automatización de tareas de terminal: el modelo puede ejecutar secuencias de comandos y corregir errores en un bucle agéntico, aprovechando su entrenamiento específico en entornos de terminal y su reducción declarada del número de llamadas a herramientas por tarea.
- Resolución de issues de software: integrado en un pipeline de CI/CD, puede recibir un issue, localizar los ficheros afectados, proponer un parche y validarlo ejecutando la suite de tests, gracias a su ajuste con SWE-bench Pro.
- Agente de codificación asistida en IDE: como backbone de un asistente tipo pi, gestiona conversaciones multi-turno con contexto de repositorio y realiza ediciones quirúrgicas sobre el código.
- Depuración interactiva: el modelo puede reproducir fallos en un entorno controlado, inspeccionar logs y proponer correcciones, apoyándose en su capacidad de tool calling.
- Migración y refactorización de código: puede ejecutar tareas de transformación de código a gran escala con verificación mediante herramientas, reduciendo la intervención manual.
- Evaluación y benchmarking de agentes: sirve como referencia para comparar estrategias de RL aplicadas a agentes de código, dado que documenta métricas antes y después del ajuste.
- Automatización de operaciones (DevOps): ejecución de scripts de despliegue, diagnóstico de fallos en entornos y aplicación de remediaciones guiadas por el modelo.

## Benchmarks y rendimiento

Las cifras disponibles provienen de la model card del adaptador y fueron medidas sobre el adaptador con el base BF16, no reevaluadas sobre este checkpoint fusionado.

| Benchmark | Base (sin adaptador) | Con adaptador pi | Reducción de llamadas a herramientas |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | 62 % menos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | 55 % menos |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 56 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 64-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con tensor parallelism para BF16.
- En GPU de consumo: no cabe en BF16 en una sola RTX 4090 (24 GB); requeriría cuantización a 8 o 4 bits (no publicada en este repo) o reparto entre varias GPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta presente), y potencialmente vLLM o SGLang si soportan la arquitectura `qwen3_5`; llama.cpp/Ollama requerirían conversión a GGUF no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-bf16 | ~27,8 B | no disponible | apache-2.0 | Agente de código ajustado con AsyncGRPO |
| Qwen/Qwen3.8-27B (base) | ~27,8 B | no disponible | no disponible | Modelo generalista multimodal |
| harness-hub/Qwen3.8-27B-pi-adapted | ~27,8 B (con adaptador) | no disponible | no disponible | Adaptador LoRA para el agente pi |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de mejora (Terminal-Bench 2.1 y SWE-bench Pro) no han sido reevaluadas sobre este checkpoint fusionado; podrían diferir del adaptador original.
- El modelo está entrenado y declarado únicamente para inglés, lo que limita su uso en castellano u otros idiomas.
- El modo de razonamiento (thinking) fue desactivado durante el entrenamiento; su comportamiento con thinking activado no está documentado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Riesgo de alucinación inherente a modelos de ~28 B, especialmente en tareas de código donde puede inventar APIs o comandos inexistentes.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B, no declarada en esta ficha.
- El tamaño en BF16 (55,6 GB) exige hardware de gama alta; no hay cuantizaciones publicadas en este repositorio.
- La arquitectura `qwen3_5` puede no estar soportada aún por todos los motores de inferencia, lo que limita las opciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.8-27B-pi-adapted-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Configuración: https://huggingface.co/prithivMLmods/Qwen3.8-27B-pi-adapted-bf16/blob/main/config.json
- Plantilla de chat: https://huggingface.co/prithivMLmods/Qwen3.8-27B-pi-adapted-bf16/blob/main/chat_template.jinja
