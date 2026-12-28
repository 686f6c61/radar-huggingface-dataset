# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step455

## Resumen

Este checkpoint es el resultado de un ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B-Base, realizado por el autor thkim0305-SNU. El objetivo del ajuste es mejorar la seguridad del modelo mediante aprendizaje por refuerzo, utilizando una mezcla de 15.456 prompts de seguridad clasificados en tres categorías: 6.741 dañinos, 5.533 benignos y 3.182 de consejos difíciles. El modelo resultante está etiquetado como "checkpoint de investigación" y corresponde a la actualización 455 de un total de 966 iteraciones de entrenamiento.

El modelo mantiene la arquitectura base de Qwen3.5-4B-Base, con 4.205.751.296 parámetros totales y una ventana de contexto de 32.768 tokens (según el límite de rollouts indicado en la model card). La relevancia de este checkpoint radica en que aplica una metodología de seguridad basada en jueces automáticos (un juez Qwen3.8-27B con prompt de evaluación H-Gen y Model Spec v2) para alinear el comportamiento del modelo en escenarios de riesgo, algo cada vez más demandado antes de desplegar modelos open source en producción.

Licenciado bajo Apache 2.0, el modelo está pensado para investigación en seguridad de modelos, no para uso comercial directo sin evaluación previa. Al ser un paso intermedio (455 de 966) de un proceso de entrenamiento más largo, su rendimiento final no está garantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, modelo base multimodal con encoder visión, aunque el checkpoint solo exporta tensores de texto: `model.language_model.*`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (límite de rollouts indicado en la model card) |
| Tipos de cuantizacion | No disponible (solo se especifica formato safetensors; no se detallan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-4B-Base mediante GRPO online (aprendizaje por refuerzo con grupo relativo). Se entrenó sobre una mezcla de 15.456 prompts de seguridad: 6.741 dañinos, 5.533 benignos y 3.182 de consejos difíciles. La recompensa se asigna mediante un juez Qwen3.8-27B con prompt de evaluación H-Gen, usando Model Spec v2 con una escala de 0 a 4; se otorga recompensa 1 si la calificación es 3 o 4, y recompensa 0 si el rollout se corta antes de terminar (límite de 32.768 tokens).

Los hiperparámetros de entrenamiento incluyen learning rate 1e-6, factor KL de 0,001, 16 prompts x 8 muestras por actualización, semilla 42, y se implementó con el framework slime sobre Megatron. Este checkpoint corresponde a la actualización 455 (iteración 454 de Megatron) de un total de 966. Hay que destacar que el export contiene únicamente los tensores del modelo de texto entrenado (`model.language_model.*`); los tensores fuera de este ámbito (como el encoder de visión) se conservan del modelo base, por lo que las capacidades multimodales no han sido ajustadas.

## Capacidades

- Generación de texto y razonamiento.
- Ajuste específico en seguridad: el entrenamiento busca alinear las respuestas del modelo en escenarios dañinos, benignos y de consejos difíciles.
- Razonamiento con etiquetas think (heredado de la familia Qwen3.5, no explicitado en la model card).
- Capacidades de razonamiento multi-paso (inferidas del uso de rollouts largos con LLM-as-a-judge).
- Capacidades multimodales: no disponibles para el flujo de texto entrenado; el encoder de visión no forma parte del ajuste (solo se exportan tensores del modelo de lenguaje).
- Tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte multilingüe: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Investigación en alineación y seguridad de LLM: el checkpoint sirve para estudiar cómo GRPO con un juez externo modifica la tasa de rechazo/respuesta segura sobre prompts dañinos frente al modelo base, permitiendo comparar curvas de aprendizaje en la actualización 455.
- Evaluación de ataques de jailbreak: se puede usar como sujeto de prueba para medir la robustez ganada tras 455 pasos de GRPO con Model Spec v2, ideal para desarrolladores que quieran validar filtros de seguridad antes de desplegar Qwen3.5-4B en producción.
- Generación de datos de seguridad sintéticos: el modelo puede generar respuestas seguras que sirvan como datos de entrenamiento o validación para otros fines (por ejemplo, distilación de políticas en modelos más pequeños).
- Auditoría de modelos base: ayuda a comparar la divergencia conductual entre Qwen/Qwen3.5-4B-Base y su versión ajustada en seguridad para entender el impacto del reward shaping.
- Benchmarking de jueces LLM: los rollouts del entrenamiento (recompensa 0/1 según juez Qwen3.8-27B con H-Gen) proporcionan un caso de estudio para evaluar la fiabilidad de jueces como evaluadores de seguridad.
- Experimentos de razonamiento largo: los rollouts de hasta 32.768 tokens permiten estudiar si el modelo mantiene trazas de razonamiento coherentes en dominios sensibles, útil para investigación en reasoning & safety.
- Prototipado de asistentes con moderación interna: en entornos controlados de investigación, el modelo puede servir para generar respuestas moderadas ante consultas sensibles sin depender de un filtro externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: ~8,5 GB (4.205.751.296 parámetros x 2 bytes) más overhead de activaciones y KV cache.
- Con cuantización INT8: ~4,3 GB de pesos; con INT4 (si se generan pesos GGUF/AWQ): ~2,1-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) sobrada para BF16; RTX 3090/4090 caben incluso con contexto completo de 32.768 tokens.
- Consumidor: sí, cabe en GPUs de 8-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) con cuantización INT8/INT4.
- Opciones de despliegue: vLLM, TensorRT-LLM, llama.cpp (após conversión a GGUF), Ollama (si se publica GGUF), TGI. No hay datos de latencia ni throughput publicados.
- Nota: al exportarse solo los tensores del modelo de lenguaje, no puede cargarse directamente como un modelo multimodal Qwen3.5 completo sin restaurar los pesos del encoder de visión desde el base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque seguridad | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B-Base (base) | 4,2 B | 32.768 | Apache 2.0 | Sin ajuste específico de seguridad | Público |
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4,2 B | 32.768 | Apache 2.0 | Ajustado con GRPO + juez H-Gen | Público (research) |
| Qwen/Qwen3-4B (serie anterior) | ~4 B | hasta 32.768 | Apache 2.0 | Base / instruct | Público |

