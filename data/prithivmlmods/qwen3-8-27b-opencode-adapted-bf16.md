# prithivMLmods/Qwen3.8-27B-opencode-adapted-bf16

## Resumen

Qwen3.8-27B-opencode-adapted-bf16 es un checkpoint autónomo en BF16 publicado por el usuario prithivMLmods que resulta de fusionar el adaptador LoRA `harness-hub/Qwen3.8-27B-opencode-adapted` sobre el modelo base `Qwen/Qwen3.8-27B`. El objetivo del adaptador es convertir el modelo en la columna vertebral del agente de programación OpenCode para tareas de ingeniería de software y de terminal, entrenado con aprendizaje por refuerzo AsyncGRPO en entornos Harbor/OpenEnv. Al fusionar los pesos en un único checkpoint BF16 se elimina la dependencia de un motor de inferencia con soporte de LoRA, de modo que el modelo puede desplegarse en cualquier runtime estándar.

El modelo conserva la arquitectura y el tokenizador del Qwen3.8-27B original, incluyendo los tensores MTP (multi-token prediction), y mantiene el modo de razonamiento desactivado tal y como se usó durante el entrenamiento del adaptador. Cuenta con 27.781.427.952 parámetros reales según los safetensors, un repositorio de 55,6 GB repartido en 18 shards y licencia Apache 2.0. La model card reporta mejoras sustanciales en SWE-bench Pro (hard 51) y Terminal-Bench 2.1 respecto al modelo base, aunque esas cifras se midieron con el adaptador sobre el base BF16 y no se han reevaluado sobre este checkpoint fusionado.

Es relevante ahora porque empaqueta un ajuste orientado a agentes de código en un artefacto listo para producción, con menos turnos por tarea y entre 6 y 8 veces menos tokens generados, lo que reduce coste y latencia en pipelines de agentes. No obstante, la información pública disponible es escasa: la model card se centra en el proceso de fusión y remite a la del adaptador para detalles de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5/Qwen3.8), con tensores MTP; detalles completos no disponibles |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, BF16) |

## Arquitectura y entrenamiento

El checkpoint es una fusión de pesos, no un entrenamiento desde cero. El adaptador original tiene rango r = 32, alpha = 64 y actúa sobre las proyecciones q, k, v, o, gate, up y down. La fusión aplica la actualización estándar `W + (alpha/r)·B@A` por tensor en fp32 y después convierte el resultado a BF16, preservando el layout de shards, los nombres de tensores y todos los tensores MTP del modelo base `Qwen/Qwen3.8-27B`. El adaptador se entrenó con AsyncGRPO (variante asíncrona de GRPO) en entornos Harbor/OpenEnv, con datasets como `harness-hub/scale800-harbor`, `harness-hub/harness-adapters`, `harness-hub/termgrade-train-harbor` y `ai-and/termgrade-environments`. El modo de razonamiento se mantuvo desactivado durante el entrenamiento y así debe usarse en inferencia.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases adicionales de RLHF o DPO más allá del AsyncGRPO. La innovación principal es el propio pipeline de adaptación: un LoRA entrenado por refuerzo para un arnés de agente concreto (OpenCode) que se puede fusionar en un checkpoint desplegable sin soporte de LoRA, manteniendo los tensores MTP del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Programación y resolución de tareas de ingeniería de software (parcheo de repositorios, lectura y edición de ficheros).
- Ejecución de tareas de terminal y uso de herramientas de línea de comandos en entornos tipo Harbor/OpenEnv.
- Soporte de agentes y razonamiento multi-paso orientado a arneses de código (OpenCode).
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado (`image-text-to-text`), aunque no se detallan las capacidades de visión en la model card.
- Etiquetas think presentes en el ecosistema Qwen, pero el adaptador se entrenó con el modo de razonamiento desactivado.
- Idiomas: inglés únicamente declarado.

## Casos de uso

- Agente de programación autónomo en CI/CD: el modelo puede recibir un issue, inspeccionar el repositorio, aplicar parches y ejecutar tests dentro de un arnés tipo OpenCode, aprovechando su entrenamiento específico en tareas de ingeniería de software y su menor número de turnos por tarea.
- Resolución de tareas de terminal: útil para automatizar operaciones de shell, diagnóstico de fallos y scripts de mantenimiento en entornos sandbox, dado el ajuste sobre Terminal-Bench.
- Asistente de revisión de código en producción: integrado en pipelines de pull requests para detectar errores, proponer cambios y validar con herramientas, beneficiándose del soporte de tool calling implícito en el entrenamiento con arneses.
- Migración y refactorización de bases de código: el modelo puede leer múltiples ficheros y aplicar cambios coordinados, con la ventaja de generar entre 6 y 8 veces menos tokens por tarea según la model card.
- Automatización de soporte técnico para desarrolladores: conversaciones multi-turno sobre errores de compilación o despliegue, con capacidad de invocar herramientas de diagnóstico.
- Evaluación y benchmarking de agentes: sirve como referencia reproducible para comparar arneses y estrategias de RL en entornos Harbor/OpenEnv, al estar publicado como checkpoint fusionado estándar.
- Despliegue en motores sin soporte de LoRA: cualquier equipo que quiera usar el adaptador en vLLM, TGI u otro runtime puede cargar directamente este checkpoint BF16 sin gestionar adaptadores.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del adaptador y se midieron con el adaptador sobre el modelo base BF16, no sobre este checkpoint fusionado.

| Benchmark | Modelo base | Con adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % |
| Turnos por tarea | referencia | 1/4 a 1/2 de los turnos |
| Tokens generados por tarea | referencia | 6-8 veces menos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ni reevaluaciones sobre este checkpoint fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo de pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto moderado.
- En cuantización de 8 bits: en torno a 28-30 GB de pesos, viable en una RTX 4090 de 24 GB solo con cuantización de 4 bits o descarga parcial.
- En cuantización de 4 bits: aproximadamente 14-16 GB de pesos, cabe en GPUs consumer de 24 GB (RTX 3090, 4090) con contexto limitado.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 para BF16; A6000 o L40S para cuantizaciones de 8 bits.
- Opciones de despliegue: vLLM, TGI, SGLang y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted-bf16 | 27,8 B | no disponible | Agente de código (OpenCode) | Apache 2.0 |
| Qwen/Qwen3.8-27B (base) | 27,8 B | no disponible | Modelo generalista | Apache 2.0 |
| harness-hub/Qwen3.8-27B-opencode-adapted (adaptador) | 27,8 B + LoRA | no disponible | Agente de código, requiere soporte LoRA | Apache 2.0 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- El modo de razonamiento debe permanecer desactivado, tal y como se entrenó; activarlo puede degradar el comportamiento esperado.
- Las cifras de SWE-bench y Terminal-Bench no se han reevaluado sobre este checkpoint fusionado, por lo que podrían diferir del adaptador original.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de código donde puede proponer APIs o ficheros inexistentes.
- No se documentan sesgos concretos ni procesos de mitigación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y de los datasets de entrenamiento.
- El tamaño del checkpoint (55,6 GB) y la falta de cuantizaciones publicadas complican el despliegue en hardware consumer sin trabajo adicional.
- El modelo está especializado en arneses OpenCode/Harbor; su rendimiento fuera de esos entornos no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.8-27B-opencode-adapted-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset de adaptadores: https://huggingface.co/datasets/harness-hub/harness-adapters
- Dataset TermGrade: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Entornos TermGrade: https://huggingface.co/datasets/ai-and/termgrade-environments
