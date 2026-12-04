# yanshi-robotics/so101-groot-sort-en3-v2-96ep-20261130

## Resumen

so101-groot-sort-en3-v2-96ep-20261130 es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por yanshi-robotics como archivo de entrenamiento completo. Se trata de un ajuste fino del modelo base nvidia/GR00T-N1.7-3B (3.144 millones de parámetros) sobre el conjunto de datos so101-snack-sorting-v2-train, compuesto por 96 episodios y 28.434 fotogramas a 30 FPS de una tarea de clasificación de aperitivos con el brazo robótico SO-101. El repositorio conserva los 10 checkpoints intermedios del entrenamiento (pasos 2.500 a 25.000) más el checkpoint seleccionado como mejor, best-step-012500, para permitir la reproducibilidad y la auditoría de la curva de aprendizaje.

La relevancia de este modelo reside en su carácter de archivo científico: no es un artefacto de despliegue limpio, sino un registro completo del proceso de entrenamiento con estados del optimizador y todos los tags intermedios. El autor publica por separado un repositorio de inferencia pura (so101-groot-snack-sorting-v2) con el tag inmutable v2.0.0-best-step-012500, sin checkpoints ni estados de optimizador. El modelo emplea la librería lerobot, se distribuye en safetensors y está pensado para investigación en imitación robótica y evaluación comparativa de políticas VLA.

La selección del mejor checkpoint se realizó con la métrica primaria h15_arm5_mae_deg = 5.561°, aunque el modelo no supera a alternativas como π₀.₅ V2 (3.705°) o SmolVLA V2 (4.067°) en la mayoría de métricas de error de articulación. Su valor diferencial está en la documentación exhaustiva del proceso y en la reproducibilidad del pipeline de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en transformer (GR00T N1.7, backbone VLM Cosmos-Reason2-2B) con cabeza de difusión para acciones |
| Parámetros totales | 3.144.016.000 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo procesa instrucciones de lenguaje, pero no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors de 11,713 GiB; repo completo de 255,4 GB) |

## Arquitectura y entrenamiento

El modelo se basa en nvidia/GR00T-N1.7-3B, una arquitectura VLA que combina un backbone de visión-lenguaje Cosmos-Reason2-2B con un cabezal de difusión para la generación de acciones motoras. El ajuste fino se realizó con la librería lerobot sobre el dataset so101-snack-sorting-v2-train (96 episodios, 28.434 fotogramas a 30 FPS). La receta de entrenamiento empleó batch size de 64 durante 25.000 pasos (56,27 épocas, 1.600.000 pasos de muestra), learning rate de 0,00014, atención SDPA (use_flash_attention=false), y una configuración de congelación selectiva: tune_llm=false, tune_visual=false, con ajuste activo de los módulos vlln, projector y diffusion. El entrenamiento se ejecutó en una sola sesión sobre una GPU Colab CLI G4 RTX PRO 6000 Blackwell de 96 GB, con una velocidad de 1,14–1,16 pasos/s durante aproximadamente 6,7 horas y un pico de VRAM de 42,10 GiB. La pérdida final registrada fue de 0,003.

El proceso de selección de checkpoint se documenta con una curva U sobre 10 checkpoints evaluados en el conjunto de desarrollo (24 episodios estratificados, 192 fotogramas). La métrica primaria fue h15_arm5_mae_deg, con best-step-012500 seleccionado por un valor de 5.561°. El repositorio incluye el archivo dev_curve.json con el desglose por articulación y por horizonte temporal. No se documenta el uso de RLHF ni DPO; el entrenamiento es de imitación supervisada sobre demostraciones.

## Capacidades

