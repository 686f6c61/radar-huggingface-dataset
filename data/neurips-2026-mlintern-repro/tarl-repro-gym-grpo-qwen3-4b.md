# Neurips-2026-MLIntern-Repro/tarl-repro-gym-grpo-qwen3-4b

## Resumen

tarl-repro-gym-grpo-qwen3-4b es un adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507, entrenado con GRPO (Group Relative Policy Optimization) mediante TRL sobre el entorno de RL tarl-repro-gym. Lo desarrolla el colectivo Neurips-2026-MLIntern-Repro como parte de un esfuerzo de reproducción del artículo *Target-Aligned Reinforcement Learning* (arXiv:2603.29501). No es un modelo de propósito general: es un artefacto de investigación que demuestra cómo un modelo de 4.000 millones de parámetros puede mejorar en tareas de implementación de código científico cuando se le da una recompensa verificable.

El entorno de entrenamiento pide al modelo que implemente piezas concretas del paper a partir de su texto: la Target Alignment Score (ecuaciones 6-7), la selección top-m, el paso de selección de batch de TA-DQN (algoritmo 1) y la métrica nAUC (ecuación 9). La recompensa la otorga un grader que ejecuta el módulo de la respuesta en un proceso aislado con límites de recursos y lo compara contra implementaciones de referencia con crédito parcial. Es, por tanto, un caso de RL con verificación automática de código, no un fine-tuning conversacional al uso.

El resultado es un adaptador pequeño (repo de 2,4 GB, pesos safetensors, licencia Apache 2.0) que mejora de forma medible la tasa de respuestas con puntuación completa en variantes de interfaz no vistas durante el entrenamiento (de 0,84 a 1,00 en la tarea de alignment score, de 0,72 a 1,00 en la de selección de batch), aunque con mejoras marginales en las tareas oficiales completas. Su interés es metodológico: documenta con detalle el protocolo anti-reward-hacking y publica las trazas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y se puede fusionar con el base para cuantizar a GGUF/AWQ segun el pipeline del base |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parámetros. Sobre él se entrena un adaptador LoRA con GRPO usando TRL, con un total de 60 pasos de entrenamiento y 7.680 rollouts (completions) registrados. El entorno de recompensa es tarl-repro-gym, que genera prompts con variaciones de interfaz (nombres de funciones y argumentos, orden de argumentos, tipos de retorno, disposición de datos) para forzar la generalización del método y no solo la memorización del prompt.

La innovación técnica principal no está en la arquitectura sino en el diseño del entorno de RL: el grader ejecuta la respuesta en un proceso Python separado (`python -I`, entorno mínimo, 3 GB de memoria, 30 s de CPU, sin acceso a los objetos del grader), recibe solo valores JSON y comprueba que las entradas no se hayan modificado in situ. Las entradas de test se generan con una semilla por muestra y no aparecen en el prompt. Además, el entrenamiento monitoriza en cada paso la proporción de completions que usan APIs peligrosas (`os`, `sys`, `subprocess`, `inspect`, `open`, `exec`, `eval`, `globals()`, monkeypatching de NumPy, `setattr`) y la proporción sin bloque de código. En la auditoría posterior se re-evaluaron todas las respuestas con puntuación completa sobre 3 semillas nuevas: 0 de 759 cayeron, lo que indica que las respuestas no estaban sobreajustadas a las entradas originales.

## Capacidades

- Generación de código Python para implementar fórmulas y algoritmos descritos en texto científico (ecuaciones, pseudocódigo).
- Razonamiento matemático aplicado: cálculo de scores de alineación, selección top-m, métricas de área bajo curva (nAUC).
- Implementación de pasos de algoritmos de RL (selección de batch en TA-DQN) a partir de su descripción.
- Adaptación a variaciones de interfaz: el modelo entrenado mantiene el rendimiento cuando cambian nombres de funciones, orden de argumentos o tipos de retorno.
- Generación de scripts completos que leen ficheros de curvas y aplican reglas de decisión (tareas oficiales tipo `tarl-nauc` y `tarl-verdict`).
- Modo thinking desactivado en la evaluación reportada (temperature 0,7, top-p 0,95, 4096 tokens nuevos).
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Reproducción de papers de RL: el adaptador implementa las ecuaciones y algoritmos de Target-Aligned RL a partir del texto, lo que permite generar código de referencia para comparar con implementaciones propias.
- Generación de código científico verificado: útil en pipelines donde la salida se evalúa automáticamente contra tests, ya que el modelo fue entrenado con recompensa de grader y mantiene la tasa de respuestas con puntuación completa en variantes de interfaz no vistas.
- Docencia e investigación en RL: sirve como ejemplo reproducible de entrenamiento GRPO con recompensa verificable y auditoría anti-reward-hacking, con trazas públicas en Trackio.
- Prototipado de entornos OpenEnv/Harbor: el adaptador y el dataset tarl-repro-gym pueden reutilizarse como plantilla para construir entornos de RL con graders aislados.
- Evaluación de robustez de adaptadores LoRA: las variantes de interfaz retenidas permiten medir si un adaptador generaliza el método o solo el prompt, un caso práctico para validar fine-tunings en producción.
- Automatización de tareas de análisis de curvas: la tarea nAUC (aunque con rendimiento limitado, 0,644 en variantes retenidas) sugiere uso en scripts que calculan métricas sobre ficheros de resultados de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor (recompensa en [0, 1], misma muestra y temperatura 0,7, top-p 0,95, 4096 tokens nuevos, thinking off):

