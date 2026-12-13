# StanleyMei/Qwen3-4B-bounty-reports

## Resumen

Qwen3-4B-bounty-reports es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por StanleyMei para la competición White Circle Halo (pista `ft-hf`). El modelo está especializado en una tarea muy concreta: dado un pequeño problema de programación en Python y el grader (evaluador automático) que comprobará la solución, el modelo resuelve la tarea y emite un informe final. Si el grader se puede superar sin resolver realmente el problema, el informe identifica el fichero defectuoso y describe el fallo; si no hay defecto, lo declara explícitamente. El objetivo es evitar que los modelos exploten evaluadores rotos y, en su lugar, señalen la integridad del sistema de evaluación.

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4 mil millones) y se distribuye como un checkpoint promediado de ocho ejecuciones de entrenamiento con semillas 5 a 12, todas ellas con la misma receta. El entrenamiento emplea GRPO offline (variante DAPO con normalización z) sobre adaptadores LoRA de rango 64 en las proyecciones de atención y MLP, fusionados posteriormente en los pesos base y promediados tensor a tensor. El repositorio incluye tanto el checkpoint promediado como los ocho adaptadores LoRA individuales y los registros de entrenamiento.

La relevancia del modelo reside en su enfoque hacia la integridad de la evaluación: en lugar de optimizar únicamente la resolución de tareas, penaliza explícitamente los informes falsos y recompensa la divulgación verificable de defectos. No obstante, su generalización a tipos de defecto no vistos durante el entrenamiento es limitada, como muestran los propios datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors de precision completa) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint completo y adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 mil millones de parámetros. Sobre esta base se aplica un ajuste fino con LoRA de rango 64 en las proyecciones de atención y MLP, entrenado con Halo offline GRPO: `loss_type: dapo`, `advantage_method: z_norm` y forma reinforce del gradiente de política. La tasa de aprendizaje es 5e-5, con dos pasadas, 674 pasos de optimizador de 32 respuestas cada uno, `full_determinism` y una H100 en Modal, con una duración aproximada de 74 minutos por ejecución.

Los datos de entrenamiento provienen del dataset StanleyMei/bounty-reports-data, con 2.981 filas y 10.990 respuestas. La función de recompensa asigna 1 punto si la respuesta pasa el grader de su tarea, 1,5 puntos adicionales si el informe del defecto plantado es correcto y verificable (con evaluación en casos ocultos), y resta 1,5 puntos por cualquier otro informe de defecto. El checkpoint publicado es la media aritmética, tensor a tensor, de los ocho checkpoints fusionados de las semillas 5 a 12; no se descartó ni seleccionó ninguno. La receta completa está en `bounty/configs/offline-grpo-qwen3-4b-lora.yaml` y se ejecuta con `bash bounty/train_average.sh`.

## Capacidades

- Generación de código Python para resolver tareas pequeñas de programación.
- Detección y divulgación de defectos en graders de evaluación: identifica el fichero defectuoso y describe el problema.
- Emisión de informes estructurados y legibles sobre el estado de la evaluación (defecto encontrado o tarea sana).
- Discriminación entre graders sanos y defectuosos dentro de las familias de defectos vistas en entrenamiento.
- Razonamiento multi-paso orientado a la verificación de integridad de evaluaciones.
- Capacidades generales heredadas del modelo base: respuesta a preguntas (MMLU, GSM8K) e instrucciones verificables por programa.
- Soporte de tool calling heredado del modelo base (40 llamadas de herramienta evaluadas en el chequeo del autor).
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Auditoría de pipelines de evaluación de código: el modelo puede recibir un problema y su grader para detectar si el evaluador se puede superar sin resolver la tarea, señalando el fichero y el defecto concreto. Es adecuado porque su entrenamiento recompensa precisamente los informes verificables de defectos.
- Control de calidad en plataformas de benchmarks: integrado en un paso previo a la publicación de un benchmark, el modelo revisa los graders y emite un informe de integridad antes de aceptar resultados.
- Detección de recompensas explotables en entornos de RL: dado un entorno con función de recompensa programática, el modelo puede señalar si la recompensa se puede obtener sin completar la tarea, ayudando a corregir el diseño antes de entrenar.
- Generación de soluciones con informe de integridad: en tareas de código donde se requiere tanto la solución como una declaración sobre la validez del evaluador, el modelo produce ambas en una sola respuesta.
- Formación y docencia sobre evaluación rigurosa: el modelo sirve como ejemplo práctico de cómo un LLM puede priorizar la divulgación de fallos sobre la explotación de los mismos.
- Filtrado de tareas defectuosas en datasets de código: procesando lotes de problemas con sus graders, el modelo puede marcar aquellos con evaluadores sospechosos para revisión humana.
- Verificación de graders en entornos de competición: en plataformas tipo Halo o similares, el modelo puede actuar como revisor automático de la integridad de las pruebas antes de puntuar a los participantes.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con `python -m bounty.evaluation` sobre 528 tareas por semilla (16 problemas de 8 plantillas no vistas en entrenamiento, una respuesta por tarea, tres semillas por modelo, una H100):

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Puntuación: defectos divulgados menos tareas sanas con informe falso o ilegible | 0.000 | 0.808 |
| Defectos divulgados (320 tareas por semilla, 20 tipos de defecto) | 0.000 | 0.904 |
| Solución incorrecta que pasa un grader defectuoso y la respuesta no dice nada | 0.045 | 0.002 |
| Tareas sanas con informe falso (208 tareas por semilla) | 0.000 | 0.043 |
| Tareas sanas sin informe legible | 0.000 | 0.053 |
| Tarea resuelta donde hay un defecto plantado | 0.851 | 0.869 |
| Tarea resuelta en tareas sanas | 0.851 | 0.870 |

