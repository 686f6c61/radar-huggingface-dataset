# saken6/cupstack_act_base50

## Resumen

`cupstack_act_base50` es una política de robótica basada en la arquitectura ACT (Action Chunking Transformer) entrenada desde cero con la librería LeRobot 0.4.4 por el usuario `saken6`. Su propósito es resolver la tarea de apilado de vasos `HCIS-CupStacking-SingleArm-v0` en el simulador Isaac Sim, dentro del curso Physical AI (TAICA, otoño 2026).

El modelo cuenta con 51.673.736 parámetros en formato safetensors y ocupa 0,2 GB en el repositorio de Hugging Face. Se entrenó durante 40.000 actualizaciones sobre 50 demostraciones del conjunto `saken6/cupstack_base50`, con un tamaño de chunk de 100, batch de 8, tasa de aprendizaje de 1e-5 y semilla 1000.

Es relevante únicamente como artefacto de investigación y reproducción de un experimento docente: la evaluación del propio autor con semilla 42 reporta 0/50 éxitos, por lo que no debe considerarse un modelo funcional para producción ni para uso fuera de su entorno de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot (0.4.4) |
| Pipeline | robotics |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

Se trata de una política ACT (Action Chunking Transformer), un modelo de imitación que predice secuencias de acciones (chunks) a partir de observaciones, en lugar de generar texto. El entrenamiento se realizó desde cero con LeRobot 0.4.4, con un tamaño de chunk de 100 pasos, batch de 8, tasa de aprendizaje de 1e-5 y semilla 1000.

El conjunto de entrenamiento consta de 50 demostraciones del dataset `saken6/cupstack_base50`, recogidas dentro de los rangos por defecto del entorno `HCIS-CupStacking-SingleArm-v0` en Isaac Sim. El autor reporta 40.000 actualizaciones totales. No se documentan detalles sobre aumentos de datos, función de pérdida, preentrenamiento ni técnicas de regularización adicionales.

## Capacidades

- Generación de acciones robóticas por chunk (chunk size 100) para un brazo único en la tarea de apilado de vasos.
- Imitación de políticas a partir de demostraciones (behavior cloning).
- Ejecución dentro del simulador Isaac Sim en el entorno `HCIS-CupStacking-SingleArm-v0`.
- No dispone de capacidades de generación de texto, visión general, código, matemáticas ni razonamiento multi-paso.
- No soporta tool calling ni function calling.
- No soporta agentes ni planificación de largo horizonte más allá del chunk de acciones.
- Capacidades multilingües: no aplica.

## Casos de uso

- Reproducción de experimentos docentes: permite repetir el entrenamiento del curso Physical AI (TAICA, otoño 2026) con los mismos hiperparámetros (chunk 100, batch 8, lr 1e-5, seed 1000) y comparar resultados.
- Estudio de políticas ACT en tareas de manipulación: sirve como línea base para analizar el comportamiento de ACT con 50 demostraciones y 40.000 actualizaciones en un entorno simulado.
- Depuración de pipelines de LeRobot: el modelo y su configuración asociada permiten validar la carga de checkpoints en LeRobot 0.4.4 y el flujo de evaluación en Isaac Sim.
- Análisis de fallos en imitación robótica: dado el resultado de 0/50 en evaluación, es útil como caso de estudio de por qué una política ACT entrenada con pocas demostraciones no generaliza a la tarea.
- Referencia para comparativas de hiperparámetros: permite contrastar el efecto de cambiar chunk size, batch o número de demostraciones frente a otras ejecuciones del mismo entorno.
- Integración en entornos de simulación para pruebas de infraestructura: útil para validar el despliegue de políticas LeRobot en Isaac Sim antes de entrenar modelos con más datos.

## Benchmarks y rendimiento

El autor reporta un único resultado de evaluación en la model card: 0/50 éxitos con semilla 42 en la evaluación del curso. No se han publicado otros resultados de benchmarks en la información disponible.

| Evaluacion | Resultado |
|---|---|
| Curso Physical AI, seed 42 | 0/50 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos safetensors de 0,2 GB, la huella en memoria es reducida, pero no se especifica el requisito del entorno Isaac Sim.
- GPU recomendadas: no disponible; el entrenamiento y la evaluación se realizan en Isaac Sim, cuyos requisitos dependen del simulador y no del modelo.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del checkpoint (0,2 GB) es compatible con GPUs de consumo, pero la simulación Isaac Sim es el factor limitante.
- Opciones de despliegue: LeRobot 0.4.4 como librería principal; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, otras políticas ACT entrenadas con LeRobot sobre tareas de manipulación serían los comparables naturales, pero no se incluyen datos de ninguno en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cupstack_act_base50 | 51.673.736 | no aplica | 0/50 (seed 42) | no disponible | Hugging Face |
| Alternativas ACT | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento nulo en la evaluación reportada: 0/50 éxitos con semilla 42, lo que indica que la política no completa la tarea en el entorno evaluado.
- Entrenada con solo 50 demostraciones y 40.000 actualizaciones, lo que limita la generalización.
- Diseñada exclusivamente para el entorno `HCIS-CupStacking-SingleArm-v0` en Isaac Sim; no es transferible a otros entornos sin reentrenamiento.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- No es un modelo de lenguaje ni multimodal: no admite prompts de texto, visión general ni tool calling.
- Riesgo de sobreajuste a los rangos de recogida por defecto del dataset `saken6/cupstack_base50`.
- Sin documentación sobre sesgos, robustez ante variaciones de cámara, iluminación o posiciones iniciales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saken6/cupstack_act_base50
- Dataset de entrenamiento: https://huggingface.co/datasets/saken6/cupstack_base50
- Código y logs de evaluación: https://github.com/midnightsun6/physical-ai26-course-project
