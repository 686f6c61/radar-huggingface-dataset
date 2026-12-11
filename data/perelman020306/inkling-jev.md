# perelman020306/Inkling-Jev

## Resumen

Inkling-Jev es un adaptador LoRA (PEFT) publicado por el usuario perelman020306 sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con arquitectura "looped" (48 pasadas lógicas de capa por token) y 26.400 millones de parámetros totales. El adaptador no busca generar texto conversacional, sino convertir el modelo base en un clasificador probabilístico calibrado de un solo paso: en lugar de producir prosa o JSON, ejecuta una única pasada forward (`max_tokens=1`), lee las log-probabilidades del primer token sobre un conjunto cerrado de opciones y emite decisiones tipadas en JSON.

El modelo resuelve tres primitivas de decisión: `noul` (juicio binario verdad/política con P(Yes) y P(No)), `choice` (selección categórica cerrada, de A a Z o enteros de un solo token hasta 100 clases) y `score` (rúbrica numérica ordenada de 1 a K con puntuación esperada continua). La propuesta es que estas decisiones salgan nativamente calibradas a temperatura T=1.0, sin escalado posterior, de modo que la confianza reportada sea utilizable para enrutamiento selectivo (aceptar automáticamente lo seguro y escalar solo la cola incierta a modelos de razonamiento mayores).

Es relevante porque ataca un nicho concreto: evaluación automática, moderación y clasificación de bajo coste y baja latencia, con un checkpoint de solo 707,9 MB que se fusiona sobre los pesos base y licencia Apache 2.0. El entrenamiento se realizó con 2.160 ejemplos y 36 pasos en Tinker, según la model card, con un coste declarado de 0 dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas "looped" (6 + 3×12 + 6 = 48 pasadas lógicas por token); adaptador LoRA sobre el modelo base |
| Parametros totales | 26.400 millones (modelo base Inkling-2-Mini); adaptador LoRA r=16 de 707,9 MB |
| Parametros activos | 3.400–5.400 millones (MoE, según model card) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un MoE de 26.400 millones de parámetros totales con 3.400–5.400 millones activos y una arquitectura de transformer con capas repetidas (looped): cada token atraviesa 48 pasadas lógicas de capa (6 + 3×12 + 6). El LoRA tiene rango 16 y `target_modules: "all-linear"`, lo que cubre todas las capas de atención, los 128 expertos MoE y la cabeza de unembedding; el checkpoint resultante pesa 707,9 MB y se fusiona limpiamente en los pesos base.

El entrenamiento usa un objetivo RLCD personalizado con pérdida de puntuación propia sobre objetivos 2D (CE + 0,5×Brier + 0,25×option_mass_nll), implementado con `forward_backward_custom` de Tinker. El conjunto de datos son 2.160 ejemplos multi-primitiva verificados sin solapamiento (0% de coincidencia frente a 26.452 huellas de evaluación), con estilos derivados de HelpSteer2 y Ultra (la model card queda truncada en ese punto). El protocolo de inferencia es una única pasada forward sin tokens de pensamiento: se salta el canal de razonamiento del modelo base y entra directamente en el canal de respuesta, leyendo las log-probabilidades del primer token sobre las opciones declaradas.

## Capacidades

- Juicio binario calibrado (`noul`): devuelve P(Yes) y P(No) para preguntas de verdad o de política.
- Selección categórica cerrada (`choice`): clasificación entre A–Z o enteros de un solo token de 0 a 99 (hasta 100 clases).
- Puntuación por rúbrica ordenada (`score`): rúbrica de 1 a K con puntuación esperada continua E[s].
- Salida JSON tipada nativa, sin generación de prosa ni de tokens de razonamiento.
- Calibración nativa a T=1.0, sin escalado de temperatura posterior (ECE declarado menor que 0,05 en los cinco benchmarks binarios).
- Decisión en una sola pasada forward (`max_tokens=1`), lo que implica latencia y coste mínimos por decisión.
- Capacidad de enrutamiento selectivo: umbral de confianza para aceptar localmente y escalar la cola incierta.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas del adaptador.

## Casos de uso

- Evaluación automática de respuestas (LLM-as-a-judge): el modelo emite P(Yes)/P(No) calibradas sobre criterios de calidad, lo que permite umbrales de aceptación fiables sin post-procesado; encaja en pipelines de evaluación de modelos donde se necesita puntuación consistente y barata.
- Moderación y filtrado de contenido: clasificación binaria o categórica de textos con confianza explícita, de modo que solo los casos dudosos se derivan a revisión humana o a un modelo mayor.
- Clasificación de tickets de soporte: con la primitiva `choice` y hasta 100 clases de un solo token, se puede mapear un ticket a una categoría (por ejemplo, las 77 clases de Banking77) en una pasada forward.
- Detección de alucinaciones: la primitiva `noul` sobre pares pregunta-respuesta permite marcar respuestas no sustentadas con una probabilidad calibrada, útil como filtro previo a la entrega al usuario.
- Puntuación de rúbricas en educación o QA: la primitiva `score` devuelve una puntuación esperada continua sobre una escala ordenada, adecuada para calificar respuestas abiertas con una métrica estable.
- Enrutamiento de consultas en producción: dado que la confianza está calibrada, se puede aceptar automáticamente la decisión cuando la confianza supera 0,90 y escalar el resto a un modelo de razonamiento mayor, reduciendo coste por token.
- Clasificación de intenciones en asistentes conversacionales: selección cerrada de intención con latencia de una pasada, integrable como paso previo a la generación de respuesta.

## Benchmarks y rendimiento

Resultados declarados en la model card, zero-shot, una pasada forward y T=1.0 sin escalado. La columna "TypeSafe Jev" corresponde a una API cerrada y "GPT" a registros publicados; se reproducen tal cual, sin verificación independiente.

