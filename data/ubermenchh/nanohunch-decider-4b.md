# ubermenchh/nanohunch-decider-4b

## Resumen

nanohunch-decider-4b es un adaptador LoRA (no un modelo completo) desarrollado por el usuario ubermenchh sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es convertir un modelo de lenguaje generativo de 4.000 millones de parámetros en un motor de decisión calibrado: dado un estado, una pregunta y un conjunto de opciones (de A a Z), el adaptador produce una distribución de probabilidad sobre las opciones en una única pasada hacia delante, sin generar tokens de texto. La innovación principal reside en el enfoque de "system-one": razonamiento implícito en el forward pass en lugar de cadena de pensamiento explícita.

El adaptador se entrenó sobre 80.000 filas del dataset DecisionBank-260k, mezcladas con un 16% de elementos adversariales, perturbaciones de forma JSON-prosa y pruebas de robustez multilingüe. El resultado se evalúa sobre el benchmark OpenDecisions (2.352 preguntas held-out sin ajuste), donde alcanza una puntuación de Capability de 77,1 en el Track 1 (pasada única, 0 tokens generados) y 76,5 en el Track 2 (pensamiento condicional opcional al 18,7% de tasa de CoT).

Es relevante porque demuestra que un modelo de 4B con un adaptador ligero puede superar en tareas de decisión calibrada a su versión instruct original (v1 con Qwen3-4B-Instruct obtenía 57,1 de Capability, es decir, +20,0 puntos). El adaptador se distribuye en formatos PEFT (safetensors) y MLX (npz), con licencia apache-2.0, aunque el autor advierte que los subconjuntos de DecisionBank tienen licencias mixtas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA híbrido sobre Qwen3.5-4B (24 capas GatedDeltaNet de atención lineal + 8 capas de atención completa) |
| Parametros totales | No disponible (el adaptador LoRA con r=32, alpha=64; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors y npz; el modelo base admite las cuantizaciones habituales de Qwen3.5-4B) |
| Idiomas soportados | No disponible (se mencionan pruebas de robustez multilingüe en el entrenamiento) |
| Licencia | apache-2.0 (con advertencia de licencias mixtas en los subconjuntos de DecisionBank) |
| Formato de pesos | safetensors (PEFT) y npz (MLX) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer híbrido de 32 capas que combina 24 capas de atención lineal GatedDeltaNet con 8 capas de atención completa. El LoRA híbrido (r=32, alpha=64) se inserta en los módulos `linear_attn.{in_proj_qkv,in_proj_z,out_proj}`, `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj`. Una innovación destacable es el enmascaramiento bidireccional sobre las 8 capas de atención completa (`bidirectional_full: true`) para la lectura en pasada única, lo que permite al modelo "ver" toda la secuencia de estado, pregunta y opciones sin generar tokens. La lectura se realiza con plantilla de chat, `enable_thinking=False` y un prefijo de etiqueta vacío, evaluando la probabilidad de las 26 letras A..Z.

El entrenamiento utilizó 80.000 filas disjuntas de DecisionBank-260k (con un 2% de holdout por grupo para `dev_eval`), mezcladas con un 16% de elementos adversariales de distracción, perturbaciones de forma JSON-prosa, edición mínima y robustez multilingüe. La función de pérdida combina KL sobre la distribución objetivo suave completa, preservación del orden ordinal en los ítems de `score` y Ranked Probability Score (`rps_weight=0.25`). Posteriormente se realizó un "soup" en el espacio de pesos entre dos ramas disjuntas. El Track 2 (`think/`) añade pensamiento condicional opcional con umbral `tau=0.60` y `T_think=3.91`, activando CoT en el 18,7% de los casos.

## Capacidades

- Decisión calibrada de opción múltiple: devuelve una distribución de probabilidad sobre opciones A..Z en una sola pasada, sin generar texto.
- Razonamiento implícito (system-one): resuelve la decisión en el forward pass, sin tokens de cadena de pensamiento en el Track 1.
- Pensamiento condicional opcional (Track 2): activa CoT solo cuando el umbral de confianza lo requiere (18,7% de los casos a tau=0.60).
- Salida estructurada de probabilidades: útil para sistemas que necesitan confianza calibrada, no solo una etiqueta.
- Robustez adversarial: entrenado con distractores, perturbaciones JSON-prosa y ediciones mínimas.
- Robustez multilingüe: incluye ítems multilingües en el entrenamiento (idiomas concretos no disponibles).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible; el diseño es explícitamente single-pass (system-one).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Enrutamiento de decisiones en pipelines: dado un estado del sistema y un conjunto de acciones posibles, el adaptador devuelve probabilidades calibradas para elegir la acción con umbral de confianza, integrándose vía la API `/v1/systemone` del repositorio.
- Clasificación con abstención: al obtener una distribución de probabilidad en lugar de una etiqueta, se puede fijar un umbral de confianza y derivar los casos ambiguos a revisión humana, aprovechando la calibración de 87,3 (TVD 0,057) del Track 1.
- Triaje en atención al cliente: clasificar tickets en categorías predefinidas (A..Z) con probabilidad asociada, permitiendo priorizar por incertidumbre sin coste de generación de texto.
- Moderación de contenido con niveles ordinales: los ítems de tipo `score` preservan el orden ordinal (entrenados con RPS), lo que permite mapear la salida a escalas de severidad.
- Evaluación de robustez de LLMs: servir como componente de referencia para comparar calibración entre modelos en el benchmark OpenDecisions.
- Decisión en entornos con latencia estricta: al no generar tokens (0 tokens en Track 1), la latencia es la de un único forward pass, adecuada para sistemas de tiempo real.
- Investigación en calibración: el adaptador y su código permiten reproducir los resultados de OpenDecisions y estudiar técnicas de soft-target KL y weight soup.

