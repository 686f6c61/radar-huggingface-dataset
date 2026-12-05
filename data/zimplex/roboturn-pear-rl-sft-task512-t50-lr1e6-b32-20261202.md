# zimplex/roboturn-pear-rl-sft-task512-t50-lr1e6-b32-20261202

## Resumen

Roboturn PEAR RL (zimplex/roboturn-pear-rl-sft-task512-t50-lr1e6-b32-20261202) es un punto de control de aprendizaje por refuerzo publicado por el usuario zimplex en Hugging Face, derivado de un modelo base etiquetado como qwen3_5 y construido a partir de miscalculation/qwen38-r2-g2-lora-code-merged. El modelo se entrena con la receta PEAR RL sobre tareas de robótica (roboturn), partiendo de un modelo previamente ajustado con SFT que exige explicaciones y código Python (con uso de una API denominada get_cloud) para resolver tareas con puntos (point-cloud).

Se trata de un hito intermedio (checkpoint 30) de una ejecución configurada de 100 actualizaciones, con una receta B32/N8, learning rate 1e-6, T50 y un contexto configurado de 204.800 tokens. El repositorio pesa unos 55,6 GB en safetensors, con 27.356.728.560 parámetros totales. Su relevancia es principalmente de nicho: es un artefacto de investigación de RL aplicado a robótica con validación trazable (identidades de episodios, medias por tarea y checksums verificados), no un modelo de propósito general documentado para despliegue productivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, detalles no disponibles) |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 204.800 tokens configurados (prompt 8192, respuesta 196608) |
| Tipos de cuantización | no disponible (export con precisión original, incluidos módulos visual y A_log en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards de export, 18 shards de peso en el modelo origen) |

## Arquitectura y entrenamiento

El modelo es un ajuste por refuerzo (etiqueta reinforcement-learning, pipeline de RL) sobre miscalculation/qwen38-r2-g2-lora-code-merged, un modelo qwen3_5 de ~27,4 mil millones de parámetros que a su vez provenía de un merge LoRA (paso 99 de la ejecución G2). La receta PEAR RL configura lotes de tamaño 32 con 8 muestras (B32/N8), learning rate 1e-6, T50, barajado activado y validación inicial. El contexto configurado es de 204.800 tokens: 8192 de prompt y 196608 de respuesta, lo que sugiere tareas de generación de código muy largas.

El entrenamiento parte de un modelo SFT cuyos prompts requieren una explicación python_exec junto con código, usando la API get_cloud fusionada. La ejecución actual se reinició desde cero tras un intento anterior fallido (sin métricas ni pasos de optimizador heredados). La validación en el checkpoint 30 se realizó con temperatura 0.2 y N=1, verificando las 223 identidades y puntuaciones de episodios nativos y las 157 medias por tarea. No se documenta el uso de RLHF/DPO en el sentido clásico ni la composición del dataset más allá del fingerprint publicado.

## Capacidades

- Generación de código Python con explicación previa (formato python_exec) para tareas de robótica.
- Resolución de tareas sobre nubes de puntos (point-cloud) mediante una API fusionada denominada get_cloud.
- Tareas de tipo roboturn: aparentemente control o evaluación de comportamientos de robot sobre datos de episodios.
- Contexto muy largo configurado (204.800 tokens), orientado a respuestas de código extensas (hasta 196.608 tokens).
- No hay evidencia documentada de tool calling genérico, agentes multi-paso, capacidades visuales de uso general ni soporte multilingüe explícito.

## Casos de uso

