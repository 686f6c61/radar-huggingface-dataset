# Syqnal/act_kitting_bolt

## Resumen

Syqnal/act_kitting_bolt es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario Syqnal en Hugging Face y se ha entrenado y subido con LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real. Resuelve una tarea concreta de manipulación: coger un perno y colocarlo en una bandeja azul, sobre un robot de tipo `so_follower` (SO-100/SO-101 de LeRobot).

La política consume el estado articular de 6 dimensiones y dos cámaras RGB de 480x640 (frontal y de muñeca), y produce acciones de 6 dimensiones. Con 51.668.614 parámetros y un repositorio de 1,0 GB, es un modelo compacto pensado para inferencia en tiempo real a 15 FPS sobre hardware modesto, no un modelo de lenguaje.

Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de imitación (dataset de 143 episodios y 40.171 fotogramas, 40.000 pasos de entrenamiento) y como política lista para desplegar en un robot de bajo coste. No obstante, es un modelo de nicho, de un solo autor, sin resultados de evaluación publicados y orientado exclusivamente a una tarea y morfología concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación definida por el chunking de acciones, no documentada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos: tipo de robot `so_follower`; cámaras `front` y `wrist`; entrada `observation.state` de forma `(6,)`, `observation.images.front` y `observation.images.wrist` de forma `(3, 480, 640)`; salida `action` de forma `(6,)`; pipeline `robotics`; librería `lerobot`; versión de LeRobot 0.6.2.

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador de imágenes (backbone visual) con un transformer que genera predicciones de acciones en forma de chunks, es decir, secuencias cortas de acciones futuras en lugar de una acción por paso. Esta formulación reduce el problema de horizonte largo y mejora la estabilidad frente a errores acumulados, y el paper original reporta altas tasas de éxito en tareas de manipulación aprendidas de datos de teleoperación. La model card no detalla el backbone visual concreto, la dimensión del chunk ni la configuración interna del transformer.

El entrenamiento se realizó sobre el dataset Syqnal/kitting_bolt: 143 episodios, 40.171 fotogramas a 15 FPS, con las tareas "Pick the bolt and place it into the blue tray" y "Sort bolt to blue container". La configuración fue de 40.000 pasos, batch size 4, optimizador AdamW, learning rate 1e-05 y semilla 1000, usando LeRobot 0.6.2. No se documenta el uso de RLHF, DPO ni ninguna fase de ajuste posterior; es aprendizaje por imitación supervisado puro sobre demostraciones.

## Capacidades

- Manipulación robótica aprendida por imitación: ejecuta la secuencia de coger un perno y depositarlo en una bandeja azul.
- Predicción de chunks de acción de 6 dimensiones a partir de estado articular y dos vistas de cámara.
- Fusión de información visual multimodal: cámara frontal para contexto global y cámara de muñeca para precisión en la manipulación.
- Control a 15 FPS, compatible con el bucle de control de LeRobot y el robot `so_follower`.
- Despliegue mediante `lerobot-rollout` con la estrategia `base`, con duración configurable y tarea especificada por texto.
- Reentrenamiento reproducible con `lerobot-train` sobre el mismo dataset u otros compatibles.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, generación de texto, código ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Clasificación y ordenación de piezas en una célula de montaje: la política toma un perno de una posición conocida y lo coloca en la bandeja azul, adecuada para tareas repetitivas de kitting en líneas de ensamblaje de bajo volumen.
- Prototipado de pipelines de imitación: sirve como referencia completa (dataset, configuración y pesos) para que un equipo replique el flujo de LeRobot antes de entrenar sus propias tareas.
- Banco de pruebas de hardware SO-100/SO-101: permite validar calibración de cámaras y brazos, latencias y precisión de agarre con una política ya entrenada.
- Demostraciones educativas de aprendizaje por imitación: útil en cursos y talleres para mostrar el ciclo teleoperación-dataset-entrenamiento-despliegue con datos reales.
- Base para fine-tuning en tareas de pick-and-place similares: al compartir morfología y espacio de acciones, puede adaptarse con pocos episodios a variantes como cambiar el contenedor o el tipo de pieza.
- Evaluación comparativa de métodos de imitación: como política ACT de referencia, permite contrastar frente a Diffusion Policy o VQ-BeT sobre el mismo dataset y robot.
- Automatización de pruebas de regresión en robótica: ejecutar la política de forma repetida para detectar degradaciones en el control o en la percepción tras cambios de software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (número de ensayos, éxitos y tasa de éxito). Tampoco hay métricas de pérdida de entrenamiento ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros, los pesos en precisión completa ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, incluyendo GTX 1650, RTX 3050 o superiores.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para entrenamiento, una RTX 3090/4090 o A100/H100 acelera los 40.000 pasos, aunque el batch size 4 permite entrenar en GPUs de gama media.
- Cabe en GPU consumer: sí, con margen amplio; también es viable en CPU para inferencia, aunque con mayor latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: el dataset y el control operan a 15 FPS; no se publican cifras de latencia por inferencia ni de throughput medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Syqnal/act_kitting_bolt | 51,7 M | estado (6,) + 2 cámaras 480x640 | sin evaluación publicada | apache-2.0 | Hugging Face, 45 descargas |
| Políticas ACT de LeRobot (referencia) | variable según tarea | misma interfaz de observación | variable, según dataset | apache-2.0 | Hugging Face / LeRobot |
| Diffusion Policy (paper) | no disponible | observaciones multimodales | reportado en paper, no comparable directamente | no disponible | implementaciones en LeRobot |
| VQ-BeT (paper) | no disponible | observaciones multimodales | reportado en paper, no comparable directamente | no disponible | implementaciones en LeRobot |

La comparación cuantitativa con alternativas no está disponible porque este modelo carece de evaluación publicada y las alternativas se documentan en sus propios papers con tareas y robots distintos.

## Limitaciones y advertencias

- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito, robustez ni generalización.
- Especialización extrema: entrenado para una única tarea ("Pick the bolt and place it into the blue tray") y una morfología concreta (`so_follower`); no funcionará en otros robots sin reentrenamiento o fine-tuning.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación (`front`, `wrist`) y con la resolución 480x640; un montaje distinto degrada el rendimiento.
- Sensibilidad a cambios de entorno: posiciones de objetos, iluminación, fondos y distracciones distintas de las del dataset pueden provocar fallos; no se documenta aumento de datos ni evaluación de robustez.
- Dataset pequeño: 143 episodios y 40.171 fotogramas limitan la cobertura de variaciones; riesgo de sobreajuste a las condiciones de recogida.
- Autor único y bajo uso: 45 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni comunidad documentada.
- Riesgo de alucinación en sentido figurado: la política puede generar acciones erráticas o inseguras ante observaciones fuera de distribución; requiere parada de emergencia y supervisión en producción.
- Licencia apache-2.0: permite uso comercial y modificación con atribución, pero no hay garantías del autor sobre seguridad física ni idoneidad para entornos industriales.
- No es un modelo de lenguaje: no procesa texto libre, no soporta tool calling ni razonamiento simbólico; la tarea se pasa como cadena descriptiva al runner.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Syqnal/act_kitting_bolt
- Dataset de entrenamiento: https://huggingface.co/datasets/Syqnal/kitting_bolt
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Syqnal/kitting_bolt
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
