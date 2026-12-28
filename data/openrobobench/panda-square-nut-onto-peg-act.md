# openrobobench/panda-square-nut-onto-peg-act

## Resumen

`panda-square-nut-onto-peg-act` es una política robótica de imitación entrenada con el algoritmo ACT (Action Chunking with Transformers) de LeRobot, publicada por OpenRoboBench como línea base oficial de la misión pública panda_sim.square_nut_onto_peg (M09). El modelo resuelve una tarea concreta de manipulación en simulación: un brazo Franka Panda monobrazo debe insertar una tuerca cuadrada en una clavija.

No es un modelo de lenguaje: es un modelo de visión-a-acción con 51.672.712 parámetros entrenado sobre 200 demostraciones en simulación (94.755 fotogramas a 30 fps), con backbone visual ResNet-18 y predicción por bloques de 100 acciones. Su relevancia práctica es servir de referencia reproducible en OpenRoboBench: permite validar un servidor de políticas, la conexión y el flujo de evaluación antes de sustituirlo por un checkpoint propio. Obtiene un 64 % de éxito (127/200 episodios en las semillas ocultas de la evaluación oficial, rango del 95 %: 57–70 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LeRobot ACT (Action Chunking with Transformers) con backbone visual ResNet-18 |
| Parámetros totales | 51.672.712 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; ventana de acción (chunk) de 100 acciones predichas por inferencia |
| Tipos de cuantización | No disponible; pesos en safetensors de precisión completa (el repo pesa 0.2 GB) |
| Idiomas soportados | No disponible (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`, más ficheros safetensors de normalización) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación de tipo transformer sobre clonación de comportamiento: un encoder visual (ResNet-18) procesa las imágenes de cámara frontal y de muñeca, se fusiona con las 8 posiciones articulares actuales y el transformer decodifica un bloque de 100 acciones objetivo (chunking de acciones) para las 8 articulaciones del brazo. La predicción por bloques amortigua el error acumulado de la política frente a la predicción paso a paso.

El entrenamiento se realizó con 200 demostraciones de la misión grabadas en simulación (94.755 fotogramas a 30 fps), durante 80.000 pasos con batch size 16 y AdamW con learning rate 1e-05. El backbone visual parte de los pesos ImageNet de ResNet-18 de torchvision (BSD-3-Clause), ya incorporados dentro de `model.safetensors`, por lo que `pretrained_backbone_weights` está vacío y no se descarga nada adicional al cargar. No se menciona RLHF, DPO ni refuerzo: es estrictamente imitación supervisada. Por defecto la política ejerce 100 acciones por predicción sin *temporal ensembling*; en `config.json` puede activarse fijando `temporal_ensemble_coeff` a 0.05 y `n_action_steps` a 1, lo que hace predecir cada paso (requiere GPU recomendada) y puede reducir el éxito en misiones precisas.

## Capacidades

- Generación de trayectorias de control articular: salida de 8 objetivos de posición articular para el brazo Franka Panda.
- IGno procesamiento de lenguaje: no es un modelo conversacional ni multilingüe.
- Percepción visual desde dos cámaras (frontal y de muñeca) más las 8 posiciones articulares como entrada.
- Imitación de tareas de ensamblaje de precisión en simulación (insertar tuerca cuadrada en clavija).
- Ejecución por bloques de 100 acciones, con opción de *temporal ensembling* para suavizar el movimiento.
- Integración con el servidor de políticas de LeRobot v0.7.0 (`lerobot-policy-server`) y con el kit de simulación de OpenRoboBench para evaluación local reproducibles.
- No dispone de tool calling, agentes, razonamiento multi-paso ni modalidades de audio.

## Casos de uso

- Validación de infraestructura de evaluación: usar el modelo como referencia para comprobar que el servidor de políticas, la conexión y el kit de simulación de la misión M09 funcionan antes de desplegar un checkpoint propio.
- Reproducción de la línea base del leaderboard: ejecutar los 10 episodios públicos del kit y comparar el 64 % de éxito oficial con el resultado local.
- Estudio de *action chunking* en manipulación: comparar la configuración por defecto (100 acciones por predicción) con la de *temporal ensembling* activado para medir el compromiso entre suavidad y tasa de éxito.
- Investigación en imitación robótica: punto de partida para *fine-tuning* sobre demostraciones adicionales de la misma tarea o de tareas relacionadas de ensamblaje.
- Generación de datos sintéticos de trayectoria: emplear las salidas del modelo como política de recogida para ampliar el conjunto de demostraciones en simulación.
- Docencia y experimentación en robótica: escenario completo de simulación ejecutable en Linux o Mac con Apple Silicon sin necesidad de robot físico, con vídeos de evaluación generados por el kit.
- Banco de pruebas de codificación de políticas: servir como baseline de precisión para medir mejoras al cambiar el backbone visual o el tamaño del chunk.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalle |
|---|---|---|
| OpenRoboBench Panda Mission M09 (semillas ocultas, evaluación oficial) | 64 % | 127/200 episodios, rango del 95 %: 57–70 %, con bloques de 100 acciones |

No se han publicado resultados de benchmarks en la información disponible más allá del resultado oficial de la misión M09.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y el backbone ResNet-18, el peso en memoria es reducido (el repositorio completo ocupa 0,2 GB), por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: el kit instala PyTorch con CUDA si detecta controlador NVIDIA (`UV_TORCH_BACKEND=auto`); no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (0,2 GB de repositorio); concretamente cualquier GPU con unos pocos GB de VRAM, aunque el autor no indica cifras.
- Opciones de despliegue: LeRobot v0.7.0 con `lerobot-policy-server --config_path=server.yaml --model.repo_or_path=<ruta>`, o ejecución local con el kit de simulación `panda_sim.square_nut_onto_peg` mediante `run_public_seeds.py`.
- Latencia y throughput: no disponible. Se indica que con *temporal ensembling* activado (predicción en cada paso) se recomienda GPU; no hay cifras de latencia publicadas.

## Comparativa con modelos similares

No se han proporcionado resultados de benchmarks de modelos alternativos en la información disponible. La comparativa cualitativa con otras políticas LeRobot de la misma categoría (ACT de otros repositorios) no está disponible en los datos suministrados.

| Modelo | Parámetros | Contexto/ventana | Resultado M09 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openrobobench/panda-square-nut-onto-peg-act | 51,7 M | 100 acciones por bloque | 64 % (127/200) | CC BY 4.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo especializado en una única tarea de simulación; no generaliza a tareas, objetos o morfologías no vistas.
- Sesgos conocidos: no documentados; al entrenarse con 200 demostraciones en simulación, hereda los sesgos de esa distribución y no hay datos de validación en mundo real.
- Riesgo de alucinación en el sentido habitual de LLM no aplica; el riesgo equivalente es el error de trayectoria en zonas fuera de la distribución de demos.
- Limitaciones de idioma: no hay capacidad de lenguaje; los campos de idiomas no están disponibles.
- Licencia CC BY 4.0: permite uso comercial con atribución ("OpenRoboBench baseline (panda_m09_act)"). LeRobot (Apache-2.0) no está incluido; el backbone proviene de ResNet-18 de torchvision (BSD-3-Clause), ya incorporado en `model.safetensors`.
- Caveat de producción: el modelo no está ajustado para ganar; es una línea base de referencia. El bloque de 100 acciones sin *temporal ensembling* es la configuración del leaderboard; activarlo puede reducir el éxito en misiones precisas.
- Dependencia de la versión de LeRobot: requiere v0.7.0 y uv 0.8 o superior para el kit de simulación.
- No hay métricas de robustez frente a cambios de iluminación, cámara o fricción; los resultados solo provienen de las semillas de simulación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrobobench/panda-square-nut-onto-peg-act
- Página de la misión M09 y leaderboard: https://openrobobench.org/board/16
- Guía de OpenRoboBench: https://openrobobench.org/guide
- Página de envío: https://openrobobench.org/submit
- Kit de simulación: https://openrobobench.org/kits/panda_sim.square_nut_onto_peg.tar.gz
- Dataset: openrobobench/panda-square-nut-onto-peg
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
