# ronke21/rlcl-Qwen2.5-3B-Instruct-eot-igbo-s125

## Resumen

El modelo `ronke21/rlcl-Qwen2.5-3B-Instruct-eot-igbo-s125` es un ajuste fino del modelo Qwen2.5-3B-Instruct desarrollado por el usuario ronke21. Se trata de un experimento de investigación centrado en el fenómeno del olvido catastrófico (catastrophic forgetting) dentro del paradigma RLCL (Reinforcement Learning with Continual Learning, o una variante de aprendizaje continuo con refuerzo), aplicado a la tarea de generar tokens de fin de turno (end-of-turn, "eot") en contexto igbo. El sufijo "s125" sugiere un paso o semilla de entrenamiento concreto dentro de una secuencia de experimentos.

El modelo parte de la arquitectura Qwen2 (transformer denso) con 3.085.938.688 parámetros totales, y ha sido sometido a un proceso de fusión de adaptadores LoRA (etiqueta `lora-merged`), lo que indica que el ajuste se realizó mediante LoRA y posteriormente se integraron los pesos en el modelo base. El repositorio ocupa 6,2 GB en formato safetensors y está pensado para generación de texto conversacional.

La relevancia de esta ficha es limitada en términos de uso práctico: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, acceso restringido (gated) y sin licencia ni idiomas declarados. No obstante, resulta útil como referencia para quienes estudian olvido catastrófico, ajuste eficiente con LoRA y comportamiento multilingüe en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-3B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la informacion) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-3B-Instruct, un transformer denso de la familia Qwen2 con 3.085.938.688 parámetros. Sobre esta base se aplicó un ajuste fino mediante LoRA, cuyos adaptadores fueron posteriormente fusionados en los pesos del modelo (etiqueta `lora-merged`), dando lugar a un checkpoint safetensors completo. El nombre del repositorio indica que el entrenamiento se enmarca en un procedimiento RLCL (aprendizaje continuo con refuerzo) orientado a la generación de tokens de fin de turno en igbo, y que forma parte de una serie de experimentos (paso o semilla "s125").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de la fusión de LoRA. La etiqueta `forgetting` sugiere que el objetivo del experimento era medir o mitigar el olvido catastrófico al especializar el modelo en una tarea concreta (generación de eot en igbo), pero no se aportan detalles metodológicos en la información disponible.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-3B-Instruct.
- Generación de tokens de fin de turno (end-of-turn) en contexto igbo, objetivo específico del ajuste.
- Razonamiento y código: presumiblemente heredados del base, aunque no verificados tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto de estudio para medir cuánto se degrada el rendimiento del base Qwen2.5-3B-Instruct tras un ajuste LoRA especializado en una tarea concreta.
- Experimentos de aprendizaje continuo con refuerzo (RLCL): permite reproducir y comparar la secuencia de checkpoints (s125 y otros pasos) para analizar la estabilidad del entrenamiento.
- Evaluación de generación de tokens de fin de turno en igbo: útil para pipelines de diálogo en esta lengua de bajos recursos, aunque sin garantías de calidad por falta de benchmarks.
- Estudio de fusión de LoRA: el checkpoint `lora-merged` permite comparar el comportamiento de los pesos fusionados frente a los adaptadores originales.
- Referencia para ajuste eficiente en modelos de 3B: sirve como ejemplo de receta LoRA aplicada a Qwen2.5-3B-Instruct en entornos con recursos limitados.
- Docencia y experimentación académica: al ser un modelo pequeño (6,2 GB en safetensors), puede cargarse en GPUs de consumo para prácticas de ajuste fino y evaluación de olvido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 2-2,5 GB.
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090, RTX 3090, RTX 4080 para uso local en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que se use cuantización o fp16 con contexto moderado.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-3B-Instruct-eot-igbo-s125 | 3.085.938.688 | no disponible | no disponible | Gated en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3.085.938.688 | 32.768 tokens (dato del modelo base, no confirmado en esta ficha) | Apache 2.0 (modelo base) | Pública |
| Llama 3.2 3B Instruct | 3.210.000.000 (aprox.) | 128.000 tokens | Llama 3.2 Community License | Pública con aceptación |
| Phi-3.5-mini-instruct | 3.800.000.000 (aprox.) | 128.000 tokens | MIT | Pública |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento del modelo ajustado para comparar benchmarks.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia no declarada: no se puede garantizar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Idiomas no declarados: se desconoce el soporte multilingüe real tras el ajuste.
- Riesgo de olvido catastrófico: el propio nombre del repositorio y la etiqueta `forgetting` indican que el ajuste puede degradar capacidades generales del base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ni de regresiones.
- Cero descargas y cero likes: no hay validación comunitaria ni informes de uso.
- Riesgo de alucinación: inherente a los modelos de 3B, especialmente tras un ajuste especializado.
- Fecha de creación futura (2026-12-13): metadato atípico que conviene verificar antes de confiar en el checkpoint.
- No se han publicado cuantizaciones GGUF ni AWQ, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-eot-igbo-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
