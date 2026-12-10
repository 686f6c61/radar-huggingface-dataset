# Sasikanth/qwen2.5-0.5b-first-step-sft

## Resumen

`Sasikanth/qwen2.5-0.5b-first-step-sft` es un ajuste fino supervisado (SFT) del modelo `Qwen/Qwen2.5-0.5B-Instruct`, publicado por el usuario Sasikanth. El modelo está entrenado para resolver una tarea muy concreta derivada del artículo *How Diffusion Models Memorize* (NeurIPS 2026, arXiv:2509.25705): dado un conjunto de constantes de schedule de un modelo de difusión y vectores latentes, calcular la predicción limpia de primer paso `x̂ = (z − c·ε_c)/s` siguiendo la ecuación 4 del artículo, opcionalmente tras un proceso de ruido directo (ecuación 2), y evaluar la distancia al latente objetivo.

Se trata de un experimento de investigación centrado en entornos de refuerzo (RL environments) y en la reproducibilidad de habilidades concretas mediante SFT con trazas oracle, no de un modelo de propósito general. Con 494 millones de parámetros, el modelo hereda la arquitectura transformer densa y el tokenizador de la familia Qwen2.5, pero su comportamiento está especializado en una tarea de aritmética de números en coma flotante de varios dígitos.

Su relevancia actual es metodológica: documenta con honestidad un caso de lift pequeño pero real (recompensa de 0,013 a 0,039 en la tarea componente a componente) y resultados negativos con GRPO, lo que lo convierte en una referencia útil para quienes diseñan entornos de RL y evalúan el techo que impone la precisión aritmética en modelos pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer denso de 0,5 mil millones de parámetros con atención causal estándar y tokenizador BPE de la familia Qwen2.5. El ajuste fino se realizó con TRL `SFTTrainer` v1.19.0, 3 épocas (282 pasos, aproximadamente 5 minutos en una GPU A10G), learning rate 1e-5, precisión bf16 y fine-tuning completo (no LoRA). El conjunto de entrenamiento consta de 1.500 instancias de un solo turno extraídas de la distribución de tareas del entorno Harbor `Sasikanth/first-step-memorization-harbor`, con familias de tareas que incluyen el caso directo `z` y el caso con ruido previo (ecuación 2), dimensiones d ∈ {2, 4} y constantes de schedule elegidas para que √ᾱ y √(1−ᾱ) sean decimales exactos.

