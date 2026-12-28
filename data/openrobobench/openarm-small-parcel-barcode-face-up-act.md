# openrobobench/openarm-small-parcel-barcode-face-up-act

## Resumen

`openarm-small-parcel-barcode-face-up-act` es una política de robótica bimanual entrenada con el algoritmo ACT (Action Chunking with Transformers) de LeRobot por OpenRoboBench, el marco de evaluación comparativa para manipulación robótica. El modelo resuelve una tarea concreta de la misión M07: manipular un paquete pequeño con código de barras orientado hacia arriba en un entorno simulado con el robot OpenArm v2.

No es un modelo de lenguaje ni un modelo multimodal generalista: es un policy checkpoint de robótica con 51,7 millones de parámetros que recibe imágenes de tres cámaras y 16 posiciones articulares, y predice 16 objetivos articulares en bloques de 100 acciones. Su relevancia radica en que actúa como baseline de referencia de la misión M07 en el leaderboard de OpenRoboBench, con una puntuación oficial del 83 % (166 de 200 episodios), lo que permite a los desarrolladores verificar su infraestructura de despliegue antes de sustituirlo por sus propios modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone visual ResNet-18 |
| Parámetros totales | 51.689.104 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de 100 acciones por predicción) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT de LeRobot: un backbone visual ResNet-18 (inicializado con pesos ImageNet de torchvision, BSD-3-Clause) que procesa las imágenes de tres cámaras (`camera_wrist_left`, `camera_wrist_right` y `front`) junto con las 16 posiciones articulares de entrada, y un transformer que predice bloques de 100 acciones (16 objetivos articulares por paso). En la configuración de referencia se ejecutan bloques completos sin ensamblado temporal; el `config.json` permite activar el ensamblado temporal con `temporal_ensemble_coeff` a 0.05 y `n_action_steps` a 1 para un movimiento más suave, a costa de requerir GPU y de poder perder precisión en misiones delicadas.

El entrenamiento se realizó sobre 50 demostraciones de la misión grabadas en simulación (5378 fotogramas a 30 fps), durante 30000 pasos con batch de 8, optimizador AdamW y tasa de aprendizaje de 1e-05. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Control robótico bimanual de precisión para la tarea de manipulación de paquetes pequeños con código de barras orientado hacia arriba.
- Percepción visual multi-cámara: procesa simultáneamente las vistas de muñeca izquierda, muñeca derecha y frontal.
- Predicción de trayectorias articulares en bloques de 100 acciones (action chunking).
- Soporte de ensamblado temporal opcional para suavizado de movimiento.
- Integración con LeRobot v0.7.0 mediante `lerobot-policy-server`.
- Evaluación reproducible en el kit de simulación público de OpenArm Mission M07 sin necesidad de robot físico.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es exclusivamente una política de control.

## Casos de uso

- Verificación de infraestructura de despliegue: ejecutar el baseline en los episodios de práctica de la misión M07 para comprobar que el servidor de políticas, la conexión y la evaluación local funcionan correctamente antes de sustituirlo por un modelo propio.
- Desarrollo de políticas de manipulación bimanual: usar el checkpoint como punto de partida o referencia de comparación para experimentos de imitación con el robot OpenArm v2 en simulación.
- Benchmarking reproducible: comparar el rendimiento de nuevos checkpoints de LeRobot contra el 83 % oficial del baseline bajo las mismas condiciones del leaderboard (bloques de 100 acciones sin ensamblado temporal).
- Investigación en action chunking: estudiar el efecto de activar o desactivar el ensamblado temporal (`temporal_ensemble_coeff`) sobre la suavidad del movimiento y la tasa de éxito en tareas de precisión.
- Generación de datos sintéticos de demostración: emplear las trayectorias generadas por el modelo como referencia para ampliar datasets de imitación en tareas de empaquetado.
- Formación y docencia en robótica: ilustrar el flujo completo de un pipeline de imitación (dataset, entrenamiento ACT, servidor de políticas, evaluación en simulación) con un ejemplo funcional y de código abierto.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| OpenArm Mission M07 (evaluación oficial, semillas ocultas) | 83 % — 166/200 episodios (rango del 95 %: 77–88 %) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y el backbone ResNet-18, el checkpoint es ligero (repo de 0,2 GB) y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos; el kit de simulación instala la build CUDA de PyTorch cuando hay driver NVIDIA y la build CPU en caso contrario.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; también es ejecutable en CPU, aunque el ensamblado temporal (predicción paso a paso) recomienda GPU.
- Opciones de despliegue: LeRobot v0.7.0 (`lerobot-policy-server --model.repo_or_path=<carpeta>`) y el kit de simulación `openarm_v2_sim.parcel_small_barcode_face_up` con `run_public_seeds.py` (Linux o Mac con Apple Silicon, Python 3.12 vía uv).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio modelo se define como baseline de referencia del leaderboard de la misión M07 de OpenRoboBench, por lo que la comparación natural es contra los checkpoints de LeRobot que los participantes envíen a dicha misión, cuyos datos no están disponibles en esta ficha.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea de la misión M07 (paquete pequeño con código de barras hacia arriba); no generaliza a otras tareas sin reentrenamiento.
- Entrenado con solo 50 demostraciones en simulación: el rendimiento en el mundo real (sim-to-real) no está documentado y es probable que degrade.
- La puntuación oficial del 83 % proviene de semillas ocultas de la evaluación oficial; el rango del 95 % (77–88 %) indica variabilidad no trivial entre ejecuciones.
- Ejecutar bloques completos de 100 acciones sin ensamblado temporal puede producir movimientos menos suaves; activar el ensamblado temporal puede reducir la tasa de éxito en misiones de precisión.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria ("OpenRoboBench baseline (openarm_m07_act)"); LeRobot (Apache-2.0) no está incluido en el repositorio y el backbone ResNet-18 original es BSD-3-Clause.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, tool calling ni multilingüismo, por lo que no debe evaluarse con benchmarks de NLP.
- Al ser un baseline "no tuneado para ganar", su función es de referencia y verificación, no de máximo rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/openrobobench/openarm-small-parcel-barcode-face-up-act
- Leaderboard de la misión M07: https://openrobobench.org/board/14
- Guía de envío y evaluación: https://openrobobench.org/guide
- Página de envío: https://openrobobench.org/submit
- Sitio principal de OpenRoboBench: https://openrobobench.org
- Kit de simulación: https://openrobobench.org/kits/openarm_v2_sim.parcel_small_barcode_face_up.tar.gz
- Dataset de entrenamiento: openrobobench/openarm-small-parcel-barcode-face-up (en Hugging Face)
