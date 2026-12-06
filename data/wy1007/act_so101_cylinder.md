# WY1007/act_so101_cylinder

## Resumen

`WY1007/act_so101_cylinder` es una política de imitación entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje, sino un controlador visuomotor para un brazo robótico de tipo `so_follower` (familia SO-101) que aprende a ejecutar la tarea "Pick and Place" a partir de demostraciones teleoperadas. El autor es el usuario WY1007 y el repositorio acumula 69 descargas y ningún "like" en el momento de la consulta.

El modelo consume una observación compuesta por el estado articular de 6 dimensiones (`observation.state`) y una imagen RGB de 480x640 píxeles procedente de una cámara cenital (`observation.images.top`), y produce una acción de 6 dimensiones (`action`). Internamente es un transformer con encoder visual y decodificador de acciones que predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error compuesto y estabiliza la ejecución en tiempo real a 30 FPS.

Su relevancia es práctica y acotada: sirve como referencia reproducible de un pipeline completo de LeRobot (grabación de dataset, entrenamiento y despliegue) para una tarea concreta de manipulación. No debe confundirse con un modelo fundacional de robótica: es una política especializada, de 51,7 millones de parámetros, entrenada sobre 118 episodios y 60.504 fotogramas de un único dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): encoder visual ResNet + transformer encoder-decoder con cabeza de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de un frame + estado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones oficiales para esta política) |
| Idiomas soportados | no aplica (modelo robótico; la tarea se especifica con la cadena "Pick and Place") |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (repositorio de 0,4 GB) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (ResNet preentrenado en ImageNet, según el paper original arXiv:2304.13705) que procesa la imagen cenital de 3x480x640, con un transformer encoder-decoder que fusiona la representación visual y el estado articular de 6 dimensiones. La salida es un chunk de acciones de 6 dimensiones por paso, con un mecanismo de agregación temporal (temporal ensembling) que suaviza las predicciones entre chunks consecutivos. Esta formulación, introducida por Zhao et al. en 2023, mitiga el problema de la varianza en políticas de imitación paso a paso.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `WY1007/so101_cylinder_v2_20261126_112009`: 118 episodios, 60.504 fotogramas a 30 FPS, tarea "Pick and Place". La configuración reportada es de 35.000 pasos, batch de 8, optimizador AdamW con learning rate 1e-5 y semilla 1000. No se documenta el número de tokens ni composición adicional del dataset, ni si hubo aumento de datos, RLHF o ajuste fino posterior; se trata de imitación supervisada pura sobre demostraciones teleoperadas.

## Capacidades

- Control visuomotor de un brazo SO-101 (`so_follower`) con 6 grados de libertad a partir de una cámara cenital.
- Ejecución de la tarea "Pick and Place" sobre cilindros, según la descripción del dataset de entrenamiento.
- Predicción de chunks de acción con agregación temporal, lo que reduce el jitter y mejora la suavidad del movimiento.
- Inferencia en tiempo real a 30 FPS, alineada con la frecuencia de captura del dataset.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: es una política de control, no un modelo generativo de propósito general.
- No dispone de modo "thinking", visión general, audio ni otras capacidades especiales más allá de la percepción visual de la cámara entrenada.

## Casos de uso

