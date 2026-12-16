# noMushroom/samrpo-table6_adaptive-grpo_s45

## Resumen

samrpo-table6_adaptive-grpo_s45 es un checkpoint experimental de investigacion publicado por el usuario noMushroom en Hugging Face. Se trata de un ajuste fino del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (7.615.616.512 parametros) mediante aprendizaje por refuerzo con el algoritmo GRPO, dentro de una familia de experimentos denominada SA-MRPO (multi-reward reinforcement learning) orientada a tareas de razonamiento matematico.

El modelo se entrena con una recompensa adaptativa de razonamiento que combina una senal de correccion con una recompensa cuadratica de longitud, acotada entre 1024 y 2048 tokens (L_min, L_max). El objetivo del experimento es estudiar como penalizar o incentivar la longitud de las cadenas de razonamiento afecta a la precision en problemas matematicos.

Es relevante para investigadores en RL para LLM, no para despliegue en produccion: se publica como artefacto reproducible de un paper o code release, con semilla 45 y 149 pasos de entrenamiento sobre DeepScaleR-Preview. Sus resultados de evaluacion son modestos (33,68 % de media en cuatro benchmarks de matematicas) y su proposito principal es la comparacion metodologica entre variantes de GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, destilado de DeepSeek-R1) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa un limite de respuesta de 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros, destilado a partir de DeepSeek-R1. El checkpoint hereda por tanto las caracteristicas de Qwen2: atencion con RoPE, normalizacion RMSNorm y tokenizador BPE multilingue.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de respuesta de 4096 tokens. La recompensa es adaptativa: combina correccion y una recompensa cuadratica de longitud con (L_min, L_max) = (1024, 2048) tokens. Se utilizo la recompensa escalarizada de verl, que incluye ademas una recompensa de formato y un termino KL a nivel de recompensa con coeficiente 0.001. El autor advierte explicitamente que este objetivo no es identico al de los otros metodos comparados en el estudio. La configuracion del experimento corresponde a `samrpo/configs/table6_adaptive.yaml` en el code release.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso (cadenas de razonamiento con etiquetas think, heredadas del modelo base destilado de DeepSeek-R1).
- Resolucion de problemas de competicion matematica (AIME, AMC, MATH, Minerva en la evaluacion publicada).
- Generacion de codigo y matematicas como capacidades secundarias heredadas del modelo base; no se han evaluado en esta ficha.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado a cadenas de razonamiento internas; no se documenta uso agentico.
- Modo de razonamiento extendido: si, mediante las etiquetas think del modelo base.

## Casos de uso

- Investigacion en RL para LLM: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de recompensas de longitud en GRPO, con semilla fija (45) y configuracion publicada.
- Reproduccion de experimentos: permite replicar los resultados de las Tablas 4 y 6 y las Figuras 2-3 del estudio SA-MRPO ejecutando `scripts/eval_math.py` con `--ckpt`.
- Analisis de longitud de razonamiento: util para medir como la recompensa cuadratica entre 1024 y 2048 tokens modifica la distribucion de tokens de respuesta (media de 816 tokens en la evaluacion publicada).
- Evaluacion comparativa de metodos de RL: sirve como baseline GRPO dentro de un banco de checkpoints del mismo proyecto.
- Docencia y formacion: ejemplo practico de ajuste fino con GRPO y recompensas multiples sobre un modelo de 7B.
- Experimentos de destilacion y reasoning: base para estudiar la transferencia de capacidades de razonamiento de DeepSeek-R1 a modelos de 7B.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 6.67 | 982 |
| AMC23 | 83 | 50.60 | 850 |
| MATH500 | 500 | 59.80 | 729 |
| Minerva | 272 | 17.65 | 705 |
| Media | | 33.68 | 816 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en float16/bf16 para 7.615.616.512 parametros; unos 30 GB en float32, que es el formato en que se publican los pesos.
- Cuantizacion: alrededor de 4-5 GB en 4 bits (Q4_K_M o similar) y 8-9 GB en 8 bits, estimaciones estandar para un modelo de 7B.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16; el code release usa por defecto 4 GPU (`--tp 4`).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 o cuantizado, y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados pero son compatibles con la arquitectura Qwen2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|
| samrpo-table6_adaptive-grpo_s45 | 7.615.616.512 | no disponible (respuesta limitada a 4096 tokens) | Media 33.68 % en AIME24/AMC23/MATH500/Minerva | MIT |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7.615.616.512 | no disponible en esta ficha | no disponible en esta ficha | MIT |
| Otros checkpoints SA-MRPO del mismo autor | no disponible | no disponible | no disponible | MIT |

No se dispone de datos de benchmarks del modelo base ni de los checkpoints hermanos en la informacion proporcionada, por lo que no es posible cuantificar la ganancia o perdida respecto al punto de partida.

## Limitaciones y advertencias

- Precision baja en benchmarks de competicion: 6,67 % en AIME24 y 17,65 % en Minerva, lo que lo hace inadecuado para uso en produccion en tareas matematicas exigentes.
- Es un checkpoint de investigacion con 39 descargas y 0 likes; no ha pasado por validacion externa ni por pruebas de seguridad.
- El objetivo de entrenamiento no es identico al de los metodos comparados (recompensa escalarizada de verl con recompensa de formato y termino KL de 0.001), lo que limita las comparaciones directas.
- La recompensa de longitud acota el razonamiento entre 1024 y 2048 tokens, lo que puede truncar cadenas de razonamiento necesarias en problemas complejos.
- Riesgo de alucinacion y de razonamiento incorrecto heredado del modelo base destilado; no se han publicado evaluaciones de sesgos.
- Idiomas soportados no documentados; la evaluacion es exclusivamente en ingles y matematicas.
- Licencia MIT heredada del modelo base, permisiva para uso comercial, pero sin garantias de calidad para produccion.
- Los pesos se publican en float32, lo que duplica el espacio en disco (30,5 GB de repositorio) respecto a bf16.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-grpo_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
