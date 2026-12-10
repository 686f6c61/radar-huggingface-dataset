# ProCreations/nips26-repro-gym-qwen3-8b-grpo

## Resumen

Repro Gym Qwen3-8B GRPO es un adaptador PEFT (LoRA) entrenado mediante GRPO sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla ProCreations como artefacto de investigación para la NeurIPS 2026 ML Intern Repro challenge, un entorno de evaluación centrado en tareas sintéticas de programación en Python. El adaptador no es un modelo generalista: es un experimento de aprendizaje por refuerzo reproducible, con protocolo preregistrado y verificación parcial automática, orientado a cuatro habilidades concretas (OLS/ridge ponderado, integración de cuenca de Duffing, scoring predictivo DAG-DGP y funciones de forma condicional CALM).

El interés del artefacto es metodológico más que de producto: documenta con intervalos de confianza bootstrap pareados qué se aprende y qué no tras 80 pasos de optimización con 1.280 rollouts, e incluye auditoría de reward hacking. El adaptador añade 87.293.952 parámetros entrenables sobre un Qwen3-8B en BF16, con rango LoRA 32 y alpha 64.

Es relevante ahora porque ejemplifica las prácticas emergentes de RL reproducible en código científico: verificación por subproceso aislado, evaluación preregistrada y separación explícita entre ganancia real y sobreajuste al enunciado. La licencia es Apache 2.0 y el repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (PEFT); rango 32, alpha 64, dropout 0, proyecciones de atención y MLP |
| Parametros totales | 8B en el modelo base; adaptador con 87.293.952 parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (adaptador distribuido en safetensors BF16; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-8B, revision b968826d9c46dd6066d109eabc6255188de91218 |
| Dataset de entrenamiento | ProCreations/nips26-repro-gym (80 variantes de entrenamiento) |
| Libreria | peft |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only, utilizado en BF16 y en modo non-thinking. El entrenamiento emplea GRPO con el mismo verificador de crédito parcial que Harbor, ejecutando cada solución generada en un subproceso Linux con recursos limitados. El policy vio las 80 variantes de entrenamiento; las 32 variantes held-out reutilizan las mismas cuatro instrucciones de tarea y solo cambian el régimen de test, con semillas y parámetros nuevos. El reproduction tier (cuatro tareas más largas) se excluyó del entrenamiento.

Hiperparámetros: LoRA r=32, alpha=64, dropout 0, proyecciones de atención y MLP; ocho completions por prompt, 16 por paso de optimizador, learning rate 2e-5 con cuatro pasos de warmup y decaimiento coseno, coeficiente KL 0.02, checkpoints cada 20 pasos y uso del adaptador final. Se completaron los 80 pasos con 1.280 rollouts en 54 minutos 50 segundos sobre una NVIDIA H100 80 GB, con un coste de 4,23 USD en Modal. Entorno: Python 3.12.12, PyTorch 2.8.0, Transformers 4.56.2, TRL 0.23.1, PEFT 0.17.1, NumPy 2.2.6.

## Capacidades

- Generación de código Python para tareas científicas acotadas: regresión ridge/OLS ponderada, integración de cuenca de Duffing, scoring predictivo DAG-DGP y funciones de forma condicional CALM.
- Razonamiento numérico de un solo paso con verificación automática de crédito parcial.
- Ejecución de código en subproceso aislado como parte del bucle de evaluación (no es una capacidad del modelo, sino del entorno de RL).
- Modo non-thinking del chat template de Qwen3 (el entrenamiento y la evaluación usan `enable_thinking=False`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento se limita a una completion por prompt.
- Capacidades multilingües: no disponible; las tareas son instrucciones en inglés orientadas a código.
- Capacidades especiales: ninguna adicional documentada (sin visión, audio ni thinking mode).

## Casos de uso

- Investigación en RL reproducible: replicar el protocolo GRPO con verificador de crédito parcial para estudiar qué habilidades se transfieren y cuáles se sobreajustan al enunciado, usando las tres evaluaciones preregistradas (held-out, T1′ y T2).
- Auditoría de reward hacking: reutilizar los attack probes, fixtures de aislamiento y controles constant/no-op descritos para validar que un adaptador no explota el verificador antes de desplegarlo en un pipeline interno.
- Benchmark de generalización a reescrituras: emplear la evaluación T1′ (reescrituras fieles) para medir si una mejora persiste cuando cambia la redacción, un escenario habitual al integrar modelos en productos con prompts propios.
- Generación asistida de código numérico en notebooks de docencia: el adaptador eleva la tasa de acierto en OLS y Duffing del 0 % y 45,8 % al 100 % en las variantes held-out, útil para ejercicios con verificación automática.
- Estudio de calibración de hiperparámetros LoRA: el artefacto documenta rango, alpha, LR, KL y número de completions, lo que permite reproducir el barrido en una sola H100 y comparar con otras configuraciones.
- Base para experimentos de currículo: dado que DAG-DGP y CALM permanecen cerca de cero, el adaptador sirve como punto de partida para probar curricula, más rollouts o verificadores alternativos en esas dos habilidades.
- Evaluación de robustez ante cambios de especificación: la caída de +0,318 a +0,089 entre held-out y T2 cuantifica el coste de generalizar a tareas relacionadas nunca vistas, útil para decidir si un adaptador es apto para producción.

## Benchmarks y rendimiento

Resultados publicados en la model card. Reward 1.0 equivale a aprobado; intervalos del 95 % por bootstrap pareado estratificado por habilidad (20.000 remuestreos).

| Evaluación | Base → entrenado (reward medio) | Cambio pareado [IC 95 %] |
|---|---:|---:|
| Held-out regimes | 0,190 → 0,508 | +0,318 [+0,291, +0,348] |
| Faithful rewrites (T1′) | 0,154 → 0,238 | +0,084 [+0,055, +0,110] |
| New specifications (T2) | 0,115 → 0,203 | +0,089 [+0,026, +0,151] |

Desglose en held-out (32 variantes, 96 completions por brazo, temperatura 0,7, top-p 0,95, límite de 832 tokens):

| Ámbito | Base [IC 95 %] | Entrenado [IC 95 %] | Cambio pareado | Pass rate base | Pass rate entrenado |
|---|---:|---:|---:|---:|---:|
| Global | 0,190 [0,164, 0,214] | 0,508 [0,500, 0,523] | +0,318 [+0,291, +0,348] | 11,5 % | 50,0 % |
| OLS attention | 0,000 [0,000, 0,000] | 1,000 [1,000, 1,000] | +1,000 [+1,000, +1,000] | 0,0 % | 100,0 % |
| Duffing | 0,760 [0,656, 0,854] | 1,000 [1,000, 1,000] | +0,240 [+0,146, +0,344] | 45,8 % | 100,0 % |
| DAG-DGP | 0,000 [0,000, 0,000] | 0,000 [0,000, 0,000] | +0,000 [+0,000, +0,000] | 0,0 % | 0,0 % |
| CALM | 0,000 [0,000, 0,000] | 0,031 [0,000, 0,094] | +0,031 [+0,000, +0,094] | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-8B en BF16 requiere aproximadamente 16 GB solo para pesos; con caché KV y margen operativo conviene contar con 20-24 GB. El adaptador añade unos 0,35 GB en BF16 (87,3 M de parámetros).
- GPU recomendadas: NVIDIA H100 80 GB (usada en el entrenamiento), A100 80/40 GB, L40S. Para inferencia en BF16, una RTX 4090 de 24 GB puede alojar el modelo con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con margen ajustado, o en RTX 3090/4080 mediante cuantización del base (no documentada en la model card).
- Opciones de despliegue: transformers + peft (ruta documentada), vLLM y TGI para servir el base con el adaptador fusionado (no verificado en la información); llama.cpp/Ollama requerirían convertir el adaptador a GGUF, no documentado.
- Latencia y throughput: no disponibles. El entrenamiento consumió 54 min 50 s para 1.280 rollouts con 80 pasos de optimizador en una H100; no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Repro Gym Qwen3-8B GRPO (este) | 8B base + 87,3 M adaptador | no disponible | Adaptador LoRA GRPO para 4 tareas sintéticas de código científico | Apache 2.0 | Hugging Face, 25 descargas |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |
| Adaptadores GRPO comparables | no disponible | no disponible | RL con verificador sobre código | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de adaptadores equivalentes en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Especialización muy estrecha: la ganancia held-out se concentra en OLS y Duffing; DAG-DGP y CALM permanecen cerca de cero en todas las evaluaciones.
- Fragilidad ante reformulaciones: bajo reescrituras fieles (T1′) la mejora cae a +0,084 y OLS vuelve al nivel del base; la ganancia depende en buena medida del enunciado v1 exacto.
- Generalización limitada a nuevas especificaciones: en T2 el cambio es +0,089 y se concentra en una sola especificación de Duffing; sin ella, +0,046 con intervalo que cruza cero.
- No es un modelo generalista: no debe usarse como sustituto de Qwen3-8B para chat, código general o tareas fuera de las cuatro habilidades entrenadas.
- Riesgo de alucinación: no evaluado con benchmarks estándar; el verificador de crédito parcial solo cubre las tareas del entorno.
- Idiomas: no documentados; las tareas están en inglés y orientadas a código.
- Limitaciones del verificador: los casos congelados de Duffing no distinguen algunas posiciones perturbadas y pierden etiquetas terminales pequeñas no nulas, lo que puede afectar a la señal de recompensa.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador se distribuye sin garantías y con resultados acotados a un entorno sintético; validar antes de cualquier despliegue en producción.
- Reproducibilidad dependiente de revisiones concretas: el base debe cargarse en la revisión b968826d9c46dd6066d109eabc6255188de91218 y con el chat template non-thinking para replicar los resultados.
- Sin datos de benchmarks estándar ni métricas de latencia/throughput, lo que impide estimar coste operativo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProCreations/nips26-repro-gym-qwen3-8b-grpo
- Dataset Repro Gym: https://huggingface.co/datasets/ProCreations/nips26-repro-gym
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Checksums del adaptador: ADAPTER.sha256 (en el repositorio del modelo)
- Resultados legibles por máquina: results.json (en el repositorio del modelo)
- Paper de referencia arXiv:2504.09663: https://arxiv.org/abs/2504.09663
- Paper de referencia arXiv:2602.08640: https://arxiv.org/abs/2602.08640
- Paper de referencia arXiv:2602.16503: https://arxiv.org/abs/2602.16503
- Paper de referencia arXiv:2607.09645: https://arxiv.org/abs/2607.09645
