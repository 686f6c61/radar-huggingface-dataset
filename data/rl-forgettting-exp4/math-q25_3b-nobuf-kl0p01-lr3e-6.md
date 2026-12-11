# RL-Forgettting-Exp4/math-q25_3b-nobuf-kl0p01-lr3e-6

## Resumen

El modelo `math-q25_3b-nobuf-kl0p01-lr3e-6` es un checkpoint de investigación publicado por el grupo RL-Forgettting-Exp4 dentro de un barrido de tasas de aprendizaje sobre olvido catastrófico en aprendizaje por refuerzo. Se trata de un ajuste fino mediante GRPO (implementado con la librería verl) sobre el modelo base Qwen2.5-3B, entrenado exclusivamente con el split de entrenamiento completo del dataset Polaris-Dataset-53K, orientado a tareas de razonamiento matemático.

El objetivo del experimento no es producir un modelo de propósito general, sino estudiar la dinámica de aprendizaje y olvido durante el entrenamiento con RL: el autor publica checkpoints cada 200 pasos (hasta 4000 pasos totales) junto con evaluaciones held-out de pass@k. La receta usa KL con coeficiente 0.01, sin normalización de ventaja, sin replay buffer y con tasa de aprendizaje constante de 3e-6.

Arquitectónicamente hereda la estructura transformer decoder-only de Qwen2.5-3B (3.090 millones de parámetros, contexto nativo de 32.768 tokens). El repositorio ocupa 135,9 GB porque contiene múltiples checkpoints independientes en bf16 safetensors, no un único modelo. Es relevante para investigadores que estudien estabilidad de RL, olvido de capacidades y la relación entre pasos de entrenamiento y rendimiento en tareas matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B) |
| Parametros totales | 3.090 millones (modelo base Qwen2.5-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (nativo del base Qwen2.5-3B); entrenamiento con prompt ≤ 1024 y respuesta ≤ 3072 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible (el base Qwen2.5-3B soporta multilingüe, pero la model card no lo detalla) |
| Licencia | other, `qwen-research` (enlazada a la licencia de Qwen2.5-3B) |
| Formato de pesos | safetensors (bf16), un subdirectorio `global_step_N/` por checkpoint |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B (revisión `3aab1f1954e9cc14eb9509a215f9e5ca08227a9b`), un transformer decoder-only denso con atención de múltiples cabezas y contexto nativo de 32.768 tokens. El ajuste se realiza con GRPO mediante verl, sin normalización de la desviación estándar de ventajas y sin replay buffer, con pérdida KL (`low_var_kl`, coeficiente 0.01) pero sin término KL en la recompensa. La tasa de aprendizaje del actor es constante a 3e-6, con weight decay 0.01, batch de 64 prompts × 8 rollouts por paso y mini-batch PPO de 64.

Los datos de entrenamiento son los 52.309 prompts del split de entrenamiento de Polaris-Dataset-53K (revisión `296f8e34132e63f4a1d70e0dcc8bddebb43f03e4`), con 800 prompts reservados para validación nativa. El entrenamiento original cubrió 2000 pasos y se extendió hasta 4000 pasos reanudando desde una copia verificada del estado completo del paso 2000 (modelo, optimizador, RNG y dataloader), manteniendo la misma receta y tasa de aprendizaje. Se ejecutó sobre 4 × H100 80 GB con semilla 1. Los checkpoints con solo shards FSDP se fusionaron con el merger de verl; el resto se subió tal cual.

## Capacidades

- Generación de texto y razonamiento matemático: el ajuste GRPO está orientado a resolver problemas matemáticos con respuesta en formato boxed.
- Razonamiento de cadena larga: entrenado con respuestas de hasta 3072 tokens, lo que permite trazas de razonamiento extensas.
- Evaluación de tipo pass@k: el modelo está pensado para ser muestreado múltiples veces (temperatura 0.6, top-p 0.95) y agregar resultados.
- No hay evidencia en la información disponible de soporte de tool calling, function calling ni comportamiento agéntico.
- No hay evidencia de capacidades de visión, audio ni modo thinking explícito.
- Capacidades multilingües: no documentadas en la model card; dependen del base Qwen2.5-3B.

## Casos de uso

- Investigación sobre olvido catastrófico en RL: comparar los checkpoints de 200 en 200 pasos permite medir cómo evoluciona pass@1 frente a pass@64 y detectar degradación de diversidad de soluciones con el entrenamiento.
- Reproducción de experimentos de GRPO: la receta completa (KL, LR, batch, longitudes, semilla) y los datos de rollout publicados permiten replicar el barrido de tasas de aprendizaje.
- Estudio de la relación entre pasos de entrenamiento y rendimiento matemático: la tabla de evaluación held-out con 600 preguntas y 160 muestras por pregunta sirve como referencia para calibrar curvas de aprendizaje.
- Análisis de estabilidad de reanudación de entrenamiento: la extensión desde el paso 2000 con estado completo permite validar que la reanudación no introduce discontinuidades en la curva de pass@k.
- Evaluación de estrategias de muestreo en tareas matemáticas: con contexto de 32.768 tokens y respuestas de hasta 3072 tokens se pueden estudiar configuraciones de temperatura y top-p sobre problemas de Polaris.
- Docencia y experimentación con modelos pequeños: al ser un modelo de 3B parámetros, sirve para probar pipelines de RL en hardware limitado (4 × H100 para entrenamiento, una sola GPU para inferencia).

## Benchmarks y rendimiento

Evaluación held-out sobre 600 preguntas de Polaris, 160 muestras por pregunta (temperatura 0.6, top-p 0.95, hasta 3072 tokens nuevos), con el scorer nativo de respuesta boxed y estimador insesgado de pass@k. El paso 0 corresponde al modelo base.

| Paso | Origen | pass@1 | pass@8 | pass@64 | pass@128 |
|---:|---|---:|---:|---:|---:|
| 0 | base | 0.1551 | 0.3940 | 0.6434 | 0.7070 |
| 200 | original | 0.1837 | 0.4174 | 0.6406 | 0.6977 |
| 400 | original | 0.2018 | 0.4236 | 0.6298 | 0.6844 |
| 600 | original | 0.2008 | 0.4152 | 0.6259 | 0.6798 |
| 800 | original | 0.2198 | 0.4234 | 0.6097 | 0.6637 |
| 1000 | original | 0.2104 | 0.4017 | 0.5989 | 0.6593 |
| 1200 | original | 0.2077 | 0.3958 | 0.5921 | 0.6439 |
| 1400 | original | 0.2019 | 0.3779 | 0.5550 | 0.6076 |
| 1600 | original | 0.2012 | 0.3831 | 0.5682 | 0.6211 |
| 1800 | original | 0.1967 | 0.3595 | 0.5470 | 0.6039 |
| 2000 | original | 0.1966 | 0.3681 | 0.5604 | 0.6307 |
| 2200 | resumed | 0.2007 | 0.3669 | 0.5447 | 0.6029 |
| 2400 | resumed | 0.2043 | 0.3861 | 0.5492 | 0.5999 |
| 2600 | resumed | 0.2046 | 0.3913 | 0.5798 | 0.6379 |
| 2800 | resumed | 0.2095 | 0.3812 | 0.5637 | 0.6274 |
| 3000 | resumed | 0.1949 | 0.3698 | 0.5578 | 0.6258 |
| 3200 | resumed | 0.2086 | 0.3650 | 0.5282 | 0.5878 |
| 3400 | resumed | 0.2131 | 0.3731 | 0.5358 | 0.5902 |
| 3600 | resumed | 0.2026 | 0.3683 | 0.5338 | 0.5876 |
| 3800 | resumed | 0.2116 | 0.3762 | 0.5397 | 0.5912 |
| 4000 | resumed | 0.1947 | 0.3674 | 0.5474 | 0.6090 |

Observaciones: pass@1 mejora desde 0.1551 en el base hasta un máximo de 0.2198 en el paso 800, mientras que pass@64 y pass@128 caen de forma sostenida (de 0.6434 y 0.7070 a 0.5474 y 0.6090 en el paso 4000). El patrón es coherente con una pérdida de diversidad de soluciones a medida que avanza el RL. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 6,2 GB de VRAM solo para pesos (3.090 M × 2 bytes), más overhead de activaciones y KV cache.
- Cuantización no documentada oficialmente; al ser un modelo de 3B, cabría en formatos de 4 bits en GPUs consumer de 8 GB, pero no se publican pesos GGUF.
- GPU recomendadas para entrenamiento: 4 × H100 80 GB según la model card.
- GPU para inferencia: una sola RTX 4090 (24 GB) o A100 40 GB es suficiente en bf16; también cabe en GPUs de 8-12 GB con cuantización, aunque no se ofrecen pesos cuantizados.
- Despliegue: compatible con transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder="global_step_N"`), y por herencia de Qwen2.5-3B con vLLM, TGI y llama.cpp (previa conversión a GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| math-q25_3b-nobuf-kl0p01-lr3e-6 | 3,09 B | 32.768 | qwen-research | Hugging Face (checkpoints por paso) | Ajuste GRPO de investigación sobre Polaris |
| Qwen2.5-3B (base) | 3,09 B | 32.768 | qwen-research | Hugging Face | Modelo base sin ajuste RL; pass@1 0.1551 en Polaris |
| Qwen2.5-Math-1.5B | 1,5 B | 32.768 (no confirmado) | qwen-research | Hugging Face | Especializado en matemáticas; sin datos comparables en la información disponible |
| Qwen2.5-7B | 7,6 B | 32.768 | qwen-research | Hugging Face | Misma familia, mayor tamaño; sin datos comparables en la información disponible |

No hay datos de benchmarks cruzados con otros modelos en la información disponible; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso general; su dominio es el razonamiento matemático sobre el dataset Polaris.
- Pérdida de diversidad: pass@64 y pass@128 caen de forma monotónica con los pasos de entrenamiento, lo que sugiere menor variedad de soluciones correctas en muestreos múltiples.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo puede generar trazas de razonamiento plausibles con respuestas incorrectas.
- Sesgos: no documentados; hereda los del base Qwen2.5-3B, no analizados en la model card.
- Idiomas: no documentados; el ajuste se realiza sobre un dataset matemático presumiblemente en inglés.
- Licencia `qwen-research`: restricciones de uso comercial según la licencia de Qwen2.5-3B; revisar antes de cualquier despliegue productivo.
- Tamaño del repositorio: 135,9 GB por contener múltiples checkpoints; descargar solo el subdirectorio `global_step_N` deseado.
- Sin soporte documentado de tool calling, agentes ni multimodalidad.
- Los checkpoints se subieron en bf16 sin cuantización oficial; no hay pesos GGUF ni versiones optimizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RL-Forgettting-Exp4/math-q25_3b-nobuf-kl0p01-lr3e-6
- Dataset de resultados y evaluaciones: https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109
- Rollouts de entrenamiento (run original 0-2000): https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109/tree/main/math-noreplay-lr3e6
- Rollouts de entrenamiento (extensión): https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109/tree/main/math-noreplay-lr3e6-ext4k
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Dataset Polaris-Dataset-53K: https://huggingface.co/datasets/POLARIS-Project/Polaris-Dataset-53K
- Librería verl: https://github.com/volcengine/verl
