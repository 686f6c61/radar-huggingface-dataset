# sevastopaul2041/qwen2.5-0.5b-gsm8k-grpo

## Resumen

`qwen2.5-0.5b-gsm8k-grpo` es un checkpoint experimental de 494 millones de parámetros derivado de Qwen2.5-0.5B, publicado por el usuario `sevastopaul2041`. Se obtiene mediante un ajuste fino completo (full-parameter) sobre el modelo intermedio `qwen2.5-0.5b-gsm8k-sft`, que a su vez parte de la base Qwen2.5-0.5B, y emplea optimización con GRPO (Group Relative Policy Optimization) sobre el conjunto de datos `openai/gsm8k` durante 200 pasos de optimización.

El objetivo del proyecto es explorar el post-entrenamiento para razonamiento matemático en modelos muy pequeños: el modelo recibe una instrucción específica que le pide mostrar los cálculos intermedios y terminar con una línea en formato `#### <respuesta>` con un único número, lo que facilita la evaluación automática en tareas de aritmética de varios pasos. Su relevancia es más metodológica que de producto: documenta un pipeline reproducible (SFT seguido de GRPO) y los resultados parciales en la carpeta `results/` del repositorio.

Se trata de un modelo con 494.032.768 parámetros de pesos, contexto de 32.768 tokens heredado de la familia Qwen2.5, arquitectura transformer densa (no MoE) y licencia Apache 2.0. El autor advierte explícitamente que no emite ninguna afirmación de precisión (no accuracy claim): es un checkpoint para inspección y experimentación, no para uso en producción sin validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Qwen2, Qwen2.5-0.5B) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-0.5B; no verificado artículo a artículo en la model card) |
| Tipos de cuantización | no disponible en la model card (los pesos están en safetensors, compatibles con cuantizaciones estándar a posteriori) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B: transformer decoder-only denso, con tokenizer propio y chat template de la familia Qwen2.5. Según la model card, se trata de una actualización de todos los parámetros (*full-parameter update*) del checkpoint `sevastopaul2041/qwen2.5-0.5b-gsm8k-sft` durante 200 pasos de optimización, con run parcial marcado como `False` (es decir, la ejecución se completó). El método de ajuste indicado en el nombre del modelo y en el README es GRPO, aplicado sobre el dataset `openai/gsm8k`. No se detallan hiperparámetros como tasa de aprendizaje, tamaño de lote, número de rollouts por prompt ni longitud máxima de generación.

El prompt de evaluación es parte del diseño: el autor instruye al usuario para que use el chat template del tokenizer con la instrucción "Show your worked calculations. End with exactly one line in the format `#### <answer>`, using only a number after `####`." Esta convención de salida estructura la evaluación de forma determinista y se emplea en los resultados recogidos en la carpeta `results/` del repositorio fuente. No se menciona RLHF con preferencias humanas ni DPO; el único bucle de refuerzo documentado es GRPO sobre GSM8K.

## Capacidades

- Generación de texto conversacional con el chat template de Qwen2.5.
- Resolución de problemas aritméticos de varios pasos al estilo GSM8K, con formato de salida forzado por prompt (`#### <número>`).
- Razonamiento encadenado guiado por instrucciones ("Show your worked calculations").
- Generación de código y capacidades multilingües heredadas de la base Qwen2.5-0.5B, no verificadas en este checkpoint.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso general fuera del formato de cálculo aritmético.
- No se documenta modo de pensamiento explícito (etiquetas think) ni capacidades de visión o audio.

## Casos de uso

- Evaluación de post-entrenamiento para razonamiento matemático: el modelo sirve como referencia para comparar el efecto de SFT + GRPO sobre un mismo backbone; lo ideal es usarlo junto a la carpeta `results/` del repositorio para reproducir la evaluación.
- Investigación sobre métodos de RL para modelos pequeños: al haberse aplicado GRPO con full-parameter update en 200 pasos, resulta útil para estudiar estabilidad del entrenamiento y colapso de formato en modelos de 0,5B.
- Prototipado de tutores básicos de aritmética: el formato de salida `#### <número>` permite parsear la respuesta final y construir un tutor con comprobación automática de soluciones en entornos educativos controlados.
- Benchmarking de pipelines de evaluación de matemáticas: el modelo es adecuado para probar extractores de respuesta final y métricas de exact-match que después se aplican a modelos mayores.
- Generación de datos sintéticos de razonamiento de bajo coste: el modelo cabe en una CPU o en cualquier GPU consumer y puede producir trazas de cálculo con formato fijo, útiles como candidatos para filtrado posterior.
- Experimentos de destilación y destilación inversa: su tamaño permite ejecutarlo en paralelo en bucle cerrado para estudiar transferencia de capacidades aritméticas a otros modelos pequeños.
- Pruebas de cuantización: al ser safetensors de 494M parámetros, es una buena base para validar pipelines de cuantización (GGUF, AWQ, bitsandbytes) en tareas de matemáticas antes de aplicar las mismas recetas a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. La model card indica únicamente que hay evaluaciones en la carpeta `results/` del repositorio fuente y que no se emite ninguna afirmación de precisión (*No accuracy claim*). No se deben asumir puntuaciones de GSM8K, MMLU, HumanEval ni de otras pruebas.

