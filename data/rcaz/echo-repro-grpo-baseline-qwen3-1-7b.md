# RCaz/echo-repro-grpo-baseline-qwen3-1.7b

## Resumen

El modelo `RCaz/echo-repro-grpo-baseline-qwen3-1.7b` es un fine-tuning por aprendizaje por refuerzo (GRPO) del modelo base Qwen3-1.7B, publicado por el usuario RCaz. Se trata del baseline "vanilla GRPO" (con coeficiente de cross-entropy del world model λ = 0) de una reproducción a escala reducida del artículo *"ECHO: Terminal Agents Learn World Models for Free"* (arXiv:2605.24517). Su propósito no es el despliegue generalista, sino servir como referencia experimental para comparar si el entrenamiento GRPO estándar, sin la señal auxiliar de ECHO, aprende o no un modelo del mundo del entorno de terminal.

El modelo se entrenó sobre 150 tareas mini-bash multi-turno generadas de forma procedural, con 120 pasos de entrenamiento, 8 generaciones por prompt, batch de 8 y tasa de aprendizaje de 1e-5. La arquitectura subyacente es la del Qwen3-1.7B original (transformer denso de 1.720.574.976 parámetros), sobre el que se aplica un fine-tuning con `GRPOTrainer` de TRL 1.19.0. Es relevante en el contexto de investigación en agentes de terminal y aprendizaje por refuerzo, ya que documenta un resultado negativo reproducible: el GRPO estándar no adquiere el world model del entorno.

La ficha describe un artefacto de investigación con un alcance muy acotado: no está pensado para producción, no declara idiomas soportados y sus métricas se limitan a tareas sintéticas de terminal. Su interés es metodológico y comparativo frente a la variante ECHO del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) con fine-tuning GRPO |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Libreria | transformers |
| Tamano del repo | 3.5 GB |
| Dataset de entrenamiento | RCaz/echo-repro-terminal-tasks (150 tareas mini-bash sinteticas) |
| Metodo de entrenamiento | GRPO (TRL 1.19.0 GRPOTrainer), λ = 0 |
| Pasos de entrenamiento | 120 (8 generaciones/prompt, batch 8, lr 1e-5) |
| Descargas | 78 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1.720.574.976 parámetros. Sobre esa base se aplica un fine-tuning con `GRPOTrainer` (TRL 1.19.0) mediante una subclase en la que el entorno proporciona la recompensa a través de `get_reward`, con criterio de coincidencia exacta de la respuesta (exact-match). El entrenamiento se realizó en 120 pasos, con 8 generaciones por prompt, batch de 8 y tasa de aprendizaje de 1e-5, sobre 150 tareas mini-bash multi-turno generadas de forma procedural.

La receta es idéntica a la del run ECHO del mismo autor, salvo que el peso de la cross-entropy de los tokens de entorno se fija a λ = 0 (`WORLD_MODEL_COEFF=0`), eliminando la señal auxiliar de world model. El objetivo es aislar el efecto del GRPO estándar frente a la variante ECHO. No se documentan innovaciones de arquitectura propias; la contribución es de metodología de entrenamiento y de evaluación comparativa.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-1.7B.
- Resolución de tareas de terminal mini-bash multi-turno (entorno sintético de 150 tareas).
- Aprendizaje por refuerzo orientado a agentes de terminal (etiqueta terminal-agents).
- No se documenta soporte explícito de tool calling ni function calling más allá del entorno de entrenamiento.
- No se documenta soporte de agentes multi-paso fuera del entorno sintético de entrenamiento.
- Capacidades multilingües: no disponibles (el autor no declara idiomas).
- No se documentan capacidades de visión, audio ni thinking mode.

## Casos de uso