- Investigación en RL para robótica: sirve como checkpoint reproducible para estudiar curvas de entrenamiento PEAR RL sobre tareas roboturn, gracias a la trazabilidad de checksums y fingerprints.
- Benchmarking de políticas de código sobre nubes de puntos: el pipeline prompt → explicación + código python_exec con la API get_cloud permite comparar modelos en la misma suite de tareas.
- Reanudación o continuación de entrenamientos: al ser un hito de una ejecución de 100 pasos, puede usarse como punto de partida para reanudar RL o hacer nuevos SFT.
- Evaluación de generalización a tareas no vistas: la validación incluye 33 tareas vistas en SFT pero excluidas del RL, útil para medir sobreajuste.
- Auditoría de reproducibilidad: los SHA256 de configuración, el fingerprint del dataset y los crc32 facilitan verificar que un experimento usa exactamente los mismos datos y ajustes.
- Base para destilación o merges posteriores: al estar en safetensors con precisión original (módulos FP32), es apto como base para LoRA o fusiones futuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas internas de validación del checkpoint 30 (temperatura 0.2, N=1):

| Conjunto de validación | Resultado |
|---|---|
| 33 tareas vistas en SFT y excluidas del RL | 21/99 |
| Antiguo pool de entrenamiento RL | 33/124 |

Estas cifras corresponden a la suite interna del proyecto, no a benchmarks públicos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~27,4 mil millones de parámetros en precisión original (con módulos FP32), se estima en el orden de 55-110 GB según precisión, más margen para el contexto de 204.800 tokens.
- GPUs recomendadas: no disponible; por tamaño, en principio se requerirían GPUs de datacenter tipo A100/H100 80 GB (varias unidades) o equivalentes.
- Consumer GPUs: no cabe en una única GPU de consumo (RTX 4090, 24 GB) sin cuantización agresiva, y no constan versiones cuantizadas publicadas.
- Opciones de despliegue: no disponible; el formato safetensors es compatible en principio con vLLM o TGI si la arquitectura qwen3_5 está soportada, pero no hay instrucciones publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Dado que es un checkpoint especializado de investigación sin benchmarks públicos, la comparación se limita a su linaje:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zimplex/roboturn-pear-rl-... (este) | 27,36 B | 204.800 (configurado) | Apache-2.0 | Checkpoint 30 de RL sobre robótica, safetensors |
| miscalculation/qwen38-r2-g2-lora-code-merged (base) | ~27 B (estimado) | no disponible | no disponible | Merge LoRA con código, base del SFT y de este RL |
| Qwen3 de tamaño similar (referencia general) | no disponible | no disponible | Apache-2.0 (familia) | no disponible en detalle |

No hay datos suficientes para una comparativa de rendimiento con alternativas: no disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (30 de 100 pasos) de una ejecución de investigación, no un modelo final ni validado para producción.
- Las métricas internas de validación (21/99 y 33/124) indican un rendimiento modesto incluso en tareas relacionadas con el entrenamiento.
- No hay model card con instrucciones de uso, chat template ni ejemplos de inferencia; la integración requiere leer la receta upstream (integrations/pear_rl/task_sets/README_sft_start.md).
- Sesgos conocidos: no disponible. Riesgo de alucinación: no evaluado públicamente.
- Idiomas soportados y capacidades multilingües: no disponibles.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base heredado (miscalculation/qwen38-r2-g2-lora-code-merged) debe revisarse por si arrastrara restricciones adicionales.
- El repo conserva el README original del SFT y crc32.txt que, según el autor, no corresponden a esta tarjeta RL ni a estos checksums de pesos; no deben confundirse.
- La traza de export mezcla precisiones (módulos visual y A_log en FP32), lo que puede afectar a herramientas que asuman precisión uniforme.

## Enlaces

- Modelo: https://huggingface.co/zimplex/roboturn-pear-rl-sft-task512-t50-lr1e6-b32-20261202
- Modelo base: https://huggingface.co/miscalculation/qwen38-r2-g2-lora-code-merged
- Revisión del modelo origen citada: https://huggingface.co/miscalculation/qwen38-r2-g2-lora-code-merged/tree/8541d1a1dc6a00f782a402b59dffc4f245aedd9b
- Receta upstream citada (ruta en el repo origen): integrations/pear_rl/task_sets/README_sft_start.md en la revisión 851c0e5d0a5053bef0c2bb166bf74cf56ea676b1
- Paper, demo u otros enlaces: no disponibles
