# shenjunhao/lightdecision-1-27b

## Resumen

LightDecision-1 27B es un modelo multimodal de decisión desarrollado por el autor shenjunhao, construido como un fine-tune del modelo base Qwen/Qwen3.5-27B. Su propuesta central es distinta a la de un modelo generativo convencional: recibe un estado visual o textual, una consulta y un conjunto de opciones escritas en lenguaje natural, y puntúa todas las opciones conjuntamente en un único forward pass, devolviendo una probabilidad para cada una. La misma interfaz sirve para elegir una acción, comparar respuestas o aplicar una rúbrica de evaluación.

El modelo se presenta como un "modelo de decisión multimodal probabilístico de vocabulario abierto" (open-vocabulary probabilistic multimodal decision model). Esto significa que las opciones candidatas no están restringidas a un conjunto cerrado de etiquetas predefinidas, sino que pueden formularse libremente en texto. Es relevante para tareas de agentes, entornos interactivos y evaluación automática, donde se necesita una señal de probabilidad calibrada en lugar de una generación libre.

Con 27B parámetros, licencia MIT y un tamaño de repositorio de 52,2 GB en safetensors, el modelo se posiciona en la gama alta de modelos abiertos con capacidad de razonamiento sobre imágenes y texto. Su enfoque en puntuación de opciones lo diferencia de los modelos de chat al uso y lo orienta a pipelines de toma de decisiones y benchmarking.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen/Qwen3.5-27B) |
| Parámetros totales | 27B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B, un transformer multimodal de 27B parámetros, y se ofrece como un fine-tune orientado a decisión. La innovación principal no reside en el backbone sino en la interfaz de puntuación: en lugar de generar texto autoregresivamente, el modelo evalúa un conjunto de opciones en lenguaje natural en un solo forward pass y produce una distribución de probabilidad sobre ellas. Esto permite comparar alternativas de forma directa y aplicar rúbricas, y es coherente con la etiqueta "image-text-to-text" del pipeline.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones de decodificación o atención más allá de lo heredado del modelo base. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Puntuación probabilística de opciones en lenguaje natural en un único forward pass, devolviendo una probabilidad por opción.
- Entrada multimodal: acepta estado visual (imágenes) y textual junto con la consulta y las opciones.
- Selección de acciones en entornos interactivos y de agente.
- Comparación de respuestas y aplicación de rúbricas de evaluación.
- Decisión de vocabulario abierto: las opciones no están limitadas a un conjunto cerrado de etiquetas.
- Capacidad de razonamiento multimodal heredada del modelo base Qwen3.5-27B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Selección de acciones en agentes sobre entornos interactivos: el modelo puede recibir el estado actual (observación visual o textual) y un conjunto de acciones candidatas, y devolver la probabilidad de cada una para que el agente elija la más probable. Los resultados en GameWorld sugieren idoneidad para este escenario.
- Evaluación automática de respuestas (LLM-as-a-judge): dada una pregunta, una respuesta y una rúbrica expresada como opciones, el modelo puntúa cada criterio en un solo paso, lo que reduce la latencia frente a la generación libre.
- Robótica y entornos embodied: con entradas visuales y opciones de acción en lenguaje natural, puede emplearse como módulo de política para tareas de manipulación o navegación, como sugiere el benchmark EmbodiedBench-ALFRED.
- Enrutamiento y clasificación abierta: al aceptar opciones en texto libre, sirve para clasificar tickets, correos o consultas en categorías definidas dinámicamente sin reentrenamiento.
- Comparación de candidatos en pipelines de generación: puntuar varias respuestas generadas por otros modelos y elegir la de mayor probabilidad según una consulta y un criterio.
- Toma de decisiones con contexto visual en producción: por ejemplo, inspección de imágenes con opciones de diagnóstico o acción, aprovechando la entrada image-text-to-text.
- Investigación en calibración de modelos de decisión: la salida probabilística y métricas como Soft Brier facilitan estudios de calibración frente a modelos generativos.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; ↑ mayor es mejor):

| Benchmark · Métrica | LightDecision-1 27B | Qwen3.5-27B | WeMM-JEV-27B | Jev 1.14 | Clef-Omni | GPT-6 Luna Decision |
|---|---|---|---|---|---|---|
| GameWorld · Progress ↑ | 41,33 | 24,62 | 33,91 | 30,51 | 22,13 | 36,03 |
| GameWorld · Success rate ↑ | 17,65 | 6,47 | 12,94 | 11,18 | 5,29 | 17,06 |
| EmbodiedBench-ALFRED · Success rate ↑ | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona además métricas Soft Brier, latencia y un "Decision Index", pero los valores concretos no están incluidos en la información proporcionada, por lo que no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 27B en safetensors (52,2 GB en el repo) requiere al menos ~54 GB en FP16/BF16, y del orden de 16-20 GB en cuantización de 4 bits, aunque estas cifras no las confirma el autor.
- GPU recomendadas: para precisión completa, GPU con 80 GB (A100, H100). Para cuantización, GPU consumer de gama alta con 24 GB (RTX 4090) podrían ser suficientes, sin confirmación oficial.
- ¿Cabe en GPU consumer? Probablemente en cuantización, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: al ser safetensors con pipeline image-text-to-text, es compatible con stacks tipo Transformers, vLLM o TGI; no se confirma soporte de llama.cpp/Ollama ni de GGUF.
- Latencia y throughput: no disponibles. La model card menciona una comparación de latencia local, pero los valores no se incluyen en el extracto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightDecision-1 27B | 27B | no disponible | Decisión multimodal probabilística | MIT | Hugging Face |
| Qwen3.5-27B | 27B | no disponible | Multimodal generativo (base) | no disponible | Hugging Face |
| WeMM-JEV-27B | 27B | no disponible | Decisión multimodal (comparado en la card) | no disponible | no disponible |
| Jev 1.14 | no disponible | no disponible | Decisión (comparado en la card) | no disponible | no disponible |

En los benchmarks publicados, LightDecision-1 27B supera a Qwen3.5-27B, WeMM-JEV-27B, Jev 1.14 y Clef-Omni en GameWorld (progress y success rate), y queda ligeramente por encima de GPT-6 Luna Decision en success rate (17,65 frente a 17,06) y por debajo en progress (41,33 frente a 36,03 a favor de LightDecision). Los datos de los competidores son los reportados por el autor.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación y de calibración deficiente: al tratarse de un modelo de puntuación, la fiabilidad de las probabilidades depende del entrenamiento, del que no hay detalles.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado fuera del inglés sin validación previa.
- Longitud de contexto no especificada, lo que impide planificar su uso en conversaciones o documentos largos.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Qwen3.5-27B, de la que depende.
- Los benchmarks publicados proceden del propio autor y se limitan a un subconjunto de tareas; faltan resultados en el extracto para EmbodiedBench-ALFRED y otras métricas.
- No hay confirmación de soporte para cuantización GGUF ni de despliegue en llama.cpp/Ollama, lo que puede limitar su uso en hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/shenjunhao/lightdecision-1-27b
- Paper (arXiv): https://arxiv.org/abs/2611.37375
- Página del proyecto: https://lightdecision.github.io/
- Repositorio GitHub: https://github.com/LightDecision/lightdecision-1
