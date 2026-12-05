# prithivMLmods/Qwen3.8-27B-hermes-adapted-bf16

## Resumen

Qwen3.8-27B-hermes-adapted-bf16 es un checkpoint autónomo en BF16 publicado por prithivMLmods que fusiona el adaptador LoRA del modelo harness-hub/Qwen3.8-27B-hermes-adapted sobre la base Qwen/Qwen3.8-27B. El objetivo de la fusión es permitir servir el modelo en cualquier motor de inferencia sin necesidad de soporte nativo de LoRA, conservando el diseño de shards, los nombres de tensores y todos los tensores MTP (multi-token prediction) del modelo original.

El adaptador original (r = 32, alpha = 64, aplicado a las proyecciones q, k, v, o, gate, up y down) se entrenó con aprendizaje por refuerzo AsyncGRPO en entornos Harbor/OpenEnv para convertir el modelo en la columna vertebral del agente Hermes en tareas de ingeniería de software y terminal. El resultado es un modelo de 27.781.427.952 parámetros (unos 27,8 mil millones) orientado a flujos agénticos, con razonamiento de múltiples pasos y ejecución de comandos.

La relevancia actual radica en su enfoque: en lugar de optimizar para benchmarks de conocimiento general, se ajusta específicamente para reducir turnos y tokens en tareas agénticas de resolución de incidencias y operación de terminal, un perfil cada vez más demandado en pipelines de automatización de desarrollo. La model card reporta mejoras sustanciales en SWE-bench Pro y Terminal-Bench 2.1 medidas sobre el adaptador, aunque el autor advierte que no se han reevaluado sobre este checkpoint fusionado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), con tensores MTP y decodificación especulativa |
| Parámetros totales | 27.781.427.952 (~27,8 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, repo de 55,6 GB), más config.json, generation_config.json, chat_template.jinja, merges.txt |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de la familia Qwen3.5 (tag `qwen3_5`) con pipeline declarado image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen-texto. Incorpora tensores MTP (multi-token prediction) y soporte de decodificación especulativa, orientados a acelerar la generación en motores compatibles. El checkpoint conserva el layout de shards, los nombres de tensores y todos los tensores MTP del modelo base.

El ajuste se realizó mediante un adaptador LoRA (r = 32, alpha = 64) sobre las proyecciones q, k, v, o, gate, up y down, entrenado con AsyncGRPO (variante asíncrona de GRPO, aprendizaje por refuerzo con recompensas verificables) en entornos Harbor/OpenEnv. Los datasets empleados incluyen harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. La fusión aplica la actualización estándar W + (alpha/r)·B@A por tensor en fp32 y vuelve a convertir a BF16. El entrenamiento se realizó con el modo de razonamiento (thinking) desactivado, por lo que se recomienda usarlo así en producción.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos orientado a tareas agénticas.
- Ejecución de tareas de ingeniería de software: resolución de incidencias, edición de código y navegación de repositorios.
- Operación de terminal: interpretación de salidas de comandos, diagnóstico de errores y ejecución iterativa.
- Integración como backbone del agente Hermes mediante adaptadores de harness.
- Soporte de tool calling / function calling y uso de agentes en entornos OpenEnv.
- Entrada multimodal imagen-texto (pipeline image-text-to-text declarado).
- Decodificación especulativa mediante tensores MTP para acelerar la inferencia.
- Capacidades multilingües limitadas: solo inglés declarado.
- Modo thinking desactivado por diseño de entrenamiento.

## Casos de uso

- Resolución automática de incidencias en repositorios: el modelo puede recibir un issue, explorar el código, aplicar parches y validar con tests, aprovechando su entrenamiento específico en SWE-bench Pro y su reducción de turnos en tareas resueltas.
- Agente de terminal para operaciones de DevOps: interpreta salidas de comandos, detecta fallos y propone correcciones iterativas, adecuado por su ajuste en Terminal-Bench 2.1 y su capacidad de razonamiento multi-paso.
- Automatización de pipelines de CI/CD: actúa como agente que diagnostica fallos de build, sugiere parches y ejecuta verificaciones, integrándose mediante tool calling.
- Asistente de desarrollo en IDE: genera y refactoriza código con contexto de repositorio, con menor consumo de tokens gracias a la generación aproximadamente 2× más eficiente reportada.
- Auditoría y mantenimiento de código legado: recorre repositorios, identifica patrones problemáticos y propone cambios, beneficiándose de su entrenamiento en entornos tipo Harbor.
- Automatización de tareas de administración de sistemas: ejecución guiada de comandos, lectura de logs y resolución de incidencias en servidores mediante el agente Hermes.
- Procesamiento de capturas o diagramas técnicos: al declarar pipeline image-text-to-text, puede incorporar imágenes como entrada en flujos de documentación técnica.

## Benchmarks y rendimiento

Los datos disponibles corresponden al adaptador sobre el modelo base BF16, medidos por el autor del adaptador; no se han reevaluado sobre este checkpoint fusionado.

| Benchmark | Base (adaptador sin aplicar) | Con adaptador Hermes | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 43,1 % | +13,7 puntos |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % | +14,1 puntos |

Además, el autor reporta que en tareas resueltas el modelo usa menos del 40 % de los turnos del modelo base y genera aproximadamente 2× menos tokens.

## Requisitos de hardware

- VRAM estimada en BF16: unos 55,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se requieren 2 GPU de 48 GB o una de 80 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con A100 40 GB / L40S mediante tensor parallelism.
- No cabe en GPU de consumo en BF16; sería necesaria cuantización (no publicada en este repo) para intentarlo en RTX 4090 (24 GB), y aun así requeriría offloading.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints. El soporte de llama.cpp/Ollama no está confirmado para esta arquitectura.
- Latencia y throughput: no disponibles; la decodificación especulativa vía MTP puede reducir la latencia en motores que la soporten.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-bf16 | ~27,8 B | no disponible | Agentes de código y terminal | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27,8 B | no disponible | Propósito general | no disponible en la información | Hugging Face |
| harness-hub/Qwen3.8-27B-hermes-adapted (adaptador LoRA) | Adaptador sobre 27,8 B | no disponible | Agentes de código y terminal | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado; el rendimiento en castellano no está garantizado.
- El modo thinking está desactivado por entrenamiento; activarlo puede degradar el comportamiento esperado.
- Las métricas de SWE-bench Pro y Terminal-Bench 2.1 se midieron sobre el adaptador, no sobre este checkpoint fusionado; pueden diferir.
- Riesgo de alucinación inherente a modelos de 27 B en tareas de código y terminal; se recomienda validación con tests y sandboxing de comandos.
- Sesgos no documentados en la información disponible.
- Longitud de contexto no especificada; planificar despliegues con margen para prompts largos de repositorio.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.8-27B antes de uso comercial.
- El pipeline declarado image-text-to-text no está detallado en la model card; las capacidades de visión deben validarse empíricamente.
- El repo tiene muy poca tracción (146 descargas, 1 like) y fue creado en noviembre de 2026; no hay validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.8-27B-hermes-adapted-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset harness-hub/scale800-harbor: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset harness-hub/harness-adapters: https://huggingface.co/datasets/harness-hub/harness-adapters
- Dataset harness-hub/termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset ai-and/termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
