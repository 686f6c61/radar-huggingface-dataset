# rchu233/kinder-recovery-students

## Resumen

kinder-recovery-students es un conjunto de políticas de imitación para robótica entrenadas como "alumnos" de un profesor PPO en el entorno de simulación KinDER. El autor, rchu233, publica tres familias de políticas vision-only (JAMB, GIST y Diffusion Policy) que reciben únicamente imágenes de cámara y el estado del robot, sin información explícita del objetivo ni del tipo de fallo, y deben recuperarse de situaciones de error en dos tareas concretas: Shelf y Sweep.

El modelo no es un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido habitual. Se trata de checkpoints de políticas de control (diffusion policy y variantes de imitación) empaquetados en un repositorio de 22,8 GB que incluye pesos, logs de entrenamiento, informes de evaluación episodio a episodio y configuraciones de ejecución. Cada carpeta contiene una política por tarea, entrenada sobre demostraciones de recuperación generadas por un profesor PPO (200 demos de Shelf, 250 de Sweep).

Es relevante para investigadores en aprendizaje por imitación y manipulación robótica que quieran reproducir o comparar métodos de destilación de políticas de recuperación en entornos simulados, así como para estudiar el gap entre profesor y alumno en tareas de recuperación con observación parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JAMB (single-arm + base port), GIST (Approach 2) y Diffusion Policy (ResNet18 + U-Net) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de acción de 16 pasos (se ejecutan 8 de cada chunk) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.ckpt`); payloads de workspace con cfg, pesos de modelo y EMA, y estado del optimizador |
| Entradas | imágenes de cámara (overview + wrist) y estado del robot (16-D arm + base tokens en JAMB) |
| Tareas | Shelf y Sweep |
| Entorno de simulación | KinDER con mujoco 3.17.0 (`kinder_mj317`) |
| Tamaño del repositorio | 22,8 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Se publican tres métodos distintos. JAMB emplea un port single-arm más base, con features de DINOv2 ViT-L/14-reg y tokens de 16 dimensiones para brazo y base, entrenado con batch 32 usando vistas overview y wrist. GIST (Approach 2) usa batch 64, c1 = 0.1, crop 210, 2 pasos de observación y horizonte 16. Diffusion Policy usa ResNet18 como extractor visual más una U-Net, con el mismo dataset y horizontes que GIST. Todos los checkpoints se entrenaron 100 épocas (JAMB tiene además checkpoints en 150 y 200 épocas).

El entrenamiento es por imitación sobre las demostraciones de recuperación del profesor PPO v1 (dataset `rchu233/kinder-recovery-demos`, carpeta `ppo_teacher/`: 200 demos de Shelf, 250 de Sweep). No se indica uso de RLHF ni DPO. La innovación principal es el planteamiento vision-only sin señal de objetivo ni de tipo de fallo: el alumno debe inferir la recuperación solo a partir de las cámaras y el estado. Los servidores de política cargan el modelo EMA en el caso de GIST/DP.

## Capacidades

- Control robótico de manipulación en simulación para las tareas Shelf y Sweep.
- Recuperación de fallos a partir únicamente de observaciones visuales y estado del robot.
- Política por tarea: no hay un modelo único multi-tarea, sino checkpoints independientes por tarea.
- Inferencia en bucle cerrado con servidor de política en GPU y clientes de simulación.
- Ejecución de chunks de acción de 16 pasos, aplicando 8 por inferencia.
- Evaluación episodio a episodio contra el profesor incluida en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües.

## Casos de uso

- Investigación en destilación de políticas: comparar JAMB, GIST y Diffusion Policy como alumnos de un profesor PPO bajo el mismo dataset y protocolo de evaluación.
- Estudio del gap profesor-alumno en recuperación: usar los informes `evals/<epoch>/compare.md` para analizar en qué episodios el alumno falla donde el profesor acierta.
- Reproducción de experimentos de imitación vision-only: el repositorio incluye configuraciones Hydra, manifiestos de datos y logs para replicar el entrenamiento.
- Benchmark de métodos de política visual: emplear las métricas de éxito en los test starts retenidos (100 para Shelf y Sweep) como referencia comparativa entre arquitecturas.
- Desarrollo de servidores de política: reutilizar `serve_jamb.py` y `serve_gist.py` como plantilla para desplegar políticas en bucle cerrado con clientes de simulación.
- Análisis de recuperación ante fallos específicos: estudiar el rendimiento diferenciado en subtareas de Sweep (terminar el barrido, recoger el limpiador, reabrir el cajón) para diagnosticar dónde falla la política.
- Evaluación de robustez con observación parcial: medir cuánto pierde un alumno al eliminar la señal de objetivo y tipo de fallo respecto al profesor.

## Benchmarks y rendimiento

Éxitos sobre los test starts retenidos (100 para Shelf y las dos primeras métricas de Sweep; 12 para reabrir el cajón):

| Objetivo (test starts) | Profesor PPO | DP e100 | JAMB e100 | GIST e100 |
|---|---|---|---|---|
| Shelf (100) | 87 | 31 | 50 | 51 |
| Sweep: terminar el barrido (100) | 85 | 44 | 51 | 51 |
| Sweep: recoger el limpiador (100) | 53 | 12 | 12 | 14 |
| Sweep: reabrir el cajón (12) | 4 | 4 | 3 | 6 |

Checkpoints posteriores de JAMB: e150 Shelf 52, sweep 51, wiper 16, drawer 4; e200 Shelf 49, sweep 58, wiper 15, drawer 4. En todos los casos el alumno queda por debajo del profesor, con la mayor brecha en Shelf (87 frente a 50-51) y en recoger el limpiador (53 frente a 12-14).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 22,8 GB e incluye pesos, EMA y estado del optimizador de múltiples checkpoints, por lo que la huella de un único checkpoint es menor.
- GPU: la evaluación en bucle cerrado se lanza con `eval_student.sbatch` en el nodo `grogu`; no se especifican modelos de GPU concretos.
- Inferencia con DINOv2 ViT-L/14-reg (JAMB) y ResNet18 + U-Net (DP/GIST), lo que implica requisitos de memoria de GPU moderados a altos según el lote.
- Despliegue mediante servidores de política propios (`serve_jamb.py`, `serve_gist.py`) y clientes de simulación KinDER con mujoco 3.17.0.
- No se documentan latencia ni throughput.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).

## Comparativa con modelos similares

| Modelo | Método | Tareas | Éxito Shelf | Éxito Sweep (barrido) | Licencia |
|---|---|---|---|---|---|
| kinder-recovery-students (JAMB e100) | Imitación vision-only | Shelf, Sweep | 50 | 51 | MIT |
| kinder-recovery-students (GIST e100) | Imitación vision-only | Shelf, Sweep | 51 | 51 | MIT |
| kinder-recovery-students (DP e100) | Diffusion Policy | Shelf, Sweep | 31 | 44 | MIT |
| Profesor PPO (referencia del mismo repo) | PPO | Shelf, Sweep | 87 | 85 | MIT |

No se dispone de comparación con políticas externas al repositorio en la información proporcionada.

## Limitaciones y advertencias

- El alumno queda sistemáticamente por debajo del profesor PPO; la brecha es especialmente grande en Shelf (50-51 frente a 87).
- Rendimiento muy bajo en la subtarea de recoger el limpiador (12-14 frente a 53 del profesor).
- Cada checkpoint cubre una sola tarea; no hay política multi-tarea ni generalización declarada a otras tareas.
- Entrenado y evaluado únicamente en simulación (KinDER, mujoco 3.17.0); no se aportan evidencias de transferencia a robot real.
- Sin señal de objetivo ni de tipo de fallo: el alumno debe inferirlos de la observación, lo que limita su aplicabilidad fuera de las condiciones de entrenamiento.
- Repositorio sin descargas ni likes, por lo que no hay validación externa de los resultados.
- No se documentan sesgos, riesgos de alucinación ni restricciones de idioma porque no es un modelo lingüístico.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio de 22,8 GB incluye estado de optimizador y múltiples checkpoints, lo que complica su despliegue en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/rchu233/kinder-recovery-students
- Dataset de demostraciones: https://huggingface.co/datasets/rchu233/kinder-recovery-demos
- Resultados e100: `results_e100.md` (incluido en el repositorio de Hugging Face)
- Código: https://github.com/RobertCHU01/adaptive-reasoning (carpeta `experiments/student_policy/`)
- Repositorio JAMB: https://github.com/RobertCHU01/JAMB (rama `kinder`, config `JAMB_kinder`)
- Repositorio GIST: https://github.com/RobertCHU01/GIST (rama `kinder`, tareas `KinDER/kinder_goal_gmm_aux` y `KinDER/kinder_rgb`)
- Notas internas: `project_knowledge/student_policy_candidates.md` (en el repositorio de código)
