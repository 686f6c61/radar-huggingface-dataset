# Noctis12138/turbovla-rokae-3task-ego-noise050

## Resumen

TurboVLA Rokae 3 task `N050` es un checkpoint de política robótica (visión-lenguaje-acción, VLA) para un brazo bimanual Rokae, desarrollado por el usuario de Hugging Face Noctis12138. El modelo resuelve el problema de generar comandos de pose de extremo de brazo a 30 Hz a partir de tres cámaras RGB y una instrucción en lenguaje natural, en tres tareas concretas de manipulación bimanual: abrir y cerrar un cajón depositando un bloque, intercambiar bloques entre baldas de distinta altura y colocar una taza y un cepillo de dientes en una balda.

La relevancia de este checkpoint es metodológica: forma parte de un experimento controlado de cinco modelos con idéntica configuración (R3, A1, N050, N100 y S1) cuyo único factor variable es el tratamiento de los datos egocéntricos (`ego`) procedentes de gafas Aria. `N050` añade a los datos de robot datos egocéntricos con ruido de 0,5 veces el error real de la estimación de manos HaWoR, simulando así la imprecisión de la etiquetado humano. El repo ocupa 3,6 GB e incluye dos checkpoints (`turbovla_step_6000.pth` y `turbovla_step_3000.pth`), código, paquete de despliegue en robot real y scripts de entrenamiento.

La arquitectura es TurboVLA v3: codificador visual DINOv3-L/16 entrenado, codificador de texto BERT, capas de fusión inicializadas desde GroundingDINO y una cabeza de acción ActionMap bimanual que predice 50 pasos de pose absoluta (matriz `[50, 16]`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TurboVLA v3: DINOv3-L/16 (vision) + BERT (texto) + capas de fusion inicializadas con GroundingDINO + cabeza ActionMap bimanual |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: instruccion de texto + 3 imagenes RGB + estado robot de 16 dimensiones; salida: 50 pasos de accion) |
| Tipos de cuantizacion | no disponible (checkpoints en `.pth`; el despliegue parece orientado a GPU con PyTorch) |
| Idiomas soportados | no disponible (prompts de tarea en ingles; no hay declaracion de cobertura multilingue) |
| Licencia | other (solo uso no comercial en investigacion) |
| Formato de pesos | PyTorch `.pth` (`checkpoints/turbovla_step_6000.pth`, ~1,8 GB; `checkpoints/turbovla_step_3000.pth`) |

## Arquitectura y entrenamiento

TurboVLA v3 combina un codificador visual DINOv3-L/16 que se entrena junto al resto del modelo, un codificador de texto BERT para la instrucción y capas de fusión inicializadas desde GroundingDINO. La cabeza de acción es un ActionMap bimanual que produce trayectorias absolutas de 50 pasos sobre 16 dimensiones: por brazo, posición `xyz`, cuaternión `xyzw` y valor de pinza en el rango 0-1, expresados en el sistema de referencia base de cada brazo, en metros. La normalización de acciones se hace con cuantiles 0,001/0,999 por paso de predicción.

El entrenamiento usa los datos `rokae_bimanual_6task` restringidos a tres tareas (`dual_arm_drawer_block_place`, `dual_arm_cross_layer_swap`, `dual_arm_toothbrush_in_cup_to_yellow_shelf`) más datos egocéntricos de gafas Aria. Configuración: 6000 actualizaciones de parámetros, batch global de 72 (48 de robot + 24 ego), learning rate 5e-5 con warmup lineal en los primeros 300 pasos y constante después, weight decay 1e-10, semilla 7 y paralelismo de datos sobre varias A5000. Los datos ego solo supervisan la posición `xyz` de ambos extremos de brazo, no la rotación ni la pinza, y no se distribuyen en el repositorio.

