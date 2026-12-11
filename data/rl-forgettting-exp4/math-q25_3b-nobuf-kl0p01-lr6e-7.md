# RL-Forgettting-Exp4/math-q25_3b-nobuf-kl0p01-lr6e-7

## Resumen

Este repositorio contiene los checkpoints de un experimento de aprendizaje por refuerzo (RL) sobre el modelo base Qwen2.5-3B, desarrollado por el grupo RL-Forgettting-Exp4. Se trata de un ajuste con GRPO (Group Relative Policy Optimization) mediante la librería verl sobre el conjunto de datos matemático Polaris-Dataset-53K, con el objetivo de estudiar el fenómeno del olvido catastrófico durante el entrenamiento con RL. El experimento forma parte de un barrido de tasas de aprendizaje (LR sweep) y este repositorio concreto corresponde a la configuración sin replay buffer, con coeficiente KL de 0,01 y tasa de aprendizaje de 6e-7.

El modelo es un transformer decoder-only de 3.000 millones de parámetros, heredado íntegramente de Qwen2.5-3B, y no introduce cambios arquitectónicos: la intervención se limita al post-entrenamiento con RL para mejorar el razonamiento matemático. El repositorio incluye diez checkpoints independientes (pasos 200 a 2000, cada 200 pasos), cada uno de ellos un modelo completo en formato Hugging Face con pesos bf16 safetensors, configuración y tokenizador.

