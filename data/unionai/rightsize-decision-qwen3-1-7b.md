# unionai/rightsize-decision-qwen3-1.7b

## Resumen

RightSize decision model (`jev-pointer`) es un adaptador LoRA sobre el torso de Qwen3-1.7B desarrollado por Union.ai para una tarea muy concreta: decidir las peticiones de recursos (memoria, CPU y GPU) de pods de Kubernetes a partir del código de la tarea, su especificación de pod, sus entradas y el histórico de ejecuciones previas. No es un modelo generativo de propósito general, sino un clasificador de decisión que elige entre un conjunto de opciones discretas escritas en el propio prompt mediante un mecanismo de pointer network.

El modelo parte del transformer denso Qwen3-1.7B, al que se le ha eliminado la cabeza de lenguaje y se le ha añadido una cabeza pointer que compara el estado oculto del último token del prompt con el de cada opción candidata por eje (memoria, CPU, GPU). El adaptador LoRA tiene rango 16, alpha 32 y se aplica a todas las proyecciones. Se entrenó con entropía cruzada sobre las celdas de etiqueta del benchmark RightSize Bench (release k8s-3).

Su relevancia es acotada pero clara para el ecosistema de orquestación de cargas: automatiza el *rightsizing* de recursos en clústeres Kubernetes, un problema clásico donde el sobredimensionamiento desperdicia capacidad y el subdimensionamiento provoca OOMKills y throttling. El modelo resuelve la decisión en un único forward pass, lo que lo hace apto para integrarse en pipelines de admisión o planificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B sin cabeza LM) + LoRA + cabeza pointer |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens (prompts mas largos se truncan por la izquierda) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repo | 0,6 GB |
| Rango y alpha LoRA | 16 / 32, aplicado a todas las proyecciones |
| Dimensiones de proyeccion pointer | 2.048 a 256 (query y key) |
| Temperaturas de calibracion | memoria 1,09; cpu 1,04; gpu 1,04 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el torso de Qwen3-1.7B, al que se le ha retirado la cabeza de modelado de lenguaje. Sobre el estado oculto del último token del prompt y sobre el estado oculto del último token de cada opción candidata se aplica LayerNorm y sendas proyecciones lineales de 2.048 a 256 dimensiones para generar queries y keys, respectivamente. La puntuación de cada opción es el producto escalar query-key, de modo que el modelo puntúa únicamente los candidatos escritos en su contexto (pointer network). Cada eje (memoria, CPU, GPU) tiene su propia cabeza y sus propias temperaturas de calibración, ajustadas sobre el split de validación: 1,09 para memoria, 1,04 para CPU y 1,04 para GPU.

El entrenamiento es supervisado con entropía cruzada sobre las celdas de etiqueta del benchmark RightSize Bench (release k8s-3). La rama `main` corresponde a la semilla 1; las ramas `seed-2` y `seed-3` contienen los otros dos entrenamientos, y `k8s3-fold-0` a `k8s3-fold-2` los modelos de los folds del release k8s-3. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica a una tarea de clasificación supervisada). La innovación técnica destacable es el uso de una pointer head sobre un LLM congelado con LoRA, que permite seleccionar entre opciones discretas definidas en el prompt en un solo forward pass, en lugar de generar texto y parsearlo.

## Capacidades

- Selección de peticiones de memoria, CPU y GPU para pods de Kubernetes en un único forward pass.
- Clasificación sobre opciones discretas definidas en el prompt (pointer network), sin generación de texto libre.
- Procesamiento de prompts multimodales en texto: código de la tarea, especificación de pod, entradas e histórico de ejecuciones previas.
- Calibración por eje mediante temperaturas ajustadas en validación.
- Read-out configurable: la función `request` usa el read-out `joint-emp`, el de menor regret en validación; también existen variantes `jev-pointer` y `jev-pointer-argmax`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Rightsizing automático en clústeres Kubernetes: el modelo recibe el código de la tarea, su pod spec, sus entradas y el histórico de ejecuciones, y devuelve una petición de memoria, CPU y GPU concreta. Es adecuado porque resuelve la decisión en un forward pass y evita el sobredimensionamiento sistemático.
- Integración en webhooks de admisión: puede invocarse antes de crear un pod para ajustar sus `resources.requests` según el tipo de tarea, reduciendo el desperdicio de capacidad en clústeres multitenant.
- Planificación de cargas en plataformas de orquestación tipo Flyte o Argo: el modelo consume el histórico de ejecuciones previas y propone peticiones para nuevas ejecuciones de tareas ya conocidas (config `flyte_tasks` del benchmark).
- Ajuste de jobs batch: para tareas de tipo job (config `jobs` del benchmark), el modelo estima peticiones de recursos a partir del código y las entradas, útil en pipelines de datos y entrenamiento.
- Detección de necesidad de GPU: la cabeza de GPU decide entre asignar una GPU o `none`, lo que permite enrutar tareas a nodos con o sin acelerador según su perfil.
- Auditoría y recomendación de recursos: puede ejecutarse offline sobre el histórico de un clúster para generar recomendaciones de rightsizing que un equipo de SRE revise antes de aplicar.
- Evaluación comparativa de políticas de asignación: sirve como baseline aprendido frente a heurísticas fijas (por ejemplo, peticiones estáticas por tipo de tarea) en experimentos de eficiencia de clúster.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (metrica: mean regret; menor es mejor). No verificados (`verified: false`).

