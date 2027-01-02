# samuelajala01/so101-red-cube-act-50-100k

## Resumen

`samuelajala01/so101-red-cube-act-50-100k` es una política de imitación para robótica entrenada con LeRobot, basada en el método Action Chunking with Transformers (ACT). El modelo aprende a partir de datos de teleoperación y predice fragmentos de acción (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación. Está desarrollado por el usuario `samuelajala01` y entrenado sobre el dataset `samuelajala01/so101-red-cube-pick-50`, con 50 episodios y 10 293 fotogramas a 30 FPS para la tarea "Put the red cube in the green box".

Está pensado para ejecutarse sobre un robot de tipo `so_follower` con dos cámaras (`front` y `wrist`) que observan imágenes de 480x640 y un vector de estado de dimensión 6, produciendo como salida un vector de acción de dimensión 6. Es relevante porque muestra el flujo completo de entrenamiento y despliegue de políticas ACT con LeRobot, desde la grabación de datos hasta el rollout con `lerobot-rollout`, y sirve como referencia reproducible para experimentos de imitación en robótica de bajo coste.

El repositorio ocupa 9,3 GB, lo que refleja los checkpoints de entrenamiento y los pesos en formato safetensors. El número de descargas (27) y de likes (1) indica que es un modelo de carácter experimental y de nicho, no una política con validación pública extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT), transformer con codificador visual y decodificador de acciones; salida en chunks |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; depende de la ventana de observaciones e historial configurada en la política) |
| Tipos de cuantizacion | no disponible (no se documenta cuantización para esta política) |
| Idiomas soportados | no disponible (política robótica con instrucción textual fija de tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Camaras | `front`, `wrist` (3x480x640 cada una) |
| Entrada de estado | `observation.state`, shape (6,) |
| Salida de accion | `action`, shape (6,) |
| Libreria | lerobot 0.7.2 |
| Dataset de entrenamiento | samuelajala01/so101-red-cube-pick-50 (50 episodios, 10 293 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 100 000 |
| Batch size | 8 |
| Optimizador | adamw, learning rate 1e-05 |
| Semilla | 1000 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que combina un codificador de imágenes con un transformer encoder-decoder. El encoder procesa las observaciones visuales de las cámaras `front` y `wrist` junto con el estado del robot, y el decoder genera una secuencia de acciones futuras (chunk) en lugar de una única acción inmediata. Esta predicción por chunks mitiga el problema de error compuesto típico de las políticas paso a paso y produce movimientos más suaves y estables en tareas de manipulación como recoger y colocar objetos.

El entrenamiento se realizó con LeRobot 0.7.2 durante 100 000 pasos, con batch size 8, optimizador AdamW y learning rate 1e-05, semilla 1000, sobre el dataset `samuelajala01/so101-red-cube-pick-50` (50 episodios, 10 293 fotogramas a 30 FPS). La tarea única es "Put the red cube in the green box". La model card no detalla la composición del dataset más allá de esos recuentos, ni indica si hubo fases de ajuste posteriores, aumento de datos o validación en robot real.

## Capacidades

- Generación de acciones continuas de dimensión 6 para el robot `so_follower` a partir de observaciones de estado e imagen.
- Predicción de chunks de acción, lo que permite trayectorias más coherentes que las políticas de un solo paso.
- Fusión de dos vistas visuales (`front` y `wrist`) con un vector de estado propioceptivo de 6 dimensiones.
- Ejecución de una tarea de manipulación concreta: colocar un cubo rojo en una caja verde.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y despliegue (`lerobot-rollout`).
- No soporta tool calling, ni razonamiento multi-paso simbólico, ni capacidades multilingües, ni visión generalista fuera del dominio de la tarea entrenada.
- No dispone de modo de pensamiento (etiquetas think) ni de capacidades de audio.

## Casos de uso

- Recogida y colocación de objetos en un robot SO-101: la política está entrenada específicamente para "Put the red cube in the green box" y puede ejecutarse en bucle con `lerobot-rollout` durante una duración configurable, por ejemplo 60 segundos, en el robot `so_follower`.
- Banco de pruebas de imitación de bajo coste: sirve para validar el flujo completo de LeRobot (grabación, entrenamiento y rollout) con dos cámaras OpenCV a 640x480 y 30 FPS, útil en laboratorios con presupuesto reducido.
- Reproducción de experimentos ACT: al incluir la configuración completa de entrenamiento (100 000 pasos, batch 8, AdamW, lr 1e-05, semilla 1000), permite replicar resultados y comparar variaciones de hiperparámetros.
- Punto de partida para reentrenamiento en tareas nuevas: la receta `lerobot-train --policy.type=act` con un dataset propio permite adaptar la arquitectura a otras tareas de manipulación con el mismo robot.
- Evaluación de generalización a perturbaciones: útil para medir sensibilidad a cambios de iluminación, posición del cubo o presencia de distractores, aunque el autor no haya publicado resultados de evaluación.
- Docencia y formación en robótica: el par política-dataset sirve como ejemplo didáctico de aprendizaje por imitación con datos teleoperados y de cómo se estructura una política ACT en la práctica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política; la sección de evaluación aparece vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (9,3 GB) incluye checkpoints de entrenamiento y no permite estimar de forma fiable la huella de inferencia; no debe inferirse el número de parámetros a partir de él.
- GPU recomendadas: no disponibles en la documentación. El comando de entrenamiento de referencia usa `--policy.device=cuda`, por lo que se asume entrenamiento en GPU NVIDIA, sin modelo concreto especificado.
- Cabe en GPU de consumo: no disponible; no hay datos publicados de consumo de memoria.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path`), con integración de cámaras OpenCV a 640x480 y 30 FPS. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La frecuencia de control de referencia del dataset es de 30 FPS, pero no se publica la latencia de inferencia de la política.
- Nota de despliegue: los nombres de cámara deben coincidir con las claves de observación del entrenamiento (`front`, `wrist`) y el puerto del robot (`--robot.port`) es específico de cada máquina.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| samuelajala01/so101-red-cube-act-50-100k | ACT (LeRobot) | no disponible | no disponible | sin evaluación publicada | no disponible | Hugging Face, 27 descargas |
| Políticas ACT de LeRobot (referencia) | ACT | no disponible | no disponible | no disponible | según repo LeRobot | código y guías en huggingface.co/docs/lerobot |
| Políticas de imitación alternativas para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados para esta política frente a alternativas concretas de la misma categoría; la comparativa se limita a la referencia metodológica de ACT y a la documentación de LeRobot.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dominio muy restringido: entrenada para una única tarea ("Put the red cube in the green box") con un objeto y una caja concretos; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de la configuración de cámara: los nombres `front` y `wrist`, la resolución 480x640 y los 30 FPS son parte del contrato de observación; cambios en la disposición o calibración de cámaras degradarán el rendimiento.
- Licencia no especificada: la model card marca la licencia como "More Information Needed", por lo que el uso comercial queda sin garantía legal hasta que el autor la defina.
- Riesgo de alucinación en el sentido de acciones erróneas: como toda política de imitación, puede producir trayectorias incorrectas ante distribuciones de entrada fuera del dataset de entrenamiento (posiciones nuevas, iluminación distinta, distractores).
- Sesgos del dataset: con solo 50 episodios y 10 293 fotogramas, la cobertura de posiciones, orientaciones y condiciones de iluminación es limitada.
- Tamaño del repositorio elevado (9,3 GB) por los checkpoints de entrenamiento, lo que puede dificultar su descarga y almacenamiento en entornos con recursos limitados.
- El ejemplo de la model card referencia `--policy.path=samuelajala01/so101-red-cube-act-50-50k`, que no coincide con el ID de este repositorio (`...-50-100k`); conviene verificar la ruta correcta antes de ejecutar el rollout.
- No es un modelo de lenguaje: no admite prompts libres, tool calling ni razonamiento simbólico; la cadena de tarea es una instrucción fija.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelajala01/so101-red-cube-act-50-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/samuelajala01/so101-red-cube-pick-50
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=samuelajala01/so101-red-cube-pick-50
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