La peculiaridad de `N050` es el ruido aplicado a las etiquetas ego: se añade ruido temporalmente correlacionado de 0,5× el error de HaWoR (estimación monocular de manos) medido frente a datos reales; a escala 1,0× el RMS por eje es de unos 18 mm. El procedimiento sigue el artículo *What Matters When Cotraining Robot Manipulation Policies on Everyday Human Videos?* (arXiv 2606.06627), que emplea los factores 0,5× y 1,0×. No consta en la información disponible el volumen de tokens, la composición completa del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de trayectorias bimanuales de 50 pasos a partir de una instrucción textual y tres cámaras RGB (cabeza, muñeca izquierda, muñeca derecha).
- Ejecución de tres tareas concretas con prompt fijo: abrir/cerrar cajón con bloque rosa, intercambio de bloques rojo y naranja entre baldas, y colocación de taza y cepillo en una balda.
- Condicionamiento por l指令 textual; los prompts deben reproducirse literalmente (`TASK=` en el paquete de despliegue).
- Salida de pose absoluta con cuaterniones, filtrado de pinza mediante `GripperHysteresis`.
- Operación a 30 Hz sobre estado del robot de 16 valores (posiciones, cuaterniones y pinzas de cada brazo).
- Inferencia en Python con `RokaePolicy` y batería de autodiagnóstico sin hardware (`tools_selftest.py`).
- No se declaran capacidades de razonamiento multi-paso, tool calling, visión general fuera de las tres cámaras de robot, ni generación de código.

## Casos de uso

