# noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s45

## Resumen

`samrpo-table6_adaptive-samrpo_g0.75_s45` es un checkpoint experimental de ajuste fino mediante aprendizaje por refuerzo publicado por el usuario noMushroom. Parte del modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, un transformer denso de 7.615.616.512 parámetros derivado de la familia Qwen2, y aplica el método SA-MRPO (multi-reward reinforcement learning) con un factor γ = 0.75 y semilla 45. El objetivo del entrenamiento es el razonamiento matemático adaptativo: combinar una recompensa de corrección con una recompensa cuadrática de longitud que penaliza respuestas fuera del intervalo de 1024 a 2048 tokens.

El checkpoint se entrenó durante una época (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta. Corresponde a la configuración `samrpo/configs/table6_adaptive.yaml` y a la tabla 6 de los experimentos del autor. Su relevancia es fundamentalmente de investigación: permite reproducir y comparar variantes de RL multi-recompensa orientadas a controlar la longitud de las cadenas de razonamiento sin degradar la precisión.

El modelo se distribuye en float32 con pesos safetensors, licencia MIT y compatibilidad con el pipeline `text-generation` de transformers y con text-generation-inference. No es un modelo de producción generalista, sino un artefacto de laboratorio con evaluación externa publicada en cuatro benchmarks matemáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen2 (heredada de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el entrenamiento y la evaluación usan un límite de respuesta de 4096 tokens |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en float32 y son cuantizables con herramientas estándar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Tamano del repositorio | 30,5 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Metodo de entrenamiento | SA-MRPO, γ = 0.75, semilla 45 |
| Dataset de entrenamiento | DeepScaleR-Preview |
| Descargas / likes | 35 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base DeepSeek-R1-Distill-Qwen-7B: un transformer denso con normalización RMSNorm, atención con RoPE y tokenizador Qwen2, del que se heredan todos los hiperparámetros estructurales. El checkpoint no introduce cambios arquitectónicos; la totalidad de la diferencia respecto al base reside en el ajuste por refuerzo.

El entrenamiento aplica SA-MRPO con una configuración adaptativa de recompensa: una señal de corrección (exactitud de la respuesta matemática) combinada con una recompensa cuadrática de longitud definida sobre el intervalo (L_min, L_max) = (1024, 2048) tokens. Esto incentiva respuestas que ni sean excesivamente cortas ni se extiendan más allá de 2048 tokens. Se ejecutó una época completa (149 pasos) sobre DeepScaleR-Preview, con 4 muestras por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un límite de generación de 4096 tokens durante el muestreo. El autor no documenta en la model card el uso de DPO, RLHF clásico ni datos adicionales fuera de DeepScaleR-Preview.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con cadenas de razonamiento (etiquetas think heredadas del modelo base DeepSeek-R1-Distill).
- Resolución de problemas de competición matemática (AIME, AMC, MATH, Minerva) bajo decodificación greedy.
- Control adaptativo de la longitud de la respuesta: el entrenamiento con recompensa cuadrática de longitud favorece respuestas en el rango 1024-2048 tokens, con una media observada de 894 tokens en evaluación.
- Generación de código y razonamiento general: capacidades heredadas del modelo base, aunque no evaluadas en esta model card.
- Soporte de tool calling y function calling: no documentado en la model card; depende de las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el modelo base Qwen2 admite plantillas de chat conversacional.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo de pensamiento extendido (thinking): heredado del base, sin control explícito documentado más allá del límite de 4096 tokens.

## Casos de uso

- Reproducción de experimentos de RL multi-recompensa: el checkpoint permite replicar la fila de la tabla 6 del estudio SA-MRPO con la configuración `table6_adaptive.yaml`, comparando el efecto de γ = 0.75 y la semilla 45 frente a otras variantes.
- Investigación sobre control de longitud en cadenas de razonamiento: sirve para estudiar cómo una recompensa cuadrática sobre (1024, 2048) tokens afecta a la precisión y a la verbosidad en problemas de matemáticas, midiendo la relación entre tokens medios y exactitud.
- Evaluación de métodos de RL sobre modelos destilados: al partir de DeepSeek-R1-Distill-Qwen-7B, permite aislar el efecto del ajuste por refuerzo respecto al modelo base sin cambiar la arquitectura ni el tokenizador.
- Generación de soluciones matemáticas con presupuesto de tokens acotado: en pipelines donde el coste por respuesta importa, el modelo produce soluciones con una media de 894 tokens en los benchmarks evaluados, lo que facilita estimar coste y latencia.
- Benchmarking interno de infraestructura de evaluación: el repositorio incluye scripts (`prepare_matheval.py`, `eval_math.py`) que permiten integrar el checkpoint en una batería de evaluación matemática reproducible con soporte multi-GPU (`--tp`, 4 GPUs por defecto).
- Fine-tuning posterior como punto de partida: al estar liberado en float32 y con licencia MIT, puede usarse como inicialización para nuevos experimentos de RL o SFT en dominios matemáticos.
- Docencia y formación en RL para LLM: el checkpoint y su configuración asociada constituyen un ejemplo concreto y reproducible de entrenamiento con recompensas compuestas.

## Benchmarks y rendimiento

Evaluación externa publicada por el autor, con decodificación greedy y límite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 30,00 | 1534 |
| AMC23 | 83 | 59,04 | 931 |
| MATH500 | 500 | 76,20 | 587 |
| Minerva | 272 | 28,31 | 525 |
| Media | — | 48,39 | 894 |

No se han publicado en la información disponible resultados comparativos frente al modelo base ni frente a otras variantes de SA-MRPO.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y caché KV; no cabe en GPUs de consumo.
- VRAM estimada en bfloat16: alrededor de 15,2 GB de pesos, lo que permite ejecución en una GPU de 24 GB (RTX 3090, RTX 4090, A10G) con margen limitado para contexto largo.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7,6 GB de pesos; en 4 bits, alrededor de 3,8 GB, lo que permite ejecución en GPUs de consumo de 8-12 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para evaluación a precisión completa; RTX 4090 o A6000 para bfloat16; RTX 3060/4060 Ti de 12 GB o superiores para cuantización de 4 bits.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (el repositorio está marcado como `endpoints_compatible`), vLLM, llama.cpp y Ollama tras conversión a GGUF, aunque el autor no publica artefactos cuantizados.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Los scripts de evaluación del autor asumen 4 GPUs por defecto (`--tp 4`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.75_s45 | 7,6 B | no disponible (límite de respuesta 4096) | Media 48,39 % en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face, 35 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,6 B | no disponible en esta ficha | No comparado en la model card | MIT | Hugging Face |
| Otras variantes SA-MRPO del mismo autor | 7,6 B | no disponible | No disponible | MIT | Hugging Face (no referenciadas en la información) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación: no ha pasado un proceso de alineación de seguridad ni de evaluación de sesgos documentado.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados; no se han publicado tasas de error factual fuera del dominio matemático.
- La evaluación se limita a cuatro benchmarks matemáticos con decodificación greedy; no hay datos de rendimiento en código, conversación general ni tareas multilingües.
- Idiomas soportados no declarados: se desconoce el comportamiento fuera del inglés y del dominio matemático.
- La recompensa de longitud está calibrada para el intervalo (1024, 2048) tokens; respuestas fuera de ese rango pueden degradarse o truncarse si se aplica un límite de generación inferior a 4096 tokens.
- El repositorio ocupa 30,5 GB por almacenar los pesos en float32; el despliegue en producción exige conversión a bfloat16 o cuantización.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo base es una destilación de DeepSeek-R1 sobre Qwen2-7B; las limitaciones del base (contexto efectivo, sesgos del corpus de entrenamiento) se trasladan al checkpoint.
- No se documenta soporte de tool calling, agentes ni multimodalidad; asumir su disponibilidad requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento referenciada: `samrpo/configs/table6_adaptive.yaml` (repositorio de código del autor, no enlazado en la model card)
- Scripts de evaluación referenciados: `scripts/prepare_matheval.py`, `scripts/eval_math.py` (repositorio de código del autor, no enlazado en la model card)
