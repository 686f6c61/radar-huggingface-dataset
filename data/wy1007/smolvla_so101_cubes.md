# WY1007/smolvla_so101_cubes

## Resumen

smolvla_so101_cubes es un modelo de vision-lenguaje-accion (VLA) compacto, un fine-tuning de lerobot/smolvla_base publicado por el usuario WY1007. Está especializado en una tarea de manipulación robótica muy concreta: recoger y colocar un cubo rojo o verde con un brazo SO-101 (so_follower) equipado con dos cámaras (top y wrist). El modelo consume el estado articular (6 dimensiones) y tres imágenes de 256x256 píxeles, y produce una acción de 6 dimensiones por paso.

El modelo se distribuye en formato safetensors con 450.046.176 parámetros (aproximadamente 450 millones) y un tamaño de repositorio de 0,9 GB. Es relevante porque demuestra el flujo completo de LeRobot: fine-tuning de un VLA pequeño sobre un dataset propio de 108 episodios y 49.581 frames a 30 FPS, desplegable en hardware de consumo. La licencia Apache 2.0 facilita su reutilización y experimentación.

No obstante, conviene subrayar que se trata de un checkpoint de investigación con cero descargas y sin resultados de evaluación publicados. Su valor es principalmente como ejemplo reproducible de entrenamiento de políticas VLA con LeRobot 0.7.0, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), transformer multimodal con codificador visual y decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural como salida; recibe una instrucción de tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo VLA compacto que combina un codificador visual con un transformer que mapea observaciones (estado articular e imágenes) a acciones. En este fine-tuning concreto, la política recibe `observation.state` de forma `(6,)` y tres cámaras de `(3, 256, 256)`, aunque la model card declara dos cámaras físicas (`top` y `wrist`); la tercera entrada visual aparece en la tabla de inputs sin detallarse su origen. La salida es un vector de acción de `(6,)` por paso de control.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset WY1007/so101_cube_red_green: 108 episodios, 49.581 frames a 30 FPS, con dos tareas ("Pick up and place the red cube" y "Pick up and place the green cube"). La configuración fue de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales; es aprendizaje por imitación supervisado.

## Capacidades

- Generación de acciones de control para un brazo robótico SO-101 (6 grados de libertad) a partir de observaciones visuales y de estado.
- Ejecución de dos tareas de manipulación: recoger y colocar un cubo rojo y recoger y colocar un cubo verde.
- Procesamiento multimodal: integra dos (o tres, según la tabla de inputs) vistas de cámara de 256x256 con el estado articular.
- Condicionamiento por instrucción de tarea en lenguaje natural ("Pick up and place the red cube").
- Despliegue en hardware de consumo según la descripción de SmolVLA.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: es una política de imitación, no un modelo conversacional.
- Capacidades multilingües: no disponibles; la instrucción de tarea se usa como condicionamiento, no como generación.

## Casos de uso

- Demostración reproducible de fine-tuning VLA: sirve como referencia para entrenar políticas SmolVLA sobre datasets propios con LeRobot, replicando la configuración de 20.000 pasos y batch 16.
- Clasificación y manipulación de objetos por color en entornos controlados: el modelo distingue cubos rojos y verdes y ejecuta la secuencia de pick-and-place, útil para validar pipelines de percepción-acción.
- Benchmark interno de infraestructura robótica: al ser un checkpoint pequeño (0,9 GB), permite medir latencia de inferencia y throughput en distintas GPUs antes de escalar a políticas mayores.
- Investigación en aprendizaje por imitación: con 108 episodios y 49.581 frames, es un caso de estudio de cuántos datos bastan para una tarea de manipulación simple.
- Educación y prototipado con SO-101: el comando `lerobot-rollout` permite ejecutar la política en un brazo real en minutos, adecuado para talleres y laboratorios docentes.
- Punto de partida para data augmentation: se puede reentrenar con variaciones de iluminación, posiciones o distracciones para estudiar la robustez de SmolVLA frente a cambios de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros en precisión completa (fp32) el peso ronda 1,8 GB, y en fp16/bf16 aproximadamente 0,9 GB, a lo que hay que sumar activaciones y buffers de imagen.
- GPU recomendadas: no disponibles en la información proporcionada; SmolVLA se describe como desplegable en hardware de consumo, lo que sugiere GPUs consumer recientes.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint (0,9 GB en el repo), aunque no se confirma con datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WY1007/smolvla_so101_cubes | 450 M | no aplica | Pick-and-place de cubos con SO-101 | Apache 2.0 | Hugging Face (0 descargas) |
| lerobot/smolvla_base | no disponible en la información | no aplica | VLA base para fine-tuning | no disponible en la información | Hugging Face |
| Otros VLA de la familia SmolVLA | no disponible | no aplica | Manipulación robótica general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo con cubos rojo y verde, el modelo probablemente no generaliza a otros objetos, colores o posiciones no vistas.
- Riesgo de alucinación: en políticas de imitación se traduce en acciones erróneas o inseguras cuando la observación se sale de la distribución de entrenamiento; no hay evaluación que lo cuantifique.
- Limitaciones de contexto o idioma: la instrucción de tarea es un condicionamiento fijo; no hay soporte multilingüe ni conversacional documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no detalladas.
- Caveats para producción: cero descargas, cero likes y ausencia total de resultados de evaluación; no debe usarse en entornos reales sin validación previa. La discrepancia entre dos cámaras declaradas y tres entradas visuales en la tabla de inputs debe verificarse antes del despliegue. El modelo está atado a la morfología del SO-101 y a las posiciones de cámara del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WY1007/smolvla_so101_cubes
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cube_red_green
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_red_green
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
