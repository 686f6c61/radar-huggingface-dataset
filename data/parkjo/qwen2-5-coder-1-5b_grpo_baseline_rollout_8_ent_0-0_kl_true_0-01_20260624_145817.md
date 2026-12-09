# parkjo/Qwen2.5-Coder-1.5B_grpo_baseline_rollout_8_ent_0.0_kl_True_0.01_20260624_145817

## Resumen

Este repositorio contiene checkpoints intermedios de un entrenamiento de aprendizaje por refuerzo (RL) sobre el modelo base Qwen2.5-Coder-1.5B, desarrollado por el usuario parkjo. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de investigación: los pesos resultantes de un run de GRPO (Group Relative Policy Optimization) ejecutado con la librería verl sobre el dominio de código. El nombre del repositorio codifica la configuración experimental: 8 rollouts por prompt, coeficiente de entropía 0.0, KL activado con coeficiente 0.01, y una marca temporal de junio de 2026.

El interés de este artefacto es doble. Por un lado, preserva 14 checkpoints intermedios (pasos 50 a 700) del actor en formato FSDP, lo que permite estudiar la evolución del entrenamiento y comparar estados intermedios. Por otro, sirve como línea base (baseline) de referencia para experimentos de RL aplicados a generación de código. No incluye estado del optimizador ni métricas de evaluación publicadas.

Al no ser un modelo listo para producción, no dispone de model card convencional, licencia declarada ni idiomas especificados más allá de los heredados del modelo base. Para utilizarlo es necesario fusionar los checkpoints con la herramienta de merge de verl y obtener un modelo en formato Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.500 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B soporta hasta 32.768 tokens, dato no confirmado en este repositorio) |
| Tipos de cuantizacion | no disponible (los checkpoints se guardan en fp32; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (state dict FSDP, fp32); requiere merge a formato Hugging Face |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-Coder-1.5B, un transformer decoder-only de aproximadamente 1.500 millones de parámetros. Sobre esta base se aplicó un proceso de RL con GRPO mediante la librería verl, usando paralelismo FSDP con world size 1 (una sola GPU o nodo). El dataset empleado fue prime_code, orientado al dominio de código. La configuración del run incluye 8 rollouts por prompt, coeficiente de entropía 0.0 (sin bonus de entropía) y una penalización KL activa con coeficiente 0.01 frente al modelo de referencia.

El entrenamiento generó checkpoints en los pasos 50, 100, 150, 200, 250, 300, 350, 400, 450, 500, 550, 600, 650 y 700. Cada directorio `global_step_N/` contiene el state dict completo del actor en fp32, el estado del scheduler de learning rate y del RNG, la configuración y el tokenizador en formato Hugging Face, y el estado del dataloader. No se guardó el estado del optimizador, lo que impide reanudar el entrenamiento desde estos checkpoints. Tampoco se documentan la composición exacta del dataset, el número total de tokens de entrenamiento ni si hubo fases previas de SFT o DPO.

## Capacidades

- Generación de texto y código: hereda las capacidades del modelo base Qwen2.5-Coder-1.5B, orientado a tareas de programación.
- Razonamiento sobre código: el ajuste con GRPO busca mejorar la calidad de las soluciones generadas mediante recompensas, aunque no se publican evaluaciones que lo confirmen.
- Relleno de código (fill-in-the-middle) y completado: capacidades típicas del modelo base, no verificadas en este artefacto.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; dependen del modelo base.
- Modo thinking, visión o audio: no disponibles; el modelo base es solo texto.

## Casos de uso

- Investigación en RL para código: sirve como línea base reproducible para comparar variantes de GRPO (distintos coeficientes de entropía, KL o número de rollouts) sobre el mismo modelo base.
- Estudio de la evolución del entrenamiento: los 14 checkpoints permiten analizar cómo cambia la distribución de salidas y la calidad del código a lo largo de los pasos, sin necesidad de reentrenar.
- Reproducción de experimentos: la configuración codificada en el nombre del repositorio facilita replicar el run con verl y verificar resultados.
- Ajuste fino posterior: tras fusionar un checkpoint con el model merger de verl, puede usarse como punto de partida para SFT o para otra ronda de RL.
- Evaluación comparativa de checkpoints: permite medir en qué paso se alcanza el mejor rendimiento en benchmarks de código como HumanEval o MBPP, si se ejecutan evaluaciones propias.
- Docencia y formación: útil para ilustrar un pipeline completo de RL con verl, desde los checkpoints FSDP hasta la conversión a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.500 millones de parámetros, en fp16 requiere aproximadamente 3 GB de VRAM; en fp32, unos 6 GB. Los checkpoints publicados están en fp32, por lo que la inferencia directa sin conversión consume más memoria.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para el merge de checkpoints FSDP se recomienda una GPU con 16 GB o más.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: tras el merge a formato Hugging Face, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama. El merge debe realizarse con `python -m verl.model_merger merge --backend fsdp`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| parkjo/Qwen2.5-Coder-1.5B_grpo_baseline | 1.5B | no disponible | no disponible | Checkpoints FSDP | Artefacto de investigación, requiere merge |
| Qwen/Qwen2.5-Coder-1.5B | 1.5B | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 (segun documentacion del modelo base) | Pesos Hugging Face listos para uso | Modelo base oficial, sin RL |
| Qwen/Qwen2.5-Coder-7B | 7B | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 (segun documentacion del modelo base) | Pesos Hugging Face listos para uso | Mayor capacidad, mas requisitos de hardware |

La comparación con el modelo base es la más relevante: este repositorio no aporta un modelo nuevo, sino un estado intermedio de ajuste por RL sobre Qwen2.5-Coder-1.5B. Frente a alternativas de código de tamaño similar (CodeLlama-7B, StarCoder2-3B), la diferencia principal es que aquí no hay garantías de calidad ni licencia declarada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. Es un riesgo legal relevante para producción.
- Checkpoints sin merge: los pesos están en formato FSDP y requieren un paso de conversión con verl antes de poder usarse con frameworks estándar.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde estos checkpoints.
- Sin evaluaciones publicadas: no hay benchmarks que respalden una mejora frente al modelo base; el ajuste con GRPO podría no haber producido ganancias medibles.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en este artefacto.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset prime_code, cuya composición no se detalla.
- Idiomas no especificados: se desconoce si el ajuste RL degradó capacidades multilingües del modelo base.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.
- Fecha de creación futura (2026): conviene verificar la integridad y procedencia de los artefactos antes de confiar en ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/parkjo/Qwen2.5-Coder-1.5B_grpo_baseline_rollout_8_ent_0.0_kl_True_0.01_20260624_145817
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Librería verl (repositorio oficial): https://github.com/volcengine/verl
