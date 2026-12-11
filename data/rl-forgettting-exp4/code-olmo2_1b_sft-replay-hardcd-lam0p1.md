# RL-Forgettting-Exp4/code-olmo2_1b_sft-replay-hardcd-lam0p1

## Resumen

`code-olmo2_1b_sft-replay-hardcd-lam0p1` es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo `allenai/OLMo-2-0425-1B-SFT`, desarrollado por el grupo de investigación RL-Forgettting-Exp4 en el marco de un estudio sobre olvido catastrófico durante el entrenamiento con RL. El objetivo del experimento es medir si un búfer de repetición de datos de SFT (SFT-replay) mitiga la degradación de capacidades previas cuando se aplica GRPO sobre tareas de generación de código. Se trata, por tanto, de una pieza de investigación reproducible, no de un modelo listo para producción.

El modelo se entrena sobre el split de entrenamiento de MBPP (320 problemas de código Python) con recompensa binaria basada en la ejecución del programa generado contra las aserciones del test, y se evalúa sobre MBPP+ (378 problemas) con la suite completa de tests. La variante publicada aquí usa un búfer de repetición SFT con muestreo `hard_cooldown` y un coeficiente lambda de 0,1; su brazo hermano sin búfer es `RL-Forgettting-Exp4/code-olmo2_1b_sft-nobuf`.

Arquitectónicamente es un transformer decoder-only de 1B parámetros con contexto de 4096 tokens, heredado de OLMo-2. La relevancia actual reside en su valor metodológico: publica checkpoints cada 50 pasos (del 50 al 300) con evaluación held-out completa, lo que permite estudiar la dinámica de aprendizaje y olvido paso a paso en un modelo pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo-2) |
| Parametros totales | 1B (aproximado, heredado de OLMo-2-0425-1B-SFT) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (el modelo base OLMo-2 es predominantemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), un subdirectorio por checkpoint `global_step_<N>/` |

## Arquitectura y entrenamiento

El modelo parte de `allenai/OLMo-2-0425-1B-SFT` (revisión `0d85a3d037876ce6ac7d4311d994400fc66ac27f`), un transformer decoder-only de la familia OLMo-2 de AI2. Sobre él se aplica GRPO implementado con la librería verl, con 8 rollouts por prompt, sin normalización de la desviación estándar de ventajas, sin pérdida KL ni KL en la recompensa, y coeficiente de entropía 0. El learning rate del actor es 1e-6 constante, con weight decay 0,01. El lote es de 64 prompts × 8 rollouts por paso, con mini-lote PPO de 64.

Los datos de entrenamiento son el split de entrenamiento de MBPP (320 prompts), con prompts de hasta 1024 tokens y respuestas de hasta 3072 tokens, compatible con el contexto de 4096 del modelo base. La recompensa es binaria: ejecución del programa generado contra las aserciones de la tarea, con timeout de 10 segundos. Se ejecutaron 300 pasos (60 épocas) con semilla 1 sobre 2 × H100 de 80 GB. La innovación metodológica es el búfer de repetición SFT con muestreo `hard_cooldown`: 128 extracciones por paso, `hard_k` 32, cooldown de 5 pasos, búfer sin límite y umbral 0,0, con lambda 0,1. El job se reinició 5 veces por preempción, reanudando desde el último checkpoint y recalculando las actualizaciones posteriores.

## Capacidades

- Generación de código Python para resolución de problemas algorítmicos tipo MBPP.
- Razonamiento paso a paso en la resolución de tareas de programación (el modelo base OLMo-2-1B-SFT está ajustado para seguir instrucciones).
- Generación de texto general heredada del modelo base SFT.
- No se ha verificado soporte de tool calling ni function calling en la información disponible.
- No se ha verificado soporte de agentes ni razonamiento multi-paso más allá de la generación de código.
- Capacidades multilingües: no disponibles en la información proporcionada; el modelo base OLMo-2 está orientado principalmente al inglés.
- No se ha verificado modo thinking explícito ni capacidades de visión o audio.

## Casos de uso

- Estudio de olvido catastrófico en RL: el modelo sirve como sujeto experimental para comparar la curva de pass@k en MBPP+ entre el brazo con búfer de repetición y el brazo sin búfer, permitiendo cuantificar el efecto de la mitigación paso a paso (checkpoints del 50 al 300).
- Reproducción de experimentos de GRPO: los scripts, configuraciones y artefactos publicados permiten replicar el entrenamiento en un clúster con 2 × H100, útil para validar metodologías de RL con verl.
- Evaluación de estrategias de repetición de datos: el búfer `hard_cooldown` con lambda 0,1 puede compararse frente a otras políticas de muestreo para determinar qué configuración preserva mejor las capacidades previas del modelo base.
- Generación de código en entornos educativos o de investigación: el modelo puede resolver problemas sencillos de programación Python con una tasa de pass@1 de 0,3778 en MBPP+ tras 300 pasos, adecuado para prototipos y análisis, no para producción crítica.
- Benchmarking de modelos pequeños de código: sirve como referencia de 1B parámetros para comparar con otros ajustes de RL sobre OLMo-2 o modelos similares en tareas de código.
- Análisis de la dinámica de entrenamiento: los checkpoints intermedios cada 50 pasos permiten estudiar la evolución de pass@1, pass@8, pass@64 y pass@128 a lo largo del entrenamiento, útil para investigar cuándo aparece el olvido y cómo lo modula el búfer.

