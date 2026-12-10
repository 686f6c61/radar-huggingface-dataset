# Sasikanth/qwen2.5-0.5b-first-step-grpo

## Resumen

`Sasikanth/qwen2.5-0.5b-first-step-grpo` es un fine-tune de Qwen2.5-0.5B-Instruct realizado por el usuario independiente Sasikanth mediante GRPO (Group Relative Policy Optimization) con la librería TRL, sobre un entorno de RL (Harbor) construido a partir del paper "How Diffusion Models Memorize" (arXiv:2509.25705, NeurIPS 2026). El objetivo concreto era que el modelo aprendiera a estimar el primer paso del proceso de difusión, en particular el cálculo de la cantidad ‖x̂−x⋆‖₂/√d y operaciones con las constantes de schedule √ᾱ y √(1−ᾱ).

El resultado es, según el propio autor, un **resultado negativo honesto**: dos intentos de GRPO de 60 pasos de optimización no produjeron ninguna mejora medible sobre el modelo base en tareas held-out. El repositorio contiene los pesos del segundo intento (recompensa por componentes con crédito parcial), que entrenó de forma estable pero sin lift (0,013 frente a 0,013 del base). El autor atribuye el fallo a que la habilidad requerida es aritmética de coma flotante precisa, que un modelo de 0,5B sin calculadora no puede adquirir por RL en ese presupuesto de pasos.

Por tanto, este modelo no es un artefacto pensado para producción, sino una pieza de investigación reproducible que documenta un experimento de RL fallido con controles anti-reward-hacking. Es relevante para quienes estudian el entrenamiento con GRPO, el diseño de entornos de RL y los límites de los modelos pequeños en tareas aritméticas. El tamaño real de pesos es de 494.032.768 parámetros y el repo ocupa 11,9 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune de Qwen2.5-0.5B-Instruct |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Algoritmo de entrenamiento | GRPO (TRL) sobre entorno Harbor |
| Pasos de optimización | 60 |
| Descargas / likes | 58 / 0 |
| Fecha de creación | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredado íntegramente de Qwen2.5-0.5B-Instruct (494 millones de parámetros). No se modificó la arquitectura; el trabajo consistió exclusivamente en un fine-tune con GRPO usando TRL sobre un entorno de RL llamado `Sasikanth/first-step-memorization-harbor`, derivado de la reproducción del paper sobre memorización en modelos de difusión.

Se realizaron dos intentos. En el intento 1 la recompensa era la puntuación del verificador del entorno sobre la tarea de distancia completa (‖x̂−x⋆‖₂/√d, con 1,0 si el error relativo era menor que 0,1% y 0,25 si era menor que 5%). El entrenamiento quedó plano en el suelo de formato de 0,05 con `frac_reward_zero_std = 1` en todos los pasos registrados: todas las completaciones puntuaban igual, de modo que GRPO carecía de señal de ventaja dentro del grupo. En el intento 2 se reformuló la recompensa como crédito parcial por componente (fracción de componentes de x̂ dentro de tolerancia, granularidad 0,25), con anclaje KL `beta=0,04` para evitar la deriva del primer intento. Este segundo entrenamiento fue estable (loss 0,17, sin colapso), pero la evaluación held-out dio una recompensa primaria de 0,013, idéntica al 0,013 del base, y 0,0 en la tarea de transferencia de distancia.

