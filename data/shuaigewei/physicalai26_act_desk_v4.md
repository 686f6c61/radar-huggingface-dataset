# shuaigewei/physicalai26_act_desk_v4

## Resumen

`shuaigewei/physicalai26_act_desk_v4` es una política robótica basada en Action Chunking Transformer (ACT) desarrollada por el usuario `shuaigewei` sobre la librería LeRobot 0.4.4. Está entrenada para una tarea concreta: que un brazo Franka Panda deposite una taza de café sobre un posavasos sin pasarla por encima de ningún dispositivo electrónico (tarea original denominada "spill-safe transfer", de nivel avanzado).

El modelo se entrenó durante 100.000 pasos sobre el dataset `desk_v4`, en precisión mixta bf16 con una única NVIDIA L4, y se evaluó en Isaac Sim con el paquete de scripts `eval/`. Con 51.673.736 parámetros y un repositorio de 0,2 GB, es un modelo pequeño centrado en control robótico por imitación, no en generación de texto: no lee instrucciones en lenguaje natural ni procesa idiomas.

Su relevancia es de nicho: sirve como referencia reproducible para replicar un pipeline completo de lerobot-ACT (dataset, entrenamiento, métricas, evaluación con intervalos de confianza de Wilson y scripts de despliegue), aunque su utilidad general es muy limitada fuera de ese entorno de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT), transformer con decodificación por chunks de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de observación por frames; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible; pesos en safetensors en bf16 según el entrenamiento en precisión mixta |
| Idiomas soportados | no disponibles (modelo robótico, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política de imitación de tipo transformer que predice un bloque (chunk) de acciones futuras a partir de observaciones visuales y de estado del brazo, en lugar de una acción por paso. En esta versión de LeRobot 0.4.4 se ejecutan 100 acciones por predicción (`n_action_steps`), ajuste que se tomó tras comparar con 50 acciones por predicción en versiones anteriores (`act_desk_v3`).

El entrenamiento duró 100.000 pasos en una sola NVIDIA L4 con precisión mixta bf16 sobre el dataset `shuaigewei/physicalai26_desk_v4`. Los hiperparámetros están en `train_config.json` y las curvas de pérdida en `metrics.csv`. Se entrenó con una única semilla. No se documenta en la información disponible composición detallada del dataset, número de episodios, número de tokens/transiciones ni procesos de RLHF o DPO (no aplican en este tipo de política supervisada). La selección de modelo se hizo con semilla 7 y la evaluación final con semilla 42.

## Capacidades

- Control robótico de manipulación: transporte de una taza y colocación sobre posavasos con una restricción de seguridad (no pasar por encima de dispositivos electrónicos).
- Política de imitación visuomotora basada en chunks de acción (predice 100 acciones por inferencia).
- Evaluado en seis configuraciones de obstáculo en Isaac Sim: `aside`, `free`, `keyboard`, `laptop`, `tablet` y `towel`.
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión generalista ni audio.
- No interpreta instrucciones en lenguaje natural (la tarea está fijada por el dataset de entrenamiento).

## Casos de uso

- Replicación de un pipeline completo lerobot-ACT: el repositorio permite reproducir dataset, entrenamiento, métricas (`metrics.csv`) y evaluación, útil para auditarlo con los scripts de `scripts/experiments/evaluate_policy.py`.
- Investigación en políticas de imitación con restricciones de seguridad: la tarea "spill-safe transfer" ejemplifica cómo evaluar una política frente a una prohibición geométrica (no sobrevolar dispositivos electrónicos) y medir la tasa de éxito por configuración de obstáculo.
- Benchmark comparativo en robótica simulada: sus tasas de éxito en Isaac Sim con intervalos del 95 % (entre el 70 % y el 100 % según escenario) sirven como línea base para comparar nuevas variantes de ACT o de otras políticas.
- Prototipado de flujos de trabajo en LeRobot: el modelo encaja en notebooks y scripts de experimentación con LeRobot 0.4.4 para validar la API de carga de Checkpoint y de inferencia con `n_action_steps=100`.
- Estudio de estabilidad de chunks de acción: comparar ACT con 100 acciones por predicción frente a configuraciones de 50 para analizar el compromiso entre reactividad y coherencia de trayectoria.
- Docencia de robótica por aprendizaje por imitación: por su tamaño contenido (51,7 M de parámetros) y su licencia MIT, es manejable en equipos modestos para demostraciones en simulación.
- Reutilización del dataset `desk_v4`: el modelo viene acompañado de un dataset documentado que puede servir para entrenar variantes y reproducir los experimentos.

## Benchmarks y rendimiento

Evaluación en Isaac Sim (semilla 42 para reporte, 100 acciones por predicción):

| Evaluación | Fichero | Semilla | Acciones por predicción | Éxitos | Intervalo 95 % |
|---|---|---|---|---|---|
| aside | `eval/spill_safe_transfer_aside_eval.py` | 42 | 100 | 23 / 25 | 75 a 98 % |
| free | `eval/spill_safe_transfer_free_eval.py` | 42 | 100 | 25 / 25 | 87 a 100 % |
| keyboard | `eval/spill_safe_transfer_keyboard_eval.py` | 42 | 100 | 22 / 25 | 70 a 96 % |
| laptop | `eval/spill_safe_transfer_eval.py` | 42 | 100 | 46 / 50 | 81 a 97 % |
| tablet | `eval/spill_safe_transfer_tablet_eval.py` | 42 | 100 | 46 / 50 | 81 a 97 % |
| towel | `eval/spill_safe_transfer_towel_eval.py` | 42 | 100 | 24 / 25 | 80 a 99 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; este modelo no es de texto ni de código, y las métricas relevantes son las tasas de éxito por escenario mostradas arriba.

## Requisitos de hardware

- Entrenamiento: una NVIDIA L4 con precisión mixta bf16, 100.000 pasos; se trata de un entrenamiento modesto.
- Inferencia: el tamaño de pesos es de 51,7 M de parámetros (0,2 GB de repositorio), por lo que cabe sobradamente en cualquier GPU consumer (RTX 3050, 3060, 4060, 4090) e incluso en CPU para la inferencia de la política; la simulación con Isaac Sim es la que exige una GPU con soporte RTX.
- GPU recomendadas para el simulador: NVIDIA RTX Ada o superior (L4, RTX 4090, L40S, A10) con drivers e Isaac Sim compatibles; el entrenamiento original usó una L4.
- Opciones de despliegue: los scripts de LeRobot 0.4.4 y el repositorio `physicalai26-verified-demonstrations` (`scripts/experiments/evaluate_policy.py`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_desk_v4 (este modelo) | 51,7 M | no aplica | 22/25 a 46/50 según escenario en Isaac Sim | MIT | Hugging Face (lerobot) |
| act_desk_v3 | no disponible | no aplica | primera evaluación de política de escritorio; usaba 50 acciones por predicción | no disponible | mencionado en la model card |
| Otras variantes de ACT en LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos numéricos de otras políticas comparables en la información proporcionada; la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo simulación: entrenado y evaluado en Isaac Sim; no hay evidencia de transferencia a un brazo Franka físico real.
- Entrenado una única vez y con una sola semilla; no se ha repetido el entrenamiento ni evaluado la varianza entre semillas.
- El modelo no lee la instrucción: la tarea está fijada por el dataset; no sirve para tareas nuevas sin reentrenamiento.
- Sesgo de escenario: el rendimiento varía de 70 a 100 % según el obstáculo (peor en `keyboard`, mejor en `free` y `towel`); el intervalo de 95 % inferior llega hasta el 70 % en el peor caso.
- Decodificación especulativa, cuantización a GGUF/AWQ y otros formatos de despliegue: no disponibles; los pesos son safetensors para lerobot.
- Riesgo de alucinación: no aplica como modelo generativo de texto, pero sí existe el riesgo de trayectorias erróneas en contextos no vistos por el entrenamiento.
- Limitaciones de idioma: no aplica, no es un modelo de lenguaje.
- Licencia MIT: permite uso comercial y modificación; no obstante, el uso comercial real está condicionado a que el modelo se desplegase en un entorno distinto del simulado, cosa no validada.
- El ajuste de 50 a 100 acciones por predicción se realizó después de observar un resultado con la semilla 42, lo que puede introducir un sesgo de selección en los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shuaigewei/physicalai26_act_desk_v4
- Dataset `desk_v4`: https://huggingface.co/datasets/shuaigewei/physicalai26_desk_v4
- Repositorio de código de evaluación: https://github.com/kevinlin000/physicalai26-verified-demonstrations
- Método ACT (Action Chunking Transformer): no disponible en la información proporcionada
- Librería LeRobot: no disponible en la información proporcionada