## Benchmarks y rendimiento

Evaluación held-out sobre MBPP+ (378 problemas), 160 muestras por problema, temperatura 0,6, top-p 0,95, hasta 3072 tokens nuevos, con la suite completa de tests de MBPP+ (~108 tests por problema). El paso 0 es el modelo base y es compartido por ambos brazos.

| Paso | Origen | pass@1 | pass@8 | pass@64 | pass@128 |
|---:|---|---:|---:|---:|---:|
| 0 | modelo base | 0,1490 | 0,4106 | 0,6165 | 0,6648 |
| 50 | esta ejecución | 0,3525 | 0,5206 | 0,6241 | 0,6472 |
| 100 | esta ejecución | 0,3607 | 0,4837 | 0,5675 | 0,5874 |
| 150 | esta ejecución | 0,3620 | 0,4551 | 0,5228 | 0,5437 |
| 200 | esta ejecución | 0,3573 | 0,4476 | 0,5230 | 0,5425 |
| 250 | esta ejecución | 0,3660 | 0,4485 | 0,5127 | 0,5279 |
| 300 | esta ejecución | 0,3778 | 0,4640 | 0,5298 | 0,5480 |

Se observa una mejora sustancial de pass@1 respecto al modelo base (0,1490 → 0,3778) pero un deterioro de pass@8, pass@64 y pass@128 a partir del paso 50, lo que sugiere pérdida de diversidad en las muestras generadas a medida que avanza el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos (1B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 3 y 6 GB según longitud de contexto y lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; H100 o A100 para entrenamiento o evaluación a gran escala (el entrenamiento se realizó en 2 × H100 de 80 GB).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090, siempre que se use bf16 o cuantización de 8 bits.
- Opciones de despliegue: transformers (carga directa con `AutoModelForCausalLM` y `subfolder="global_step_300"`), vLLM y TGI para servir en bf16; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | pass@1 en MBPP+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-olmo2_1b_sft-replay-hardcd-lam0p1 (paso 300) | 1B | 4096 | 0,3778 | Apache 2.0 | Hugging Face |
| allenai/OLMo-2-0425-1B-SFT (base) | 1B | 4096 | 0,1490 | Apache 2.0 | Hugging Face |
| RL-Forgettting-Exp4/code-olmo2_1b_sft-nobuf (brazo hermano) | 1B | 4096 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación directa con el brazo sin búfer requiere consultar el repositorio hermano y el dataset de resultados `RL-Forgettting-Exp4/rebuttal-results-20261109`, donde se publican las trayectorias completas de ambos brazos. No se dispone de datos de benchmarks para otros modelos de 1B comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción; su propósito es estudiar el olvido catastrófico durante el RL, no ofrecer un asistente de código robusto.
- Deterioro de pass@k con el entrenamiento: aunque pass@1 mejora, pass@8, pass@64 y pass@128 caen respecto al modelo base, lo que indica pérdida de diversidad y posible sobreajuste a las 320 prompts de entrenamiento.
- Riesgo de alucinación: como todo modelo generativo de 1B parámetros, puede producir código sintácticamente plausible pero incorrecto; la evaluación se basa en ejecución real, no en juicio humano.
- Sesgos conocidos: no documentados en la información proporcionada; el modelo base OLMo-2 puede heredar sesgos de sus datos de preentrenamiento.
- Limitaciones de idioma: el modelo base está orientado principalmente al inglés; el soporte multilingüe no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación conviene citar el trabajo original y verificar la licencia del modelo base.
- Contexto limitado a 4096 tokens, insuficiente para tareas de código con repositorios grandes o conversaciones muy largas.
- Checkpoints incompletos: no se publican estados de optimizador, FSDP ni del búfer de repetición, por lo que no es posible reanudar el entrenamiento exactamente desde un checkpoint publicado.
- El paso 300 se fusionó offline desde shards FSDP, lo que puede introducir diferencias menores respecto a una exportación nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RL-Forgettting-Exp4/code-olmo2_1b_sft-replay-hardcd-lam0p1
- Brazo hermano sin búfer: https://huggingface.co/RL-Forgettting-Exp4/code-olmo2_1b_sft-nobuf
- Dataset de resultados y evaluaciones: https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109
- Directorio de evaluaciones: https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109/tree/main/evaluations
- Directorio de artefactos de entrenamiento: https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109/tree/main/mbpp-olmo2-1b-sft-hardcd-lam0p1
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-SFT