Su relevancia es fundamentalmente de investigación: proporciona una traza completa de cómo evoluciona el rendimiento matemático (pass@1, pass@8, pass@64, pass@128) a lo largo del entrenamiento, lo que permite analizar la relación entre la mejora en la tarea objetivo y la posible degradación de capacidades previas. No está pensado como un modelo de producción, sino como material reproducible para estudiar dinámicas de RL y olvido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B) |
| Parametros totales | 3.000 millones (aproximado, segun el modelo base Qwen2.5-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (bf16), con config y tokenizer por checkpoint |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-3B, un transformer decoder-only denso de aproximadamente 3.000 millones de parámetros. No se modifica la estructura: el entrenamiento consiste en un ajuste por RL sobre los pesos preentrenados. El algoritmo empleado es GRPO implementado con verl, sin normalización de la desviación estándar de las ventajas y sin replay buffer. Se aplica una pérdida KL con coeficiente 0,01 y variante `low_var_kl`, sin término KL en la recompensa.

Los datos de entrenamiento son el split completo de entrenamiento del Polaris-Dataset-53K (52.309 prompts), con 800 prompts reservados para validación nativa. La tasa de aprendizaje del actor es constante de 6e-7, sin warmup ni decaimiento, con weight decay de 0,01. El lote es de 64 prompts con 8 rollouts por paso y mini-lote PPO de 64. Las longitudes máximas son 1024 tokens de prompt y 3072 de respuesta, con temperatura de rollout de 1,0. El entrenamiento se ejecutó durante 2000 pasos (checkpoint cada 200) con semilla 1 sobre 4 GPUs H100 de 80 GB. Los checkpoints que solo existían como shards FSDP se fusionaron con el merger de verl.

## Capacidades

- Generación de texto y razonamiento matemático: el ajuste con GRPO sobre Polaris busca mejorar la resolución de problemas matemáticos con respuesta en caja (boxed-answer).
- Razonamiento multi-paso: el formato de entrenamiento con respuestas largas (hasta 3072 tokens) favorece cadenas de razonamiento extendidas.
- Evaluación de pass@k: el repositorio documenta pass@1, pass@8, pass@64 y pass@128, lo que refleja capacidad de muestreo diverso.
- Herencia de capacidades del modelo base: al no haber cambios arquitectónicos, conserva las capacidades generales de Qwen2.5-3B, aunque el experimento se centra en medir su posible degradación (olvido).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el modelo es solo texto.

## Casos de uso

- Investigación sobre olvido catastrófico en RL: el repositorio ofrece diez checkpoints intermedios con métricas de pass@k en cada uno, lo que permite trazar curvas de aprendizaje y de degradación y comparar configuraciones del barrido de LR.
- Reproducción de experimentos de GRPO con verl: la configuración completa (hiperparámetros, dataset, semilla, hardware) está documentada, lo que facilita replicar el pipeline en entornos con GPUs H100.
- Estudio de la influencia del coeficiente KL: al fijarse KL en 0,01 y compararse con otras ejecuciones del barrido, sirve para analizar el equilibrio entre exploración y anclaje al modelo base.
- Análisis de la relación entre pass@1 y pass@k: los datos muestran mejoras en pass@1 y pass@8 pero ligeros descensos en pass@64 y pass@128, un caso útil para estudiar cómo el RL estrecha la distribución de salidas.
- Evaluación de la estabilidad del entrenamiento sin replay buffer: la traza de 2000 pasos permite medir la varianza del rendimiento y detectar mesetas o retrocesos.
- Base para experimentos de destilación o merging: los checkpoints en formato HF pueden usarse como punto de partida para otros ajustes o para técnicas de fusión de modelos en investigación.

## Benchmarks y rendimiento

Evaluación sobre 600 preguntas reservadas de Polaris, con 160 muestras por pregunta (temperatura 0,6, top-p 0,95, hasta 3072 tokens nuevos), empleando el scorer nativo de boxed-answer y el estimador insesgado de pass@k. El paso 0 corresponde al modelo base.

| Paso | Origen | pass@1 | pass@8 | pass@64 | pass@128 |
|---:|---|---:|---:|---:|---:|
| 0 | modelo base | 0,1551 | 0,3940 | 0,6434 | 0,7070 |
| 200 | esta ejecución | 0,1780 | 0,4102 | 0,6414 | 0,6993 |
| 400 | esta ejecución | 0,1825 | 0,4146 | 0,6392 | 0,6999 |
| 600 | esta ejecución | 0,1895 | 0,4183 | 0,6378 | 0,6917 |
| 800 | esta ejecución | 0,1914 | 0,4234 | 0,6514 | 0,7109 |
| 1000 | esta ejecución | 0,1956 | 0,4242 | 0,6438 | 0,7002 |
| 1200 | esta ejecución | 0,1934 | 0,4179 | 0,6362 | 0,6898 |
| 1400 | esta ejecución | 0,1989 | 0,4220 | 0,6357 | 0,6916 |
| 1600 | esta ejecución | 0,1991 | 0,4229 | 0,6352 | 0,6924 |
| 1800 | esta ejecución | 0,2041 | 0,4270 | 0,6442 | 0,6973 |
| 2000 | esta ejecución | 0,2015 | 0,4237 | 0,6377 | 0,6968 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 6 GB de pesos más overhead de activaciones y caché KV; con cuantización a 8 bits rondaría 3-4 GB y a 4 bits unos 2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó con 4 × H100 80 GB; para inferencia basta una GPU con al menos 8-10 GB de VRAM en bf16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 en bf16 o cuantizado.
- Opciones de despliegue: transformers (cargando el subfolder del checkpoint), llama.cpp u Ollama si se convierten los pesos a GGUF, y vLLM o TGI para servir en bf16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (math-q25_3b-nobuf-kl0p01-lr6e-7) | ~3B | no disponible | RL matemático con GRPO sobre Polaris | qwen-research | Hugging Face, 10 checkpoints |
| Qwen2.5-3B (base) | ~3B | 32.768 (según modelo base) | Modelo general preentrenado | qwen-research | Hugging Face |
| Qwen2.5-Math-1.5B/7B | 1,5B / 7B | 4.096 (según variante) | Especializado en matemáticas | qwen-research | Hugging Face |

La comparación directa con otros modelos ajustados con GRPO sobre Polaris no está disponible en la información proporcionada. El modelo base Qwen2.5-3B es la referencia natural, y los datos de pass@k del paso 0 permiten comparar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al heredar el modelo base, puede arrastrar los sesgos de Qwen2.5-3B.
- Riesgo de alucinación: presente, como en cualquier modelo de 3B; el ajuste en matemáticas no elimina las alucinaciones fuera del dominio.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni la longitud de contexto efectiva tras el ajuste; el entrenamiento usó prompts de hasta 1024 tokens.
- Restricciones de licencia: licencia qwen-research, que restringe el uso comercial; es necesario revisar los términos del modelo base Qwen2.5-3B.
- Caveat para producción: es un artefacto de investigación con 0 descargas y 0 likes; los checkpoints intermedios pueden tener calidad variable y no se garantiza su estabilidad.
- El repositorio ocupa 68 GB e incluye diez checkpoints completos, lo que puede dificultar su descarga y almacenamiento.
- Los resultados muestran una mejora modesta en pass@1 (de 0,1551 a 0,2015) y un ligero descenso en pass@64 y pass@128 en varios pasos, lo que sugiere una posible pérdida de diversidad en las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RL-Forgettting-Exp4/math-q25_3b-nobuf-kl0p01-lr6e-7
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Dataset Polaris-Dataset-53K: https://huggingface.co/datasets/POLARIS-Project/Polaris-Dataset-53K
- Dataset de resultados y evaluaciones: https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109
- Evaluaciones (última instantánea): https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109/tree/main/evaluations
- Rollouts y métricas de entrenamiento: https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109/tree/main/math-noreplay-lr6e7
