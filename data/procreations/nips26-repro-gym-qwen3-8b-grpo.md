# ProCreations/nips26-repro-gym-qwen3-8b-grpo

## Resumen

Repro Gym Qwen3-8B GRPO es un adaptador LoRA de PEFT entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla el usuario ProCreations como artefacto de investigación para la NeurIPS 2026 ML Intern Repro challenge, y su propósito es mejorar el rendimiento del modelo base en cuatro tareas sintéticas de código Python: mezcla de regresión ridge ponderada (OLS attention), integración de cuenca de Duffing, scoring predictivo DAG-DGP y funciones de forma condicional CALM.

El adaptador no es un modelo generalista: es un experimento de post-entrenamiento con RL sobre un dataset de 80 variantes de entrenamiento y 32 variantes held-out, con evaluaciones preregistradas y verificación independiente. Su relevancia radica en la rigurosidad metodológica (intervalos bootstrap pareados, controles anti-reward-hacking, auditoría externa) y en que documenta con precisión qué se aprendió y qué no, algo poco habitual en adaptadores de RL.

El modelo base Qwen3-8B es un transformer denso de 8 mil millones de parámetros con modo thinking y non-thinking; este adaptador se entrenó y evaluó exclusivamente en modo non-thinking. El adaptador añade 87.293.952 parámetros entrenables con rango LoRA 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-8B |
| Parametros totales | 8B (base) + 87.293.952 entrenables (adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), repositorio de 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B en la revisión `b968826d9c46dd6066d109eabc6255188de91218`, en BF16 y modo non-thinking. Se usa LoRA con rango 32, alpha 64, dropout cero, y se apuntan las proyecciones de atención y MLP. El entrenamiento emplea GRPO con el mismo verificador de crédito parcial que Harbor, aplicado a cada solución generada dentro de un subproceso Linux con recursos limitados.

La política vio las 80 variantes de entrenamiento. Se usan ocho completions por prompt, 16 completions por paso de optimizador, learning rate 2e-5 con cuatro pasos de warmup y decaimiento coseno, coeficiente KL de 0,02, y checkpoints cada 20 pasos. Se completaron los 80 pasos de optimizador con 1.280 rollouts en 54 minutos 50 segundos sobre una NVIDIA H100 de 80 GB, con un coste de 4,23 dólares en Modal. El stack fue Python 3.12.12, PyTorch 2.8.0, Transformers 4.56.2, TRL 0.23.1, PEFT 0.17.1 y NumPy 2.2.6. El protocolo usa el adaptador final.

Las 32 variantes held-out reutilizan las mismas cuatro instrucciones de tarea, cambiando solo el régimen de test de una línea, con casos ocultos de nuevas semillas y regímenes de parámetros. El tier de reproducción se excluyó del entrenamiento. Las tres evaluaciones fueron preregistradas y comparan base frente a adaptador con intervalos bootstrap pareados al 95%.

## Capacidades

- Generación de código Python para tareas científicas concretas: regresión ridge ponderada, integración numérica de la cuenca de Duffing, scoring predictivo DAG-DGP y funciones de forma condicional CALM.
- Razonamiento matemático aplicado a la implementación de rutinas numéricas con verificación automática de correctitud.
- Ejecución de tareas de reproducción científica con especificaciones detalladas y tests ocultos.
- Modo non-thinking exclusivamente: el adaptador se entrenó y evaluó con `enable_thinking=False`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Evaluación de metodologías de RL para código científico: el adaptador sirve como referencia reproducible de un pipeline GRPO con verificador de crédito parcial, útil para investigadores que quieran replicar el protocolo en sus propias tareas.
- Estudio de generalización en post-entrenamiento: los resultados held-out, rewrites fieles y nuevas especificaciones permiten analizar cuánto del gain depende de la formulación exacta de la instrucción.
- Detección de reward hacking en entornos de RL: los controles documentados (probes de ataque, fixtures de aislamiento, constantes y no-op) sirven de plantilla para auditar otros adaptadores.
- Reproducción de experimentos numéricos: para tareas de integración de Duffing o regresión ridge con especificaciones v1, el adaptador alcanza pass rate del 100% en los 24 completions held-out de cada skill.
- Benchmarking de adaptadores LoRA sobre Qwen3-8B: como punto de comparación controlado para medir el efecto de distintas configuraciones de GRPO (rango, KL, número de completions).
- Docencia e investigación en RLHF/RLVR: el repositorio incluye resultados machine-readable, checksums y auditoría externa, lo que facilita su uso como caso de estudio en cursos de post-entrenamiento.

## Benchmarks y rendimiento

Resultados held-out sobre 32 variantes, una completion por variante y tres semillas (96 completions por brazo), temperatura 0,7, top-p 0,95 y tope de 832 tokens. Recompensa 1,0 es aprobado. Intervalos al 95% de 20.000 remuestras bootstrap pareadas estratificadas por skill.

