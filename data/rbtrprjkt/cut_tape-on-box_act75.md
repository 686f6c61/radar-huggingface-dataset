# rbtrprjkt/cut_tape-on-box_act75

## Resumen

El modelo `cut_tape-on-box_act75` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. Lo desarrolla el usuario rbtrprjkt y se distribuye a través de Hugging Face Hub con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es una política visuomotora que mapea observaciones (estado del robot y cuatro cámaras) a comandos de acción de 7 dimensiones para un brazo robótico WidowX AI.

El modelo resuelve una tarea concreta y acotada: "Pick the custom utility knife and cut the black tape on the cardboard box" (coger el cuchillo de utilidad y cortar la cinta negra de la caja de cartón). Se entrenó mediante aprendizaje por imitación sobre 60 episodios teleoperados (53.826 fotogramas a 30 FPS) y consta de 51.645.063 parámetros almacenados en formato safetensors.

Su relevancia es la de un artefacto reproducible de robótica de manipulación: demuestra el flujo completo de LeRobot (grabación de datos, entrenamiento ACT, despliegue en robot real) sobre una tarea de corte con cuchillo, que exige precisión espacial y coordinación de ambas muñecas. No hay resultados de evaluación publicados, por lo que debe tratarse como una política experimental y no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación visuomotora |
| Parametros totales | 51.645.063 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana de observación definida por la configuración de ACT en LeRobot 0.6.2) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se especifica mediante una cadena de texto fija en el comando de rollout) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que predice trozos (chunks) de acciones futuras en lugar de un único paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación fina. La política consume `observation.state` con forma `(7,)` y cuatro imágenes RGB de 480x640 procedentes de las cámaras `cam_high`, `cam_low`, `cam_left_wrist` y `cam_right_wrist`, y produce una acción de forma `(7,)`. El robot objetivo es un `widowxai_follower_robot` con dos muñecas, lo que explica la combinación de vista cenital, vista baja y dos vistas de muñeca.

El entrenamiento se realizó con LeRobot 0.6.2 durante 75.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre el dataset `rbtrprjkt/cut-tape-on-box` (60 episodios, 53.826 fotogramas, 30 FPS). No se documenta el uso de RLHF, DPO ni técnicas de refinamiento posteriores; es aprendizaje por imitación puro a partir de demostraciones teleoperadas. La model card no detalla la composición exacta del dataset ni variaciones de posiciones, iluminación o distractores.

## Capacidades

- Manipulación robótica visuomotora: genera comandos de acción de 7 dimensiones para un brazo WidowX AI a partir de estado y cuatro cámaras.
- Ejecución de una tarea concreta de corte: coger un cuchillo de utilidad y cortar cinta negra sobre una caja de cartón.
- Predicción de chunks de acción, lo que aporta suavidad y consistencia temporal en la ejecución.
- Percepción multi-cámara: integra vista cenital, vista baja y las dos muñecas en una sola política.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto: la tarea se pasa como cadena fija al comando de rollout.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera de las cuatro cámaras de entrada.

## Casos de uso