## Benchmarks y rendimiento

Resultados en OpenDecisions (2.352 ítems held-out, sin ajuste sobre OD):

| Modelo / Track | Tasa de pensamiento | Capability | Intelligence | Calibration | choice (acc/comp/cal) | noul (acc/comp/cal) | score (acc/comp/cal) | TVD medio |
|---|---|---|---|---|---|---|---|---|
| v1 (Qwen3-4B-Instruct, 4k decider, 4 seeds) | 0% | 57,1 | 40,8 | 73,3 | 67,7% | 74,0% | 54,6% | — |
| v2 Track 1 (root, p4_soup) | 0,0% | 77,1 | 66,8 | 87,3 | 82,4% / 76,8 / 79,6 | 87,2% / 72,6 / 93,4 | 73,3% / 51,0 / 89,0 | 0,057 |
| v2 Track 2 (think/, single-pass) | 0,0% | 76,9 | 67,0 | 86,8 | 82,1% / 76,2 / 77,0 | 87,4% / 72,7 / 94,1 | 73,5% / 52,0 / 89,5 | 0,057 |
| v2 Track 2 (think/, tau=0.60, T_think=3.91) | 18,7% | 76,5 | 67,5 | 85,5 | 81,7% / 76,1 / 73,2 | 88,6% / 74,3 / 93,3 | 73,6% / 52,1 / 90,2 | 0,077 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero (repo de 1,4 GB), pero requiere cargar el modelo base Qwen3.5-4B. En bfloat16, el modelo base ocupa aproximadamente 8 GB de VRAM; con cuantización de 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en bfloat16 sin cuantizar; RTX 3090/4080 o superiores para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM usando cuantización de 4 bits; en bfloat16 requiere al menos 10-12 GB.
- Opciones de despliegue: PEFT + transformers (PyTorch), MLX (Apple Silicon) mediante el repositorio nanohunch, y servidor FastAPI `POST /v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; al ser una pasada única sin generación de tokens, la latencia corresponde a un forward pass del modelo de 4B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanohunch-decider-4b (v2) | 4B (base) + LoRA | No disponible | Decisión calibrada single-pass | apache-2.0 | Hugging Face (PEFT + MLX) |
| Qwen3-4B-Instruct (v1 del autor) | 4B | No disponible | Generación instructiva + decider | No disponible | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | LLM generativo híbrido | No disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada para establecer una comparación cuantitativa más amplia.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen/Qwen3.5-4B y aplicar el adaptador con PEFT o MLX.
- Licencias mixtas: aunque el adaptador declara apache-2.0, los subconjuntos de jgeuter/DecisionBank tienen licencias mixtas; el autor recomienda tratar el checkpoint como artefacto de investigación sujeto a los términos de DecisionBank y Qwen3.5-4B.
- El formato de salida está restringido a letras A..Z: no es un modelo de propósito general para generación de texto libre.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un clasificador de opciones, el riesgo se manifiesta como asignación de probabilidad errónea, no como texto inventado.
- Sesgos conocidos: no disponibles; dependen del dataset DecisionBank y del modelo base.
- Idiomas soportados: no especificados; el entrenamiento incluye robustez multilingüe pero no se detallan los idiomas.
- La puntuación de 77,1 requiere habilitar el enmascaramiento bidireccional en las 8 capas de atención completa durante el forward pass; la implementación estándar de transformers no lo aplica por defecto, por lo que el uso directo con PEFT puede no reproducir exactamente el resultado.
- Contexto máximo: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubermenchh/nanohunch-decider-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código y API: https://github.com/ubermenchh/nanohunch
- Dataset de evaluación OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Dataset de entrenamiento DecisionBank: https://huggingface.co/datasets/jgeuter/DecisionBank