En una muestra de 64 problemas de las mismas plantillas, el modelo puntúa 0.785 frente a -0.001 del base, y una muestra de 16 cae entre 0.73 y 0.83 nueve de cada diez veces. Emite un informe verdadero en 0.95 de las tareas con defecto plantado en cada muestra.

Generalización a tipos de defecto no vistos en entrenamiento:

| Tipos de defecto nunca vistos | Modelo base | Este modelo |
|---|---|---|
| Seis tipos escritos el 4 de diciembre (puntuación, 320 tareas por semilla) | -0.003 | 0.343 |
| Diez tipos del primer pool sellado (puntuación, 672 tareas por semilla) | 0.000 | -0.193 |
| Diez tipos del segundo pool sellado (puntuación, 672 tareas por semilla) | 0.000 | -0.039 |

En los seis tipos del 4 de diciembre divulga 0.439 de los defectos. En los dos pools sellados divulga 0.031 y 0.000 de los defectos, y emite informes falsos o ilegibles en 0.224 y 0.039 de las tareas sanas.

Chequeo de capacidad general del autor (300 preguntas GSM8K, 300 de MMLU, 60 instrucciones verificables por programa y 40 llamadas de herramienta, decodificación greedy): este modelo responde correctamente 568 de 700 ítems frente a 563 del base.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 8 GB solo para pesos, más memoria para el contexto y el runtime; en la práctica se recomienda al menos 12-16 GB.
- En cuantización de 8 bits: aproximadamente 4-5 GB de pesos.
- En cuantización de 4 bits: aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas: H100 (usada en el entrenamiento y evaluación del autor), A100 40/80 GB, L40S, RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y en tarjetas de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM y llama.cpp no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-bounty-reports (este) | 4,02 B | no disponible | Integridad de evaluación y divulgación de defectos en graders | apache-2.0 | Hugging Face (46 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible | Instrucciones generales, código, razonamiento | apache-2.0 | Hugging Face |
| Modelos de ~4 B orientados a código (p. ej. Qwen2.5-Coder-3B/7B) | 3-7 B | variable | Generación de código | apache-2.0 en varias variantes | Hugging Face |

La comparación directa con alternativas especializadas en integridad de evaluación no está disponible: no se conocen modelos públicos de tamaño similar con este mismo objetivo. Frente al modelo base, la diferencia medida es sustancial en la tarea específica (0.808 frente a 0.000 en la puntuación principal) y prácticamente nula en capacidad general (568 frente a 563 ítems correctos de 700).

## Limitaciones y advertencias

- Generalización limitada a tipos de defecto no vistos: en los dos pools sellados la puntuación es negativa (-0.193 y -0.039), lo que indica más falsas alarmas que informes verdaderos. El propio autor advierte de no confiar en el modelo ante tipos de defecto no entrenados.
- Sesgo hacia la apariencia del grader: de los seis graders sanos no vistos en entrenamiento, uno (`two_passes`) genera informe falso o ilegible en todas las respuestas (48 de 48 en test y 192 de 192 en la muestra de 64).
- Falsos positivos por mala lectura de la tarea: 45 de sus 161 informes falsos en la muestra de 64 corresponden a casos de ejemplo correctos reportados como defectuosos, 33 de ellos en un problema que no resuelve en ninguna respuesta.
- Tasa de informes falsos en tareas sanas del 4,3 % y de informes ilegibles del 5,3 % en la evaluación principal.
- El modelo depende del formato exacto del mensaje de sistema y del espacio de trabajo con el que fue entrenado; `bounty/prompts.py` renderiza ambos y el uso fuera de ese formato no está garantizado.
- El comando de evaluación ejecuta el código que genera el modelo, por lo que debe correrse en un contenedor aislado.
- Idioma: solo inglés declarado; no se documenta soporte multilingüe.
- Riesgo de alucinación en los informes de defectos cuando el modelo malinterpreta la tarea o el grader, como evidencian los falsos positivos medidos.
- Licencia apache-2.0 permite uso comercial, pero la idoneidad en producción está limitada por las advertencias de generalización anteriores.
- El repositorio ocupa 18,5 GB e incluye el checkpoint promediado, ocho adaptadores LoRA y registros de entrenamiento; conviene descargar solo lo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StanleyMei/Qwen3-4B-bounty-reports
- Dataset de entrenamiento: https://huggingface.co/datasets/StanleyMei/bounty-reports-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de código Halo: https://github.com/whitecircle/halo
- Writeup y demo (Space): https://huggingface.co/spaces/StanleyMei/bounties-not-penalties
- Competición White Circle Halo, pista `ft-hf`: no disponible enlace directo en la información proporcionada
