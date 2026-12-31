# Noctis12138/turbovla-rokae-3task-robot-only

## Resumen

TurboVLA Rokae 3task robot-only (código `R3`) es un checkpoint de política robótica visuomotora para un brazo robótico bimanual Rokae, desarrollado por el usuario Noctis12138 dentro de una familia de cinco modelos de comparación sobre TurboVLA v3. El modelo resuelve el problema de generar comandos de pose absoluta de extremo de brazo a 30 Hz a partir de tres cámaras RGB (vista principal, muñeca izquierda y muñeca derecha), el estado propioceptivo de 16 dimensiones del robot y un prompt textual de tarea.

`R3` es el grupo de control de un experimento sobre co-entrenamiento con datos egocéntricos de manos humanas (gafas Aria): se entrena exclusivamente con datos de robot real de tres tareas bimanuales (abrir cajón y colocar bloque, intercambio entre estantes y colocar cepillo de dientes en vaso). Su relevancia es metodológica: sirve como línea base para medir si añadir datos de vídeo egocéntrico con distintos niveles de ruido o de reescalado temporal mejora la tasa de éxito en robot real.

La arquitectura es TurboVLA v3: codificador visual DINOv3-L/16 entrenado, codificador de texto BERT, capas de fusión inicializadas desde GroundingDINO y una cabeza de acción ActionMap bimanual. El repo ocupa 3,6 GB e incluye checkpoints de 1,8 GB, código de inferencia y el paquete de despliegue en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TurboVLA v3 (DINOv3-L/16 + BERT + fusión inicializada con GroundingDINO + cabeza ActionMap bimanual) |
| Parametros totales | no disponible (checkpoint de inferencia de ~1,8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: prompt textual + 3 imágenes RGB + vector de estado de 16 dimensiones) |
| Tipos de cuantizacion | no disponible (checkpoint en `.pth`, sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (prompts de tarea en inglés) |
| Licencia | other (solo uso no comercial en investigación) |
| Formato de pesos | PyTorch `.pth` (checkpoints `turbovla_step_6000.pth` y `turbovla_step_3000.pth`) |

## Arquitectura y entrenamiento

TurboVLA v3 combina un codificador visual DINOv3-L/16 que se entrena junto al resto del modelo, un codificador de texto BERT y capas de fusión multimodal inicializadas desde GroundingDINO. La salida la produce una cabeza de acción ActionMap para dos brazos que predice comandos de pose absoluta de extremo de brazo; las acciones se normalizan por paso de predicción con cuantiles 0,001/0,999. El modelo genera un horizonte de 50 pasos de acción de 16 dimensiones (`[50, 16]`) a 30 Hz, donde cada paso codifica posición xyz, cuaternión xyzw y apertura de garra por brazo en el sistema de coordenadas base de cada brazo.

El entrenamiento de `R3` usa exclusivamente los tres conjuntos de robot real `dual_arm_drawer_block_place`, `dual_arm_cross_layer_swap` y `dual_arm_toothbrush_in_cup_to_yellow_shelf` del conjunto `rokae_bimanual_6task`, sin ningún dato egocéntrico. Se realizaron 6000 actualizaciones de parámetros con batch global 48 (todas muestras de robot), tasa de aprendizaje 5e-5 con warmup lineal de 300 pasos y valor constante después, weight decay 1e-10 y semilla 7, sobre varias GPU A5000 en paralelo de datos. El repo incluye también el checkpoint intermedio `turbovla_step_3000.pth` y los ficheros `stats.json`, `stats_ego.json` y `train_args.json` con estadísticas de normalización y argumentos de entrenamiento.

## Capacidades

- Generación de comandos de acción bimanual de pose absoluta de extremo de brazo (`[50, 16]`, 30 Hz) a partir de tres cámaras RGB y estado del robot.
- Control de dos brazos coordinados con garra (apertura 0..1) y filtrado de histéresis de garra (`GripperHysteresis`).
- Ejecución de tres tareas bimanuales concretas mediante prompt textual en inglés, con el texto exacto indicado en la model card.
- Percepción visual egocéntrica de tercera persona y de muñeca integrada en el mismo forward pass (DINOv3-L/16).
- Inferencia offline sin robot mediante `tools_selftest.py` y API Python (`RokaePolicy.predict`).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual libre, visión generalista ni audio.

## Casos de uso

- Automatización de manipulación bimanual en laboratorio: el modelo ejecuta las tres tareas Rokae (abrir cajón y colocar bloque, intercambio entre estantes, colocar cepillo en vaso) a 30 Hz con comandos de pose absoluta, lo que permite integrarlo en el bucle de control del robot sin planificación adicional.
- Línea base de ablaciones de co-entrenamiento: al ser el grupo de control sin datos egocéntricos, se usa para comparar tasas de éxito frente a los checkpoints `A1`, `N050`, `N100` y `S1` bajo el mismo protocolo de evaluación (éxito por tarea, media de tres tareas e intervalo de confianza al 95 %).
- Evaluación de ruido en etiquetas de mano: combinado con los checkpoints con ruido calibrado según HaWoR (RMS de ~18 mm por eje a 1,0×), permite medir la sensibilidad de la política a la precisión de la estimación de mano en datos egocéntricos.
- Investigación sobre reescalado temporal de demostraciones: el checkpoint `S1` (fragmentación por fases de acción atómica y factor de ralentización 1–4×, mediana ~3,45×) se contrasta con `R3` para aislar el efecto del alineamiento temporal entre dominios.
- Validación en robot real de políticas visuomotoras: el paquete `deploy/` reproduce el flujo de despliegue de TurboVLA Rokae v3, seleccionando automáticamente el checkpoint de mayor paso (`turbovla_step_6000.pth`) y aceptando el prompt de tarea como cadena exacta.
- Reproducción de experimentos: el repo incluye scripts de entrenamiento (`experiments/rokae/train_mix.py`), procesado de datos egocéntricos y ajuste de ruido, aunque con rutas de servidor de entrenamiento, lo que permite reconstruir el pipeline completo.
- Integración en pipelines de investigación con API Python: `RokaePolicy.predict(prompt, head_rgb, left_wrist_rgb, right_wrist_rgb, robot_state16)` devuelve el array `[50, 16]` directamente, útil para prototipado rápido sin el paquete de despliegue completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de evaluación recomendado (tasa de éxito por tarea, media de las tres tareas e intervalo de confianza al 95 % con aproximación normal `p ± 1,96·√(p(1−p)/n)`), pero no incluye cifras de éxito de `R3` ni de los otros cuatro checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint de inferencia pesa ~1,8 GB en fp32, por lo que en fp16/bf16 el modelo ocuparía del orden de 1 GB de pesos más activaciones del codificador DINOv3-L/16 y del decodificador de acciones.
- GPU recomendadas: el entrenamiento se realizó en varias NVIDIA A5000; para inferencia se requiere una GPU CUDA (`device='cuda'` en la API `RokaePolicy`).
- Cabe en GPU de consumo: no confirmado en la documentación; por tamaño de pesos (~1,8 GB) sería viable en GPUs de consumo con suficiente VRAM, pero el repo no publica requisitos mínimos ni pruebas en RTX.
- Opciones de despliegue: paquete `deploy/` propio del repo (flujo idéntico a TurboVLA Rokae v3), inferencia directa con PyTorch vía `RokaePolicy`, y autocomprobación con `tools_selftest.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el modelo emite comandos a 30 Hz (horizonte de 50 pasos), pero no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `R3` (este) | Solo robot (3 tareas) | 3 bimanuales Rokae | other, solo investigación no comercial | HF: Noctis12138/turbovla-rokae-3task-robot-only |
| `A1` | Robot + ego limpio (ralentizado 2×) | 3 bimanuales Rokae | other | HF: Noctis12138/turbovla-rokae-3task-ego-clean |
| `N050` | Robot + ego con ruido 0,5× (~9 mm RMS por eje) | 3 bimanuales Rokae | other | HF: Noctis12138/turbovla-rokae-3task-ego-noise050 |
| `N100` | Robot + ego con ruido 1,0× (~18 mm RMS por eje) | 3 bimanuales Rokae | other | HF: Noctis12138/turbovla-rokae-3task-ego-noise100 |
| `S1` | Robot + ego con reescalado temporal por fases (1–4×) | 3 bimanuales Rokae | other | HF: Noctis12138/turbovla-rokae-3task-ego-phase-speed |
| TurboVLA Rokae v3 (toothbrush) | no disponible | Tarea cepillo de dientes | other | HF: Noctis12138/turbovla-rokae-toothbrush |

Los cinco checkpoints comparten exactamente la misma arquitectura, datos de robot, hiperparámetros y protocolo de entrenamiento (6000 pasos, batch 48, lr 5e-5, semilla 7); la única diferencia es el tratamiento de los datos egocéntricos. No se dispone de resultados numéricos de éxito para establecer comparativas de rendimiento entre ellos.

## Limitaciones y advertencias

- Licencia `other` con restricción explícita a uso no comercial en investigación; no se permite uso comercial sin autorización del autor.
- El modelo está especializado en tres tareas concretas de un robot Rokae bimanual; no es una política generalista y no se documenta su comportamiento fuera de esas tareas.
- Los prompts de tarea deben coincidir literalmente con las cadenas indicadas en la model card; no se documenta robustez a variaciones de redacción.
- El vector de entrada `robot_state16` debe respetar el formato exacto (xyz, cuaternión xyzw y garra 0..1 por brazo en el sistema base de cada brazo); errores de calibración o de convención degradarán la política.
- El checkpoint se distribuye en `.pth` sin cuantizaciones oficiales, lo que limita el despliegue en entornos con poca VRAM o sin PyTorch/CUDA.
- No se publican métricas de éxito en robot real, sesgos, tasas de alucinación ni análisis de fallos; la evaluación queda a cargo del usuario.
- El repo incluye scripts de entrenamiento con rutas de servidor y datos egocéntricos no incluidos en el repositorio, por lo que la reproducción completa del pipeline no es directa.
- No se documentan idiomas soportados; los prompts publicados están en inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Noctis12138/turbovla-rokae-3task-robot-only
- Checkpoint `A1`: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-clean
- Checkpoint `N050`: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise050
- Checkpoint `N100`: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise100
- Checkpoint `S1`: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-phase-speed
- TurboVLA Rokae v3 (toothbrush): https://huggingface.co/Noctis12138/turbovla-rokae-toothbrush
- Paper de referencia citado en la model card: arXiv 2606.06627 (What Matters When Cotraining Robot Manipulation Policies on Everyday Human Videos)
