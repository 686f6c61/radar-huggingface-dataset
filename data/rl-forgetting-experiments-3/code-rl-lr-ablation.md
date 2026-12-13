# RL-Forgetting-Experiments-3/code-rl-lr-ablation

## Resumen

`code-rl-lr-ablation` es un repositorio de artefactos de investigación publicado por el colectivo `RL-Forgetting-Experiments-3` en Hugging Face. No es un modelo entrenado para uso general, sino una ablación sistemática sobre la tasa de aprendizaje del actor en un pipeline de aprendizaje por refuerzo (GRPO) aplicado a generación de código sobre el conjunto MBPP. El objetivo declarado es localizar el punto de la escala de learning rates por debajo del valor por defecto (1e-6) en el que el entrenamiento deja de ser estable, y determinar si un búfer de repetición de experiencias (SFT-replay con `hard_cooldown`) desplaza ese punto.

El repositorio contiene, por cada celda de la ablación, directorios de modelo completos en formato Hugging Face (`global_step_<N>`, con cadencia de 30 pasos más el checkpoint final), junto con logs del entrenador y rollouts muestreados. Los modelos base son `Qwen/Qwen2.5-3B` en las celdas de la escala publicada aquí, y los runs de referencia con lr=1e-6 viven en repositorios separados del mismo autor.

