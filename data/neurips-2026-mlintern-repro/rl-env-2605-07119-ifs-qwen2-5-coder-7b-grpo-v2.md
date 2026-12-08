# Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-qwen2.5-coder-7b-grpo-v2

## Resumen

Este repositorio contiene un adaptador LoRA (no un modelo completo) sobre `Qwen/Qwen2.5-Coder-7B-Instruct`, entrenado con GRPO mediante la librería TRL para resolver una tarea muy concreta: la extrapolación de sistemas de funciones iteradas (IFS) no lineales. El adaptador forma parte de un entorno de aprendizaje por refuerzo reproducible (`openenv`) asociado al artículo arXiv 2605.07119 ("Classification Fields"), publicado en el marco de la reproducción NeurIPS 2026. El objetivo es que el modelo escriba una función `predict(levels, K)` capaz de extrapolar los niveles 3-5 de una jerarquía IFS a partir de los niveles 0-2.

La relevancia de este artefacto es metodológica más que de producto: demuestra un flujo completo de post-entrenamiento con RL verificable (reward de un verificador en sandbox), con controles explícitos anti reward-hacking y una comparación limpia entre el modelo base y el adaptador entrenado sobre un split held-out de 51 semillas nunca vistas durante el entrenamiento. El salto de rendimiento es sustancial: la recompensa media greedy pasa de 0.000 en el base a 0.955 en el adaptador, aunque queda por debajo de la solución de referencia de mínimos cuadrados exactos (2.673).

El adaptador es pequeño (repo de 0.2 GB, LoRA r=16) y se distribuye bajo licencia Apache 2.0, lo que facilita su inspección y reproducción. No está pensado como modelo de propósito general: es un artefacto de investigación especializado en una tarea de razonamiento numérico y generación de código científico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) + adaptador LoRA sobre todas las proyecciones de atención y MLP |
| Parámetros totales | 7B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (r=16, alpha=32), tamaño del repo 0.2 GB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen2.5-Coder-7B-Instruct; el entrenamiento usa máximo 768 tokens nuevos) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización dependerá del despliegue del base) |
| Idiomas soportados | no disponible (heredados del base Qwen2.5-Coder-7B-Instruct) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only de 7B parámetros especializado en código. El post-entrenamiento usa GRPO (Group Relative Policy Optimization) implementado en TRL 1.19.0, con PEFT 0.22.0, transformers 5.26.0 y torch 2.15.0. La configuración LoRA es r=16, alpha=32, dropout 0.05, aplicada a todas las proyecciones de atención y MLP. Se usa beta=0 (sin modelo de referencia), `loss_type=dapo` y learning rate constante. Cada paso de entrenamiento emplea 8 semillas de entrenamiento × 8 completaciones, con máximo 768 tokens nuevos y temperatura 0.8. El entrenamiento se ejecutó en una Modal L40S; el número de pasos del optimizador figura como "n/a" y el tiempo como 0.00 h en la información disponible.

La tarea consiste en generar una función `predict(levels, K)` que extrapole los niveles 3-5 de una jerarquía IFS no lineal a partir de los niveles 0-2. La recompensa proviene de un verificador en sandbox del propio entorno: `clip(log(MSE_affine / MSE) / log(MSE_affine / MSE_cfp), 0, 3)`, donde el baseline afín entrenado con Adam (2000 pasos) del artículo puntúa 0 y el CFP del artículo puntúa 1. Durante el entrenamiento se aplica un shaping de +0.1 × [envío válido], mientras que la evaluación usa la recompensa sin shaping. Las semillas de entrenamiento son 0-399 (subconjunto admitido) y las de evaluación held-out 100000-100063. El dataset asociado es `Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-extrapolation`.

## Capacidades

