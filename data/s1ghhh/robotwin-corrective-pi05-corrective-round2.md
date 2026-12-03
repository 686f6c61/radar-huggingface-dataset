# s1ghhh/robotwin-corrective-pi05-corrective-round2

## Resumen

`robotwin-corrective-pi05-corrective-round2` es un modelo de visión-lenguaje-acción (VLA) para control robótico, publicado por el usuario `s1ghhh` en Hugging Face y empaquetado en formato LeRobot. Se trata de un fine-tuning de π0.5 (pi05) sobre diez tareas del benchmark RoboTwin 2.0, entrenado exclusivamente con escenas limpias. Su interés radica en la metodología de entrenamiento: es la segunda ronda de una cadena de "demo correctiva", en la que parte de los datos nuevos son continuaciones expertas a partir de rollouts fallidos rebobinados.

El modelo tiene 4.143.404.816 parámetros (unos 4,14 mil millones) en pesos safetensors, con un repositorio de 9,4 GB, y se distribuye con la librería LeRobot y el pipeline `robotics`. La model card reporta una tasa de éxito del 79,8 % en escenas limpias, 22,2 % en escenas aleatorizadas y 51,0 % agregada sobre una lista fija de 1000 episodios de test.

Es relevante ahora porque documenta de forma explícita una técnica de aumento de datos para políticas VLA (aprendizaje a partir de fallos corregidos) y porque publica resultados separados por régimen de escena, lo que permite evaluar la brecha de generalización entre entornos limpios y aleatorizados en manipulación robótica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05), empaquetada en formato LeRobot; detalles internos de la arquitectura no disponibles |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio LeRobot, 9,4 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de π0.5 en formato LeRobot. La model card no detalla la arquitectura interna (composición de visión, lenguaje y acción, ni el mecanismo de generación de acciones), por lo que no se puede confirmar aquí la configuración exacta de capas, encoder visual o esquema de difusión de acciones. El checkpoint incluye `config.json` y `policy_preprocessor.json`, con `pretrained_path` a null y `tokenizer_name` apuntando a `google/paligemma-3b-pt-224`, lo que sugiere el uso de un tokenizador PaliGemma en el preprocesado de la política.

El entrenamiento cubre diez tareas de RoboTwin 2.0 con escenas limpias únicamente. Esta segunda ronda parte del modelo de la ronda 1 (que a su vez partió del modelo base) y se entrena sobre 500 demos nuevas de escena limpia (50 por tarea) más las 500 demos base limpias, durante 3000 pasos con batch global de 32. De las 500 demos nuevas, 160 son demos correctivas: una continuación experta desde un rollout fallido rebobinado, conservando solo la parte posterior al punto de rebobinado. Los pesos publicados son los del entrenamiento, sin modificaciones posteriores.

## Capacidades

- Control robótico por imitación en diez tareas de manipulación de RoboTwin 2.0, con entrada multimodal (observación visual y estado) y salida de acciones.
- Ejecución de políticas VLA en el ecosistema LeRobot mediante el pipeline `robotics`.
- Aprendizaje a partir de demos correctivas: el modelo ha sido entrenado con datos derivados de fallos corregidos por un experto.
- Rendimiento medido en dos regímenes de escena: limpia y aleatorizada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión general, audio: no disponibles más allá del uso robótico descrito.

## Casos de uso

- Evaluación de políticas VLA en RoboTwin 2.0: sirve como checkpoint de referencia para reproducir la lista fija de 1000 episodios (10 tareas × limpio/aleatorizado × 50 semillas) y comparar metodologías de entrenamiento.
- Investigación en aprendizaje a partir de fallos: permite estudiar el efecto de las demos correctivas (160 de 500 en esta ronda) frente a demos ordinarias en la tasa de éxito final.
- Análisis de la brecha de generalización: con 79,8 % en limpio y 22,2 % en aleatorizado, es un caso útil para medir la caída de rendimiento al cambiar las condiciones visuales y físicas de la escena.
- Base para fine-tuning en tareas de manipulación propias: al estar en formato LeRobot y con 4,14 mil millones de parámetros, puede reentrenarse sobre demos nuevas de un brazo o entorno concreto.
- Estudio de cadenas de entrenamiento iterativo: la ronda 2 parte de la ronda 1, lo que permite analizar la acumulación de datos correctivos a lo largo de iteraciones.
- Docencia y reproducción de pipelines VLA: el repositorio incluye configuración de preprocesado y pesos en safetensors, adecuado para prácticas de despliegue con LeRobot.
- Comparación de estrategias de aumento de datos en robótica: los resultados por régimen de escena permiten contrastar con políticas entrenadas solo con demos limpias ordinarias.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre una lista fija de 1000 episodios (10 tareas × limpio/aleatorizado × 50 semillas fijas, una semilla de entrenamiento):

| Regimen de escena | Tasa de exito |
|---|---|
| Limpio | 79,8 % |
| Aleatorizado | 22,2 % |
| Agregado | 51,0 % |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje o código (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, 4,14 mil millones de parámetros en fp16 suponen unos 8,3 GB de pesos, a los que hay que sumar el estado del optimizador solo en entrenamiento y los buffers de inferencia.
- GPU recomendadas: no disponibles. Por tamaño del checkpoint, cabría esperar viabilidad en GPU de consumo con suficiente VRAM (por ejemplo, 16-24 GB) en precisión reducida, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No confirmado; depende de la cuantización y del pipeline LeRobot empleado.
- Opciones de despliegue: LeRobot (librería declarada). Soporte de vLLL, llama.cpp, Ollama o TGI no disponible para este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-corrective-round2 | 4.143.404.816 | no disponible | 79,8 % limpio / 22,2 % aleatorizado / 51,0 % agregado (1000 episodios) | no disponible | Hugging Face (LeRobot) |
| π0.5 base | no disponible | no disponible | no disponible | no disponible | Referenciado como modelo de partida |
| Ronda 1 de la cadena correctiva | no disponible | no disponible | no disponible | no disponible | No disponible en la información |

No se dispone de datos de otros checkpoints comparables de RoboTwin 2.0 en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con escenas limpias: la caída a 22,2 % en escenas aleatorizadas indica una generalización limitada fuera de las condiciones de entrenamiento.
- Los resultados provienen de una única semilla de entrenamiento, lo que limita la estimación de varianza entre ejecuciones.
- La model card no especifica licencia, lo que impide confirmar el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- No se documentan sesgos, idiomas ni comportamiento fuera del dominio robótico de RoboTwin 2.0.
- `train_config.json` no está incluido en el repositorio, lo que dificulta la reproducción exacta del entrenamiento.
- Las rutas locales de entrenamiento fueron sustituidas y `pretrained_path` es null; la trazabilidad del checkpoint base depende del identificador del hub del tokenizador.
- Riesgo de alucinación: no aplica en el sentido de texto libre, pero sí existe riesgo de acciones incorrectas o fuera de distribución en escenas no vistas.
- El modelo está acoplado a las diez tareas y al entorno RoboTwin 2.0; su uso fuera de ese dominio requiere fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-corrective-round2
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- LeRobot (librería): no disponible en la información proporcionada
- RoboTwin 2.0 (benchmark): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
