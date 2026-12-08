# perelman020306/Inkling-Jev

## Resumen

Inkling-Jev es un adaptador LoRA de tipo PEFT publicado por el usuario perelman020306 sobre el modelo base thinkingmachines/Inkling-2-Mini (26,4B parámetros totales, MoE con 3,4B–5,4B activos y contexto de 1M tokens). Su propósito no es generar texto conversacional, sino actuar como un clasificador probabilístico calibrado de un solo paso: recibe un prompt con opciones declaradas y emite, en un único forward pass, probabilidades nativas sobre la primera ficha (token) de la respuesta.

El modelo se presenta como un "single-pass calibrated probabilistic decision model" que se salta el canal de razonamiento del modelo base y entra directamente en el canal de respuesta. A partir de las log-probabilidades del token #1 construye tres primitivas tipadas en JSON: `noul` (juicio binario verdad/política), `choice` (selección categórica cerrada de hasta 100 clases) y `score` (rúbrica numérica ordenada con puntuación esperada continua).

La relevancia actual reside en su enfoque de "System-1": decisiones rápidas, baratas y calibradas (ECE por debajo de 0,05 en los benchmarks binarios) que permiten aceptar automáticamente la cola de alta confianza y escalar solo los casos inciertos a modelos de razonamiento de frontera. El adaptador pesa 707,9 MB y se entrenó con 2.160 ejemplos en 36 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer con bucles (looped transformer): 6 + 3×12 + 6 = 48 pasadas lógicas de capa por token; adaptador LoRA sobre atención, 128 expertos MoE y cabeza de unembedding |
| Parametros totales | 26,4B (modelo base); adaptador LoRA de 707,9 MB |
| Parametros activos | 3,4B–5,4B (MoE del modelo base) |
| Longitud de contexto | 1M tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, `adapter_model.safetensors`); se fusiona con los pesos del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling-2-Mini, un modelo MoE con transformer de capas repetidas (48 pasadas lógicas por token) y 128 expertos. El LoRA tiene rango r=16 con `target_modules: "all-linear"`, lo que cubre todas las capas de atención, las MLP de los 128 expertos MoE y la cabeza de unembedding. El checkpoint final ocupa 707,9 MB y se fusiona limpiamente en los pesos base.

El entrenamiento emplea una función de pérdida de scoring propio RLCD con objetivo bidimensional (CE + 0,5×Brier + 0,25×option_mass_nll) implementada mediante `forward_backward_custom` de Tinker. Se usaron 2.160 ejemplos multi-primitiva sin fuga de datos (0% de solapamiento verificado contra 26.452 huellas de evaluación), en 36 pasos (~20 minutos) y con coste de 0 dólares en Tinker. La innovación clave es que la calibración es nativa a T=1.0, sin escalado de temperatura posterior, y que la inferencia se resuelve con `max_tokens=1` y cero tokens de pensamiento.

## Capacidades

- Juicio binario de verdad o política (`noul`) con probabilidades P(Yes) y P(No) calibradas.
- Selección categórica cerrada (`choice`) entre A–Z o enteros de un solo token 0–99, hasta 100 clases.
- Puntuación numérica ordenada (`score`) en rúbricas 1–K con puntuación esperada continua E[s].
- Decisión en un único forward pass con `max_tokens=1` y cero tokens de razonamiento.
- Calibración nativa a T=1.0 (ECE de 0,019–0,049 en los cinco benchmarks binarios).
- Salida JSON tipada para las tres primitivas.
- Escalado selectivo: cobertura de alta confianza (≥0,90) con precisión del 91–97% en el tramo auto-aceptado.
- No soporta generación de prosa conversacional ni tool calling en el sentido habitual; su función es la clasificación probabilística.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: usar `choice` para clasificar el ticket en una de hasta 100 categorías (por ejemplo, las 77 de Banking77, con 78,0% de acierto) en un solo token y derivar al agente adecuado.
- Filtro de seguridad previo a un LLM generativo: usar `noul` para decidir si una petición cumple la política y aceptar automáticamente los casos con confianza ≥0,90 (80,9% de acierto global en EvalSafe-O*NET-AA).
- Evaluación automática de respuestas (LLM-as-a-judge): usar `score` para puntuar respuestas de otro modelo con una rúbrica 1–K y puntuación esperada continua, con Brier de 0,081 en RewardBench.
- Detección de alucinaciones en pipelines RAG: usar `noul` para juzgar si una afirmación está respaldada por el contexto, con 85,7% de acierto y Brier de 0,105 en HaluEval.
- Moderación de contenido en tiempo real: clasificación binaria calibrada a 15–40 ms por decisión en M5 Max o RTX 5090, apta para pre-filtrado de alto volumen antes de modelos de razonamiento.
- Escalado selectivo de costes: aceptar localmente las decisiones con confianza ≥0,90 (cobertura del 24–69% según benchmark) y enviar solo la cola incierta a un modelo de frontera, reduciendo el coste por token.
- Clasificación de intenciones en asistentes de voz o chatbots: `choice` sobre enteros de un solo token permite mapear hasta 100 intenciones sin generar texto.

## Benchmarks y rendimiento

Resultados zero-shot, single forward pass (`max_tokens=1`, 0 tokens de pensamiento), T=1.0 en crudo, cobertura del 100% con argmax o umbral P≥0,5.

