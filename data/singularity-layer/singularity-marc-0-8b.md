# singularity-layer/Singularity-MARC-0.8B

## Resumen

Singularity-MARC-0.8B es un modelo de lenguaje de 0,8 mil millones de parámetros desarrollado por singularity-layer, obtenido mediante post-entrenamiento de Qwen/Qwen3.5-0.8B con la herramienta Halo sobre el conjunto de datos MARC-train. Su propósito no es la generación de texto generalista, sino la selección de servicios para agentes de software: el modelo debe emitir una decisión estructurada entre elegir un único servicio, construir un DAG de flujo de trabajo, abstenerse o solicitar aclaración, respetando restricciones duras y blandas y evidencia del mundo real.

El modelo cubre la selección entre servicios REST, MCP (Model Context Protocol), x402, GraphQL, CLI y servicios cloud, lo que lo sitúa en la capa de orquestación de agentes más que en la de razonamiento conversacional. Está asociado a la competición White Circle Halo (pista `ft-hf`) y tiene un modelo hermano, Singularity-xMESH-0.8B.

Es relevante por su enfoque acotado: en lugar de competir en benchmarks generales, ataca un problema concreto de los sistemas agénticos (qué herramienta invocar y cuándo abstenerse) con un modelo pequeño desplegable en hardware modesto. No obstante, en el momento de redactar esta ficha la model card indica explícitamente que fue preparada antes del entrenamiento y que no se reporta ninguna métrica hasta que se mida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-0.8B; arquitectura del base no detallada en la informacion) |
| Parametros totales | 0,8B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se somete a post-entrenamiento con Halo (repositorio github.com/whitecircle/halo) sobre el dataset singularity-layer/MARC-train. La model card no detalla la arquitectura interna del base (tipo de transformer, atención, número de capas) ni el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica si Halo introduce decodificación restringida, plantillas de decisión o algún esquema de verificación de restricciones.

La innovación declarada es la formulación de la tarea: el modelo debe producir una de cuatro salidas (selección única, DAG de workflow, abstención o aclaración) bajo restricciones duras y blandas, evaluándose en MARC-eval-unseen con métricas específicas de decisión (exact decision match, tasa de violación de restricciones duras, precisión y recall de abstención, exactitud de workflow y calibración ECE/Brier). No se aportan detalles sobre cómo se construyen esas restricciones ni sobre el proceso de anotación.

## Capacidades

- Selección de servicios para agentes de software entre REST, MCP, x402, GraphQL, CLI y servicios cloud.
- Construcción de DAG de flujo de trabajo multi-servicio (workflow exact match como métrica objetivo).
- Abstención calibrada cuando la evidencia es insuficiente o las restricciones son incompatibles.
- Solicitud de aclaración al usuario o al orquestador ante ambigüedad.
- Razonamiento bajo restricciones duras (p. ej. compatibilidad, permisos) y blandas (p. ej. coste, latencia).
- Uso de evidencia del mundo real para fundamentar la decisión.
- Capacidad multilingüe: limitada al inglés según la model card.
- Soporte de tool calling: no confirmado explícitamente; la tarea es de selección de herramientas, no de invocación directa.
- Modo thinking: no disponible en la información.

## Casos de uso

- Orquestación de agentes en producción: dado un objetivo y un catálogo de servicios, el modelo emite la selección o el DAG que el runtime ejecuta, reduciendo la lógica de enrutamiento codificada a mano.
- Enrutamiento de peticiones en pasarelas de API: elegir entre endpoints REST, GraphQL o CLI según restricciones de latencia y coste declaradas en el catálogo.
- Integración con pagos x402: seleccionar el servicio de pago adecuado y abstenerse cuando el coste supere un umbral, usando la calibración ECE/Brier como señal de confianza.
- Selección de herramientas MCP en asistentes de código: decidir qué servidor MCP invocar para una tarea de desarrollo y pedir aclaración si el objetivo es ambiguo.
- Automatización de operaciones cloud: construir un workflow de varios pasos entre servicios cloud respetando restricciones de permisos y región.
- Control de calidad de catálogos de servicios: usar la tasa de violación de restricciones duras como test automático de compatibilidad de un catálogo antes de publicarlo.
- Filtrado previo en pipelines agénticos: descartar servicios inviables antes de una llamada costosa a un modelo mayor, aprovechando el tamaño de 0,8B para baja latencia.

## Benchmarks y rendimiento

La model card declara las métricas objetivo sobre MARC-eval-unseen, pero todos los valores figuran como TBD (pendientes) tanto para el base como para el modelo ajustado:

| Metrica (MARC-eval-unseen) | Qwen3.5-0.8B (base) | Singularity-MARC-0.8B |
|---|---|---|
| Exact decision match | TBD | TBD |
| Hard-constraint violation rate | TBD | TBD |
| Abstention precision / recall | TBD | TBD |
| Workflow exact match | TBD | TBD |
| ECE / Brier | TBD | TBD |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de 0,8B, en fp16 rondaría 1,6 GB de pesos más overhead de contexto y KV cache, y en cuantización de 4 bits podría situarse por debajo de 1 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo tipo RTX 3060/4060/4090, pero no hay validación publicada.
- Cabe en GPU de consumo: probable por el tamaño, sin confirmación oficial.
- Opciones de despliegue: no disponible (no se especifican vLLM, llama.cpp, Ollama ni TGI, ni el formato de pesos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Singularity-MARC-0.8B | ~0,8B | no disponible | Selección de servicios para agentes | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Generación general | no disponible en esta ficha | Hugging Face |
| Singularity-xMESH-0.8B (hermano) | ~0,8B | no disponible | No detallada | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a tamaño y licencia.

## Limitaciones y advertencias

- Modelo no validado: la model card fue preparada antes del entrenamiento y no reporta ninguna métrica medida; no debe asumirse que el ajuste mejora al base.
- Idiomas: solo inglés declarado; el uso en castellano no está soportado oficialmente.
- Sesgos: no documentados; al derivar de Qwen3.5-0.8B hereda los sesgos del base, no evaluados aquí.
- Riesgo de alucinación: alto en la selección de servicios si el catálogo no se proporciona de forma estructurada; la abstención es precisamente la salvaguarda que el modelo debe aprender y aún no se ha medido su precisión.
- Contexto: longitud no especificada, lo que impide garantizar catálogos grandes o workflows largos.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones propias que conviene verificar.
- Producción: sin receta de entrenamiento, formato de pesos ni comando de reproducción publicados, la reproducibilidad y el despliegue quedan sin garantizar.
- Descargas y likes a cero en el momento de la consulta: ecosistema de validación inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/singularity-layer/Singularity-MARC-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/singularity-layer/MARC-train
- Dataset de evaluación: https://huggingface.co/datasets/singularity-layer/MARC-eval-unseen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo hermano: https://huggingface.co/singularity-layer/Singularity-xMESH-0.8B
- Repositorio Halo: https://github.com/whitecircle/halo
