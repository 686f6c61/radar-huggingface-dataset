# SieloRobotics/fineart_vla_machine_tending_II_action

## Resumen

FineART-VLA machine tending II action es un checkpoint de ajuste fino (post-training) del modelo vision-language-action (VLA) `lerobot/FineART-VLA-subtask-midtrained`, desarrollado por SieloRobotics. El modelo está especializado en tareas de "machine tending", es decir, la alimentación y retirada de piezas en máquinas herramienta dentro de entornos de fabricación, y ha sido entrenado sobre el dataset propio `SieloRobotics/rebot_machine_tending_II_annotated`.

La relevancia de este checkpoint es acotada y muy específica: no se trata de un modelo de propósito general, sino de un artefacto de investigación aplicada en robótica que traduce observaciones visuales y consignas de tarea en acciones de control para un brazo robótico. Su interés principal reside en demostrar la viabilidad del ajuste fino de un VLA preentrenado sobre un conjunto de datos anotado propio, un flujo de trabajo cada vez más habitual en laboratorios de robótica que no pueden permitirse entrenar un VLA desde cero.

La información pública disponible es muy escasa: la model card se limita a indicar el modelo base y el dataset de ajuste, y no detalla arquitectura, número de parámetros, longitud de contexto ni composición de los datos de entrenamiento. El repositorio ocupa 18,7 GB en formato safetensors, lo que sugiere pesos de precisión completa o media precisión de un modelo de tamaño medio, pero no permite inferir el número exacto de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de licencia de Gemma) |
| Formato de pesos | safetensors (tamano del repo: 18,7 GB) |

## Arquitectura y entrenamiento

El modelo es un VLA construido a partir de `lerobot/FineART-VLA-subtask-midtrained`, un checkpoint intermedio del proyecto FineART dentro del ecosistema LeRobot. La model card no describe la arquitectura interna (componente visual, componente de lenguaje y cabecera de acciones), el número de parámetros ni el esquema de atención o de fusión multimodal. Por el nombre del modelo base y el flujo de trabajo de LeRobot, cabe esperar un transformer multimodal con una cabeza de predicción de acciones, pero este extremo no está confirmado en la documentación publicada.

El entrenamiento consiste en un ajuste fino supervisado sobre el dataset `SieloRobotics/rebot_machine_tending_II_annotated`, con anotaciones de tareas de machine tending. No se especifican el número de tokens, el número de episodios de demostración, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o aprendizaje por imitación con objetivos auxiliares. La model card únicamente indica que los checkpoints se guardan en `checkpoints/` durante la ejecución del entrenamiento.

## Capacidades

- Control robótico guiado por visión: genera acciones de robot a partir de observaciones visuales y de una consigna de tarea, orientado a operaciones de machine tending.
- Ajuste específico de tarea: especializado en el dominio del dataset `rebot_machine_tending_II_annotated`, no en robótica general.
- Herencia del modelo base: al derivar de `FineART-VLA-subtask-midtrained`, se espera que conserve la interfaz de entrada/salida del VLA original (observación visual más instrucción), aunque no se documenta explícitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): visión como entrada para la política de acciones; no se documentan otras capacidades especiales.

## Casos de uso

- Alimentación de máquinas herramienta en líneas de fabricación: el modelo traduce la imagen de la célula de trabajo y la consigna de tarea en trayectorias de agarre y colocación de piezas, lo que permite automatizar la carga y descarga de piezas en tornos o fresadoras dentro de un banco de pruebas de laboratorio.
- Investigación en ajuste fino de VLA: sirve como referencia reproducible para equipos que quieran replicar el flujo de post-training de un VLA de LeRobot sobre un dataset anotado propio de manipulación.
- Evaluación de políticas de imitación en entornos controlados: útil para comparar el rendimiento de un checkpoint ajustado frente al modelo base en la misma tarea de machine tending, midiendo tasas de éxito por episodio.
- Prototipado de células robóticas flexibles: permite validar en simulación o en un banco físico si la política aprendida generaliza a variaciones de posición de la pieza antes de invertir en un sistema industrial.
- Generación de datos sintéticos de manipulación: las trayectorias generadas por el modelo pueden servir como punto de partida para aumentar el dataset de entrenamiento con rollouts adicionales.
- Docencia y demostraciones de VLA: adecuado para mostrar en un curso o taller cómo un modelo multimodal pasa de la percepción visual a la acción motora en una tarea industrial concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de pesos ocupa 18,7 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos sin cuantizar, más el overhead de activaciones y del codificador visual.
- GPU recomendadas: no disponibles. Por el tamaño de los pesos, una GPU con 24 GB o más (RTX 4090, L40S, A100 40 GB, H100) sería el punto de partida razonable para inferencia sin cuantización, pero no hay confirmación del fabricante.
- ¿Cabe en GPU de consumo? No confirmado; probablemente requiere una GPU de gama alta con 24 GB o más para cargar los pesos completos, y podría caber en GPUs de 16 GB solo con cuantización, opción no documentada.
- Opciones de despliegue: no documentadas. Al tratarse de un modelo del ecosistema LeRobot, el despliegue natural sería mediante las utilidades de LeRobot para políticas VLA, pero no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SieloRobotics/fineart_vla_machine_tending_II_action | no disponible | no disponible | Machine tending (VLA) | Gemma | Hugging Face |
| lerobot/FineART-VLA-subtask-midtrained | no disponible | no disponible | VLA general con subtareas | no disponible | Hugging Face |
| Otros VLA de robotica abierta (p. ej. familias OpenVLA o pi0) | no disponible en la informacion proporcionada | no disponible | Manipulacion robotica general | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para una tarea concreta de machine tending sobre un dataset específico; su comportamiento fuera de ese dominio no está garantizado.
- Documentación insuficiente: no se publican arquitectura, número de parámetros, contexto, datos de entrenamiento ni métricas, lo que dificulta evaluar su idoneidad para producción.
- Riesgo de sobreajuste al entorno de entrenamiento: al ser un ajuste fino sobre un dataset propio, es probable que la política dependa de la configuración de cámara, iluminación y disposición física del banco de pruebas original.
- Riesgo de alucinación en el sentido de acciones incorrectas: como política de control, puede generar trayectorias erráticas o inseguras ante situaciones no vistas, con el consiguiente riesgo físico en un entorno con maquinaria.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los términos de la licencia de Gemma, que imponen restricciones y obligaciones específicas; es necesario revisarlos antes de cualquier despliegue productivo.
- Idiomas: no se documenta soporte multilingüe; las consignas de tarea podrían estar limitadas al idioma usado en el dataset de entrenamiento.
- Sin garantías de mantenimiento: el repositorio registra 0 descargas y 0 likes, y no hay evidencia de soporte activo por parte del autor.
- Fecha de creación futura registrada (2026-11-17): conviene verificar la integridad y procedencia de los artefactos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SieloRobotics/fineart_vla_machine_tending_II_action
- Modelo base: https://huggingface.co/lerobot/FineART-VLA-subtask-midtrained
- Dataset de ajuste: `SieloRobotics/rebot_machine_tending_II_annotated` (referenciado en la model card; no se proporciona URL directa)
- Repositorio LeRobot: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
