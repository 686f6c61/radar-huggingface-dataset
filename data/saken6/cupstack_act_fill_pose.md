# saken6/cupstack_act_fill_pose

## Resumen

`cupstack_act_fill_pose` es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada desde cero con LeRobot 0.4.4 para la tarea de apilado de vasos `HCIS-CupStacking-SingleArm-v0`, dentro del curso Physical AI (TAICA, otoño 2026). El modelo aprende a partir de 110 demostraciones del dataset `saken6/cupstack_fill_light` (episodios 0-112 excluyendo 71, 85 y 99) y se distribuye en formato safetensors bajo la librería `lerobot`, con un total de 51.673.736 parámetros de pesos completos y un tamaño de repositorio de 0,4 GB.

A diferencia de un LLM, no es un modelo de lenguaje: es una política de imitación que mapea observaciones visuales y de estado del robot a secuencias de acciones (chunks de 100 pasos) para ejecutar la tarea de apilar vasos con un brazo robótico. Su relevancia radica en que sirve como referencia reproducible de entrenamiento ACT con datos sintéticos generados en Isaac Sim, con logs de evaluación públicos en el repositorio del autor.

El checkpoint principal (`step-040000`, 40.000 actualizaciones) obtiene 17/50 aciertos con semilla 42 y 81/150 con semillas held-out (101, 202, 303). Existe un segundo checkpoint (`step-060000`) reanudado desde el de 40.000 que no fue evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (chunk size de 100 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de imitación que combina un codificador visual con un transformer que predice bloques de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación de horizonte largo. En este caso el chunk size es de 100 pasos de acción.

El entrenamiento se realizó desde cero con LeRobot 0.4.4, batch size 8, learning rate 1e-5 y semilla 1000, sobre 110 demostraciones del dataset `saken6/cupstack_fill_light` (episodios 0-112 excepto 71, 85 y 99). El dataset está asociado a simulaciones en Isaac Sim. El checkpoint principal corresponde a 40.000 actualizaciones; el checkpoint de 60.000 se reanudó desde el de 40.000 y no cuenta con evaluación publicada. No se dispone de información sobre composición del dataset, número de tokens (no aplica) ni técnicas de RLHF/DPO.

## Capacidades

- Ejecución de la tarea de apilado de vasos `HCIS-CupStacking-SingleArm-v0` con un brazo robótico en simulación.
- Política de imitación que genera chunks de 100 acciones a partir de observaciones.
- Integración nativa con el ecosistema LeRobot (carga directa vía `lerobot` y safetensors).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Evaluación de políticas ACT en simulación: usar el checkpoint `step-040000` como línea base reproducible para comparar variantes de arquitectura o hiperparámetros en la tarea de apilado de vasos, gracias a los logs de evaluación públicos del autor.
- Generación de datos sintéticos en Isaac Sim: emplear la política como generador de trayectorias para aumentar el dataset `cupstack_fill_light` con demostraciones adicionales etiquetadas.
- Estudio de robustez a semillas: las evaluaciones con semillas 42, 101, 202 y 303 permiten analizar la varianza de la política antes de desplegarla en un entorno físico.
- Benchmark de entrenamiento desde cero con LeRobot: el modelo sirve como referencia de configuración (batch 8, lr 1e-5, chunk 100, seed 1000) para reproducir el pipeline en otras tareas de manipulación.
- Docencia e investigación en robótica: material didáctico para el curso Physical AI (TAICA) que ilustra el ciclo completo dataset-dataset sintético-entrenamiento-evaluación con ACT.
- Pruebas de integración de LeRobot en pipelines propios: validar la carga de checkpoints safetensors y la ejecución de políticas ACT dentro de un entorno de simulación antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

| Checkpoint | Actualizaciones | Semilla 42 | Semillas held-out (101, 202, 303) |
|---|---|---|---|
| `step-040000` (principal) | 40.000 | 17/50 | 81/150 |
| `step-060000` | 60.000 (reanudado desde 40.000) | no evaluado | no evaluado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 51,7 M de parámetros en safetensors (0,4 GB de repositorio) la huella en memoria es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090 y GPUs de datacenter (A100, H100) si se ejecuta junto con el simulador.
- Cabe en GPU consumer: sí, por el tamaño del modelo; el requisito real de VRAM vendrá del simulador (Isaac Sim) o del entorno de ejecución, no de la política.
- Opciones de despliegue: carga mediante la librería `lerobot` (formato safetensors); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saken6/cupstack_act_fill_pose` | 51.673.736 | no disponible (chunk 100) | 17/50 (seed 42); 81/150 (held-out) | no disponible | Hugging Face |
| Otras políticas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente para la tarea `HCIS-CupStacking-SingleArm-v0`; no generaliza a otras tareas sin reentrenamiento.
- El rendimiento es moderado: 17/50 con semilla 42 y 81/150 en semillas held-out, lo que indica una tasa de éxito limitada y sensible a la semilla.
- El checkpoint `step-060000` no ha sido evaluado, por lo que no se recomienda su uso en producción sin validación previa.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; conviene contactar con el autor antes de reutilizarlo.
- Entrenado sobre datos sintéticos de Isaac Sim; el rendimiento en un robot físico puede degradarse por la brecha sim-to-real.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es lingüístico; estas categorías no aplican.
- No hay información sobre cuantizaciones ni sobre latencias de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saken6/cupstack_act_fill_pose
- Dataset asociado: https://huggingface.co/datasets/saken6/cupstack_fill_light
- Código y logs de evaluación: https://github.com/midnightsun6/physical-ai26-course-project