| Benchmark | Resultado |
|---|---|
| GSM8K | no disponible (ver `results/` del repositorio) |
| MMLU | no disponible |
| HumanEval | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (FP16/BF16): aproximadamente 1 GB para los pesos (494M × 2 bytes) más memoria de caché KV y overhead; un rango de 1,5–2 GB es razonable en configuraciones típicas.
- VRAM en cuantización de 8 bits: del orden de 0,6 GB de pesos, con margen para el contexto; en 4 bits, del orden de 0,3 GB.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM; no requiere GPU de centro de datos. Funciona en GPUs consumer de gamas bajas (GTX 1650 4 GB, RTX 3050 6 GB) y, con cuantización, incluso en entornos sin GPU dedicada.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090), así como en CPU mediante llama.cpp.
- Opciones de despliegue: `transformers` (biblioteca indicada en la model card), TGI (el tag `text-generation-inference` está presente), endpoints compatibles (`endpoints_compatible` en los tags), y vLLM o llama.cpp previa conversión a los formatos que estos motores exijan. No se documenta que el autor haya publicado pesos GGUF.
- Latencia y throughput estimados: no disponibles; con 494M parámetros en una GPU consumer moderna se espera una generación de decenas a centenares de tokens por segundo, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Base | Licencia | Notas |
|---|---|---|---|---|---|
| sevastopaul2041/qwen2.5-0.5b-gsm8k-grpo | 494M | 32.768 tokens (heredado) | Qwen2.5-0.5B + SFT + GRPO sobre GSM8K | Apache 2.0 | Checkpoint experimental sin afirmación de precisión |
| sevastopaul2041/qwen2.5-0.5b-gsm8k-sft | 494M (no confirmado) | 32.768 tokens (heredado) | Qwen2.5-0.5B + SFT | Apache 2.0 (según licencia del repo) | Estado intermedio antes de GRPO |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Qwen2.5-0.5B + instrucción | Apache 2.0 | Modelo oficial de la familia, con ficha y evaluaciones publicadas |
| Qwen2.5-Math-1.5B-Instruct | 1,5B (aprox.) | no disponible en esta búsqueda | Qwen2.5 | Apache 2.0 (a confirmar) | Alternativa más grande especializada en matemáticas |

Los datos de parámetros y contexto del modelo base y de la variante Instruct proceden de la familia Qwen2.5; los números concretos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental sin afirmación de precisión: el autor pide explícitamente no asumir exactitud y remitirse a `results/`.
- Riesgo de alucinación inherente a un modelo de 494M parámetros, agravado por la tarea de razonamiento aritmético: puede producir cálculos plausibles pero incorrectos.
- Formato de salida dependiente de la plantilla de chat y de la instrucción exacta; cambios en el prompt pueden degradar la tasa de respuestas válidas en formato `#### <número>`.
- La información sobre idiomas soportados no está disponible en la model card; se espera, por la base, un comportamiento desplazado hacia inglés y chino, pero no está verificado.
- Licencia Apache 2.0 permite uso comercial, siempre que se conserven los avisos de copyright y licencia; el modelo base Qwen2.5 también usa Apache 2.0.
- El tamaño del repositorio (2,0 GB) es muy superior al peso en FP16 (≈1 GB), probablemente por artefactos de entrenamiento u otros ficheros no detallados.
- No hay documentación de soporte de tool calling, agentes ni modo de pensamiento explícito; usos avanzados pueden fallar silenciosamente.
- No se han publicado mediciones de latencia, throughput ni comportamiento bajo cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sevastopaul2041/qwen2.5-0.5b-gsm8k-grpo
- Modelo base en Hugging Face: https://huggingface.co/sevastopaul2041/qwen2.5-0.5b-gsm8k-sft
- Repositorio fuente del post-entrenamiento: https://github.com/sevastopaul2047/math-reasoning-post-training/tree/38a74770b18b6b87056e65a71c3eb0b913c55141
- Dataset de entrenamiento: https://huggingface.co/datasets/openai/gsm8k
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B (no referenciado explícitamente en la model card)