| Read-out | Config | Split | Mean regret |
|---|---|---|---|
| jev-pointer | flyte_tasks | test | 16,36 |
| jev-pointer | jobs | test | 17,87 |
| jev-pointer | flyte_tasks | unseen | 47,41 |
| jev-pointer | jobs | unseen | 52,31 |
| jev-pointer-argmax | flyte_tasks | test | 34,87 |
| jev-pointer-argmax | jobs | test | 36,71 |
| jev-pointer-argmax | flyte_tasks | unseen | 68,91 |
| jev-pointer-argmax | jobs | unseen | 74,54 |
| jev-pointer\|joint-emp | flyte_tasks | test | 8,53 |
| jev-pointer\|joint-emp | jobs | test | 9,15 |
| jev-pointer\|joint-emp | flyte_tasks | unseen | 31,83 |
| jev-pointer\|joint-emp | jobs | unseen | 32,09 |

El read-out `joint-emp` es el de menor regret en validación y el que usa la función `request`. El salto de rendimiento entre los splits `test` y `unseen` (por ejemplo, de 8,53 a 31,83 en flyte_tasks con joint-emp) indica una degradación notable en tareas no vistas durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en fp16 ocupa aproximadamente 3,4 GB de pesos; el adaptador LoRA añade una fracción pequeña. En la práctica, con activaciones y overhead de runtime, se puede ejecutar en torno a 4-6 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; A100, H100, L40S o RTX 4090 funcionan sin problema y sobran recursos.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090, entre otras.
- Opciones de despliegue: al ser un adaptador PEFT con una cabeza pointer personalizada, el despliegue estándar es mediante la clase `RightSizePointer` incluida en el repo (`rightsize_pointer.py`), que carga pesos con `transformers`, `peft` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo estándar.
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de un único forward pass sobre un prompt de hasta 3.072 tokens, la latencia esperada es baja, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos directamente comparables en la misma tarea (rightsizing de recursos Kubernetes con pointer network sobre un LLM). Como referencia estructural, se compara con el modelo base y con alternativas genéricas de razonamiento sobre Kubernetes, si bien ninguna de ellas resuelve la misma tarea de forma nativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unionai/rightsize-decision-qwen3-1.7b | 1,7 B (base) + LoRA | 3.072 | Clasificación de peticiones de recursos K8s | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7 B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| LLMs generales (p. ej. Qwen3 mayores) | 7 B o más | variable | Razonamiento general, no especializado en rightsizing | variable | Hugging Face |

La comparación con LLMs generales no es directa: este modelo no genera texto ni razona de forma abierta, sino que puntúa opciones discretas. Su ventaja frente a un LLM general es la eficiencia (un forward pass, sin generación) y la calibración por eje; su desventaja es que solo sirve para la tarea para la que fue entrenado.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un asistente conversacional ni un generador de texto; solo produce decisiones de recursos entre las opciones incluidas en el prompt.
- Degradación notable en tareas no vistas: el regret medio sube de 8,53 a 31,83 (flyte_tasks, joint-emp) al pasar del split `test` al `unseen`, lo que sugiere poca generalización fuera de la distribución de entrenamiento.
- Solo inglés: el prompt y las opciones están en inglés; no se documenta soporte para otros idiomas.
- Contexto limitado a 3.072 tokens, con truncado por la izquierda; prompts más largos pierden información del inicio.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de decisiones erróneas (sobredimensionamiento o subdimensionamiento) con impacto directo en coste y estabilidad del clúster.
- Resultados de benchmarks no verificados (`verified: false`): los valores provienen del autor y no han sido reproducidos de forma independiente.
- Sesgos: no documentados en la información disponible; al entrenarse sobre un benchmark concreto, puede heredar los sesgos de distribución de ese dataset.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia (Apache 2.0), que debe respetarse.
- Para producción, conviene validar el modelo sobre el histórico real del clúster antes de aplicar sus recomendaciones de forma automática, dado el salto de regret en datos no vistos.
- No se documenta soporte para cuantización ni para runtimes de inferencia estándar (vLLM, TGI, llama.cpp), lo que limita las opciones de despliegue a la clase Python incluida en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-decision-qwen3-1.7b
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de Union.ai: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
