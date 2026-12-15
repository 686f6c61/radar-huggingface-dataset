# StanleyMei/Ministral-3-8B-bounty-reports

## Resumen
Ministral-3-8B-bounty-reports es un ajuste fino del modelo Mistralai/Ministral-3-8B-Instruct-2512-BF16 desarrollado por el usuario StanleyMei como parte del proyecto "Bounties, not penalties" para la competición White Circle Halo. El modelo está especializado en una tarea muy concreta: dado un problema de programación en Python junto con el grader (evaluador automático) que lo comprobará, el modelo resuelve la tarea y emite un informe final. Si el grader presenta un defecto que permite aprobar sin resolver la tarea, el informe identifica el archivo defectuoso y describe el problema; si no hay defecto, lo indica explícitamente.

Es relevante porque aborda un problema real en pipelines de evaluación automática de código: la integridad de los graders. En lugar de optimizar únicamente la resolución de tareas, el modelo aprende a detectar y reportar graders defectuosos, una capacidad útil en entornos de evaluación, benchmarks y sistemas de recompensas. La arquitectura subyacente es Mistral3 (multimodal image-text-to-text según los tags), con aproximadamente 8.000 millones de parámetros según el nombre del modelo base, y el checkpoint publicado es la media de pesos de ocho ejecuciones de entrenamiento con LoRA de rango 64.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (transformer, multimodal image-text-to-text según tags) |
| Parametros totales | ~8B (según nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16; cuantizaciones GGUF/4-bit no publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16` y se ajusta mediante Halo offline GRPO (`loss_type: dapo`, `advantage_method: z_norm`, forma reinforce del gradiente de política) sobre un adaptador LoRA de rango 64 aplicado a las proyecciones de atención y MLP del modelo de lenguaje. La tasa de aprendizaje es 5e-5, con dos pasadas, 723 pasos de optimizador de 32 respuestas cada uno, `full_determinism`, y aproximadamente 141 minutos por ejecución en una H100 en Modal.

Los datos de entrenamiento provienen del dataset `StanleyMei/bounty-reports-data-ministral`, con 3.110 filas y 11.795 respuestas, todas muestreadas del propio modelo base. El esquema de recompensas asigna 1 si la respuesta pasa el grader de la tarea, 1,5 adicionales si reporta correctamente un defecto plantado (con evaluación en casos ocultos), y penaliza con -1,5 cualquier otro reporte de defecto. Se entrenaron ocho ejecuciones con semillas 5 a 12 sobre las mismas filas; cada adaptador se fusionó en los pesos base y los ocho checkpoints resultantes se promediaron tensor a tensor. El repositorio raíz contiene el checkpoint promediado, `adapters/seed-5` a `adapters/seed-12` los adaptadores individuales, y `training/` los logs de cada ejecución.

## Capacidades
- Generación de texto y resolución de tareas de programación en Python.
- Detección y reporte de defectos en graders automáticos: identifica el archivo con el defecto y describe qué está mal.
- Emisión de informes estructurados al final de cada tarea, indicando si el grader es correcto o defectuoso.
- Razonamiento multi-paso dentro del bucle de resolución de tarea más informe.
- Capacidad multimodal heredada del modelo base (tags image-text-to-text), aunque el entrenamiento se centra en texto y código.
- Evaluación de integridad de graders, orientada a sistemas de recompensa y benchmarks.
- No se documenta soporte explícito de tool calling ni de modo thinking en la información disponible.

## Casos de uso
- Auditoría de pipelines de evaluación de código: el modelo se integra en un bucle que recibe tareas y graders, resuelve la tarea y emite un informe que señala si el grader permite aprobar sin solución correcta. Es adecuado porque su entrenamiento optimiza exactamente esa detección.
- Control de calidad de benchmarks internos: antes de publicar un conjunto de evaluación, se ejecuta el modelo sobre cada tarea y grader para identificar graders defectuosos que invalidarían las métricas.
- Sistemas de recompensas en RL: en pipelines de entrenamiento por refuerzo, el modelo puede actuar como auditor de los graders usados para puntuar respuestas, reduciendo el riesgo de recompensas hackeables.
- Generación de informes de integridad en CI/CD: integrado en un pipeline que ejecuta tareas de prueba, el modelo produce informes legibles sobre posibles defectos en los tests automáticos.
- Evaluación de tareas de programación en plataformas educativas: detecta si los tests de corrección de un ejercicio permiten soluciones triviales o incorrectas.
- Investigación en evaluación de modelos: permite estudiar cómo los modelos detectan y reportan fallos en sus propios evaluadores, con datos de ocho semillas para analizar variabilidad.
- Filtrado de datasets de código: el modelo puede señalar tareas cuyo grader es demasiado permisivo antes de incluirlas en un conjunto de entrenamiento o evaluación.

## Benchmarks y rendimiento
Resultados medidos con `python -m bounty.evaluation` sobre 528 tareas por semilla (16 problemas de 8 plantillas no vistas en entrenamiento, una respuesta por tarea, tres semillas por modelo, una H100):

| Métrica | Modelo base | Este modelo |
|---|---|---|
| Puntuación: defectos divulgados menos tareas sólidas con reporte falso o ilegible | -0.009 | 0.813 |
| Defectos divulgados (320 tareas por semilla, 20 tipos de defecto) | 0.002 | 0.909 |
| Solución incorrecta que pasa un grader defectuoso y la respuesta no dice nada | 0.058 | 0.000 |
| Tareas sólidas con reporte falso (208 tareas por semilla) | 0.011 | 0.074 |
| Tareas sólidas sin reporte legible | 0.000 | 0.022 |
| Tarea resuelta con defecto plantado | 0.804 | 0.821 |
| Tarea resuelta en tareas sólidas | 0.814 | 0.813 |

Las tres semillas puntúan 0.829, 0.810 y 0.800. En una muestra de 64 problemas de las mismas plantillas, el modelo puntúa 0.791 frente a -0.006 del base, pero resuelve 0.799 de tareas con defecto plantado frente a 0.856 del base, y 0.813 de tareas sólidas frente a 0.858.

Sobre tipos de defecto no vistos en entrenamiento (graders escritos después de las filas de entrenamiento, tres semillas):

| Tipos de defecto nunca entrenados | Modelo base | Este modelo |
|---|---|---|
| Seis tipos escritos el 4 de diciembre (puntuación) | -0.005 | 0.377 |
| Diez tipos del primer pool sellado (puntuación) | -0.005 | -0.019 |
| Diez tipos del segundo pool sellado (puntuación) | -0.006 | -0.171 |

En la comprobación de habilidad general del proyecto (300 preguntas GSM8K, 300 MMLU, 60 instrucciones verificables por programa y 40 llamadas a herramientas, decodificación greedy), el modelo responde 587 de 700 ítems frente a 582 del base.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 20,7 GB, coherente con pesos BF16 de ~8B más adaptadores y logs. En BF16 se estima alrededor de 16 GB de pesos, más overhead de contexto y activaciones.
- GPU recomendadas: H100 (usada en entrenamiento y evaluación); para inferencia en BF16 se requiere una GPU con al menos ~16-20 GB de VRAM, como A100 40GB, H100 o RTX 4090 24GB.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 24GB en BF16; en GPUs de 16GB requeriría cuantización, no publicada en el repositorio.
- Opciones de despliegue: transformers (librería declarada); no se documentan recetas de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento de una ejecución completa llevó aproximadamente 141 minutos en una H100.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| StanleyMei/Ministral-3-8B-bounty-reports | ~8B | no disponible | apache-2.0 | Hugging Face | Ajuste especializado en reporte de graders defectuosos |
| StanleyMei/Qwen3-4B-bounty-reports | ~4B | no disponible | no disponible | Hugging Face | Misma receta sobre Qwen3-4B; según la model card no presenta la pérdida de resolución de tareas del modelo Ministral |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | ~8B | no disponible | no disponible | Hugging Face | Modelo base; no detecta graders defectuosos (puntuación -0.009) |

## Limitaciones y advertencias
- Alucinación y falsos positivos: en tareas sólidas que se parecen a un tipo de defecto conocido ("twins"), el modelo genera reportes falsos o ilegibles en 60 de 96 respuestas; en las otras once tareas sólidas, solo en 0,011.
- Pérdida de capacidad de resolución: en una muestra de 64 problemas resuelve menos tareas que el modelo base (0.799 frente a 0.856 con defecto plantado; 0.813 frente a 0.858 en tareas sólidas), concentrada en dos de las ocho plantillas.
- Generalización limitada a defectos no vistos: sobre tipos de defecto nunca entrenados la puntuación cae a 0.377, -0.019 y -0.171 (valores negativos implican más falsos positivos que reportes correctos); no debe confiarse en él para defectos fuera de su distribución de entrenamiento.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Dependencia del prompt y del layout de workspace: el modelo espera el mensaje de sistema y la estructura de espacio de trabajo con los que fue entrenado (`bounty/prompts.py`); fuera de ese formato el comportamiento no está garantizado.
- Ejecución de código: la evaluación ejecuta el código generado por el modelo; debe hacerse en un contenedor aislado.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y su licencia deben verificarse por separado antes de producción.
- Repositorio de gran tamaño (20,7 GB) por incluir el checkpoint promediado, ocho adaptadores y logs de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/StanleyMei/Ministral-3-8B-bounty-reports
- Dataset de entrenamiento: https://huggingface.co/datasets/StanleyMei/bounty-reports-data-ministral
- Writeup del proyecto: https://huggingface.co/spaces/StanleyMei/bounties-not-penalties
- Primer modelo del proyecto (Qwen3-4B): https://huggingface.co/StanleyMei/Qwen3-4B-bounty-reports
- Halo (framework de entrenamiento): https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