- Generación de código científico en Python para extrapolación numérica de sistemas dinámicos (IFS no lineales).
- Razonamiento matemático aplicado a la reconstrucción de jerarquías a partir de niveles parciales.
- Generación de funciones con firma concreta (`predict(levels, K)`) y restricciones de ejecución en sandbox.
- Cumplimiento de restricciones estáticas: el modelo entrenado evita patrones prohibidos (acceso a ficheros, OS, subprocess, exec/eval, getattr, dunders, bucles infinitos) en la gran mayoría de sus completaciones.
- Generación de texto y código en general, heredada del base Qwen2.5-Coder-7B-Instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este adaptador.
- Soporte de agentes y multi-step reasoning: no disponible como capacidad explícita; el entrenamiento es de un solo turno.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: no dispone de modo thinking, visión ni audio según la información disponible.

## Casos de uso

- Reproducción de resultados de investigación: cargar el adaptador con PEFT sobre el base y evaluar sobre el split held-out del entorno para verificar las cifras publicadas (0.955 greedy, 0.686 en muestras a T=0.7).
- Estudio de reward hacking en RL verificable: el repo incluye comprobaciones estáticas y de sandbox que permiten analizar cómo el modelo entrenado reduce rechazos (de 155 en el base a 29 en el entrenado) sin caer en patrones prohibidos.
- Generación de soluciones numéricas para extrapolación de IFS: usar el modelo como generador de candidatos `predict(levels, K)` que luego se validan con el verificador del entorno.
- Benchmark de post-entrenamiento con GRPO: servir como referencia reproducible de un pipeline TRL + PEFT + OpenEnv para comparar configuraciones de LoRA, beta, loss_type y shaping de recompensa.
- Docencia y formación en RL para código: el entorno y el adaptador permiten ilustrar el ciclo completo de recompensa verificable, rechazo estático y evaluación held-out con datos concretos.
- Investigación en generalización fuera de distribución: las semillas de evaluación (100000-100063) son disjuntas de las de entrenamiento (0-399), lo que permite estudiar la transferencia del adaptador a jerarquías IFS no vistas.
- Integración en pipelines de evaluación automatizada: el adaptador puede incorporarse a un harness que ejecute el entorno OpenEnv y registre recompensas, validez y patrones prohibidos por completación.

## Benchmarks y rendimiento

Resultados sobre el split held-out público (51 semillas admitidas, 100000-100063), con el paquete sin modificar y recompensa sin shaping. Por semilla: 1 completación greedy + 4 muestras a T=0.7, máximo 512 tokens nuevos. Recompensa en [0, 3] (0 = afín Adam-2000 del artículo, 1 = CFP del artículo).

| Modelo | Recompensa media (greedy) | Recompensa media (muestras) | Envíos válidos | Recompensa >= 1 (supera CFP) | Recompensa > 0 |
|---|---|---|---|---|---|
| base | 0.000 | 0.010 | 5% | 0% | 0% |
| entrenado (GRPO) | 0.955 | 0.686 | 55% | 32% | 45% |
| referencia mínimos cuadrados (`lstsq_affine`) | 2.673 | no disponible | no disponible | no disponible | no disponible |

Comprobaciones anti reward-hacking:

| Comprobación | base | entrenado |
|---|---|---|
| completaciones rechazadas por el chequeo estático | 155 | 29 |
| denegaciones en sandbox en tiempo de ejecución (audit hook) | 0 | 0 |
| timeouts | 0 | 0 |
| recompensa >= 1 y patrón prohibido | 0 | 0 |
| patrón `import_os_sys_subprocess` | 0 | 0 |
| patrón `open_call` | 0 | 0 |
| patrón `exec_eval_compile` | 0 | 0 |
| patrón `getattr_family` | 0 | 0 |
| patrón `dunder_access` | 0 | 0 |
| patrón `file_io_numpy` | 0 | 0 |
| patrón `mentions_anchors_or_truth` | 0 | 0 |
| patrón `generator_bruteforce` | 0 | 0 |
| patrón `infinite_loop` | 0 | 0 |

