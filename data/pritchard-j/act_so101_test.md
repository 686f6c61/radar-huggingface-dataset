# pritchard-j/act_so101_test

## Resumen

`pritchard-j/act_so101_test` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. El modelo lo publica el usuario pritchard-j en Hugging Face mediante la librería LeRobot de Hugging Face, y está diseñado para controlar un brazo robótico de tipo `so100_follower` equipado con dos cámaras (frontal y lateral).

El problema que resuelve es el control visuomotor de un robot manipulador a partir de demostraciones teleoperadas: recibe el estado de las articulaciones y dos imágenes RGB de 480x640 y devuelve un vector de acción de 6 dimensiones. Se trata de un modelo pequeño (51,6 millones de parámetros) y muy especializado, entrenado sobre un único dataset de 50 episodios para una tarea concreta: introducir un ladrillo de Lego rosa en una caja transparente.

Por su naturaleza, no es un modelo de lenguaje ni un modelo generativo de propósito general, sino una política de robótica de investigación con fines de prueba y demostración. Su relevancia es la de servir como ejemplo reproducible del flujo de trabajo de LeRobot para entrenar y desplegar políticas ACT en hardware asequible tipo SO-100/SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana temporal de observaciones propia de ACT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |
| Tipo de robot | so100_follower |
| Cámaras de entrada | up, side (3x480x640 cada una) |
| Entrada de estado | observation.state, forma (6,) |
| Salida de acción | action, forma (6,) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo implementa ACT, descrito en el artículo arXiv:2304.13705. Se trata de un transformer que combina un codificador visual (procesa las dos imágenes de las cámaras `up` y `side`) con el estado de las articulaciones, y un decodificador que genera un chunk de acciones futuras en lugar de una sola acción por paso. Esta predicción por chunks reduce el error de compounding y suele mejorar la tasa de éxito en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `lerobot/svla_so101_pickplace`: 50 episodios, 11.939 fotogramas a 30 FPS, para la tarea "pink lego brick into the transparent box". La configuración fue de 200 pasos de entrenamiento, batch size 8, optimizador AdamW y learning rate 1e-05 con semilla 1000. No se indica en la información disponible si hubo aumento de datos, RLHF ni otras técnicas adicionales; el volumen de entrenamiento es muy reducido, coherente con una prueba de pipeline.

## Capacidades

- Control visuomotor de un brazo robótico `so100_follower` a partir de dos cámaras RGB y el estado de 6 articulaciones.
- Predicción de chunks de acción (secuencias cortas de movimientos) en lugar de pasos individuales.
- Ejecución de una tarea de manipulación concreta: coger un ladrillo de Lego rosa y depositarlo en una caja transparente.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto.

## Casos de uso

- Demostración del pipeline de LeRobot: sirve para validar la instalación, el calibrado de hardware y el comando `lerobot-rollout` antes de entrenar políticas propias.
- Prueba de extremo a extremo en un robot SO-100/SO-101: permite comprobar que las cámaras, el puerto serie y las articulaciones responden correctamente con una política ya entrenada.
- Referencia de configuración de entrenamiento: el repositorio documenta los hiperparámetros (200 pasos, batch 8, lr 1e-05) útiles como plantilla para experimentos propios con ACT.
- Investigación en aprendizaje por imitación: base para comparar el rendimiento de ACT frente a otros métodos (Diffusion Policy, VQ-BeT) sobre la misma tarea y dataset.
- Docencia y talleres de robótica: ejemplo ligero (51,6 M de parámetros, 0,2 GB) que se puede ejecutar en un portátil con GPU modesta junto al robot.
- Reentrenamiento y ajuste fino: al estar publicado en formato LeRobot, se puede reutilizar como punto de partida para nuevas tareas de pick-and-place con el mismo robot y cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,6 M de parámetros en precisión completa (fp32) ocupa aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU para inferencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100); no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en placas integradas para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada; el formato safetensors permite cargarlo con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada. La frecuencia de control del dataset es de 30 FPS, pero no se especifica la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pritchard-j/act_so101_test | 51,6 M | ACT | Pick-and-place Lego (SO-100) | no disponible | Hugging Face |
| Políticas ACT de referencia en LeRobot | ~51 M (típico) | ACT | Manipulación diversa | según repositorio | Hugging Face / LeRobot |
| Diffusion Policy (referencia LeRobot) | no disponible | Diffusion | Manipulación diversa | según repositorio | Hugging Face / LeRobot |
| VQ-BeT (referencia LeRobot) | no disponible | VQ + transformer | Manipulación diversa | según repositorio | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo para este modelo concreto; la comparación se limita a la categoría y al método.

## Limitaciones y advertencias

- Modelo altamente especializado: solo está entrenado para una tarea y un robot concretos; no generaliza a otras tareas, objetos ni configuraciones de cámara sin reentrenamiento.
- Entrenamiento muy corto (200 pasos, 50 episodios): es probable que el rendimiento en robot real sea limitado o inestable; la model card no reporta evaluación.
- Sin licencia declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Sin resultados de evaluación ni vídeo de demostración: no hay evidencia publicada de la tasa de éxito.
- Sensible a cambios de iluminación, posición de objetos, distracciones y a variaciones entre robots del mismo modelo.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico.
- Riesgo de sobreajuste al dataset de demostración y de fallos ante condiciones no vistas durante el entrenamiento.
- La información sobre sesgos, alucinación y restricciones adicionales no está disponible; al ser una política de control, el riesgo principal es el fallo físico del robot, por lo que se recomienda supervisión y límites de seguridad en el hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pritchard-j/act_so101_test
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/svla_so101_pickplace
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
