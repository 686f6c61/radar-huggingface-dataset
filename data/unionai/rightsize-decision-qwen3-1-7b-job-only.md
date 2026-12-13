# unionai/rightsize-decision-qwen3-1.7b-job-only

## Resumen

RightSize decision model `jev-pointer-k8s` es un adaptador LoRA sobre el torso de Qwen3-1.7B, desarrollado por Union.ai, especializado en una única tarea: decidir los recursos de Kubernetes (memoria, CPU y GPU) que debe solicitar un pod de tipo Job. Dado el código de una tarea por lotes, su pod spec, sus entradas y el histórico de ejecuciones anteriores, el modelo emite en un solo forward pass una petición de memoria, una de CPU y una de GPU (o ninguna). No es un modelo conversacional generalista: es un cabezal de decisión entrenado sobre el benchmark RightSize Bench.

Técnicamente, el modelo elimina la cabeza de lenguaje de Qwen3-1.7B y conserva el torso con un adaptador LoRA (rango 16, alpha 32, aplicado a todas las proyecciones). Sobre la última posición del prompt, un cabezal tipo pointer network compara el estado oculto del último token del prompt con el de cada opción candidata escrita en el contexto, puntuando las alternativas disponibles por eje. Es, por tanto, un clasificador de selección entre opciones discretas, no un generador de texto libre.

Su relevancia es acotada pero concreta: el sobredimensionamiento de recursos en clústeres Kubernetes es un problema de coste recurrente, y este modelo propone una aproximación aprendida y determinista (un forward pass, sin generación autoregresiva) para automatizar el rightsizing de cargas Job. La variante publicada es una ablación entrenada solo con pods de tipo Job, lo que limita su ámbito de aplicación frente a la versión completa del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) sin cabeza de lenguaje + LoRA + cabezal pointer network |
| Parámetros totales | 1.700 millones (modelo base Qwen3-1.7B); adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens (truncado por la izquierda) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte del torso de Qwen/Qwen3-1.7B con la cabeza de modelado de lenguaje eliminada. Sobre ese torso se aplica un adaptador LoRA de rango 16 y alpha 32 en todas las proyecciones. La entrada es un prompt que termina con las opciones candidatas de cada eje (memoria, CPU, GPU), y para cada eje un cabezal pointer compara el estado oculto del último token del prompt con el estado oculto del último token de cada opción, mediante LayerNorm y proyecciones query/key de 2.048 a 256 dimensiones. El resultado son puntuaciones sobre las opciones escritas en el contexto, no una generación libre. Los prompts que superan los 3.072 tokens se truncan por la izquierda, y según el autor ningún prompt del benchmark alcanza esa longitud.

Las temperaturas de calibración por eje se ajustaron sobre el split de validación: memoria 1,20, CPU 1,04 y GPU 0,99. El entrenamiento se realizó sobre el dataset RightSize Bench (release k8s-3), en la configuración de pods Job exclusivamente, lo que constituye una ablación respecto al modelo completo. El repositorio `main` corresponde a la semilla 1; las ramas `seed-2` y `seed-3` contienen los otros dos entrenamientos, y `k8s3-fold-0` a `k8s3-fold-2` los modelos de los folds del release k8s-3. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Selección de peticiones de recursos de Kubernetes: memoria, CPU y GPU (o ninguna) para pods de tipo Job en un solo forward pass.
- Clasificación por pointer network sobre opciones discretas presentes en el contexto, en lugar de generación de texto.
- Condicionamiento sobre código de la tarea, pod spec, entradas e histórico de ejecuciones previas incluidas en el prompt.
- Lectura de out-of-distribution: el autor reporta métricas separadas para los splits `test` y `unseen`, lo que indica evaluación sobre configuraciones no vistas.
- Calibración por eje mediante temperaturas ajustadas en validación.
- Lectura conjunta (`joint-emp`) como modo de decisión por defecto, según el autor el de menor regret.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Solo inglés.

## Casos de uso

- Rightsizing automático de pods Job en clústeres Kubernetes: dado el manifiesto y el histórico de ejecuciones, el modelo propone requests de memoria, CPU y GPU, reduciendo el sobredimensionamiento sistemático que encarece el clúster.
- Integración en pipelines de CI/CD o en controladores de admisión: el modelo puede invocarse antes de aplicar un manifiesto para sugerir o validar los `resources.requests` de un Job, con un único forward pass y baja latencia.
- Ajuste de cargas por lotes en plataformas de orquestación tipo Flyte: el modelo se entrenó sobre la configuración `flyte_tasks` del benchmark, por lo que encaja en flujos de tareas por lotes con histórico de ejecuciones.
- Detección de sobreasignación en auditorías de coste: comparar la petición actual de cada Job con la sugerida por el modelo permite priorizar qué cargas revisar.
- Recomendación asistida para equipos de plataforma: el modelo actúa como sugerencia que un operador humano valida, dado el riesgo de infrapetición en cargas críticas.
- Evaluación comparativa de políticas de asignación: el modelo sirve como referencia aprendida frente a heurísticas manuales o reglas fijas en experimentos internos, usando el regret como métrica.
- Generación de datos sintéticos de configuración de recursos para entrenar o validar otras herramientas de scheduling.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), sobre RightSize Bench, release k8s-3, con la métrica de regret medio (menor es mejor). Se incluyen las variantes de lectura `argmax` y `joint-emp`:

