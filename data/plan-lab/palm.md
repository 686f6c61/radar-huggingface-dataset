# PLAN-Lab/PALM

## Resumen

PALM (Progress-Aware Policy Learning via Affordance Reasoning) es un framework de visión-lenguaje-acción (VLA) para manipulación robótica de horizonte largo, desarrollado por PLAN-Lab. Aborda un problema concreto de los modelos VLA actuales: la falta de mecanismos internos de razonamiento que identifiquen pistas de interacción relevantes para la tarea o que hagan seguimiento del progreso dentro de una subtarea, lo que provoca errores críticos como acciones repetidas, pasos omitidos o terminación prematura.

La propuesta combina dos componentes: destilación de representaciones de affordance complementarias (relevancia del objeto, geometría de contacto, colocación espacial y dinámica del movimiento) que actúan como anclas para el control visuomotor, y la predicción de un progreso continuo dentro de cada subtarea que permite transiciones fluidas entre subtareas. El modelo se publica con licencia MIT y un repositorio de 6,5 GB en Hugging Face.

Según la información disponible, PALM alcanza un 91,8 % de tasa de éxito en LIBERO-LONG, una mejora del 12,5 % en longitud media en CALVIN ABC → D y una mejora de 2x frente a baselines en el mundo real en tres configuraciones de generalización de horizonte largo. No se dispone de detalles sobre arquitectura interna, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Framework VLA (visión-lenguaje-acción) con razonamiento de affordance y predicción de progreso; detalles internos no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (tamaño del repo: 6,5 GB) |

## Arquitectura y entrenamiento

PALM se presenta como un framework VLA que estructura el aprendizaje de política en torno a dos elementos: razonamiento de affordance centrado en la interacción y pistas de progreso por subtarea. El modelo destila representaciones de affordance complementarias que capturan cuatro aspectos: relevancia del objeto, geometría de contacto, colocaciones espaciales y dinámica del movimiento. Estas representaciones sirven como anclas relevantes para la tarea en el control visuomotor.

Para estabilizar la ejecución de horizonte largo, PALM predice un progreso continuo dentro de la subtarea, lo que habilita transiciones entre subtareas sin necesidad de mecanismos externos de segmentación. La información disponible no detalla el backbone concreto (por ejemplo, si emplea un transformer multimodal preentrenado), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Manipulación robótica de horizonte largo en entornos simulados (LIBERO-LONG, CALVIN ABC → D) y en el mundo real.
- Razonamiento de affordance: identificación de relevancia del objeto, geometría de contacto, colocación espacial y dinámica del movimiento.
- Seguimiento de progreso continuo dentro de subtareas, con transiciones automáticas entre subtareas.
- Control visuomotor guiado por representaciones de affordance destiladas.
- Generalización en tres configuraciones de horizonte largo en experimentos reales.
- No se dispone de información sobre soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, modo de razonamiento explícito, visión general o audio.

## Casos de uso

- Manipulación robótica de horizonte largo en simulación: evaluación y entrenamiento de políticas en benchmarks como LIBERO-LONG y CALVIN, donde PALM reporta un 91,8 % de éxito en LIBERO-LONG y una mejora del 12,5 % en longitud media en CALVIN ABC → D.
- Tareas de recogida y colocación multi-paso en el mundo real: el modelo predice progreso continuo dentro de cada subtarea, lo que reduce acciones repetidas y terminaciones prematuras en secuencias largas.
- Automatización de laboratorio o almacén con objetos diversos: las representaciones de affordance (relevancia del objeto, geometría de contacto) permiten seleccionar el punto de agarre y la colocación espacial adecuados.
- Integración en pipelines de investigación en robótica: al publicarse con licencia MIT y repositorio en GitHub, puede servir como base para experimentos de generalización en horizonte largo.
- Evaluación comparativa de políticas VLA: los resultados en LIBERO-LONG y CALVIN lo convierten en una referencia para medir mejoras en tareas de múltiples pasos.
- Desarrollo de asistentes robóticos domésticos: la capacidad de encadenar subtareas con transiciones basadas en progreso es adecuada para tareas como preparar una mesa o recoger objetos en secuencia.
- Investigación en razonamiento de affordance: las representaciones destiladas (contacto, colocación, dinámica) pueden reutilizarse en otros modelos de control visuomotor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparación |
|---|---|---|
| LIBERO-LONG | 91,8 % de tasa de éxito | Supera a los baselines evaluados en el paper |
| CALVIN ABC → D | Mejora del 12,5 % en longitud media | Frente a baselines |
| Mundo real (3 configuraciones de generalización de horizonte largo) | Mejora de 2x | Frente a baselines |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni la tabla comparativa detallada del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 6,5 GB, lo que sugiere pesos en precisión mixta o fp16, pero no se confirma el número de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación proporcionada para elaborar una comparativa con alternativas concretas (parámetros, contexto, licencia y disponibilidad de otros modelos VLA). No disponible.

## Limitaciones y advertencias

- Los detalles de arquitectura, parámetros y contexto no están publicados en la información disponible, lo que dificulta estimar requisitos de cómputo y latencia.
- El modelo está orientado específicamente a manipulación robótica; no se documentan capacidades de propósito general (texto, código, matemáticas).
- No se especifican sesgos conocidos ni tasas de alucinación.
- No se documentan idiomas soportados.
- La licencia MIT permite uso comercial, pero se recomienda revisar el repositorio de GitHub y el paper para condiciones adicionales de los datasets y entornos de simulación empleados.
- Los resultados reportados provienen de los autores; no se dispone de evaluaciones independientes en la información proporcionada.
- No se indican restricciones de seguridad ni salvaguardas para despliegue en robots físicos.

## Enlaces

- Hugging Face: https://huggingface.co/PLAN-Lab/PALM
- Paper (arXiv): https://arxiv.org/abs/2601.07060
- Página del proyecto: https://plan-lab.github.io/projects/palm/
- Repositorio GitHub: https://github.com/PLAN-Lab/PALM
