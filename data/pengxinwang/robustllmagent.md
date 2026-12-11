# PengxinWang/RobustLLMAgent

## Resumen

RobustLLMAgent es una colección de adaptadores LoRA (PEFT) entrenados mediante aprendizaje por refuerzo sobre los modelos Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct, desarrollada por el usuario PengxinWang. El objetivo del proyecto es estudiar la robustez de agentes LLM en entornos interactivos de decisión secuencial, concretamente en los benchmarks ALFWorld (manipulación de objetos en entornos domésticos simulados) y WebShop (compra de productos en una tienda web simulada). No se trata de un modelo base nuevo, sino de un conjunto de pesos adaptadores que modifican el comportamiento del modelo Qwen2.5 subyacente para mejorar su desempeño como agente.

La contribución técnica principal es la comparación sistemática de métodos de entrenamiento robusto: una línea base "Vanilla" (entrenamiento estándar por refuerzo), SAM (Sharpness-Aware Minimization aplicada a canales FFN), inyección de ruido gaussiano y SPrPO (Stable Prompt/Policy Optimization, una variante con ruido gaussiano estabilizado). Los adaptadores se publican para combinaciones de tamaño (1.5B y 7B), entorno (ALFWorld y WebShop) y método, todos en el checkpoint step200 con semilla 0 y modo de razonamiento desactivado.