| Benchmark (n) | Inkling-Jev (Brier ↓) | TypeSafe Jev | GPT |
|---|---|---|---|
| RM-Bench Hard (200) | 0,096 | 0,353 | no disponible |
| JudgeBench (350) | 0,186 | 0,297 | 0,095 (GPT-6) |
| RewardBench (300) | 0,081 | 0,112 | 0,109 (GPT-6) |
| HaluEval (300) | 0,105 | 0,186 | 0,229 (GPT-6) |
| RM-Bench Easy (200) | 0,112 | 0,153 | no disponible |
| EvalSafe-O*NET-AA (1.342) | 0,127 | 0,07 (Jev 1.14) | 0,12 (GPT-6 Luna Decisions) |

| Benchmark (n) | Inkling-Jev (accuracy ↑) | TypeSafe Jev | GPT |
|---|---|---|---|
| RM-Bench Hard (200) | 88,0% | 76,6–85,4% | no disponible |
| JudgeBench (350) | 72,0% | no disponible | 56,6% (GPT-4o) |
| RewardBench (300) | 88,7% | 92,2% | 93,5% (GPT-6 Astra) |
| HaluEval (300) | 85,7% | 87,5% | no disponible |
| RM-Bench Easy (200) | 85,0% | 87,6–88,5% | no disponible |
| EvalSafe-O*NET-AA (1.342) | 80,9% | 88% (Jev 1.14) | 78% (GPT-6 Luna Decisions) |
| Banking77 (77 clases, 300) | 78,0% | 76,0–81,1% | 62,0% (GPT-5.2) |

Rendimiento con escalado selectivo (confianza ≥ 0,90, T=1.0):

| Benchmark | Cobertura (conf ≥ 0,90) | Precisión en la franja auto-aceptada | Precisión global | ECE ↓ |
|---|---|---|---|---|
| RM-Bench Hard | 50,5% | 97,0% | 88,0% | 0,049 |
| RewardBench | 69,0% | 96,6% | 88,7% | 0,019 |
| RM-Bench Easy | 54,5% | 96,3% | 85,0% | 0,035 |
| JudgeBench (350) | 24,0% | 95,2% | 72,0% | 0,048 |
| HaluEval | 69,0% | 94,7% | 85,7% | 0,048 |
| Banking77 (77 clases) | 67,3% | 91,1% | 78,0% | 0,106 |

## Requisitos de hardware

- El adaptador pesa 707,9 MB, pero requiere cargar el modelo base completo de 26.400 millones de parámetros; la VRAM necesaria la determina el base, no el adaptador.
- VRAM estimada para el base: no disponible de forma oficial; con cuantización de 16 bits el orden de magnitud es de decenas de GB, y con cuantizaciones de 4 bits podría reducirse sustancialmente (no se documentan tipos de cuantización soportados).
- GPU recomendadas: no disponible. La model card menciona latencias de 15–40 ms por decisión en M5 Max y RTX 5090, lo que sugiere viabilidad en GPU de consumo de gama alta con el modelo cuantizado, pero no se detalla la configuración.
- Opciones de despliegue: PEFT con safetensors; la model card no documenta integración con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: 15–40 ms por decisión declarados en M5 Max y RTX 5090, con coste 0 dólares por token en local según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| Inkling-Jev | 26,4B totales (3,4–5,4B activos) + LoRA r=16 | 1M | Apache 2.0 | Hugging Face (58 descargas) | Decisión probabilística calibrada de un paso |
| TypeSafe Jev | no disponible | no disponible | API cerrada | API | Decisión calibrada (referencia de la model card) |
| GPT-6 / GPT-4o | no disponible | no disponible | API cerrada | API | Modelo generalista de razonamiento |

La comparación con TypeSafe Jev y GPT procede de los datos de la propia model card; no se dispone de una comparación independiente con otros adaptadores LoRA de decisión calibrada.

## Limitaciones y advertencias

- Modelo de nicho: no genera texto conversacional; solo produce las tres primitivas documentadas (`noul`, `choice`, `score`) sobre opciones declaradas por el usuario.
- Los benchmarks son autoinformados por el autor, con 58 descargas y 0 likes; no hay verificación independiente ni resultados reproducidos por terceros.
- El conjunto de entrenamiento es pequeño (2.160 ejemplos, 36 pasos), lo que limita la generalización a dominios alejados de HelpSteer2 y Ultra.
- La model card está truncada en la descripción de los datos de entrenamiento, por lo que la composición exacta del dataset no está completamente documentada.
- Idiomas soportados no disponibles: no hay garantía de calibración fuera del inglés.
- Riesgo de alucinación en la decisión: la calibración reportada es agregada por benchmark; en dominios fuera de distribución la confianza puede no ser fiable.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base thinkingmachines/Inkling-2-Mini, que deben verificarse por separado.
- Tipos de cuantización no documentados: el despliegue en hardware limitado requiere validar la cuantización del base por cuenta propia.
- El ECE en Banking77 (0,106) es notablemente peor que en los benchmarks binarios, lo que sugiere menor calibración en clasificación multiclase.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/perelman020306/Inkling-Jev
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- RM-Bench: https://github.com/THU-KEG/RM-Bench
- JudgeBench: https://huggingface.co/datasets/ScalerLab/JudgeBench
- RewardBench: https://huggingface.co/spaces/allenai/reward-bench
- HaluEval: https://github.com/RUCAIBox/HaluEval
- EvalSafe-O*NET-AA: https://artificialanalysis.ai/evaluations/evalsafe-onet-aa
- Banking77: https://huggingface.co/datasets/mteb/banking77
- Referencia citada: JEV-as-a-Judge (Li et al., arXiv 2026), sin enlace directo en la información disponible.