| Configuración | Split | Lectura | Regret medio |
|---|---|---|---|
| flyte_tasks | test | jev-pointer-k8s | 25,95 |
| jobs | test | jev-pointer-k8s | 18,47 |
| flyte_tasks | unseen | jev-pointer-k8s | 57,80 |
| jobs | unseen | jev-pointer-k8s | 60,34 |
| flyte_tasks | test | jev-pointer-k8s-argmax | 47,99 |
| jobs | test | jev-pointer-k8s-argmax | 35,42 |
| flyte_tasks | unseen | jev-pointer-k8s-argmax | 84,63 |
| jobs | unseen | jev-pointer-k8s-argmax | 79,51 |
| flyte_tasks | test | jev-pointer-k8s joint-emp | 13,28 |
| jobs | test | jev-pointer-k8s joint-emp | 9,12 |
| flyte_tasks | unseen | jev-pointer-k8s joint-emp | 32,79 |
| jobs | unseen | jev-pointer-k8s joint-emp | 28,68 |

La lectura `joint-emp` es la de menor regret en todas las configuraciones, coherente con el uso por defecto que documenta el autor. El salto entre `test` y `unseen` (por ejemplo, de 9,12 a 28,68 en jobs con joint-emp) indica degradación sustancial fuera de distribución.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en precisión completa ocupa del orden de 3,4 GB en fp16; con el adaptador LoRA el requisito es marginalmente superior. En cuantización de 8 bits cabría en torno a 2 GB, y en 4 bits en torno a 1,2 GB, aunque el autor no documenta cuantizaciones probadas (no disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM es suficiente para fp16 (RTX 3060, 4060, 4070, 4090). Para despliegue en servidor, A100 o H100 no son necesarias dado el tamaño; una T4 o L4 bastan.
- Cabe en GPU consumer: sí, con holgura, en todas las RTX de 8 GB o más.
- Opciones de despliegue: el uso documentado es mediante el script `rightsize_pointer.py` descargado del repositorio, con torch, transformers, peft y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un cabezal pointer personalizado sobre el torso, estos motores estándar no lo ejecutarían sin adaptación.
- Latencia y throughput: no disponible. Al tratarse de un único forward pass sin generación autoregresiva, la latencia esperada es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (decisión de asignación de recursos Kubernetes). Las alternativas habituales en este dominio son heurísticas y herramientas de recomendación basadas en histórico (por ejemplo, Vertical Pod Autoscaler de Kubernetes), no modelos de lenguaje adaptados. Comparativa frente a estas:

| Aspecto | rightsize-decision-qwen3-1.7b-job-only | Vertical Pod Autoscaler (referencia) |
|---|---|---|
| Enfoque | Modelo aprendido sobre Qwen3-1.7B + pointer network | Estadísticas de uso histórico por contenedor |
| Entrada | Código, pod spec, entradas e histórico | Métricas de consumo observadas |
| Salida | Memoria, CPU y GPU sugeridas en un forward pass | Recomendaciones de requests/limits |
| Ámbito | Pods Job (esta ablación) | Cualquier workload |
| Licencia | Apache 2.0 | Apache 2.0 (proyecto Kubernetes) |
| Despliegue | Script Python con torch/peft | Componente del clúster |

No hay datos de benchmarks comparativos entre ambos enfoques en la información disponible.

## Limitaciones y advertencias

- Modelo de nicho: solo decide recursos para pods de tipo Job; no debe usarse para otros workloads ni como modelo de propósito general.
- Solo inglés: los prompts y opciones están en inglés.
- Degradación fuera de distribución: el regret en `unseen` es entre dos y tres veces mayor que en `test`, lo que desaconseja confiar en él sin validación en clústeres propios.
- Riesgo de infrapetición: una recomendación demasiado ajustada puede provocar OOMKilled o throttling; conviene usar el modelo como sugerencia con validación humana o límites de seguridad.
- Sin verificación independiente: las métricas del model-index están marcadas como no verificadas y proceden del propio autor.
- Contexto limitado a 3.072 tokens con truncado por la izquierda; prompts más largos pierden información del inicio.
- Dependencia de un script propio (`rightsize_pointer.py`) para la inferencia; no es un modelo estándar de `transformers` que se cargue directamente con `AutoModel`.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propios términos que conviene revisar.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto libre), pero sí de puntuaciones erróneas sobre opciones no presentes en el contexto.
- El repositorio incluye múltiples semillas y folds; usar la rama `main` sin comprobar la variante puede dar resultados distintos a los reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-decision-qwen3-1.7b-job-only
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Union.ai: https://union.ai
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