- Generación de acciones motoras para el brazo robótico SO-101 a partir de observaciones visuales e instrucciones de lenguaje.
- Clasificación de aperitivos (snack sorting) como tarea principal entrenada, con capacidad de manipulación de objetos.
- Procesamiento de instrucciones de lenguaje condicionadas (language gate superado con diferencias de 6,67° a 11,93° entre pares de instrucciones).
- Control multi-horizonte: el modelo predice acciones a horizontes t0, h15 y h40, con degradación controlada del error.
- Inferencia con múltiples semillas (3-seed diffusion std de 0,8029° en arm5).
- Capacidad de mantenimiento de posición en reposo (rest-departure h15_arm5 de 3.988°, la mejor de los tres modelos comparados).
- No se declaran capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Investigación en imitación robótica: el repositorio conserva los 10 checkpoints intermedios, lo que permite estudiar la evolución del error por articulación y horizonte a lo largo del entrenamiento y auditar la curva U de selección de checkpoint.
- Reproducibilidad de pipelines VLA: al incluir estados del optimizador y tags inmutables, un investigador puede reanudar el entrenamiento desde cualquier checkpoint (por ejemplo, 012500 o 017500) y comparar recetas de ajuste fino sobre GR00T N1.7.
- Clasificación de aperitivos con SO-101: el modelo está entrenado específicamente para la tarea de snack sorting; puede desplegarse en el brazo SO-101 para separar aperitivos por categorías en un entorno controlado de laboratorio.
- Evaluación comparativa de políticas: sirve como referencia GR00T N1.7 en la comparativa tripartita con SmolVLA V2 y π₀.₅ V2 sobre el mismo conjunto de desarrollo, útil para seleccionar arquitectura en proyectos de manipulación.
- Docencia y formación: el archivo completo con dev_curve.json y la receta detallada (bs=64, lr=0,00014, congelación selectiva) sirve como material didáctico para explicar el ajuste fino de modelos VLA y la selección de checkpoint por métricas por articulación.
- Auditoría de sesgos de reposo: el fallo del Do-Nothing Gate (j4 wrist_roll a 1,530×) es un caso de estudio concreto para investigar la deriva en reposo de políticas de difusión y diseñar mecanismos de corrección.
- Desarrollo de harness de rollout seguro: el código asociado en Yanshi-Robotics/Lets-Build-Robots-S1-SO101 permite integrar el modelo en un pipeline de despliegue con validación previa al rollout físico.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo V2 (24 episodios, 192 fotogramas) comparando con SmolVLA V2 y π₀.₅ V2:

| Métrica | SmolVLA V2 | π₀.₅ V2 (2,83B) | GR00T N1.7 V2 (3B) |
|---|---|---|---|
| Mejor checkpoint | Paso 17.500 / 25k | Paso 27.000 / 30k | Paso 12.500 / 25k |
| Tamaño de pesos de inferencia | 1,024 GiB | 12,983 GiB | 11,713 GiB |
| h15_arm5_mae_deg (primaria) | 4,067° | 3,705° | 5,561° |
| h15_gripper_mae_pct | 6,765% | 6,115% | 7,438% |
| t0 overall / arm5 / P90 MAE | 2,592° / 2,201° / 6,213° | 2,309° / 2,114° / 5,656° | 4,379° / 4,242° / 10,659° |
| h40 arm5 / gripper MAE | 5,841° / 8,446% | 5,160° / 7,789% | 6,856° / 8,513% |
| Rest-departure h15_arm5 (frame 0) | 5,514° | 4,564° | 3,988° |
| Do-Nothing Gate (t=0:15) | PASS (máx. 0,980× j4) | PASS (máx. 0,797× j4) | FAIL (j4 wrist_roll 1,530×) |
| State OOD "-1" frames | N/A | 0 / 192 PASS | N/A |
| Carry-phase pan spread [16:40] | 17,002° | 2,156° | 11,926° |
| Counterfactual language gate | PASS (LM 10,41° / MR 6,59° / LR 17,00°) | FAIL (LM 0,75° / MR 1,41° / LR 2,16°) | PASS (LM 6,67° / MR 5,26° / LR 11,93°) |
| 3-seed diffusion std (arm5 / gripper) | 0,2110° / 0,2074% | 0,2526° / 0,2738% | 0,8029° / 0,5643% |
| all_gates (compuesto offline) | PASS | FAIL (solo language) | FAIL (solo Do-Nothing j4) |

Curva U de los 10 checkpoints (extracto de métricas primarias):

| Tag | Paso | t0 MAE | h15 arm5 MAE | h15 gripper MAE | h40 arm5 MAE |
|---|---|---|---|---|---|
| 002500 | 2.500 | 5,301° | 6,983° | 7,893% | 8,035° |
| 005000 | 5.000 | 4,368° | 5,661° | 7,628% | 7,070° |
| 012500 (mejor) | 12.500 | 4,379° | 5,561° | 7,438% | 6,856° |
| 017500 | 17.500 | 4,521° | 5,571° | 7,296% | 6,851° |
| 025000 | 25.000 | 4,506° | 5,624° | 7,260% | 6,901° |

