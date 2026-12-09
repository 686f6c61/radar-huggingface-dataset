# Z0217/so101-act-pick-cube

## Resumen

SO101 ACT Pick Cube es una política de control robótico basada en Action Chunking Transformer (ACT), desarrollada por el usuario Z0217 y publicada bajo licencia Apache 2.0. Está diseñada para que un brazo seguidor SO101 ejecute una única tarea de manipulación sobre mesa: coger un cubo rojo y depositarlo en un contenedor translúcido. No es un modelo de lenguaje, sino un modelo de imitación que mapea observaciones visuales y de estado articular directamente a comandos de actuación en espacio de articulaciones.

El modelo cuenta con aproximadamente 51,7 millones de parámetros, emplea un backbone visual ResNet-18 preentrenado en ImageNet-1K y un transformer de 512 de anchura con 8 cabezas de atención, 4 capas de encoder y 1 de decoder. Genera chunks de 100 acciones por inferencia, lo que reduce la frecuencia efectiva de replanificación y suaviza la ejecución. Se entrenó durante 100.000 pasos sobre 50 demostraciones teleoperadas (19.178 fotogramas a 30 FPS) recogidas con un par líder/seguidor SO101.

Su relevancia es acotada: se trata de una línea base reproducible para investigación y docencia en aprendizaje por imitación con LeRobot, no de un sistema listo para producción. La publicación incluye artefactos de compatibilidad con LeRobot v0.4.3 (pipelines de preprocesado y postprocesado con estadísticas de normalización extraídas del checkpoint original), lo que facilita su carga y evaluación offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) con encoder VAE y backbone visual ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; observación de 1 paso, chunk de 100 acciones) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de precisión completa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 206.699.736 B) más JSON de configuración y procesadores |

## Arquitectura y entrenamiento

ACT combina un backbone convolucional ResNet-18 preentrenado en ImageNet-1K que procesa dos cámaras de 640x480 (vista fija externa y vista de muñeca), con un transformer de anchura 512, 8 cabezas de atención, anchura feed-forward de 3200, 4 capas de encoder y 1 capa de decoder. Incluye un VAE con dimensión latente 32 y 4 capas de encoder, con peso KL de 10,0 y dropout de 0,1. La entrada son 6 dimensiones de estado articular (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll y gripper) y la salida son 6 dimensiones de acción en espacio de articulaciones. La política predice chunks de 100 acciones y ejecuta las 100 por inferencia (n_action_steps=100).

El entrenamiento se realizó con LeRobot v0.3.4 durante 100.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-5 (también para el backbone), weight decay 1e-4, gradient clipping 10,0, seed 1000, 4 workers de datos y AMP desactivado. El dataset contiene 50 demostraciones exitosas teleoperadas, 19.178 fotogramas a 30 FPS, con dos cámaras AV1 de 640x480 y una única instrucción de tarea. No se reporta uso de RLHF ni DPO, al tratarse de aprendizaje por imitación supervisado. El repositorio incluye pipelines de normalización migrados desde el checkpoint original mediante el script oficial de LeRobot; las estadísticas de imagen corresponden a la media y desviación de ImageNet usadas en entrenamiento.

## Capacidades

- Control robótico de pick-and-place en espacio articular para un brazo SO101 seguidor.
- Política de imitación visual-motora que consume dos vistas de cámara y estado de 6 articulaciones.
- Generación de chunks de 100 acciones, lo que permite ejecución abierta en bucle durante tramos largos sin replanificación.
- Inferencia offline verificada en CPU y GPU con salidas finitas de 6 dimensiones.
- Integración con el ecosistema LeRobot v0.4.3 mediante pipelines de preprocesado y postprocesado.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Docencia en aprendizaje por imitación: sirve como ejemplo mínimo reproducible de una política ACT entrenada de principio a fin con LeRobot, útil para que estudiantes comparen configuraciones y curvas de entrenamiento.
- Reproducción de línea base en investigación: permite medir el efecto de cambios en el dataset, el chunk size o el backbone sobre una tarea de pick-and-place fija y bien delimitada.
- Validación de pipelines de migración LeRobot: al incluir procesadores de normalización compatibles con v0.4.3, se puede usar para verificar que una instalación carga políticas antiguas correctamente.
- Pruebas de integración hardware-software: con `lerobot-record` y un SO101 real, se puede ensayar el bucle de captura, inferencia y actuación en un entorno controlado de laboratorio.
- Evaluación comparativa de políticas: al ser una tarea única y un dataset pequeño (50 demostraciones), resulta adecuada para contrastar ACT frente a otras políticas de imitación en igualdad de condiciones.
- Demostraciones educativas de robótica de mesa: el modelo puede ejecutar la tarea de coger el cubo y dejarlo en el contenedor en entornos de exhibición, siempre con supervisión y sin requisitos de seguridad crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa aproximadamente 207 MB, por lo que en FP32 se requiere del orden de 0,3-0,5 GB de VRAM incluyendo activaciones de las dos cámaras de 640x480; en FP16 se reduce aún más.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha verificado inferencia en CPU y GPU. Una RTX 4090 o A100 no son necesarias para esta carga.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia offline.
- Opciones de despliegue: LeRobot v0.4.3 (`ACTPolicy.from_pretrained`), `lerobot-record` para rollout real; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; la política ejecuta 100 acciones por inferencia, lo que amortiza el coste de cómputo por paso.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, otras políticas de imitación del ecosistema LeRobot (por ejemplo, Diffusion Policy o TDMPC) abordan tareas similares, pero no se aportan datos de parámetros, contexto ni rendimiento que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SO101 ACT Pick Cube | 51,7 M | no aplica | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo entrenado para una única tarea y un único entorno: no generaliza a otras posiciones de cubo, iluminación, fondo u objetos distintos.
- Solo 50 demostraciones y 19.178 fotogramas: alta sensibilidad a variaciones en la configuración de cámaras y a cambios en el brazo.
- No apto para producción ni para uso crítico en seguridad; el propio autor lo restringe a investigación y educación.
- Riesgo de sobreajuste al dataset y de fallos silenciosos ante distribuciones de entrada distintas a las de entrenamiento.
- No incluye checkpoints intermedios, estados del optimizador ni estados RNG, lo que limita la reproducibilidad exacta del entrenamiento.
- La compatibilidad verificada es con LeRobot v0.4.3; versiones distintas pueden requerir ajustes en los procesadores.
- No dispone de capacidades lingüísticas, de razonamiento simbólico ni de tool calling; cualquier uso fuera del control robótico carece de sentido.
- Licencia Apache 2.0 permite uso comercial del código y pesos, pero la idoneidad técnica y de seguridad debe evaluarse de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z0217/so101-act-pick-cube
- Dataset de entrenamiento: https://huggingface.co/datasets/Z0217/so101-pick-cube-dataset
- LeRobot (repositorio oficial): https://github.com/huggingface/lerobot
