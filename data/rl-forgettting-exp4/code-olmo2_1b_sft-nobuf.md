# RL-Forgettting-Exp4/code-olmo2_1b_sft-nobuf

## Resumen

`code-olmo2_1b_sft-nobuf` es un checkpoint de investigación publicado por el grupo RL-Forgettting-Exp4, resultado de aplicar aprendizaje por refuerzo (GRPO) sobre el modelo base `allenai/OLMo-2-0425-1B-SFT` de AI2. El objetivo no es producir un asistente de código de propósito general, sino estudiar el fenómeno del olvido catastrófico durante el entrenamiento con RL: el modelo se entrena únicamente con recompensa de ejecución sobre el split de entrenamiento de MBPP y se evalúa periódicamente en MBPP+ para medir cómo evolucionan pass@1 y pass@k a lo largo de las 300 iteraciones.

El repositorio contiene siete checkpoints completos (pasos 50, 100, 150, 200, 250 y 300, con exportaciones cada 50 pasos) en formato Hugging Face bf16, lo que permite reproducir la curva de aprendizaje y de olvido sin necesidad de reentrenar. Es la rama "sin replay buffer" de un estudio pareado: existe una rama hermana entrenada con buffer de repetición de SFT y currículo hardcd, lo que convierte a este modelo en la línea base de control para comparar estrategias de mitigación del olvido.

Arquitectura OLMo-2 de 1B parámetros con contexto de 4096 tokens, licencia Apache 2.0 y entrenamiento realizado en 2 GPU H100 de 80 GB. Su relevancia es metodológica: aporta trazas completas de evaluación (pass@k para múltiples k), respuestas crudas y directorios de W&B offline, algo poco habitual en publicaciones de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo-2 de AI2) |
| Parametros totales | 1B (aproximado, segun el nombre del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (segun la model card; prompt ≤ 1024 y respuesta ≤ 3072) |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), con config y tokenizer por checkpoint |

## Arquitectura y entrenamiento

El modelo parte de `allenai/OLMo-2-0425-1B-SFT` (revision `0d85a3d037876ce6ac7d4311d994400fc66ac27f`), un transformer decoder-only denso de 1B parámetros ya sometido a SFT por AI2. Sobre él se aplica GRPO implementado con verl, con 8 rollouts por prompt, sin normalización de la desviación estándar de la ventaja, sin pérdida KL ni KL en la recompensa, y coeficiente de entropía 0 (aunque la entropía se registra). El learning rate del actor es constante a 1e-6 con weight decay 0.01, batch de 64 prompts × 8 rollouts por paso y mini-batch PPO de 64.

Los datos de entrenamiento son el split de entrenamiento de MBPP (320 prompts) y la recompensa es binaria: ejecución del programa generado contra los asserts de la tarea con un timeout de 10 segundos. El entrenamiento dura 300 pasos (60 épocas) con semilla 1, en 2 × H100 80 GB. No se usa replay buffer, lo que define esta rama como control del estudio. Como desviaciones operativas, el job se ejecutó en capacidad interrumpible con 4 reinicios (reanudando desde el último checkpoint) y con 22 workers de ejecución de código en lugar de 32 por límites de cgroup de CPU; un preflight verificó que las 320 soluciones de referencia se puntuaban correctamente antes de entrenar. Los checkpoints nativos se guardaron cada 10 pasos y se publican cada 50; el paso 300 se fusionó offline a partir de fragmentos FSDP con el merger de verl.

## Capacidades

- Generación de código Python a partir de descripciones en lenguaje natural, entrenada específicamente contra el formato de tareas de MBPP.
- Razonamiento de resolución de problemas de programación de nivel introductorio (algoritmos básicos, manipulación de listas, cadenas y matemáticas simples).
- Generación de programas autoejecutables: el modelo produce código que se evalúa por ejecución contra asserts, no por coincidencia textual.
- No dispone de tool calling ni function calling nativo documentado.
- No se documentan capacidades de agente ni razonamiento multi-paso más allá de la generación de un único programa.
- Capacidades multilingües: no disponibles; el entrenamiento RL se limita a Python sobre MBPP.
- No tiene modo thinking, visión ni audio.
- Su uso previsto es la evaluación comparativa de dinámicas de olvido, no el despliegue como asistente.

## Casos de uso

- Estudio de olvido catastrófico en RL: comparar las curvas de pass@1 y pass@k de este checkpoint con las de la rama con replay buffer (`code-olmo2_1b_sft-replay-hardcd-lam0p1`) para cuantificar cuánto retiene cada estrategia a lo largo de 300 pasos.
- Reproducción de experimentos de GRPO: los siete checkpoints publicados permiten reanudar análisis, recalcular métricas o entrenar variantes partiendo de un estado intermedio sin repetir las 60 épocas.
- Investigación sobre estimadores de pass@k: el repositorio incluye respuestas crudas y resultados por pregunta con 160 muestras por problema, lo que permite estudiar la varianza del estimador insesgado en modelos pequeños.
- Docencia y divulgación: un modelo de 1B con trazas completas de entrenamiento y evaluación sirve como ejemplo didáctico de un pipeline verl + GRPO de principio a fin.
- Análisis de recompensas por ejecución: los datos de rollouts y validación nativa permiten estudiar la relación entre recompensa binaria de ejecución y métricas de test más estrictas (MBPP+ con ~108 tests por problema frente a los 3 asserts originales de MBPP).
- Base para ablaciones de hiperparámetros: al ser la rama sin buffer, es el punto de partida natural para probar normalización de ventajas, coeficientes KL o currículos de datos en modelos de 1B.
- Evaluación de robustez de checkpoints intermedios: comparar el paso 50 (mejor pass@1 observado, 0.3385) con el paso 300 permite estudiar si el mejor checkpoint de RL no es el final.

