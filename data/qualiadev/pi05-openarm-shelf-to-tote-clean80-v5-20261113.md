# qualiadev/pi05-openarm-shelf-to-tote-clean80-v5-20261113

## Resumen

El modelo `qualiadev/pi05-openarm-shelf-to-tote-clean80-v5-20261113` es un ajuste fino (fine-tune) del modelo vision-language-action pi0.5, desarrollado por qualiadev, especializado en una única tarea de manipulación robótica: devolver un cartón desde el estante inferior hasta la caja de origen (shelf-to-tote) con el brazo izquierdo de un robot OpenArm. Se trata de un piloto en simulación, no validado en robot real, entrenado sobre 80 demostraciones de cinemática inversa (IK) simuladas.

Arquitectura pi05 compuesta por gemma_2b como backbone de visión-lenguaje y gemma_300m como cabeza de acción, en bfloat16, con acciones en espacio de articulaciones (joint space) y predicción de chunks de 35 acciones a 30 Hz (1,17 s de horizonte). El modelo consume tres cámaras RGB (base, muñeca izquierda y muñeca derecha) y un estado de 16 articulaciones, y se sirve mediante la librería openpi.

Su relevancia es acotada: es un checkpoint de investigación para evaluar políticas VLA en entornos simulados concretos (Newton y OVRTX), con prompts cerrados y un conjunto de condiciones de recogida excluidas del entrenamiento. No es un modelo de propósito general ni está pensado para despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action): gemma_2b + gemma_300m, bfloat16 |
| Parametros totales | no disponible (repo de 125,3 GB, incluye pesos JAX y PyTorch) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 tokens maximos de prompt |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (prompts en ingles, cerrados) |
| Licencia | other |
| Formato de pesos | safetensors (PyTorch) y pesos JAX en `params/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi05, un VLA que combina un modelo de lenguaje-visión gemma_2b con un experto de acción gemma_300m. Las acciones se representan en espacio de articulaciones: el estado de entrada son 16 valores absolutos (7 articulaciones por brazo más pinza), y la salida es un chunk de 35 acciones de 16 dimensiones, de las cuales 14 son deltas respecto al estado actual (máscara de deltas `1111111011111110`) y las dos restantes son objetivos absolutos de pinza. El servidor reconstruye los objetivos absolutos sumando el estado a cada dimensión delta.

El entrenamiento parte del checkpoint `qualiadev/pi05-openarm-restock-sequences@727526e44d32d168b044d5f1ba2fb8e44865f9ab` y se ajusta sobre el dataset `qualiadev/openarm-shelf-to-tote-clean100-v5-train-20261113` (LeRobot v2.1), con 80 episodios y 55.630 frames, hasta el paso 4999. La función de pérdida es flow matching con peso 1.0, y las pérdidas de subtarea y FAST están a 0.0. Se usa entrada de estado discreta y longitud máxima de token de 200. Cuatro condiciones de recogida (20 trayectorias) quedan excluidas del entrenamiento y de la normalización, lo que sirve como conjunto de validación fuera de distribución.

## Capacidades

- Generación de acciones robóticas en espacio de articulaciones para una tarea única: devolver un cartón del estante inferior a la caja de origen.
- Procesamiento de tres cámaras RGB: `base_0_rgb` (vista superior), `left_wrist_0_rgb` y `right_wrist_0_rgb`.
- Condicionamiento por prompt de texto cerrado: solo acepta el prompt "Return the carton from the lower shelf to the source tote."; el servidor rechaza cualquier otro.
- Control a 30 Hz con chunks de 35 acciones (1,17 s de horizonte).
- Interfaz de 16 articulaciones del robot OpenArm, con brazo izquierdo activo y brazo derecho aparcado.
- No soporta tool calling, agentes multi-paso, visión general, audio ni razonamiento de texto libre.

## Casos de uso

- Evaluación de políticas VLA en simulación: el modelo se usa con el entorno Newton y OVRTX para medir tasas de éxito en la tarea shelf-to-tote bajo condiciones controladas.
- Investigación en manipulación con espacio de articulaciones: sirve para estudiar la representación de acciones delta frente a absolutas en políticas pi05.
- Validación de generalización: las cuatro condiciones de recogida excluidas del entrenamiento permiten medir comportamiento fuera de distribución.
- Reproducción de experimentos: el `checkpoint.json` y los scripts de openpi permiten relanzar el servidor de política y replicar las evaluaciones.
- Desarrollo de pipelines de simulación a real: como punto de partida para ajustes posteriores con datos reales de OpenArm.
- Benchmarking de infraestructura de inferencia robótica: permite medir latencia y throughput del servidor openpi con pesos PyTorch convertidos desde JAX.

## Benchmarks y rendimiento

| Benchmark | Episodios | Métricas | Timing |
|---|---|---|---|
| `shelf-to-tote-settled-start-validation20-v1` (arena-final-outcome-v1) | 20 puntuados, 0 inválidos | condition_01: 5 episodios, éxito 0,4; condition_05: 5 episodios, éxito 0,4; condition_06: 5 episodios, éxito 0,2; condition_12: 5 episodios, éxito 0,6; grasp_rate 1; lift_rate 0,4 | lockstep |
| `shelf-to-tote-validation20-v1` (arena-final-outcome-v1) | 20 puntuados, 0 inválidos | condition_01: 5 episodios, éxito 0; condition_05: 5 episodios, éxito 0; condition_06: 5 episodios, éxito 0,2; condition_12: 5 episodios, éxito 0 | lockstep |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 125,3 GB e incluye pesos JAX y PyTorch en bfloat16.
- GPU recomendadas: no disponible; por el tamaño del backbone (gemma_2b + gemma_300m) se requiere al menos una GPU con memoria suficiente para bfloat16, aunque no se especifica modelo concreto.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: servidor de política de openpi (`policies/openpi/start_policy_server.sh`), con pesos PyTorch en `pytorch/` o JAX en `params/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: control a 30 Hz y chunks de 35 acciones; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-openarm-shelf-to-tote-clean80-v5 (este) | gemma_2b + gemma_300m | 200 tokens | shelf-to-tote, simulación | other | Hugging Face |
| pi05-openarm-restock-sequences (base) | gemma_2b + gemma_300m | no disponible | restock, simulación | other | Hugging Face |
| Otros VLA pi0.5 de openpi | no disponible | no disponible | manipulación general | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: no hay validación en robot real.
- Tarea única y prompt cerrado: el servidor rechaza cualquier prompt distinto del entrenado.
- Brazo derecho aparcado: el modelo no controla el brazo derecho de forma activa.
- Cuatro condiciones de recogida (20 trayectorias) excluidas del entrenamiento y la normalización, lo que limita la generalización a esas condiciones.
- Tasas de éxito bajas en validación (0,0 a 0,6 según condición), con `lift_rate` de 0,4 en el mejor benchmark.
- Licencia "other": no se especifican términos de uso comercial; es necesario consultar al autor antes de cualquier despliegue productivo.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de acción, el riesgo se traduce en movimientos incorrectos o fallos de agarre.
- Idiomas: no disponible; los prompts están en inglés.
- El checkpoint requiere conversión JAX→PyTorch si la revisión no incluye `pytorch/`.

## Enlaces

- Hugging Face: https://huggingface.co/qualiadev/pi05-openarm-shelf-to-tote-clean80-v5-20261113
- Modelo base: https://huggingface.co/qualiadev/pi05-openarm-restock-sequences
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/openarm-shelf-to-tote-clean100-v5-train-20261113
- Repositorio openpi (librería): no disponible en la información proporcionada
- Paper de pi0.5: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