Las completaciones de entrenamiento son trazas paso a paso generadas por la solución de referencia oracle del propio entorno (`solution/solve.sh`), de modo que el verificador del entorno puntuaría cada objetivo de entrenamiento con 1,0. La pérdida bajó de 0,19 a 0,16 y la precisión de token se mantuvo entre 0,92 y 0,94. El autor documenta además dos intentos de GRPO en un modelo separado (`qwen2.5-0.5b-first-step-grpo`): el primero con recompensa de distancia final tuvo varianza de recompensa nula en todos los pasos; el segundo, con recompensa componente a componente y crédito parcial, no colapsó pero quedó exactamente al nivel base en evaluación held-out. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional de un solo turno, heredada del modelo base Instruct.
- Cálculo de la predicción limpia de primer paso `x̂ = (z − c·ε_c)/s` a partir de constantes de schedule y vectores, con trazas paso a paso.
- Aplicación opcional de ruido directo según la ecuación 2 antes del cálculo.
- Evaluación de distancia entre el latente estimado y un latente objetivo (tarea de transferencia, sin lift observado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la traza aritmética de la tarea.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: modo de razonamiento paso a paso orientado a la tarea de difusión; sin visión ni audio.

## Casos de uso

- Reproducción de experimentos del artículo *How Diffusion Models Memorize*: el modelo puede generar las trazas de cálculo de la ecuación 4 para verificar resultados de forma independiente en un pipeline de investigación, aunque con precisión aritmética limitada.
- Docencia y divulgación sobre modelos de difusión: sirve como ejemplo ejecutable de cómo se calcula la predicción limpia de primer paso a partir de constantes de schedule, útil en materiales formativos.
- Estudio de entornos de RL: el modelo y su entorno Harbor asociado permiten analizar cómo se comporta un modelo de 0,5B ante tareas de aritmética exacta y dónde está el techo de recompensa.
- Investigación sobre reward hacking: los controles documentados (baseline constante, diversidad de respuestas, pool held-out disjunto) sirven como plantilla para diseñar verificadores robustos en otros entornos.
- Prototipado de pipelines de evaluación con TRL: el script de SFT y las métricas de evaluación publicadas (`eval_results.json`) pueden reutilizarse como referencia para experimentos similares con modelos pequeños.
- Generación de trazas sintéticas de aritmética de difusión para aumentar datasets de entrenamiento de modelos mayores, dado que las trazas oracle son correctas por construcción.

## Benchmarks y rendimiento

Resultados del verificador del entorno sobre instancias held-out con pool de semillas disjunto (semillas de entrenamiento 123.000+, semillas de evaluación 901.000+):

| Conjunto held-out | Base | Entrenado | Baseline constante |
|---|---|---|---|
| Primario — x̂ componente a componente, ecuación 4 (48 instancias, d ∈ {2,4,8}) | 0,013 (parse 0,646) | 0,039 (parse 0,792) | 0,0 |
| Transferencia — distancia completa ‖x̂−x⋆‖/√d (16 instancias) | 0,0 | 0,0 | no aplica |

El autor interpreta el resultado como un lift pequeño pero real (aproximadamente 3 veces la recompensa base, +15 puntos de tasa de parseo) en la sub-habilidad componente a componente, y transferencia nula a la tarea de distancia completa. La recompensa está limitada por la precisión aritmética de coma flotante de varios dígitos, no por el formato ni por la varianza de la recompensa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bf16 (494M parámetros × 2 bytes) más overhead de activaciones y contexto; alrededor de 0,5 GB en cuantización de 8 bits y 0,3 GB en 4 bits, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizó en una A10G en unos 5 minutos, lo que indica que una RTX 3060, RTX 4060 o RTX 4090 son suficientes para inferencia e incluso para fine-tuning completo.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento de 282 pasos en A10G sugiere un throughput alto para inferencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Sasikanth/qwen2.5-0.5b-first-step-sft` | 494M | no disponible | Aritmética de difusión (primer paso) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens (según la familia Qwen2.5) | Propósito general, conversacional | Apache 2.0 | Hugging Face |
| `Sasikanth/qwen2.5-0.5b-first-step-grpo` | 494M | no disponible | Aritmética de difusión (intentos GRPO, sin lift) | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de 0,5B de propósito general (SmolLM2-360M, Llama-3.2-1B) no está disponible en la información proporcionada. Frente a su modelo base, la diferencia es la especialización en la tarea de primer paso, con un lift medido de 0,013 a 0,039 en la recompensa componente a componente.

## Limitaciones y advertencias

- Precisión aritmética insuficiente: el modelo no generaliza a la tarea de distancia completa (recompensa 0,0) y su recompensa componente a componente sigue siendo baja (0,039), limitada por la aritmética de coma flotante de varios dígitos.
- Tasa de parseo del 79,2% en held-out: aproximadamente una de cada cinco generaciones no se puede interpretar con el verificador.
- Riesgo de alucinación: al ser un modelo de 0,5B entrenado con trazas oracle, puede producir pasos plausibles pero numéricamente incorrectos sin señal de incertidumbre.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen2.5-0.5B-Instruct.
- Limitaciones de contexto e idioma: no se publican; el modelo base Qwen2.5 soporta varios idiomas, pero el ajuste fino se realizó solo sobre tareas en inglés técnico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está diseñado para investigación y no se recomienda para producción en tareas distintas de la especializada.
- Caveat para producción: los intentos de GRPO no produjeron lift; el autor recomienda añadir una calculadora o herramienta al entorno, usar un modelo base mayor o un currículo de aritmética exacta antes de esperar mejoras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Entorno Harbor: https://huggingface.co/datasets/Sasikanth/first-step-memorization-harbor
- Modelo con intentos GRPO: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-grpo
- Datos de reproducción de la Figura 1(a): https://huggingface.co/datasets/Sasikanth/sd14-fig1a-reproduction-results
- Artículo: https://arxiv.org/abs/2509.25705
- Página del artículo en Hugging Face: https://huggingface.co/papers/2509.25705
- Resultados de evaluación: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-sft/blob/main/eval_results.json