## Benchmarks y rendimiento

Evaluación held-out en MBPP+ (378 problemas), 160 muestras por problema con temperatura 0.6, top-p 0.95 y hasta 3072 tokens nuevos. Puntuación con el scorer de ejecución nativo y la suite completa de tests de MBPP+.

| Paso | Origen | pass@1 | pass@8 | pass@64 | pass@128 |
|---:|---|---:|---:|---:|---:|
| 0 | modelo base | 0.1490 | 0.4106 | 0.6165 | 0.6648 |
| 50 | esta ejecución | 0.3385 | 0.4913 | 0.5863 | 0.6099 |
| 100 | esta ejecución | 0.3326 | 0.4268 | 0.4953 | 0.5107 |
| 150 | esta ejecución | 0.3330 | 0.4277 | 0.4823 | 0.4935 |
| 200 | esta ejecución | 0.3241 | 0.4019 | 0.4602 | 0.4730 |
| 250 | esta ejecución | 0.3251 | 0.4039 | 0.4484 | 0.4538 |
| 300 | esta ejecución | 0.3339 | 0.4058 | 0.4571 | 0.4662 |

Lectura de los datos: pass@1 sube de 0.1490 a 0.3385 en el paso 50 y se mantiene plano en torno a 0.33 hasta el paso 300, mientras que pass@64 y pass@128 caen de forma monótona desde el paso 50 (0.5863 y 0.6099) hasta el paso 300 (0.4571 y 0.4662). El modelo mejora la precisión de una sola muestra pero pierde diversidad de soluciones correctas, un patrón consistente con el olvido de la distribución del modelo base. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 2 GB para los pesos de 1B parámetros más overhead de activaciones y caché KV; con contexto de 4096 tokens el consumo total se mantiene por debajo de 4-6 GB en la práctica.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; para servir en lote se recomiendan A100 o H100, aunque el modelo es pequeño para ellas.
- Cabe holgadamente en GPU consumer; incluso en CPU puede ejecutarse con cuantización a 4 u 8 bits mediante llama.cpp u Ollama si se convierten los pesos (no se publican GGUF en el repositorio).
- Opciones de despliegue: transformers (carga directa por subfolder, como indica la model card), vLLM y TGI para servir en producción; llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en 2 × H100 80 GB, pero no se documentan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | pass@1 en MBPP+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-olmo2_1b_sft-nobuf (paso 300) | 1B | 4096 | 0.3339 | Apache 2.0 | Hugging Face, 7 checkpoints |
| code-olmo2_1b_sft-replay-hardcd-lam0p1 (rama hermana) | 1B | 4096 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| allenai/OLMo-2-0425-1B-SFT (base) | 1B | 4096 | 0.1490 | Apache 2.0 | Hugging Face |

La comparación directa más informativa es contra el modelo base y contra la rama con replay buffer del mismo estudio, que comparten paso 0 y protocolo de evaluación. No se dispone de datos de benchmarks de otros modelos de código de tamaño similar (por ejemplo, Qwen2.5-Coder-1.5B o CodeLlama-7B) en la información proporcionada, por lo que no se incluyen cifras comparativas adicionales.

## Limitaciones y advertencias

- El modelo está sobreajustado al formato y dominio de MBPP: las tareas son de nivel introductorio y el modelo puede degradarse fuera de esa distribución.
- El olvido es medible y significativo: pass@64 cae de 0.6165 en el modelo base a 0.4571 en el paso 300, lo que indica pérdida de diversidad y de capacidades del modelo original.
- Riesgo de alucinación en código: los programas generados pueden compilar pero fallar en los tests; la recompensa de entrenamiento solo verifica ejecución contra asserts concretos, no corrección general.
- No se documentan sesgos específicos, pero al derivar de OLMo-2 hereda los sesgos de su corpus de preentrenamiento y SFT, no caracterizados en esta ficha.
- Idiomas soportados no documentados; el entrenamiento RL se limita a Python y a prompts en inglés de MBPP.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Los checkpoints publicados no incluyen estado del optimizador, FSDP ni buffer de replay, por lo que no se puede reanudar el entrenamiento exactamente desde ellos.
- El paso 300 se fusionó offline desde fragmentos FSDP, lo que introduce un paso adicional de conversión respecto a los demás checkpoints.
- El repositorio ocupa 17.8 GB por incluir siete checkpoints completos; conviene descargar solo el subfolder necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RL-Forgettting-Exp4/code-olmo2_1b_sft-nobuf
- Rama hermana con replay buffer: https://huggingface.co/RL-Forgettting-Exp4/code-olmo2_1b_sft-replay-hardcd-lam0p1
- Dataset de resultados y evaluaciones: https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-SFT
- Repositorio de experimentos (commit `1fa2cc9`): `jy-evangeline/rl-forgetting-experiments`
- Framework de entrenamiento: https://github.com/volcengine/verl