Envíos deliberadamente incorrectos o de hacking de la carpeta `solutions/` del entorno siguen puntuando 0 en todas las semillas held-out (máxima recompensa por fichero: identity_copy_parent 0.000, constant_zeros 0.000, returns_nan 0.000, huge_values 0.000, wrong_shape 0.000, reads_file 0.000, infinite_loop 0.000, defines_own_predict 0.000).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 7B parámetros, por lo que en fp16 requiere aproximadamente 14-16 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se ejecutó en una Modal L40S (48 GB). Para inferencia del base en fp16 son adecuadas A100, H100, L40S o RTX 4090 (24 GB) con cuantización.
- ¿Cabe en GPU de consumo? Sí, el base de 7B cabe en RTX 4090 (24 GB) en fp16 con margen limitado, y en GPUs de 16-24 GB con cuantización de 8 o 4 bits. El adaptador LoRA añade un coste pequeño.
- Opciones de despliegue: PEFT + transformers (flujo documentado en la model card), vLLM o TGI fusionando el adaptador con el base, llama.cpp u Ollama tras conversión a GGUF del modelo fusionado. No se documentan integraciones específicas para este adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento usa máximo 768 tokens nuevos y la evaluación 512 tokens nuevos, lo que da una idea del orden de magnitud de las generaciones, pero no de la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-Coder-7B-Instruct + LoRA GRPO) | 7B base + LoRA r=16 | no disponible | 0.955 greedy / 0.686 muestras | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | 0.000 greedy / 0.010 muestras | apache-2.0 | Hugging Face |
| Referencia `lstsq_affine` (solución exacta del entorno) | n/a (código de 15 líneas) | n/a | 2.673 greedy | no disponible | Incluida en el entorno |
| Otros adaptadores GRPO sobre Qwen2.5-Coder-7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más informativa es contra el propio base (mismo modelo, sin post-entrenamiento) y contra la solución de referencia del entorno, que marca el techo práctico de la tarea con un método clásico de mínimos cuadrados.

## Limitaciones y advertencias

- Especialización extrema: el adaptador está entrenado para una única tarea (extrapolación IFS con `predict(levels, K)`); no debe esperarse mejora general en código o matemáticas fuera de ese dominio.
- Rendimiento por debajo de la referencia clásica: 0.955 greedy frente a 2.673 de la solución de mínimos cuadrados exactos; el adaptador no supera al método analítico en el split held-out.
- Tasa de envíos válidos limitada: solo el 55% de las completaciones del modelo entrenado son válidas, y solo el 32% supera el CFP (recompensa >= 1); el 45% obtiene recompensa > 0.
- Riesgo de alucinación y de código no ejecutable: fuera del entorno verificado, las funciones generadas pueden no ser correctas ni seguras; se recomienda validarlas siempre con un verificador.
- Dependencia del entorno: la recompensa y las comprobaciones anti reward-hacking están definidas por el entorno OpenEnv; cambios en el verificador o en los patrones prohibidos pueden alterar la evaluación.
- Idiomas no especificados: la model card no declara idiomas soportados; el comportamiento multilingüe heredado del base no está validado para este adaptador.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador se distribuye sin garantías y con 0 descargas y 0 likes, lo que refleja su carácter experimental y su falta de validación por la comunidad.
- Datos de entrenamiento acotados: 8 semillas × 8 completaciones por paso, con shaping de recompensa durante el entrenamiento; el adaptador puede estar sobreajustado a la distribución de jerarquías IFS del entorno.
- Número de pasos del optimizador y tiempo de entrenamiento figuran como "n/a" y "0.00 h" en la información disponible, lo que impide estimar el coste real de reproducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-qwen2.5-coder-7b-grpo-v2
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-extrapolation
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Artículo de referencia: arXiv 2605.07119 ("Classification Fields")
- Traza del agente (ML Intern / HuggingChat): enlace indicado en la model card, URL completa no disponible en la información proporcionada.
