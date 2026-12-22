# saken6/cupstack_act_arrive_mix

## Resumen

`cupstack_act_arrive_mix` es una política de robótica basada en ACT (Action Chunking Transformer) publicada por el usuario saken6 en Hugging Face bajo la librería LeRobot. No es un modelo de lenguaje, sino un modelo de control motor entrenado desde cero para la tarea de apilado de vasos (`HCIS-CupStacking-SingleArm-v0`) del curso Physical AI (TAICA, otoño 2026), ejecutada en el simulador Isaac Sim.

El modelo se entrenó con 328 demostraciones: 110 procedentes de un rellenado de posiciones de vasos y 218 de un demostrador con compuerta de llegada (*arrival-gated demonstrator*). Emplea una arquitectura ACT con chunking de acciones de tamaño 100, entrenada con LeRobot 0.4.4, lote de 8, tasa de aprendizaje 1e-5 y semilla 1000.

Su relevancia es acotada: se trata de un artefacto de proyecto académico con 0 descargas y 0 likes en el Hub, sin licencia declarada, útil como referencia reproducible de entrenamiento de políticas de imitación en LeRobot más que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.673.736 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |
| Pipeline | robotics |
| Tamaño del repositorio | 0,6 GB |
| Chunk size de acciones | 100 |
| Dataset de entrenamiento | saken6/cupstack_arrive_mix (328 demostraciones) |
| Entorno de simulación | Isaac Sim (`HCIS-CupStacking-SingleArm-v0`) |

## Arquitectura y entrenamiento

La arquitectura es ACT, un transformer de chunking de acciones diseñado para imitación robótica: en lugar de predecir una acción por paso, predice un bloque de 100 acciones futuras condicionado por observaciones visuales y propioceptivas, lo que reduce el error de acumulación y mejora la estabilidad del control. El modelo se entrenó desde cero con LeRobot 0.4.4, con lote de 8, tasa de aprendizaje 1e-5 y semilla 1000.

El entrenamiento utilizó 328 demostraciones mezcladas de dos fuentes: 110 de un rellenado de posiciones de vasos y 218 de un demostrador con compuerta de llegada. La model card reporta tres checkpoints evaluados con semilla 2026 para selección: `step-120000` (46/50, seleccionado), `step-150000` (26/50) y `step-180000` (31/50). El checkpoint seleccionado alcanza 48/50 con semilla 42 y 142/150 en semillas reservadas (101, 202 y 303). No se indica si hubo RLHF, DPO ni otras etapas de ajuste; al ser un modelo de imitación, no aplica en sentido estricto.

## Capacidades

- Control robótico de un brazo para la tarea de apilado de vasos en el entorno `HCIS-CupStacking-SingleArm-v0`.
- Predicción de chunks de 100 acciones por inferencia, lo que permite ejecutar trayectorias más estables que con políticas de acción única.
- Imitación de políticas entrenadas sobre datos mixtos (rellenado de posiciones y demostrador con compuerta de llegada).
- Integración con el ecosistema LeRobot 0.4.4 y el formato safetensors.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Reproducción de experimentos académicos: el modelo sirve como referencia para replicar el entrenamiento de ACT con LeRobot 0.4.4 sobre el dataset `saken6/cupstack_arrive_mix`, dado que la model card documenta hiperparámetros completos (chunk size 100, batch 8, lr 1e-5, seed 1000).
- Evaluación de políticas de imitación en Isaac Sim: permite cargar el checkpoint seleccionado (`step-120000`) y medir la tasa de éxito en la tarea de apilado de vasos con las semillas reportadas (42, 101, 202, 303).
- Estudio de mezcla de datos en robótica: el modelo ilustra el efecto de combinar demostraciones de rellenado de posiciones (110) con demostraciones con compuerta de llegada (218), útil para analizar cómo la composición del dataset afecta la tasa de éxito.
- Selección de checkpoints: los datos de evaluación (46/50 en `step-120000` frente a 26/50 en `step-150000` y 31/50 en `step-180000`) permiten estudiar el sobreentrenamiento y el colapso de rendimiento en políticas ACT.
- Base para fine-tuning en tareas de manipulación similares: al estar en formato LeRobot y safetensors, puede servir como inicialización para otras tareas de un solo brazo con espacio de acción comparable.
- Docencia y prácticas de robótica: el repositorio asociado (`midnightsun6/physical-ai26-course-project`) incluye código y registros de evaluación, lo que facilita su uso como material de curso.

## Benchmarks y rendimiento

Los únicos resultados disponibles son tasas de éxito de la tarea de apilado de vasos, reportadas en la model card:

| Checkpoint | Actualizaciones | Semilla 2026 (selección) | Otras semillas |
|---|---|---|---|
| `step-120000` (principal, seleccionado) | 120.000 | 46/50 | 48/50 (semilla 42); 142/150 (semillas 101, 202, 303) |
| `step-150000` | 150.000 | 26/50 | no disponible |
| `step-180000` | 180.000 | 31/50 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y pesos en safetensors de 0,6 GB en el repositorio, la huella en memoria es reducida y cabe en cualquier GPU con al menos 2-4 GB libres, aunque el requisito real lo marca el simulador Isaac Sim.
- GPU recomendadas: no disponible en la model card; Isaac Sim requiere GPU con soporte RTX (por ejemplo, RTX 4090 o superiores) para renderizado y simulación.
- GPU de consumo: sí cabe en GPU de consumo para la política en sí; la viabilidad depende del entorno de simulación.
- Opciones de despliegue: LeRobot 0.4.4 (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, ACT es una arquitectura de imitación robótica habitual en LeRobot, pero no se han aportado datos de otros checkpoints o políticas para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cupstack_act_arrive_mix` | 51.673.736 | no aplica | 46/50 (semilla 2026); 142/150 en semillas reservadas | no disponible | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una política de imitación entrenada con 328 demostraciones, es esperable que herede los sesgos de distribución de esas demostraciones, pero no se documentan.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es la generalización pobre fuera de la distribución de entrenamiento, no cuantificada.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje ni tiene ventana de contexto; está especializado en una única tarea (`HCIS-CupStacking-SingleArm-v0`).
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier uso fuera de ámbito académico.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, fue creado en diciembre de 2026 y no cuenta con validación externa; los resultados reportados (46/50, 142/150) proceden únicamente de la model card del autor.
- Dependencia del simulador: el entrenamiento y la evaluación se realizaron en Isaac Sim, por lo que el rendimiento en un robot físico no está verificado.
- Selección de checkpoint sensible: el rendimiento cae de 46/50 a 26/50 entre `step-120000` y `step-150000`, lo que indica inestabilidad en el entrenamiento y la necesidad de fijar el checkpoint seleccionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saken6/cupstack_act_arrive_mix
- Dataset: https://huggingface.co/datasets/saken6/cupstack_arrive_mix
- Código y registros de evaluación: https://github.com/midnightsun6/physical-ai26-course-project
- Librería LeRobot: no se proporciona enlace directo en la información disponible.