Es relevante ahora porque documenta empíricamente el fenómeno de olvido catastrófico durante RL sobre código y ofrece checkpoints intermedios que permiten reproducir la curva de degradación. Su valor es metodológico y de reproducibilidad, no de despliegue: no hay model card con idiomas, benchmarks de capacidades generales ni instrucciones de uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `Qwen/Qwen2.5-3B`); pipeline de RL con GRPO |
| Parametros totales | 3B (heredados del modelo base; no se especifica en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-3B; no declarada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (directorios completos de modelo Hugging Face) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen2.5-3B`, un transformer decoder-only de 3B parámetros. Sobre él se aplica GRPO (Group Relative Policy Optimization) con 8 rollouts por prompt, batch de 64 y longitud de respuesta de 3072 tokens. La recompensa es binaria y se obtiene ejecutando el programa generado contra los asserts de la tarea, lo que convierte el entrenamiento en un bucle de RL con verificación por ejecución.

Los datos son 320 problemas de MBPP, seleccionados de forma que queden fuera tanto de MBPP+ (378 problemas) como del split de test canónico de MBPP (276), preservando ambos conjuntos para evaluación. La ablación cubre tres learning rates del actor por debajo del valor por defecto de 1e-6 (6e-6, 3e-6 y 6e-7), cada uno ejecutado dos veces: sin repetición y con un búfer de SFT-replay que reproduce 128 rollouts pasados por paso con peso lambda=0.1, muestreados mediante la estrategia `hard_cooldown`. Todo lo demás permanece idéntico a los runs de referencia con lr=1e-6.

La innovación técnica destacable no es arquitectónica sino experimental: la publicación de checkpoints intermedios cada 30 pasos (rango 30-800 en la celda con replay, 330-800 en la celda sin búfer) permite trazar la curva de olvido catastrófico paso a paso y comparar ambas ramas en el mismo eje temporal.

## Capacidades

- Generación de código Python para resolución de problemas tipo MBPP, verificable por ejecución contra tests.
- Razonamiento multi-paso dentro de una respuesta de hasta 3072 tokens.
- Entrenamiento con recompensa verificable (RLVR) mediante ejecución de programas.
- Checkpoints intermedios para análisis de dinámica de entrenamiento y olvido catastrófico.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documentan capacidades multilingües, de visión ni de audio.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación sobre olvido catastrófico en RL: los checkpoints cada 30 pasos permiten medir la degradación de capacidades fuera de distribución a lo largo del entrenamiento y ajustar la tasa de aprendizaje en consecuencia.
- Reproducción de ablaciones de learning rate: las celdas publicadas (6e-7 con y sin replay) sirven como referencia directa para comparar con nuevos experimentos bajo idéntico protocolo.
- Estudio de búferes de repetición de experiencias: la comparación entre la rama `hardcd_lam0p1` y `nobuf` a la misma tasa permite aislar el efecto del replay sobre la estabilidad.
- Evaluación de robustez de evaluadores de código: el uso del conjunto completo de tests de MBPP+ (~108 tests por problema) frente a los 3 asserts originales de MBPP permite estudiar cómo cambia la señal de recompensa y la métrica reportada.
- Selección de hiperparámetros para pipelines GRPO en código: los resultados de la escala (1e-5 inestable, 1e-4 y 1e-3 letales según la model card) informan la elección de rangos seguros en entrenamientos propios.
- Análisis de rollouts: los directorios `rollouts/` permiten inspeccionar cualitativamente qué tipos de soluciones genera el modelo en cada fase y detectar modos de fallo.
- Base para experimentos de destilación o continued pretraining: los checkpoints intermedios pueden servir como puntos de partida controlados en estudios de recuperación de capacidad.

## Benchmarks y rendimiento

La model card describe el protocolo de evaluación (MBPP+, 378 problemas, n=160 muestras, temperatura 0.6, top_p 0.95, pass@k no sesgado, suite completa de tests de MBPP+), pero no incluye una tabla con resultados numéricos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para un modelo de 3B parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones para el tamaño del modelo base, no verificadas en la model card).
- GPU recomendadas para entrenamiento GRPO con batch 64 y respuestas de 3072 tokens: A100 80 GB o H100; el pipeline completo con 8 rollouts por prompt es intensivo en memoria y cómputo.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) para inferencia del modelo de 3B en cuantización; el entrenamiento GRPO completo no es viable en estas tarjetas con la configuración descrita.
- Opciones de despliegue: transformers (carga directa con `subfolder` apuntando al checkpoint), vLLM y TGI para serving del modelo base o de un checkpoint concreto; llama.cpp y Ollama requerirían conversión a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 814 GB, lo que implica almacenamiento considerable si se descargan todos los checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `code-rl-lr-ablation` (este) | 3B | No disponible | Ablación GRPO sobre MBPP con checkpoints intermedios | Apache 2.0 | Hugging Face, 814 GB |
| `RL-Forgetting-Experiments-3/code-q3_1p7b-nobuf` | 1,7B (según nombre) | No disponible | Run de referencia lr=1e-6 sin búfer | No disponible | Hugging Face, repo del mismo autor |
| `RL-Forgetting-Experiments-3/code-q25_3b-*` | 3B | No disponible | Runs de referencia lr=1e-6 sobre Qwen2.5-3B | No disponible | Hugging Face, repos del mismo autor |
| `Qwen/Qwen2.5-3B` | 3B | 32 768 tokens (modelo base) | Modelo preentrenado generalista | Apache 2.0 | Hugging Face |

La comparación con modelos de propósito general no es directa: este repositorio contiene artefactos de investigación derivados de Qwen2.5-3B, no un modelo con model card de capacidades. Los runs de referencia del mismo autor son las alternativas naturales para comparar el efecto de la tasa de aprendizaje y del búfer de replay.

## Limitaciones y advertencias

- No es un modelo listo para producción: carece de model card de uso, evaluación de capacidades generales y documentación de idiomas.
- Riesgo alto de olvido catastrófico por diseño del experimento; los checkpoints intermedios pueden haber degradado capacidades del modelo base fuera de la tarea de código.
- Entrenado únicamente sobre 320 problemas de MBPP; el sobreajuste a ese dominio es esperable y no se documenta mitigación.
- Riesgo de alucinación en código no verificado por ejecución: la recompensa binaria por tests no garantiza corrección general.
- La evaluación reportada en la model card usa MBPP+, un conjunto del que el modelo fue explícitamente excluido en entrenamiento, pero no se ofrecen cifras en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el estado de los checkpoints (artefactos de ablación) desaconseja su uso fuera de investigación.
- Tamaño del repositorio de 814 GB: la descarga completa es costosa en almacenamiento y ancho de banda.
- No se documentan sesgos conocidos ni limitaciones idiomáticas; los idiomas soportados figuran como no disponibles.
- La model card advierte que 1e-5 es inestable y 1e-4 / 1e-3 letales; no se detalla la métrica exacta de fallo ni los umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/RL-Forgetting-Experiments-3/code-rl-lr-ablation
- Run de referencia sin búfer (lr=1e-6): https://huggingface.co/RL-Forgetting-Experiments-3/code-q3_1p7b-nobuf
- Run de referencia con replay (lr=1e-6): https://huggingface.co/RL-Forgetting-Experiments-3/code-q3_1p7b-replay-lam0p1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset MBPP+: https://huggingface.co/datasets/evalplus/mbppplus
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Paper de EvalPlus (MBPP+): https://arxiv.org/abs/2305.01210