La relevancia actual del repositorio es fundamentalmente de investigación: proporciona artefactos reproducibles (adaptadores, configuraciones, catálogo de experimentos y resultados de evaluación) para quien quiera estudiar robustez en agentes LLM de pequeño y mediano tamaño. El repositorio ocupa 71,7 GB, lo que refleja que incluye no solo adaptadores sino también registros de entrenamiento, resultados de evaluación y artefactos auxiliares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA (PEFT) |
| Parámetros totales | 1.5B (Qwen2.5-1.5B-Instruct) y 7B (Qwen2.5-7B-Instruct); adaptadores LoRA de tamaño no especificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5) |
| Tipos de cuantización | no disponible (los adaptadores se distribuyen en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | en, zh (según los tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); también tensorboard para registros |

## Arquitectura y entrenamiento

El modelo base es la familia Qwen2.5-Instruct en variantes de 1.5B y 7B parámetros, un transformer decoder-only con atención causal estándar. Sobre él se aplican adaptadores LoRA entrenados con aprendizaje por refuerzo en dos entornos de agente: ALFWorld y WebShop. El entrenamiento se organiza en dos grandes ramas: "training" (Vanilla) y "robust_training", que incluye los métodos SAM sobre canales FFN, ruido gaussiano y SPrPO (ruido gaussiano estabilizado). Todos los adaptadores principales corresponden al checkpoint global_step_200 con seed=0 y thinking desactivado.

La model card documenta explícitamente la gestión de versiones: el SPrPO principal de WebShop corresponde a la antigua versión v6 y el de ALFWorld a la v5; el SAM principal de WebShop es una versión fresh-start, mientras que la antigua continuación se conserva solo como dependencia histórica de ablaciones. Los warmups de 50/80 (v4/v5) fueron eliminados y se mantienen las ablaciones sin planificación de scheduler. No se ofrecen pesos de step300/400 en la versión actual, y las ejecuciones que no alcanzaron step200 se marcan como incompletas. Los detalles de rho, alpha, warmup y hashes SHA256 de checkpoints están en el catálogo de experimentos del repositorio.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la toma de decisiones secuencial en entornos interactivos.
- Ejecución de acciones de agente en ALFWorld: navegación, examen y manipulación de objetos en escenarios domésticos simulados.
- Ejecución de acciones de agente en WebShop: búsqueda, selección y compra de productos en una tienda web simulada.
- Entrenamiento robusto frente a perturbaciones: los adaptadores SAM, Gaussian y SPrPO están diseñados para mantener el rendimiento bajo condiciones de ruido o cambios en la política.
- Soporte multilingüe limitado a inglés y chino (heredado del modelo base y declarado en los tags).
- Compatibilidad con PEFT: los adaptadores se cargan sobre Qwen2.5-Instruct mediante la librería peft.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Investigación en robustez de agentes LLM: comparar Vanilla frente a SAM, Gaussian y SPrPO en ALFWorld y WebShop usando los adaptadores step200 y las configuraciones publicadas, para medir la degradación del rendimiento bajo perturbaciones.
- Reproducción de experimentos académicos: cargar los adaptadores con peft sobre Qwen2.5-1.5B-Instruct o 7B-Instruct y ejecutar los scripts del repositorio de GitHub para replicar las curvas de entrenamiento y las tablas del paper.
- Evaluación de técnicas de regularización en RL: usar los adaptadores SAM (canales FFN) como referencia para estudiar cómo la minimización de la nitidez afecta a la estabilidad de la política en tareas de decisión de horizonte largo.
- Estudio de inyección de ruido en políticas: emplear los adaptadores Gaussian y SPrPO para analizar el compromiso entre exploración, estabilidad y éxito final en WebShop, donde las recompensas son dispersas.
- Desarrollo de agentes de compra simulada: partir del adaptador WebShop para prototipar políticas de búsqueda y selección de productos en entornos de e-commerce sintéticos antes de trasladar el diseño a un entorno real.
- Análisis de eficiencia de adaptadores: comparar el coste de entrenamiento e inferencia de LoRA sobre 1.5B frente a 7B en las mismas tareas, usando el catálogo de experimentos para contrastar hiperparámetros y checkpoints.
- Docencia y formación: utilizar los adaptadores y los registros de tensorboard como material didáctico para explicar RLHF/RL en agentes y el efecto de métodos robustos en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la carpeta `evaluation_results` del repositorio y al catálogo `experiments.csv`/`experiments.json` para las tablas y datos de reproducción, pero no incluye cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, Qwen2.5-1.5B-Instruct en fp16 requiere del orden de 3-4 GB y Qwen2.5-7B-Instruct en fp16 del orden de 14-16 GB, a lo que se suma el adaptador LoRA (tamaño no especificado).
- GPU recomendadas: no disponible en la información proporcionada. Para el 7B en fp16 se necesitan GPU con al menos 16-24 GB (por ejemplo, A100, H100 o RTX 4090); para el 1.5B bastan GPU consumer de gama media-alta.
- Cabe en GPU consumer: el 1.5B sí, en la mayoría de GPU con 8 GB o más; el 7B requiere cuantización o GPU de 16 GB o más.
- Opciones de despliegue: peft sobre transformers es el camino documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RobustLLMAgent (este) | 1.5B / 7B + LoRA | no disponible | Agentes RL robustos en ALFWorld/WebShop | Apache 2.0 | Hugging Face (adaptadores) |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en la información | Modelo base instruct generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no disponible en la información | Modelo base instruct generalista | Apache 2.0 | Hugging Face |
| Agentes RL sobre Llama/Mistral | variable | variable | Adaptadores de agente en entornos similares | variable | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Los adaptadores están especializados en dos entornos concretos (ALFWorld y WebShop); no son modelos generalistas y su uso fuera de esos dominios no está validado.
- Solo se publican checkpoints step200; no hay pesos de step300/400, y las ejecuciones incompletas no tienen adaptador step200.
- El modo de razonamiento (thinking) está desactivado en el entrenamiento principal; no se documenta comportamiento con thinking activado.
- Idiomas limitados a inglés y chino según los tags; no se declara soporte de castellano.
- Riesgo de alucinación inherente al modelo base Qwen2.5-Instruct, especialmente en la generación de acciones válidas en entornos simulados.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es de investigación y no se documentan garantías de robustez en producción.
- El repositorio de 71,7 GB incluye artefactos de entrenamiento y evaluación; descargar solo los adaptadores requiere seleccionar rutas concretas.
- La gestión de versiones (v4/v5/v6, fresh-start frente a continuation) puede inducir a error si no se consulta el catálogo de experimentos.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PengxinWang/RobustLLMAgent
- GitHub: https://github.com/PengxinWang/RobustLLMAgent
- Catálogo de experimentos (CSV): https://huggingface.co/PengxinWang/RobustLLMAgent/blob/main/evaluation_results/analysis/experiment_catalog/experiments.csv
- Catálogo de experimentos (JSON): https://huggingface.co/PengxinWang/RobustLLMAgent/blob/main/evaluation_results/analysis/experiment_catalog/experiments.json
- Resultados de evaluación: https://huggingface.co/PengxinWang/RobustLLMAgent/tree/main/evaluation_results
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