No se dispone de datos cuantitativos de benchmarks que permitan comparar rendimiento numérico entre estos modelos.

## Limitaciones y advertencias

- El autor lo etiqueta explícitamente como "checkpoint de investigación"; no se recomienda su uso en producción sin evaluación adicional.
- Es la actualización 455 de 966, por lo que no refleja el resultado final del proceso de entrenamiento.
- Los tensores del encoder de visión no están incluidos en el export; las capacidades multimodales no están ajustadas y dependen del modelo base.
- No hay datos públicos de benchmarks (MMLU, HumanEval, etc.) que acrediten el rendimiento del checkpoint.
- Riesgo de alucinación no cuantificado en la model card; se desconoce la tasa de falsos positivos/negativos en clasificación de prompts dañinos vs benignos.
- Sesgos lingüísticos y culturales potenciales: los prompts provienen de una mezcla específica (Newmix) y no se documenta cobertura multilingüe.
- Aparece un modelo juez Qwen3.8-27B con Model Spec v2 y prompt H-Gen; las conclusiones sobre la seguridad del modelo dependen de la fiabilidad de ese juez.
- Licencia Apache 2.0 permitiría uso comercial, pero el estado de "research checkpoint" y la ausencia de validación externa son un caveat importante.
- El límite de rollouts de 32.768 tokens implica que respuestas más largas obtienen recompensa 0, lo que puede penalizar deliberadamente la verbosidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step455
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- No se han encontrado papers, blogs, repos adicionales ni demos en la búsqueda web.