| Benchmark (n) | Metrica | Inkling-Jev | TypeSafe Jev | GPT |
|---|---|---|---|---|
| RM-Bench Hard (200) | Brier ↓ | 0,096 | 0,353 | — |
| JudgeBench (350) | Brier ↓ | 0,186 | 0,297 | 0,095 (GPT-6) |
| RewardBench (300) | Brier ↓ | 0,081 | 0,112 | 0,109 (GPT-6) |
| HaluEval (300) | Brier ↓ | 0,105 | 0,186 | 0,229 (GPT-6) |
| RM-Bench Easy (200) | Brier ↓ | 0,112 | 0,153 | — |
| EvalSafe-O*NET-AA (1.342) | Brier ↓ | 0,127 | 0,07 (Jev 1.14) | 0,12 (GPT-6 Luna Decisions) |
| RM-Bench Hard (200) | Accuracy ↑ | 88,0% | 76,6–85,4% | — |
| JudgeBench (350) | Accuracy ↑ | 72,0% | — | 56,6% (GPT-4o) |
| RewardBench (300) | Accuracy ↑ | 88,7% | 92,2% | 93,5% (GPT-6 Astra) |
| HaluEval (300) | Accuracy ↑ | 85,7% | 87,5% | — |
| RM-Bench Easy (200) | Accuracy ↑ | 85,0% | 87,6–88,5% | — |
| EvalSafe-O*NET-AA (1.342) | Accuracy ↑ | 80,9% | 88% (Jev 1.14) | 78% (GPT-6 Luna Decisions) |
| Banking77 (300) | Accuracy ↑ | 78,0% | 76,0–81,1% | 62,0% (GPT-5.2) |

Rendimiento con escalado selectivo (conf ≥0,90, T=1.0 en crudo):

| Benchmark | Cobertura | Precision tramo auto-aceptado | Precision global | ECE ↓ |
|---|---|---|---|---|
| RM-Bench Hard | 50,5% | 97,0% | 88,0% | 0,049 |
| RewardBench | 69,0% | 96,6% | 88,7% | 0,019 |
| RM-Bench Easy | 54,5% | 96,3% | 85,0% | 0,035 |
| JudgeBench (350) | 24,0% | 95,2% | 72,0% | 0,048 |
| HaluEval | 69,0% | 94,7% | 85,7% | 0,048 |
| Banking77 (77 clases) | 67,3% | 91,1% | 78,0% | 0,106 |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 707,9 MB, pero requiere cargar el modelo base de 26,4B parámetros; en bf16 son aproximadamente 52,8 GB, en int8 unos 26,4 GB y en int4 unos 13,2 GB (estimaciones derivadas del tamaño, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o L40S para int8; RTX 4090 y RTX 5090 viables en int4.
- Cabe en GPU de consumo (RTX 4090, RTX 5090) con cuantización de 4 bits; el autor cita latencias de 15–40 ms por decisión en M5 Max y RTX 5090.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; vLLM y TGI no están confirmados para este adaptador; llama.cpp y Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: 15–40 ms por decisión de un solo token en M5 Max o RTX 5090 según el autor; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-Jev | 26,4B (LoRA sobre Inkling-2-Mini) | 1M | Clasificación probabilística calibrada, 1 token | Apache 2.0 | Hugging Face (adaptador) |
| TypeSafe Jev | no disponible | no disponible | Clasificación probabilística (API cerrada) | Propietaria | API cerrada |
| GPT-4o / GPT-6 | no disponible | no disponible | LLM generativo de propósito general | Propietaria | API cerrada |

Inkling-Jev supera a TypeSafe Jev en Brier en RM-Bench Hard (0,096 frente a 0,353), RewardBench (0,081 frente a 0,112), HaluEval (0,105 frente a 0,186) y RM-Bench Easy (0,112 frente a 0,153), y queda por detrás en EvalSafe-O*NET-AA (0,127 frente a 0,07). En precisión, supera a GPT-4o en JudgeBench (72,0% frente a 56,6%) y a GPT-5.2 en Banking77 (78,0% frente a 62,0%), pero queda por debajo de GPT-6 Astra en RewardBench (88,7% frente a 93,5%).

## Limitaciones y advertencias

- No es un modelo generativo: no produce prosa ni JSON libre; solo emite las tres primitivas declaradas sobre opciones predefinidas.
- El repositorio registra 0 descargas y 0 likes, y el modelo se publicó en diciembre de 2026; no hay validación externa independiente de los resultados.
- El conjunto de entrenamiento es reducido (2.160 ejemplos, 36 pasos), lo que limita la generalización a dominios alejados de las fuentes usadas (HelpSteer2, Ultra y similares).
- La calibración se degrada en clasificación de muchas clases: ECE de 0,106 en Banking77 (77 clases) frente a 0,019–0,049 en los binarios.
- El rendimiento en EvalSafe-O*NET-AA (80,9%) queda por debajo de TypeSafe Jev (88%), lo que sugiere menor robustez en juicios de seguridad.
- Idiomas soportados no disponibles; el entrenamiento parece centrado en inglés, sin garantías multilingües.
- Riesgo de alucinación en el sentido de calibración excesiva: una probabilidad alta no garantiza corrección fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini también es Apache 2.0; conviene verificar los términos del modelo base al redistribuir.
- Requiere el modelo base completo (26,4B) para funcionar; el adaptador por sí solo no es autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/perelman020306/Inkling-Jev
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- RM-Bench: https://github.com/THU-KEG/RM-Bench
- JudgeBench: https://huggingface.co/datasets/ScalerLab/JudgeBench
- RewardBench: https://huggingface.co/spaces/allenai/reward-bench
- HaluEval: https://github.com/RUCAIBox/HaluEval
- EvalSafe-O*NET-AA: https://artificialanalysis.ai/evaluations/evalsafe-onet-aa
- Banking77: https://huggingface.co/datasets/mteb/banking77
- Tinker: no disponible
