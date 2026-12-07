# zk0bot/onarm-ft-zk0-so101

## Resumen

onarm-ft-zk0-so101 es un checkpoint de ajuste fino (fine-tune) del modelo SmolVLA, una politica vision-language-action (VLA) orientada a control de robots manipuladores. Lo publica el usuario zk0bot como artefacto de estudio y copia de seguridad de un experimento de investigación, no como modelo listo para producción. El modelo base es lerobot/smolvla_base y el punto de partida del ajuste es ivelin/zk0-smolvla-fl, una revisión concreta de la línea de trabajo zk0. La model card indica de forma explícita que este repositorio no contiene el modelo zk0 que se distribuye oficialmente.

El ajuste se realizó sobre el dataset lerobot/svla_so101_pickplace, con 50 episodios de demostraciones de recogida y colocación (pick and place) en un brazo SO-101, durante 10.000 pasos, y finalizó el 19 de noviembre de 2026. El checkpoint corresponde a una celda de una preinscripción experimental denominada "on-arm 2x2", es decir, un diseño factorial con dos factores y dos niveles cada uno, del que este repositorio solo documenta una de las celdas.

Con 450 millones de parámetros y un peso de safetensors de aproximadamente 1,2 GB, el modelo encaja en el rango de las políticas VLA compactas que se pueden ejecutar en hardware de escritorio o en un nodo DGX Spark, el equipo donde se entrenó según la model card. Su interés actual es acotado: sirve para reproducir o auditar un experimento concreto de ajuste de SmolVLA en una tarea de manipulación, no como base general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (política vision-language-action basada en transformer, según la librería lerobot) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors de precisión completa) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 1.197.789.256 bytes) |

Otros datos técnicos: hash sha256 del fichero de pesos local antes de la subida, 80d020776d1166ae3e40e5a98faec80d9d581f0bee94e44f1b505b015577bea4; tamaño del repositorio, 1,2 GB; descargas registradas, 56; likes, 0; creado el 22 de noviembre de 2026 y actualizado el 30 de noviembre de 2026.

## Arquitectura y entrenamiento

La arquitectura corresponde a SmolVLA, una política VLA de la familia LeRobot que combina un codificador visual y un modelo de lenguaje pequeño para producir acciones motoras a partir de observaciones e instrucciones. La model card no detalla la composición interna (número de capas, dimensión oculta, mecanismo de atención) ni el tokenizador, por lo que esos datos no están disponibles.

El entrenamiento consistió en un ajuste fino supervisado sobre lerobot/svla_so101_pickplace, un dataset de 50 episodios de pick and place con el brazo SO-101, durante 10.000 pasos. No se documenta el número de tokens, la composición del dataset más allá de los episodios citados, ni si hubo RLHF o DPO; en el contexto de políticas robóticas, el ajuste suele ser de imitación supervisada, pero la model card no lo confirma. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de acciones motoras para manipulación robótica: el modelo produce comandos de control a partir de observaciones visuales e instrucciones de tarea, orientado a la tarea pick and place del dataset de ajuste.
- Comprensión visual y de lenguaje: al ser una política VLA, procesa imágenes de la escena junto con una instrucción en lenguaje natural.
- Ejecución de una tarea concreta: recogida y colocación de objetos con el brazo SO-101, según los 50 episodios de entrenamiento.
- Integración con el ecosistema LeRobot: se carga mediante la librería lerobot, lo que facilita su uso en pipelines de evaluación y despliegue de políticas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión general, audio): no disponibles más allá del uso como política visomotora.

## Casos de uso

- Reproducción de experimentos de ajuste de SmolVLA: el checkpoint permite repetir la celda "on-arm 2x2" sobre el dataset svla_so101_pickplace y comparar resultados con otras celdas del diseño factorial, gracias a que se publica el hash del fichero de pesos y el número de pasos.
- Auditoría de entrenamiento: sirve para verificar que un ajuste de 10.000 pasos sobre 50 episodios produce una política funcional en la tarea pick and place, y para inspeccionar los pesos con herramientas de LeRobot.
- Evaluación comparativa de políticas VLA pequeñas: con 450 millones de parámetros, se puede ejecutar en paralelo con otras políticas de tamaño similar para medir tasas de éxito en la misma tarea.
- Punto de partida para nuevos ajustes: al estar bajo licencia apache-2.0, se puede reentrenar sobre datasets propios de manipulación con el brazo SO-101 u otros brazos de bajo coste.
- Docencia y formación en robótica basada en aprendizaje: el tamaño reducido y la licencia permisiva lo hacen adecuado para prácticas de ajuste de políticas VLA en laboratorio.
- Copia de seguridad y trazabilidad de checkpoints: el repositorio cumple la función declarada de respaldo remoto de un checkpoint significativo, útil para reconstruir el linaje de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica el número de pasos de entrenamiento y el dataset, sin tasas de éxito ni métricas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 a 3 GB en fp16 para los 450 millones de parámetros, más el coste del codificador visual y de los buffers de observación; no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería bastar; el entrenamiento se realizó en un DGX Spark según la model card.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, aunque no se confirma en la documentación.
- Opciones de despliegue: librería lerobot como vía principal; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje y no a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| onarm-ft-zk0-so101 | 450 M | no disponible | apache-2.0 | Hugging Face (zk0bot) | Checkpoint de estudio, no es el modelo oficial zk0 |
| ivelin/zk0-smolvla-fl | no disponible | no disponible | no disponible | Hugging Face (ivelin) | Modelo base del ajuste según la model card |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | Hugging Face (LeRobot) | Política base de SmolVLA sobre la que se construye la línea zk0 |

No se dispone de datos de rendimiento de ninguno de los tres modelos en la información proporcionada, por lo que la comparación se limita a linaje, licencia y disponibilidad.

## Limitaciones y advertencias

- No es el modelo oficial: la model card advierte que este repositorio es un artefacto de estudio y una copia de seguridad, y que el modelo zk0 distribuido vive en ivelin/zk0-smolvla-fl.
- Especialización estrecha: el ajuste se hizo sobre 50 episodios de una única tarea pick and place con el brazo SO-101; no se espera generalización a otras tareas, objetos o morfologías sin nuevo ajuste.
- Sin métricas de evaluación: no hay tasas de éxito ni benchmarks publicados, por lo que se desconoce su fiabilidad real.
- Riesgo de sobreajuste: 10.000 pasos sobre 50 episodios es una proporción alta de repetición; no se documenta regularización ni validación.
- Sesgos conocidos: no disponibles; en políticas robóticas, los sesgos provienen de la distribución de demostraciones (posiciones, iluminación, objetos), que aquí no se detalla.
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero sí existe riesgo de acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación con atribución, pero conviene verificar la licencia de los modelos base (smolvla_base y zk0-smolvla-fl), no indicada en la información disponible.
- Caveat para producción: al ser un checkpoint de respaldo sin validación publicada, no debería desplegarse en un robot real sin una evaluación previa en entorno controlado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zk0bot/onarm-ft-zk0-so101
- Modelo base del ajuste: https://huggingface.co/ivelin/zk0-smolvla-fl
- Política base de SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Dataset de ajuste: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