- Automatización de una celda de corte de cinta en línea de embalaje: la política ejecuta la secuencia de coger cuchillo y cortar la cinta sobre cajas de cartón en un puesto fijo, siempre que el layout de cámara y robot coincida con el de entrenamiento.
- Reproducción de un experimento de imitación: sirve como referencia para validar el pipeline de LeRobot (grabación, entrenamiento ACT, rollout) antes de escalar a tareas propias.
- Base para fine-tuning con datos propios: al ser una política ACT de 51,6 M de parámetros y licencia Apache 2.0, se puede reentrenar con un dataset adicional de la misma tarea para adaptarla a nuevas posiciones de caja o cuchillo.
- Docencia y formación en robótica de manipulación: permite mostrar de extremo a extremo cómo se pasa de demostraciones teleoperadas a una política desplegable en un WidowX AI.
- Pruebas de integración hardware-software: útil para verificar calibración de cámaras, puertos del robot y sincronización a 30 FPS con `lerobot-rollout` antes de invertir en políticas más complejas.
- Benchmark interno de éxito de tareas de corte: aunque no hay tasas publicadas, el modelo puede usarse como línea base contra la que comparar variantes entrenadas con más episodios o con aumentos de datos.
- Investigación en chunking de acciones: permite estudiar el efecto del tamaño de chunk y del número de pasos de entrenamiento en tareas de precisión con herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet"), por lo que no existen tasas de éxito, métricas de precisión ni comparaciones cuantitativas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,6 M de parámetros en safetensors (aproximadamente 0,2 GB en fp32); la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, aunque el cuello de botella real es el procesamiento de cuatro imágenes de 480x640 a 30 FPS.
- GPU recomendadas: RTX 3060/4060 o superiores para despliegue en tiempo real; A100/H100 no son necesarias para esta política, pero pueden usarse para entrenamiento o para servir varios robots en paralelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-6 GB de VRAM; una RTX 4090 ofrece margen sobrado para inferencia a 30 FPS.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=rbtrprjkt/cut_tape-on-box_act75`; el resto del ecosistema LeRobot (scripts de entrenamiento `lerobot-train`, evaluación y visualización de dataset) es compatible. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del número de cámaras conectadas y de la frecuencia de control del WidowX AI. El dataset se grabó a 30 FPS, lo que sugiere que el bucle de control debe sostener esa cadencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rbtrprjkt/cut_tape-on-box_act75 (este) | 51,6 M | estado (7,) + 4 cámaras 480x640 | Cortar cinta en caja con cuchillo | Apache 2.0 | Hugging Face Hub, 29 descargas |
| Políticas ACT de referencia en LeRobot (p. ej. `lerobot/act_aloha_sim_transfer_cube_human`) | del orden de decenas de millones (no confirmado en la información disponible) | estado + cámaras según configuración | Tareas de manipulación simuladas o reales | Apache 2.0 (según repositorio) | Hugging Face Hub |
| Políticas Diffusion Policy en LeRobot | no disponible en la información proporcionada | estado + cámaras | Manipulación visuomotora | Apache 2.0 (según repositorio) | Hugging Face Hub |

La comparación cuantitativa con alternativas no es posible porque este modelo no publica tasas de éxito ni métricas de evaluación, y las alternativas citadas tampoco se han verificado con datos en esta ficha. La comparación debe limitarse a categoría (política de imitación ACT), licencia permisiva y formato de distribución.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su robustez fuera de las condiciones de entrenamiento.
- Sesgo de dominio: entrenado con 60 episodios de una única tarea y un único robot (`widowxai_follower_robot`); probablemente falle ante cambios de posición de la caja, iluminación, tipo de cuchillo o cinta.
- Dependencia estricta de la configuración de cámaras: los nombres `cam_high`, `cam_low`, `cam_left_wrist` y `cam_right_wrist` y sus posiciones deben coincidir con las del entrenamiento; cualquier cambio invalida la política.
- Riesgo de alucinación en el sentido robótico: puede ejecutar movimientos plausibles pero incorrectos (por ejemplo, aproximarse al cuchillo sin agarre firme) sin señal de error interna.
- Tarea potencialmente peligrosa: implica un cuchillo de utilidad; el despliegue requiere parada de emergencia, límites de fuerza y supervisión humana.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el integrador.
- No es un modelo de lenguaje: no procesa instrucciones en lenguaje natural variables, solo la cadena de tarea fija con la que se entrenó.
- Fecha de creación futura en los metadatos (2026-11-28): conviene verificar la integridad del repositorio y la versión de LeRobot (0.6.2) antes de reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rbtrprjkt/cut_tape-on-box_act75
- Dataset de entrenamiento: https://huggingface.co/datasets/rbtrprjkt/cut-tape-on-box
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rbtrprjkt/cut-tape-on-box
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
