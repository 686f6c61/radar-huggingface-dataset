# WZepher/act_so101_pick_place_10k

## Resumen

`act_so101_pick_place_10k` es una política de imitación entrenada con el método Action Chunking with Transformers (ACT) sobre el robot `so_follower` (SO-101) y publicada en Hugging Face Hub a través de LeRobot. No es un modelo de lenguaje: es un controlador visomotor que recibe el estado articular de 6 dimensiones y una imagen de muñeca de 480x640 y emite un vector de acción de 6 dimensiones. El autor es el usuario WZepher y la tarea concreta es "Put the eraser into the pencil case" (meter la goma en el estuche).

El modelo resuelve el problema clásico de manipulación robótica de pick-and-place aprendiendo de 32 episodios de teleoperación (9.482 fotogramas a 30 FPS). Su relevancia radica en que ACT es una de las referencias de imitación más citadas (paper arXiv 2304.13705) y este checkpoint demuestra el flujo completo de LeRobot 0.6.1: grabación de datos, entrenamiento y despliegue con `lerobot-rollout`.

Con 51,7 millones de parámetros y 3,1 GB de repositorio, es un modelo pequeño que cabe en cualquier GPU consumer, pero también muy especializado: solo funciona con la configuración de cámara y robot con la que fue entrenado y no tiene evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de robótica; las instrucciones de tarea son texto libre en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visomotora que predice *chunks* de acciones (varias acciones futuras de golpe) en lugar de un único paso, lo que reduce el error de compounding y suaviza la ejecución. El modelo combina un backbone visual que procesa la imagen de muñeca `observation.images.wrist` (3x480x640), una proyección del estado `observation.state` (6,) y un decodificador que genera acciones de 6 dimensiones. El paper original introduce además una pérdida de reconstrucción tipo CVAE para modelar la variabilidad humana en las demostraciones.

El entrenamiento se realizó con LeRobot 0.6.1 durante 10.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset de origen, `WZepher/so101_my_task_50ep_20261128_163705`, contiene 32 episodios y 9.482 fotogramas a 30 FPS de la tarea "Put the eraser into the pencil case". No se documenta composición adicional del dataset, aumento de datos ni fases de RLHF/DPO (no aplicables a imitación supervisada).

## Capacidades

- Control visomotor de pick-and-place: mueve un brazo SO-101 de 6 grados de libertad para coger un objeto y depositarlo en un contenedor.
- Predicción de chunks de acción: genera secuencias de acciones de 6 dimensiones en lugar de pasos individuales, lo que produce trayectorias más estables.
- Condicionamiento por tarea en texto: acepta una instrucción de tarea (`--task="Put the eraser into the pencil case"`) que debe coincidir con la del dataset de entrenamiento.
- Entrada multimodal limitada: una única cámara de muñeca (`wrist`) más el estado articular; no usa cámaras externas ni de muñeca adicionales.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: es una política reactiva de imitación.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Automatización de pick-and-place en laboratorio: usar la política con `lerobot-rollout` sobre un SO-101 calibrado para depositar objetos pequeños en un contenedor, aprovechando que el modelo ya está entrenado para esa tarea concreta.
- Base para fine-tuning con nuevos objetos: partir de este checkpoint y reentrenar con un dataset propio de 30-50 episodios para adaptar la tarea a otras piezas, gracias a que ACT converge con pocos datos.
- Docencia y prototipado de imitación: servir como ejemplo reproducible del pipeline LeRobot (grabar, entrenar, desplegar) en cursos de robótica de manipuladores de bajo coste.
- Benchmark interno de hardware SO-101: medir repetibilidad y latencia del brazo con una política conocida antes de invertir en datasets propios.
- Pruebas de integración de visión: validar la cadena cámara-muñeca, calibración y resolución 640x480 en un montaje real antes de escalar a tareas más complejas.
- Demostración de manipulación en ferias o vídeos: ejecutar la política en bucle (`--duration=60`) para mostrar el funcionamiento del robot sin necesidad de teleoperador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, latencia medida ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,2 GB, por lo que cualquier GPU con 4 GB o más es suficiente.
- GPU recomendadas: RTX 3060/4060 o superiores; también funciona en CPU para inferencia, aunque con mayor latencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), scripts de LeRobot en PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del robot, la cámara y el hardware. El control se ejecuta a 30 FPS según la tasa del dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_pick_place_10k (este) | 51,7 M | Pick-and-place SO-101 | no aplica | apache-2.0 | Hugging Face Hub |
| ACT original (paper 2304.13705) | ~80 M (según paper) | Imitación bimanual ALOHA | no aplica | MIT (código de referencia) | GitHub |
| Políticas LeRobot `act` genéricas | variable | Imitación en distintos robots | no aplica | apache-2.0 | Hugging Face Hub |
| Diffusion Policy (Chi et al.) | variable | Imitación visomotora | no aplica | MIT | GitHub |

No hay datos de rendimiento comparativo publicados para este checkpoint concreto, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real; el rendimiento es desconocido.
- Especialización extrema: solo funciona con el robot `so_follower`, una cámara `wrist` a 480x640 y la tarea "Put the eraser into the pencil case"; cambiar la cámara, la resolución o el objeto degrada el comportamiento.
- Dataset pequeño: 32 episodios y 9.482 fotogramas; probable sobreajuste a posiciones, iluminación y fondo del entorno de grabación.
- Sin capacidades de lenguaje: no genera texto, no razona y no admite instrucciones arbitrarias; la instrucción de tarea debe coincidir con la del entrenamiento.
- Riesgo de alucinación en el sentido de acciones incoherentes fuera de distribución: ante objetos o configuraciones no vistas, la política puede ejecutar movimientos erráticos sin señal de confianza.
- Sesgos de los datos de teleoperación: refleja el estilo, la velocidad y la precisión del operador que grabó las demostraciones.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad de seguridad en un robot real recae en el integrador; no hay garantías del autor.
- Requiere calibración previa del SO-101 y coincidencia exacta de los nombres de cámara con las claves de observación (`observation.images.wrist`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WZepher/act_so101_pick_place_10k
- Dataset de entrenamiento: https://huggingface.co/datasets/WZepher/so101_my_task_50ep_20261128_163705
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WZepher/so101_my_task_50ep_20261128_163705