- Validación de políticas bimanuales en banco: usar el checkpoint con `tools_selftest.py --checkpoint ../checkpoints/turbovla_step_6000.pth` para comprobar que la tubería de inferencia produce trayectorias `[50, 16]` sin conectar el brazo Rokae.
- Investigación sobre co-entrenamiento con datos humanos: comparar el éxito real de `N050` frente a `R3`, `A1`, `N100` y `S1` para estudiar el efecto del ruido en las etiquetas ego, manteniendo idénticas condiciones de entrenamiento.
- Reproducción de experimentos de ruido: aplicar la metodología de confianza binomial (95 %, aproximación normal) y el mismo número de ensayos por tarea, tal como recomienda la model card, para obtener métricas comparables entre checkpoints.
- Despliegue en robot real Rokae: integrar `RokaePolicy` en un bucle de 30 Hz que lea las tres cámaras y el estado de 16 valores, y ejecute los comandos absolutos de pose tras el filtrado de pinza.
- Demostración de lazo cerrado en escenarios de pick-and-place: las tareas de cajón y de baldas permiten evaluar el comportamiento ante banquetas y errores de aproximación sin datos de entrenamiento extra.
- Estudio de simulación a real con datos egocéntricos degradados: reutilizar los scripts de `training/` (ajuste de ruido HaWoR y调速 por fases) para reproducir niveles alternativos de ruido y medir la robustez de la política.
- Evaluación comparativa de políticas VLA de pequeño presupuesto de cómputo: el modelo se entrenó con 6000 pasos y varias GPU A5000, lo que sirve como línea base de coste asequible frente a políticas de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo sugerido de evaluación en robot real (tasa de éxito por tarea y media sobre las tres tareas, con intervalos de confianza al 95 %), pero no incluye cifras de éxito de `N050` ni de los checkpoints comparativos.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explícita. El checkpoint de inferencia pesa unos 1,8 GB, más el estado del codificador visual DINOv3-L/16 y el de texto BERT; como referencia, la huella en memoria de una política de este tamaño en FP16/BF16 se sitúa típicamente en un rango de varios GB, pero no hay dato oficial publicado.
- GPU recomendadas: el entrenamiento se realizó con varias NVIDIA A5000 (24 GB) en paralelismo de datos; la inferencia puede ejecutarse con `device='cuda'` según el código de ejemplo.
- GPU de consumo: no se confirma el equivalente en RTX 4090/3090; la model card no lo indica.
- Despliegue: PyTorch con `RokaePolicy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es de generación autoregresiva de texto sino de predicción de acciones.
- Latencia y throughput: se asume un ciclo de control a 30 Hz por el requisito del robot, sin mediciones publicadas de latencia ni de throughput.
- Espacio en disco: repositorio de 3,6 GB + aproximadamente 1,8 GB por checkpoint si se descargan solo los pesos.

## Comparativa con modelos similares

| Modelo | Repositorio | Diferencia en datos | Licencia | Tamano repo | Contexto | Rendimiento |
|---|---|---|---|---|---|---|
| `N050` (este) | `Noctis12138/turbovla-rokae-3task-ego-noise050` | Robot + ego con 0,5× ruido HaWoR | other, no comercial | 3,6 GB | no disponible | no disponible |
| `R3` | `Noctis12138/turbovla-rokae-3task-robot-only` | Solo robot, 3 tareas (control) | other, no comercial | no disponible | no disponible | no disponible |
| `A1` | `Noctis12138/turbovla-rokae-3task-ego-clean` | Robot + ego limpio (ralentizado 2×) | other, no comercial | no disponible | no disponible | no disponible |
| `N100` | `Noctis12138/turbovla-rokae-3task-ego-noise100` | Robot + ego con 1,0× ruido HaWoR | other, no comercial | no disponible | no disponible | no disponible |
| `S1` | `Noctis12138/turbovla-rokae-3task-ego-phase-speed` | Robot + ego segmentado por fases (1-4×) | other, no comercial | no disponible | no disponible | no disponible |
| Baseline | `Noctis12138/turbovla-rokae-toothbrush` (TurboVLA Rokae v3) | El modelo original de una tarea | other, no comercial | no disponible | no disponible | no disponible |

Los cinco checkpoints de la serie comparten arquitectura, datos de robot, hiperparámetros de entrenamiento (6000 pasos, batch 72) y licencia; la única variable es el tratamiento de los datos ego. No hay benchmarks publicados que permitan ordenarlos por rendimiento.

## Limitaciones y advertencias

- El modelo está especializado en tres tareas concretas con prompts literales; fuera de esas instrucciones y del setup Rokae bimanual no se garantiza comportamiento correcto.
- La salida es una trayectoria de 50 pasos en espacio de pose absoluta; errores de calibración de las cámaras o de los sistemas base de los brazos degradan directamente el resultado.
- Los datos ego solo supervisan posición `xyz`, no rotación ni pinza, lo que introduce un sesgo de dominio frente a las trayectorias reales de robot.
- El ruido añadido en `N050` (0,5× el error de HaWoR, con 18 mm RMS por eje a escala 1,0×) es una aproximación estadística al error real de etiquetado humano, no un modelo completo de incertidumbre.
- Licencia `other`: uso restringido a investigación no comercial; no se permite uso comercial sin autorización del autor.
- Riesgo de alucinación en instrucciones fuera de distribución: el modelo puede producir trayectorias plausibles pero no válidas en tareas no cubiertas, y la model card no documenta mecanismos de rechazo o abstención.
- No hay datos publicados de sesgos, cobertura multilingüe, contexto de idioma ni tasas de éxito que permitan cuantificar la fiabilidad en producción.
- Los scripts de `training/` incluyen rutas absolutas de un servidor de entrenamiento; requieren adaptación para reproducir el pipeline en otra máquina.
- El repositorio no incluye los datos ego originales; para reproducir el entrenamiento hay que obtenerlos por separado.
- La fecha de creación y actualización (2026-12-31) y el contador de descargas (0) indican que el modelo acaba de publicarse, sin validación externa todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise050
- Checkpoint de solo robot (control): https://huggingface.co/Noctis12138/turbovla-rokae-3task-robot-only
- Checkpoint con ego limpio: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-clean
- Checkpoint con ruido 1,0×: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise100
- Checkpoint con调速 por fases: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-phase-speed
- Modelo base TurboVLA Rokae v3 (toothbrush): https://huggingface.co/Noctis12138/turbovla-rokae-toothbrush
- Artículo de referencia sobre co-entrenamiento con vídeo humano: arXiv 2606.06627 (*What Matters When Cotraining Robot Manipulation Policies on Everyday Human Videos?*)
