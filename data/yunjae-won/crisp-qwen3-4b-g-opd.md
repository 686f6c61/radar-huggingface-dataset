# yunjae-won/CRISP-Qwen3-4B-G-OPD

## Resumen

CRISP-Qwen3-4B-G-OPD es un ajuste fino por destilación de conocimiento del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won. Forma parte de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies) y se asocia al artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). El objetivo es mejorar el razonamiento matemático de un estudiante de 4B parámetros mediante una recompensa contrastiva calculada como la diferencia de log-probabilidades por token entre Qwen3-14B y Qwen3-4B.

El modelo mantiene la arquitectura del Qwen3-4B base (transformer denso, 4.022.468.096 parámetros) y se entrenó durante 100 pasos con coeficiente KL β=5 sobre un split de 30.000 ejemplos matemáticos de OpenThoughts. El checkpoint publicado como `main` corresponde a `step-50`, con una precisión media Accuracy@12 del 26,06 % en cinco benchmarks de competición (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).

Su relevancia radica en que demuestra que un profesor "peor" (Qwen3-4B) puede servir como denominador en una recompensa contrastiva para destilar de un profesor mejor (Qwen3-14B) sin necesidad de datos de preferencias humanas, un enfoque útil para investigadores que quieran replicar destilación matemática de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del Qwen3-4B base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso de 4.022 millones de parámetros. El ajuste se realiza mediante G-OPD (una variante de destilación on-policy), donde la recompensa por token es la diferencia entre las log-probabilidades asignadas por Qwen3-14B (numerador) y Qwen3-4B (denominador), usando el prompt matemático estándar en ambas políticas. La pérdida incluye un coeficiente KL β=5.

El entrenamiento se ejecutó durante 100 pasos sobre el split `openthoughts_math_30k_opsd_split` del dataset OpenThoughts math (30.000 ejemplos). Se publican checkpoints cada 10 pasos (`step-10` a `step-100`), y `main` apunta a `step-50`. La evaluación se realizó con el modo thinking desactivado, 12 muestras por problema, temperatura 1.0, top-p 1.0, sin top-k y un límite de 16.384 tokens nuevos.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Razonamiento matemático orientado a problemas de competición (AMC, AIME, HMMT).
- Destilación de conocimiento desde un profesor de mayor tamaño (Qwen3-14B) mediante recompensa contrastiva.
- Soporte de etiquetas think heredado del Qwen3 base (desactivado en la evaluación reportada).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación en destilación matemática: reproducir el método G-OPD sobre Qwen3-4B usando Qwen3-14B como profesor y comparar checkpoints (`step-10` a `step-100`) para estudiar la dinámica de la recompensa contrastiva.
- Evaluación de currículos de entrenamiento: usar el split de 30.000 ejemplos matemáticos para medir cómo evoluciona Accuracy@12 a lo largo de 100 pasos con β=5.
- Generación de soluciones matemáticas paso a paso en entornos educativos, aprovechando el ajuste específico sobre problemas de competición (AMC23, AIME24/25, HMMT25).
- Benchmarking de modelos pequeños en tareas de razonamiento: servir como línea base de 4B parámetros frente a Qwen3-4B original y otros modelos destilados.
- Fine-tuning posterior: partir de `step-50` como checkpoint intermedio para tareas matemáticas específicas con menos pasos de ajuste.
- Experimentos de ablación sobre el coeficiente KL (β) y el número de pasos, dado que se publican checkpoints intermedios cada 10 pasos.
- Integración en pipelines de evaluación con `text-generation-inference` y endpoints compatibles, según los tags del Hub.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (step-50) | 26,06 % |
| Benchmarks evaluados | AMC23, AIME24, AIME25, HMMT25 febrero, HMMT25 noviembre |
| Configuracion de evaluacion | thinking desactivado, 12 muestras, temperatura 1.0, top-p 1.0, sin top-k, 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparaciones numéricas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo denso de 4.022 millones de parámetros en fp16 requiere aproximadamente 8 GB de pesos, y en cuantizaciones de 4 bits alrededor de 2-3 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información; por tamaño (4B) es plausible en GPUs de consumo con al menos 8 GB en fp16 o 4 GB en 4 bits, pero no está verificado.
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles (según los tags del Hub). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-G-OPD | 4.022 M | no disponible | Accuracy@12 26,06 % (step-50) | no disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.022 M | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-14B (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa numérica no puede completarse.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido; conviene consultar la licencia del Qwen3-4B base antes de desplegar.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingüe más allá de la heredada del Qwen3-4B.
- El ajuste se limita a 100 pasos sobre un dataset matemático de 30.000 ejemplos; el rendimiento fuera del dominio matemático puede degradarse respecto al base.
- La evaluación reportada usa thinking desactivado y 12 muestras por problema; los resultados con thinking activado no se reportan.
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de entrenamiento (AMC/AIME/HMMT).
- Sesgos conocidos: no disponibles en la información proporcionada.
- El checkpoint `main` apunta a `step-50`, no al final del entrenamiento (`step-100`); es necesario especificar la revisión para reproducir resultados.
- El tamaño del repositorio (80,5 GB) sugiere múltiples checkpoints almacenados; la descarga completa puede ser costosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-G-OPD
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-G-OPD/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo: https://arxiv.org/abs/2612.15491
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