El autor documenta controles anti-reward-hacking: pool held-out disjunto del de entrenamiento (semillas 123.000 frente a 901.000), verificador que recalcula cada referencia a partir de los parámetros de la instancia, baseline de respuesta constante a 0,0, seguimiento de diversidad de respuestas (20–38 completaciones únicas por evaluación) e instancias generadas en el momento de evaluar. La conclusión es que no hubo evidencia de reward hacking ni de aprendizaje de la aritmética. Los pesos publicados corresponden al intento 2.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento de varios pasos limitado por el tamaño de 0,5B.
- Generación de código básico y matemáticas elementales (capacidad del base, no reforzada por este fine-tune).
- Soporte de tool calling / function calling heredado del base (no verificado en este fine-tune).
- Capacidades multilingües del base (no documentadas en esta model card).
- No se ha demostrado ninguna capacidad nueva: el fine-tune GRPO no produjo mejora medible en la tarea objetivo.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de GRPO: sirve como referencia de un caso de entrenamiento fallido con controles documentados, útil para comparar configuraciones de recompensa y detectar entornos sin señal de ventaja.
- Estudio de diseño de entornos de RL: el repo ilustra cómo una recompensa demasiado gruesa (`frac_reward_zero_std = 1`) anula el aprendizaje en GRPO y cómo el crédito parcial por componente no basta si la habilidad subyacente es aritmética precisa.
- Investigación sobre límites de modelos pequeños: permite analizar por qué un modelo de 0,5B no generaliza operaciones de coma flotante multi-dígito con 60 pasos de RL.
- Docencia y divulgación: ejemplo didáctico de resultado negativo honesto, con verificación anti-reward-hacking y evaluación held-out disjunta.
- Punto de partida para ablaciones: el autor sugiere continuar con rollouts integrados con calculadora, un modelo base mayor o un currículo aritmético previo al estimador; este checkpoint sirve como baseline de comparación.
- Auditoría de metodología de evaluación: el `eval_results.json` y el diseño del verificador (que recalcula referencias y no almacena respuestas) son material reutilizable para diseñar evaluaciones robustas.

## Benchmarks y rendimiento

Los únicos datos publicados son las recompensas del entorno de RL, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Intento 1 | Intento 2 | Base |
|---|---|---|---|
| Recompensa de entrenamiento | plana en 0,05 (suelo de formato) | estable, loss 0,17 | no aplica |
| `frac_reward_zero_std` | 1 en todos los pasos | no disponible | no aplica |
| Recompensa held-out (tarea primaria) | 0,0039 | 0,013 | 0,013 |
| Tarea de transferencia de distancia | no disponible | 0,0 | no disponible |
| Baseline de respuesta constante | 0,0 | 0,0 | no aplica |
| Tasa de parseo | 1,0 | no disponible | no disponible |
| Respuestas únicas por evaluación | 20 | 20–38 | no disponible |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1 GB para los pesos (494 M de parámetros), más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,5 GB de pesos; en 4 bits, en torno a 0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también CPU para pruebas puntuales.
- Cabe holgadamente en GPU consumer e incluso en iGPU con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF en el repo), vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GRPO first-step) | 494 M | no disponible | Sin lift sobre el base en la tarea objetivo (0,013 vs 0,013) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (según el modelo base, no confirmado en esta ficha) | Base de referencia; mismo rendimiento en la tarea evaluada | apache-2.0 | Hugging Face |
| Sasikanth/qwen2.5-0.5b-first-step-sft | 494 M | no disponible | Según el autor, produjo una pequeña mejora (lift) en la tarea | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con otros modelos de 0,5B de la misma categoría.

## Limitaciones y advertencias

- No ha demostrado aprendizaje de la tarea objetivo: la recompensa held-out es estadísticamente indistinguible del modelo base.
- El autor lo describe explícitamente como un resultado negativo; no debe presentarse como un modelo mejorado.
- La habilidad requerida (aritmética de coma flotante precisa con √ᾱ y operaciones multi-dígito) está fuera del alcance de un modelo de 0,5B sin calculadora en 60 pasos de RL.
- Riesgo de alucinación en cálculos numéricos: el modelo puede producir respuestas con formato correcto pero valores incorrectos (en el intento 1 aprendió el formato, no la aritmética).
- Sesgos heredados del modelo base Qwen2.5-0.5B-Instruct, no evaluados en esta ficha.
- Idiomas soportados no documentados; se asumen los del base, sin verificación.
- Longitud de contexto no documentada en la model card.
- Licencia apache-2.0 permite uso comercial, pero el modelo no está validado para producción ni para tareas numéricas críticas.
- El repo ocupa 11,9 GB pese a los 494 M de parámetros, probablemente por checkpoints intermedios; conviene revisar qué ficheros se descargan.
- No se han publicado benchmarks estándar ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-grpo
- Resultados de evaluación: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-grpo/blob/main/eval_results.json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Entorno de RL (Harbor): https://huggingface.co/datasets/Sasikanth/first-step-memorization-harbor
- Follow-up SFT: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-sft
- Paper: https://arxiv.org/abs/2509.25705
- Página del paper en HF: https://huggingface.co/papers/2509.25705