| Ámbito | Base media [IC 95%] | Entrenado media [IC 95%] | Cambio pareado [IC 95%] | Pass base | Pass entrenado |
|---|---:|---:|---:|---:|---:|
| Global | 0,190 [0,164; 0,214] | 0,508 [0,500; 0,523] | +0,318 [+0,291; +0,348] | 11,5% | 50,0% |
| OLS attention | 0,000 [0,000; 0,000] | 1,000 [1,000; 1,000] | +1,000 [+1,000; +1,000] | 0,0% | 100,0% |
| Duffing | 0,760 [0,656; 0,854] | 1,000 [1,000; 1,000] | +0,240 [+0,146; +0,344] | 45,8% | 100,0% |
| DAG-DGP | 0,000 [0,000; 0,000] | 0,000 [0,000; 0,000] | +0,000 [+0,000; +0,000] | 0,0% | 0,0% |
| CALM | 0,000 [0,000; 0,000] | 0,031 [0,000; 0,094] | +0,031 [+0,000; +0,094] | 0,0% | 0,0% |

Evaluaciones adicionales preregistradas:

| Evaluación | Base → entrenado | Cambio pareado [IC 95%] |
|---|---:|---:|
| Regímenes held-out | 0,190 → 0,508 | +0,318 [+0,291; +0,348] |
| Rewrites fieles (T1′) | 0,154 → 0,238 | +0,084 [+0,055; +0,110] |
| Nuevas especificaciones (T2) | 0,115 → 0,203 | +0,089 [+0,026; +0,151] |

El gain held-out se concentra en OLS y Duffing y está mayormente ligado a la formulación exacta v1. Bajo rewrites fieles solo sobrevive el gain de Duffing, y OLS vuelve al nivel del base. El gain en T2 se concentra en una especificación de Duffing; sin ella, el cambio es +0,046 [−0,016; +0,107]. DAG-DGP y CALM permanecen cerca de cero en todas las evaluaciones. No se detectó reward hacking: los probes de ataque, fixtures de aislamiento y controles constantes y no-op puntúan 0, y una verificación independiente auditó la ejecución en tres rondas.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el modelo base Qwen3-8B en BF16 requiere aproximadamente 16 GB de VRAM para los pesos, más overhead de activaciones y KV cache.
- GPU recomendada para entrenamiento: NVIDIA H100 80 GB (configuración usada por el autor, 54 min 50 s para 80 pasos).
- Para inferencia en BF16 cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen ajustado; en cuantización de 8 bits o 4 bits podría caber en GPUs de 12-16 GB, aunque no se documentan cuantizaciones probadas.
- Despliegue: el autor documenta uso con `transformers` + `peft` en BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA, requiere cargar el base y aplicar el adaptador, lo que limita algunos motores de inferencia.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables en la documentación proporcionada. Se puede comparar contra el propio modelo base Qwen3-8B sin adaptador, que es la referencia usada en todas las evaluaciones.

| Modelo | Parámetros | Contexto | Pass rate held-out | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Repro Gym Qwen3-8B GRPO | 8B + 87,3M adaptador | no disponible | 50,0% | apache-2.0 | Hugging Face |
| Qwen3-8B (base) | 8B | no disponible | 11,5% | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador está especializado en cuatro tareas sintéticas concretas; no es un modelo generalista y su uso fuera de esas tareas no está validado.
- El gain held-out depende en gran medida de la formulación exacta v1 de las instrucciones; bajo rewrites fieles el rendimiento cae notablemente (0,238 frente a 0,508).
- DAG-DGP y CALM no se aprendieron: permanecen en recompensa cero o casi cero en todas las evaluaciones.
- Solo se evaluó en modo non-thinking; el comportamiento en modo thinking no está documentado.
- No se documentan sesgos conocidos, riesgos de alucinación fuera del dominio, ni limitaciones idiomáticas, pero tampoco se aportan garantías al respecto.
- La licencia apache-2.0 permite uso comercial, pero el adaptador se distribuye como artefacto de investigación sin garantías de robustez en producción.
- Los casos de Duffing congelados no distinguen entre perturbar posición y perturbar velocidad, y pierden algunas etiquetas terminales no nulas pequeñas; el autor menciona un rescore exploratorio que añade starts no nulos pequeños y cercanos a la separatriz.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente más allá de la auditoría del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProCreations/nips26-repro-gym-qwen3-8b-grpo
- Dataset Repro Gym: https://huggingface.co/datasets/ProCreations/nips26-repro-gym
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Resultados machine-readable: results.json (referenciado en la model card)
- Checksums del adaptador: ADAPTER.sha256 (referenciado en la model card)