- Referencia experimental en investigación de RL para agentes: sirve como baseline contra el que comparar la variante ECHO y medir si la señal auxiliar de world model aporta mejora en tareas de terminal.
- Reproducción de resultados: permite replicar la tabla de evaluación del autor (pasos 20 a 120, 24 tareas held-out) para validar el pipeline de entrenamiento GRPO.
- Estudio de resultados negativos: útil para analizar por qué el GRPO estándar no aprende el world model del entorno (CE de probes deterministas 5.403 frente a 5.048 de ECHO).
- Docencia y formación en RL aplicado: ejemplo concreto y reproducible de entrenamiento GRPO con recompensa exact-match en un entorno de terminal.
- Comparación de recetas de entrenamiento: aislar el efecto del coeficiente λ comparando este modelo con su gemelo ECHO bajo la misma receta.
- Base para escalado: punto de partida para reentrenar con más pasos o un modelo mayor, según sugiere el propio autor en la model card.

## Benchmarks y rendimiento

Resultados en 24 tareas held-out, 2 generaciones por tarea, evaluadas cada 20 pasos:

| Paso de evaluacion | 20 | 40 | 60 | 80 | 100 | 120 |
|---|---|---|---|---|---|---|
| GRPO baseline (este modelo) | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 | 0.500 |
| GRPO+ECHO | 0.500 | 0.667 | 0.667 | 0.708 | 0.708 | 0.729 |

Cross-entropy de tokens de entorno en probes fijos:

| Tipo de probe | GRPO baseline | GRPO+ECHO |
|---|---|---|
| Probes de salida determinista (media) | 5.403 | 5.048 |
| Probes de aleatoriedad irreducible | 3.056 | 3.049 |

El baseline se mantiene plano en 0.500 durante todo el entrenamiento, mientras que ECHO mejora hasta 0.729. La CE en probes deterministas apenas baja respecto a ECHO, lo que el autor interpreta como que el GRPO vanilla no aprende el world model. No hay resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1.72B en fp16 se requieren aproximadamente 3.5 GB de pesos, y en cuantización de 8 bits o 4 bits sustancialmente menos, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo cabe en GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (1.72B), si bien no se confirma en la documentación.
- Opciones de despliegue: transformers (librería declarada); compatible con text-generation-inference y endpoints según los tags. No se documentan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas held-out (paso 120) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GRPO baseline) | 1.72B | no disponible | 0.500 | apache-2.0 | Hugging Face |
| RCaz/echo-repro-echo-qwen3-1.7b (GRPO+ECHO) | 1.72B | no disponible | 0.729 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.72B | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparación más directa es con el run ECHO del mismo autor, que comparte receta salvo λ, y con el modelo base Qwen3-1.7B, del que no se reportan métricas en la información disponible. No se dispone de comparaciones con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para tareas sintéticas de terminal mini-bash; su utilidad fuera de ese dominio no está validada.
- El baseline no mejora durante el entrenamiento (0.500 constante), por lo que no debe interpretarse como un modelo competente en tareas de terminal.
- Riesgo de alucinación y de comportamiento fuera de distribución al usarse en entornos reales, dado el alcance reducido del entrenamiento (120 pasos, 150 tareas).
- No se declaran idiomas soportados, lo que impide garantizar cobertura multilingüe.
- Sesgos conocidos: no documentados por el autor.
- Licencia apache-2.0, que permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- No se publican cuantizaciones ni guías de despliegue, lo que limita su uso directo en pipelines de inferencia.
- Los resultados se basan en 24 tareas held-out con 2 generaciones cada una, una muestra pequeña que limita la significación estadística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RCaz/echo-repro-grpo-baseline-qwen3-1.7b
- Modelo ECHO de comparación: https://huggingface.co/RCaz/echo-repro-echo-qwen3-1.7b
- Paper ECHO: https://arxiv.org/abs/2605.24517
- Dataset de tareas: https://huggingface.co/datasets/RCaz/echo-repro-terminal-tasks
- Script de entrenamiento: https://huggingface.co/buckets/RCaz/echo-repro/resolve/main/scripts/train.py
- Informe completo: https://huggingface.co/buckets/RCaz/echo-repro
- Resultados de probes: https://huggingface.co/RCaz/echo-repro-grpo-baseline-qwen3-1.7b/resolve/main/probe_eval.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