- **Automatización de pick-and-place en laboratorio:** el modelo ejecuta la tarea de recogida y colocación de cilindros sobre una mesa con cámara cenital, adecuado para prototipos de manipulación con el brazo SO-101 y para validar pipelines de imitación antes de escalar a tareas más complejas.
- **Reproducción de experimentos de ACT:** sirve como baseline reproducible para comparar variantes de ACT (distintos backbones, tasas de aprendizaje o número de pasos) sobre el mismo dataset de 118 episodios.
- **Docencia y formación en robótica de imitación:** al estar entrenado con LeRobot 0.7.0 y documentar la configuración completa, es útil en cursos que cubren grabación de datos teleoperados, entrenamiento y despliegue en hardware real.
- **Validación de hardware SO-101:** permite comprobar la calibración de un brazo `so_follower` y de la cámara cenital antes de invertir en la grabación de un dataset propio, ya que la política solo funciona si la cinemática y el encuadre coinciden con los del entrenamiento.
- **Punto de partida para fine-tuning:** el checkpoint puede ajustarse con un dataset propio de pick-and-place sobre la misma plataforma para adaptar la política a nuevos objetos o posiciones, reduciendo el coste frente a entrenar desde cero.
- **Benchmark interno de latencia y throughput:** útil para medir el rendimiento de inferencia de ACT en una GPU consumer y comparar con otras políticas de LeRobot (Diffusion Policy, VQ-BeT) sobre la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía con la nota "No evaluation results have been provided for this policy yet", por lo que no hay tasas de éxito en robot real ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el modelo tiene 51,7 M de parámetros. En fp32 ocupa aproximadamente 207 MB de pesos; en fp16, unos 103 MB. Con activaciones y buffer de imagen (3x480x640) el consumo real se sitúa típicamente por debajo de 1-2 GB de VRAM.
- **GPU recomendadas:** cualquier GPU con al menos 4 GB de VRAM es suficiente. Una RTX 3060, RTX 4060 o RTX 4090 funcionan sin problema; también una Jetson Orin Nano para despliegue embebido.
- **Cabe en GPU consumer:** sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para inferencia a baja frecuencia (aunque no se garantizan los 30 FPS).
- **Opciones de despliegue:** LeRobot (`lerobot-rollout`) es la vía oficial. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política. Para producción se puede exportar a TorchScript u ONNX (no documentado en la model card).
- **Latencia y throughput estimados:** no disponibles. La model card no reporta latencia medida; el único dato objetivo es la frecuencia de entrenamiento de 30 FPS, que marca el objetivo de inferencia en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WY1007/act_so101_cylinder` | 51,7 M | Estado 6D + imagen 3x480x640 | Pick and Place (SO-101) | no disponible | Hugging Face (LeRobot) |
| ACT original (Zhao et al., 2023) | ~80 M (ResNet-18 + transformer) | Estado + múltiples cámaras | Manipulación bimanual (ALOHA) | MIT (código de referencia) | GitHub del paper |
| Diffusion Policy (Chi et al., 2023) | variable según backbone | Estado + imagen | Manipulación diversa | MIT (código de referencia) | GitHub del paper |
| Otras políticas LeRobot en el Hub | variable | variable | variable | variable | Hugging Face (LeRobot) |

La comparación con ACT original y Diffusion Policy es cualitativa: no hay datos de éxito publicados para esta política concreta que permitan una comparación numérica. En términos de tamaño, esta política es más pequeña que el ACT de referencia del paper, lo que sugiere un backbone visual más ligero, aunque la model card no detalla la arquitectura exacta.

## Limitaciones y advertencias

- **Licencia no especificada:** la model card indica "More Information Needed", por lo que no se puede garantizar el uso comercial. Es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- **Sobreajuste al entorno de entrenamiento:** la política se entrenó con una única cámara cenital y un brazo `so_follower` concreto. Cambios en iluminación, posición de la cámara, fondo de la mesa u objetos distintos a los del dataset degradarán el rendimiento sin aviso.
- **Sin evaluación publicada:** no hay tasas de éxito en robot real, por lo que no se puede afirmar que la política funcione de forma fiable fuera del conjunto de entrenamiento.
- **Dataset pequeño y de una sola tarea:** 118 episodios y una única tarea ("Pick and Place") limitan la generalización. No hay evidencia de robustez ante distracciones, oclusiones o variaciones de posición.
- **Riesgo de alucinación en el sentido robótico:** la política puede generar acciones plausibles pero incorrectas (por ejemplo, colisiones o agarres fallidos) cuando la observación se sale de la distribución de entrenamiento; no hay mecanismo de verificación interna.
- **Sin soporte multilingüe ni de texto:** no es un modelo de lenguaje; no procesa instrucciones en lenguaje natural más allá de la cadena de tarea usada en el rollout.
- **Dependencia de LeRobot 0.7.0:** la API de `lerobot-rollout` y los nombres de las claves de observación pueden cambiar en versiones posteriores, lo que rompería la reproducibilidad.
- **Sin cuantizaciones oficiales:** no se documentan versiones GGUF, ONNX ni cuantizadas, lo que limita el despliegue en hardware muy restringido sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WY1007/act_so101_cylinder
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cylinder_v2_20261126_112009
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cylinder_v2_20261126_112009
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
