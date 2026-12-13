# TurboFreeze/inkling-2-mini-lookup-grpo

## Resumen

Inkling 2 Mini multi-hop lookup (GRPO) es un adaptador LoRA de tipo PEFT desarrollado por el usuario TurboFreeze sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador está especializado en una tarea muy concreta: resolver consultas de búsqueda multi-salto (multi-hop lookup) sobre tablas sintéticas, es decir, encadenar entre 4 y 10 saltos de referencias para localizar un valor final. Se entrenó con GRPO (Group Relative Policy Optimization) partiendo de un adaptador SFT previo, dentro de la competición White Circle Halo (ft-inkling).

El modelo no es un modelo fundacional ni un chat generalista: es un ajuste fino de bajo rango pensado para una evaluación de coincidencia exacta del siguiente token tras un prefijo `Answer:`, con el esfuerzo de razonamiento del modelo base fijado a cero. Su relevancia es acotada pero interesante para investigación en RL aplicado a tareas de recuperación estructurada y razonamiento multi-paso, ya que documenta una mejora medible frente al SFT y al modelo base en precisión de coincidencia exacta sobre grafos sintéticos.

El repositorio tiene un tamaño de 0.0 GB (solo pesos del adaptador, no del modelo base), 0 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia Apache 2.0. La información pública disponible es muy limitada: no hay detalles sobre arquitectura del modelo base, número de parámetros, contexto ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parametros totales | No disponible (solo se distribuye el adaptador LoRA; el base no se detalla) |
| Parametros activos | No aplica (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` (revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`) |
| Libreria | peft |
| Dataset de entrenamiento | `TurboFreeze/inkling-multihop-lookup` |
| Checkpoint | Paso 202 |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `thinkingmachines/Inkling-2-Mini` mediante PEFT LoRA, por lo que la arquitectura subyacente es la del modelo base (no documentada en la información disponible). El entrenamiento combina dos fases: un calentamiento SFT (adaptador `TurboFreeze/inkling-2-mini-lookup-sft`, revisión `194eb6b14cd946b3327c09f8dc9d5f841cce406e`) y una fase posterior de GRPO con recompensa mixta (mixed-reward) sobre 202 grupos de rollouts, correspondientes a tareas de lookup de 4 a 6 saltos. El checkpoint publicado es el paso 202, seleccionado como el mejor de la competición.

La innovación técnica principal es el uso de GRPO con recompensa exact-match offline sobre grupos de rollouts, aplicado a una tarea de recuperación multi-salto con tablas barajadas. La evaluación se realiza midiendo la coincidencia exacta del siguiente token tras un prefijo `Answer:`, con el esfuerzo de razonamiento del modelo base fijado a cero, lo que implica que el adaptador debe resolver la tarea sin cadena de pensamiento explícita. No se documentan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el algoritmo de RLHF/DPO más allá de GRPO.

## Capacidades

- Resolución de consultas de búsqueda multi-salto (multi-hop lookup) sobre tablas sintéticas, con cadenas de 4 a 10 saltos.
- Recuperación de un valor final a partir de referencias encadenadas en grafos sintéticos con tablas barajadas.
- Evaluación de coincidencia exacta del siguiente token tras el prefijo `Answer:`.
- Funcionamiento con esfuerzo de razonamiento a cero (sin cadena de pensamiento explícita) en la evaluación documentada.
- Entrenamiento con recompensa mixta (mixed-reward) en grupos de rollouts, lo que sugiere cierta robustez ante variaciones de la tarea.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación en RL aplicado a recuperación estructurada: el adaptador sirve como referencia reproducible para estudiar cómo GRPO con recompensa exact-match mejora tareas de lookup multi-salto frente a SFT y al modelo base.
- Evaluación de pipelines de razonamiento multi-paso: permite medir la precisión de coincidencia exacta en cadenas de 7 a 10 saltos sobre grafos sintéticos, útil para comparar estrategias de entrenamiento.
- Benchmarking de adaptadores LoRA: al publicarse junto al SFT y al base, facilita comparaciones controladas de técnicas de ajuste fino en una tarea acotada.
- Prototipado de sistemas de resolución de referencias encadenadas: puede integrarse como componente de un pipeline que resuelva consultas sobre tablas de metadatos o índices jerárquicos.
- Docencia y experimentación con PEFT: el adaptador es un ejemplo compacto de cómo cargar un LoRA sobre un base concreto y evaluar con el procesador del base.
- Reproducción de la competición White Circle Halo: sirve como checkpoint de referencia para quienes quieran replicar o superar los resultados en la tarea ft-inkling.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre tres semillas de fixtures reservadas, con 7 a 10 saltos, tablas barajadas y cinco opciones etiquetadas (precisión de coincidencia exacta):

| Modelo | Precision exact-match (7-10 saltos) |
|---|---|
| Adaptador GRPO (este modelo, paso 202) | 77.67% |
| Adaptador SFT | 67.25% |
| Modelo base `Inkling-2-Mini` | 51.33% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `Inkling-2-Mini`, cuyos parámetros no se documentan. El adaptador LoRA en sí ocupa 0.0 GB en el repositorio.
- GPU recomendadas: no disponible, al no conocerse el tamaño del base.
- ¿Cabe en GPU de consumo? No disponible por la misma razón.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base `thinkingmachines/Inkling-2-Mini` con la librería `peft` y el procesador del base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para lookup multi-salto) ni datos de parámetros, contexto o rendimiento de alternativas. La única comparación documentada es interna: este adaptador frente al SFT y al modelo base en la tarea de lookup.

## Limitaciones y advertencias

- Especialización extrema: el adaptador está entrenado exclusivamente para lookup multi-salto sobre tablas sintéticas; no se documentan capacidades generales de chat, código, matemáticas o visión.
- Evaluación limitada: los resultados (77.67% frente a 67.25% del SFT y 51.33% del base) provienen de tres semillas de fixtures reservadas con grafos sintéticos y cinco opciones, no de benchmarks estándar ni de datos reales.
- Dependencia del base: requiere cargar `thinkingmachines/Inkling-2-Mini` en la revisión exacta `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`; otras revisiones pueden romper la compatibilidad del adaptador.
- Configuración de evaluación específica: la métrica se define con esfuerzo de razonamiento a cero y prefijo `Answer:`; el comportamiento fuera de ese protocolo no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de lookup, un fallo de recuperación puede producir una respuesta plausible pero incorrecta.
- Sesgos: no documentados.
- Idiomas: no documentados; no se puede asumir soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener sus propias condiciones que conviene verificar.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin validación externa ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/TurboFreeze/inkling-2-mini-lookup-grpo
- Adaptador SFT de calentamiento: https://huggingface.co/TurboFreeze/inkling-2-mini-lookup-sft/tree/194eb6b14cd946b3327c09f8dc9d5f841cce406e
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/TurboFreeze/inkling-multihop-lookup
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