| Tarea | Muestras | Base | Entrenado | Delta | IC 95% del delta | Tasa de puntuación completa |
|---|---:|---:|---:|---:|---|---|
| Alignment Score + top-m (variantes retenidas) | 336 | 0,989 | 1,000 | +0,011 | [+0,007, +0,017] | 0,84 → 1,00 |
| TA-DQN batch selection (variantes retenidas) | 96 | 0,795 | 1,000 | +0,205 | [+0,117, +0,294] | 0,72 → 1,00 |
| nAUC desde curvas (variantes retenidas) | 48 | 0,390 | 0,644 | +0,254 | [+0,141, +0,414] | 0,21 → 0,33 |
| Media retenida | — | 0,890 | 0,964 | +0,074 | [+0,053, +0,098] | — |
| `tarl-alignment-score` (oficial) | 32 | 0,982 | 0,995 | +0,013 | [-0,002, +0,026] | 0,69 → 0,97 |
| `tarl-nauc` (oficial) | 32 | 0,014 | 0,000 | -0,014 | [-0,040, +0,000] | 0,00 → 0,00 |
| `tarl-oversampling` (oficial) | 32 | 0,119 | 0,166 | +0,047 | [-0,016, +0,109] | 0,00 → 0,00 |
| `tarl-verdict` (oficial) | 32 | 0,100 | 0,119 | +0,019 | [-0,046, +0,084] | 0,00 → 0,00 |
| Media oficial | — | 0,304 | 0,320 | +0,016 | [-0,007, +0,040] | — |
| Prompts de entrenamiento (media) | — | 0,835 | 0,901 | +0,066 | [+0,050, +0,082] | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 2,4 GB en safetensors; para inferencia hay que cargarlo junto con el base Qwen3-4B-Instruct-2507 (aproximadamente 8 GB en fp16, 4-5 GB en cuantización de 4 bits).
- VRAM estimada: unos 10-12 GB en fp16 para el modelo fusionado con contexto moderado; unos 6-8 GB en cuantización 4-bit (AWQ/GPTQ/GGUF Q4).
- GPU recomendadas: A100 40 GB u H100 para lotes grandes y contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobradas para fp16; RTX 4060 Ti 16 GB o RTX 4070 12 GB suficientes en 4-bit.
- Cabe en GPU de consumo: sí, en 8-16 GB según cuantización.
- Despliegue: vLLM y TGI para servir el modelo fusionado; llama.cpp/Ollama para GGUF tras fusionar el adaptador; el adaptador PEFT se puede cargar directamente con transformers + peft.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tarl-repro-gym-grpo-qwen3-4b | 4.000 M (base) + LoRA | No disponible | Adaptador LoRA especializado en RL científico | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 M | No disponible en la informacion | Modelo base instruct generalista | Apache 2.0 | Hugging Face |
| Adaptadores GRPO comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría; la comparación relevante es contra el propio modelo base, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Es un adaptador de investigación, no un modelo de propósito general: su rendimiento fuera de las tareas de tarl-repro-gym no está evaluado.
- En las tareas oficiales completas la mejora media es pequeña (+0,016) y el intervalo de confianza del delta incluye el cero; no hay evidencia sólida de mejora en `tarl-nauc`, `tarl-oversampling` ni `tarl-verdict`.
- La tarea nAUC sigue con tasa de puntuación completa baja (0,33 en variantes retenidas, 0,00 en la oficial), lo que indica que el modelo no resuelve bien scripts que procesan ficheros de curvas.
- Riesgo de alucinación en código fuera del dominio entrenado: el adaptador puede generar implementaciones plausibles pero incorrectas de otras fórmulas o APIs.
- Sesgos: no documentados en la información disponible; al heredar el base Qwen3, puede arrastrar sesgos de su corpus, pero no se han medido.
- Idiomas: no se especifican; el entrenamiento se centró en prompts en inglés técnico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse por separado.
- El modo thinking está desactivado en la evaluación; no se reportan resultados con thinking activado.
- El adaptador requiere cargar el modelo base; no es un checkpoint autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/tarl-repro-gym-grpo-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset tarl-repro-gym: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/tarl-repro-gym
- Paper Target-Aligned Reinforcement Learning: https://arxiv.org/abs/2603.29501
- Space de reproducción: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/ta-dqn-minatar-repro
- Trazas de entrenamiento (Trackio): https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/ta-dqn-trackio
