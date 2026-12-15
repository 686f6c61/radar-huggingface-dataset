# prithivMLmods/Nanbeige4.3-3B-pi-adapted-bf16

## Resumen

Nanbeige4.3-3B-pi-adapted-bf16 es un checkpoint autónomo en BF16 (aproximadamente 8,3 GB) publicado por prithivMLmods que fusiona el adaptador LoRA `harness-hub/Nanbeige4.3-3B-pi-adapted` sobre el modelo base `Nanbeige/Nanbeige4.3-3B`. El resultado es un modelo de generación de texto de 3B parámetros con arquitectura de transformer con bucles ("looped transformer") de 22 capas, pensado para servir directamente con `--trust-remote-code` sin necesidad de soporte de LoRA en tiempo de ejecución.

El adaptador se entrenó con aprendizaje por refuerzo AsyncGRPO en TRL sobre entornos sandbox de Harbor (split hard del dataset `UltraTerminal`) con una recompensa binaria de verificador, para potenciar el agente de programación **pi** con razonamiento multi-turno activado. Según la model card del adaptador, bajo pi mejora Pass@1 en Terminal-Bench 2.1 de 46,0% a 58,0% (+12,8 puntos emparejados) y en SWE-bench Pro (hard 51) de 35,3% a 43,1% (+7,8 puntos emparejados), reduciendo además la densidad de razonamiento por turno entre un 9% y un 14% y el tiempo total entre un 18% y un 22%.