## Requisitos de hardware

- VRAM estimada para inferencia: el pico de VRAM durante el entrenamiento fue de 42,10 GiB; la inferencia pura con pesos safetensors de 11,713 GiB requiere aproximadamente 12–16 GiB en precisión nativa (estimación, no confirmada en la información disponible).
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (usada en entrenamiento); para inferencia se puede emplear cualquier GPU con al menos 16 GB de VRAM.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) en precisión nativa; en GPUs de 16 GB requeriría cuantización, cuyos formatos no se declaran.
- Opciones de despliegue: librería lerobot (declarada); el harness de rollout seguro está en Yanshi-Robotics/Lets-Build-Robots-S1-SO101. No se confirman integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: durante el entrenamiento se registraron 1,14–1,16 pasos/s con batch 64 en una RTX PRO 6000 Blackwell. No se publican latencias de inferencia por acción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (h15 arm5) | Disponibilidad |
|---|---|---|---|---|---|
| GR00T N1.7 V2 (3B) | 3.144 M | no disponible | apache-2.0 | 5,561° | Hugging Face (este repo) |
| π₀.₅ V2 | 2,83B | no disponible | no disponible | 3,705° | Hugging Face (yanshi-robotics) |
| SmolVLA V2 | no disponible | no disponible | no disponible | 4,067° | Hugging Face (yanshi-robotics) |

En la comparativa tripartita, GR00T N1.7 V2 obtiene el mejor resultado en rest-departure h15_arm5 (3,988°), pero es el peor en la métrica primaria h15_arm5_mae_deg (5,561°) y en t0 overall MAE (4,379°). Falla el Do-Nothing Gate por deriva en j4 wrist_roll (1,530×) y aprueba el language gate con diferencias de 6,67° a 11,93°. SmolVLA V2 es el único que supera todas las puertas compuestas (all_gates PASS), mientras que π₀.₅ V2 falla solo el language gate y GR00T falla solo el Do-Nothing Gate.

## Limitaciones y advertencias

- El modelo falla el Do-Nothing Gate: en reposo, la articulación j4 (wrist_roll) deriva a 1,530× el umbral permitido, lo que puede provocar movimientos no deseados en producción.
- Es el peor de los tres modelos comparados en la métrica primaria h15_arm5_mae_deg (5,561°) y en t0 overall MAE (4,379°), con un P90 de 10,659°.
- Alta varianza entre semillas en difusión (3-seed std de 0,8029° en arm5 frente a 0,2110° de SmolVLA), lo que reduce la repetibilidad de las acciones.
- El estado de rollout físico está marcado como PENDING PHYSICAL ROLLOUT: no se ha validado en hardware real según la model card.
- Este repositorio es un archivo de entrenamiento con estados del optimizador y 10 checkpoints (255,4 GB); para despliegue debe usarse el repositorio de inferencia pura so101-groot-snack-sorting-v2.
- Entrenado exclusivamente para la tarea de clasificación de aperitivos con SO-101; no se declaran capacidades generales de visión, lenguaje o tool calling.
- No se declaran idiomas soportados ni sesgos conocidos; el dataset es específico de una tarea y un entorno de laboratorio.
- La licencia apache-2.0 permite uso comercial, pero el modelo base nvidia/GR00T-N1.7-3B puede tener condiciones adicionales que deben verificarse por separado.
- El dataset de entrenamiento es reducido (96 episodios, 28.434 fotogramas), lo que limita la generalización a variaciones de entorno, iluminación u objetos no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanshi-robotics/so101-groot-sort-en3-v2-96ep-20261130
- Repositorio de inferencia pura: https://huggingface.co/yanshi-robotics/so101-groot-snack-sorting-v2
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-train
- Dataset de evaluación: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-dev
- Comparativa SmolVLA V2: https://huggingface.co/yanshi-robotics/so101-smolvla-snack-sorting-v2
- Comparativa π₀.₅ V2: https://huggingface.co/yanshi-robotics/so101-pi05-snack-sorting-v2
- Código y harness de rollout: https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101
