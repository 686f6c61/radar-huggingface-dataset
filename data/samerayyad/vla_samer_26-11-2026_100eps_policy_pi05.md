# SamerAyyad/VLA_Samer_26.11.2026_100eps_policy_Pi05

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) denominada pi05, un fine-tuning del modelo base lerobot/pi05_base desarrollado por Physical Intelligence. El ajuste lo ha realizado el usuario SamerAyyad sobre un conjunto de datos propio de 100 episodios para una tarea concreta de manipulación robótica: coger una CPU con una ventosa y colocarla en una caja. El modelo resultante se distribuye en formato safetensors a través de la librería LeRobot y está pensado para ejecutarse sobre un robot UR5.

La relevancia de esta ficha es acotada: no se trata de un modelo de propósito general, sino de una política de imitación entrenada para una única tarea y un único montaje físico (un UR5 con una cámara y una ventosa). Su valor está en servir como ejemplo reproducible del flujo de fine-tuning de pi05 en LeRobot y como punto de partida para quien quiera adaptar el modelo base a su propio robot y tarea.

El modelo tiene 4.143.404.816 parámetros (unos 4,14 mil millones) y un tamaño de repositorio de 9,4 GB. La información disponible sobre arquitectura interna, contexto, cuantizaciones o benchmarks es muy limitada: la model card se limita a describir la configuración de entrenamiento y el uso mediante la CLI de LeRobot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) pi05, implementación de LeRobot adaptada de OpenPI; detalles internos no disponibles |
| Parámetros totales | 4.143.404.816 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como pi05, un VLA de Physical Intelligence diseñado para generalización en entornos abiertos y evolución de pi0. La implementación concreta es la de LeRobot, adaptada del repositorio OpenPI. No se detallan en la información disponible el tipo de backbone, el mecanismo de atención, la composición del dataset de preentrenamiento ni si hubo RLHF o DPO; esos datos corresponden al modelo base lerobot/pi05_base y no se reproducen aquí.

El fine-tuning se realizó sobre el dataset SamerAyyad/VLA_Samer_26.11.2026_100eps, con 100 episodios, 67.696 fotogramas a 30 FPS y una única tarea: "Pick up the CPU with the suction gripper and place it in the box". La configuración de entrenamiento fue de 20.000 pasos, batch de 32, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot 0.6.2. Las entradas son una imagen de cámara de forma (3, 480, 640) y un vector de estado de 7 dimensiones; la salida es un vector de acción de 7 dimensiones, coherente con un UR5 de 6 ejes más la ventosa.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones visuales y de estado (política de imitación end-to-end).
- Ejecución de una tarea de manipulación concreta: recoger una CPU con ventosa y depositarla en una caja.
- Control de un robot UR5 con efector de succión, con acciones de 7 dimensiones.
- Procesamiento de imagen RGB a 480x640 y 30 FPS como entrada visual.
- Integración con el ecosistema LeRobot para rollout y reentrenamiento.
- No se documentan capacidades de tool calling, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento; al ser una política VLA, su salida es acción motora, no texto.

## Casos de uso

- Automatización de una celda de pick-and-place: la política ejecuta el ciclo de recogida con ventosa y depósito en caja sobre un UR5, adecuada para tareas repetitivas de manipulación de componentes electrónicos.
- Prueba de concepto de VLA en laboratorio: sirve para validar el pipeline completo de LeRobot (grabación, entrenamiento y rollout) antes de escalar a tareas más complejas.
- Base para fine-tuning adicional: al partir de lerobot/pi05_base, puede reentrenarse con nuevos datasets para variantes de la misma tarea (otras posiciones, otros objetos).
- Generación de datos de demostración: útil para comparar políticas de imitación y medir la variabilidad entre ejecuciones en un mismo montaje.
- Docencia y formación en robótica de imitación: ejemplo real y reproducible de entrenamiento de una política con 100 episodios y configuración documentada.
- Integración en un banco de pruebas de manipulación con ventosa: permite evaluar la robustez frente a cambios de iluminación o posición de la pieza en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,14 mil millones de parámetros en safetensors, los pesos ocupan aproximadamente 8,3 GB en fp16 y unos 16,6 GB en fp32, a lo que hay que sumar el coste del codificador visual y del estado de inferencia.
- GPU recomendadas: no disponibles en la información; por tamaño, una GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090, A100 40 GB) sería el rango razonable para fp16, pero no está confirmado por el autor.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas de 24 GB en fp16, aunque no hay confirmación oficial ni requisitos publicados.
- Opciones de despliegue: LeRobot (comando `lerobot-rollout`), que es el método documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política VLA de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamerAyyad/VLA_Samer_26.11.2026_100eps_policy_Pi05 | 4.143.404.816 | no disponible | Pick-and-place con UR5 | apache-2.0 | Hugging Face (34 descargas) |
| lerobot/pi05_base | no disponible en la información | no disponible | VLA base de propósito general | no disponible en la información | Hugging Face |
| Otras políticas LeRobot para UR5 | no disponible | no disponible | Manipulación | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Entrenada para una única tarea y un único montaje (UR5 con ventosa y una cámara); no se espera generalización a otros objetos, robots o configuraciones de cámara sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay tasas de éxito medidas, por lo que el rendimiento real en producción es desconocido.
- Dataset pequeño (100 episodios, 67.696 fotogramas) y una sola tarea, lo que limita la robustez frente a variaciones de iluminación, posición o distractores.
- Riesgo de sobreajuste al entorno de grabación y de fallos silenciosos en condiciones distintas a las de entrenamiento.
- No se documentan sesgos demográficos ni lingüísticos porque el modelo no procesa lenguaje de forma generativa; el riesgo principal es el fallo físico en la manipulación.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base lerobot/pi05_base debe verificarse por separado antes de un despliegue comercial.
- Requiere hardware robótico específico y calibración; no es un modelo desplegable en software puro.
- La model card no incluye información sobre cuantizaciones ni sobre el comportamiento en fp16/fp32, lo que dificulta planificar el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamerAyyad/VLA_Samer_26.11.2026_100eps_policy_Pi05
- Dataset de entrenamiento: https://huggingface.co/datasets/SamerAyyad/VLA_Samer_26.11.2026_100eps
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de pi05 de Physical Intelligence: https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamerAyyad/VLA_Samer_26.11.2026_100eps