Su relevancia radica en que empaqueta en un único checkpoint servible un modelo base pequeño (3B) especializado en tareas de agentes de código con ventana de contexto de 131k tokens, lo que permite desplegarlo en infraestructura modesta sin pipelines de adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 22 capas |
| Parametros totales | 3B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (131k) |
| Tipos de cuantizacion | BF16 en este checkpoint; existe versión GGUF publicada por el mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (2 shards: 5 GB + 3,34 GB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles: 22 capas que se reutilizan iterativamente, definida en los ficheros personalizados `configuration_nanbeige.py` y `modeling_nanbeige.py` que se incluyen en el repositorio. El adaptador LoRA fusionado tiene rango r = 32, alpha = 64 y 47,9 millones de parámetros entrenables, aplicados sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en las 22 capas con bucle.

El entrenamiento del adaptador consistió en 40 pasos de AsyncGRPO (aprendizaje por refuerzo con GRPO asíncrono) en TRL sobre entornos sandbox de Harbor usando el split hard del dataset `UltraTerminal`, con una recompensa binaria pura de verificador. El objetivo era optimizar el agente de programación pi con razonamiento multi-turno habilitado (`enable_thinking=true`, `preserve_thinking=true`), caché KV en BF16, ventana de 131k tokens y hasta 20.480 tokens de salida por turno. El checkpoint final fusiona el adaptador en los pesos base junto con una plantilla de chat que preserva el prefijo (`chat_template.jinja`).

## Capacidades

- Generación de texto conversacional en inglés con soporte de modo de razonamiento multi-turno (etiquetas think, con `enable_thinking` y `preserve_thinking`).
- Resolución de tareas de agentes de código en entornos terminal (Terminal-Bench 2.1) y tareas de ingeniería de software (SWE-bench Pro).
- Razonamiento multi-paso orientado a agentes, con hasta 20.480 tokens de salida por turno.
- Soporte de contexto largo: 131.072 tokens de ventana.
- Integración con el agente pi mediante adaptador de harness (`harness-adapter`).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Resolución automática de incidencias en repositorios: el modelo puede recibir el estado de un repositorio y una descripción de bug, y generar un parche verificable, aprovechando su entrenamiento en SWE-bench Pro y su ventana de 131k tokens para incluir ficheros de contexto extensos.
- Agente de terminal autónomo: integrado en el harness pi, puede ejecutar comandos y corregirse a partir de la salida del sandbox, gracias al entrenamiento con recompensa de verificador sobre UltraTerminal.
- Asistente de programación en IDE con razonamiento explícito: el modo de razonamiento multi-turno permite mostrar al desarrollador trazas de pensamiento antes de proponer código, útil para depuración asistida.
- Automatización de tareas de mantenimiento de código en CI/CD: el modelo puede analizar logs de fallos de build y proponer cambios concretos, con la ventaja de un checkpoint único servible sin gestión de LoRA.
- Evaluación de agentes en entornos sandbox: sirve como referencia para comparar políticas de razonamiento (p. ej. thinking activado frente a desactivado) en benchmarks de terminal y SWE.
- Despliegue en infraestructura modesta para prototipado de agentes: al ser un modelo de 3B en BF16 con cuantización GGUF disponible, permite iterar localmente antes de escalar a modelos mayores.
- Generación de scripts y comandos de shell con contexto largo: útil para tareas de administración de sistemas donde se necesita arrastrar historial extenso de comandos y salidas.

## Benchmarks y rendimiento

Los datos publicados corresponden al adaptador `harness-hub/Nanbeige4.3-3B-pi-adapted` bajo el agente pi, y no se han reevaluado de forma independiente sobre este checkpoint autónomo.

| Benchmark | Base (sin adaptador) | Con adaptador (bajo pi) | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1 (Pass@1) | 46,0% | 58,0% | +12,8 puntos (emparejado) |
| SWE-bench Pro (hard 51) | 35,3% | 43,1% | +7,8 puntos (emparejado) |

Métricas de eficiencia reportadas en tareas que ambos modelos resuelven: reducción de densidad de razonamiento por turno del 9% al 14%, reducción de tiempo total del 18% al 22% y reducción de tokens de salida totales del 8% al 23%.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,3 GB solo de pesos, más caché KV; con 131k de contexto la caché KV puede añadir varios GB, por lo que se recomienda al menos 24 GB para contextos largos.
- VRAM estimada en cuantización GGUF: no disponible en detalle; existe versión GGUF publicada por el mismo autor que reduce el requisito por debajo de los 8,3 GB.
- GPU recomendadas: A100 40/80 GB, H100 para contextos de 131k; RTX 4090 (24 GB) viable en BF16 con contextos moderados o en GGUF con contextos largos.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB usando cuantización GGUF.
- Opciones de despliegue: transformers con `--trust-remote-code` (requerido por los ficheros de modelado personalizados), llama.cpp/Ollama mediante la versión GGUF; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-pi-adapted-bf16 (este) | 3B | 131k | Apache 2.0 | Hugging Face, BF16 y GGUF | Especializado en agentes de código bajo pi |
| Nanbeige/Nanbeige4.3-3B | 3B | No disponible | Apache 2.0 | Hugging Face | Modelo base sin adaptación de agente |
| harness-hub/Nanbeige4.3-3B-pi-adapted | 3B + LoRA (47,9M) | 131k | No disponible | Hugging Face | Requiere soporte LoRA en runtime |
| Otros modelos de 3B para agentes de código | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está documentado.
- Los resultados de benchmarks reportados proceden de la model card del adaptador y no se han reevaluado de forma independiente sobre este checkpoint fusionado.
- El entrenamiento del adaptador fue corto (40 pasos de AsyncGRPO), por lo que la mejora está acotada a las tareas del dataset `UltraTerminal` y puede no generalizar a otros dominios de agentes.
- Requiere `--trust-remote-code` por los ficheros de modelado personalizados (`configuration_nanbeige.py`, `modeling_nanbeige.py`), lo que implica ejecutar código del repositorio.
- La arquitectura de transformer con bucles no es estándar; puede haber incompatibilidades con herramientas de inferencia que no soporten este modelado.
- Riesgo de alucinación en tareas de código no verificado con datos; el entrenamiento con recompensa binaria de verificador mitiga parcialmente este riesgo solo en entornos con verificador.
- El uso de contexto de 131k en BF16 exige VRAM considerable por la caché KV, lo que puede limitar el despliegue en GPUs de consumo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución respecto a los modelos base y adaptador originales.

## Enlaces

- Checkpoint BF16: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-pi-adapted-bf16
- Versión GGUF: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-pi-adapted-GGUF
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Adaptador original: https://huggingface.co/harness-hub/Nanbeige4.3-3B-pi-adapted
- Informe técnico incluido en el repo: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-pi-adapted-bf16/blob/main/report.pdf
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
