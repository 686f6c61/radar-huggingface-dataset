# s1ghhh/robotwin-corrective-pi05-default-round2

## Resumen

robotwin-corrective-pi05-default-round2 es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario s1ghhh en Hugging Face. Se trata de un fine-tuning de π0.5 (pi05) en formato LeRobot, entrenado sobre 10 tareas del benchmark RoboTwin 2.0 con escenas limpias exclusivamente. El modelo forma parte de una cadena experimental de entrenamiento por rondas ("default-demo chain"), en la que cada ronda parte del modelo de la ronda anterior y añade nuevos datos de demostración.

El modelo resuelve el problema de control robótico guiado por instrucciones en lenguaje natural y observaciones visuales, es decir, mapea instrucciones y observaciones visuales a acciones de manipulación. Con 4.143.404.816 parámetros (aproximadamente 4,1 mil millones), se distribuye en formato safetensors con un tamaño de repositorio de 9,4 GB, lo que sugiere pesos en precisión de 16 bits.

Es relevante como pieza de un experimento controlado sobre el efecto de datos correctivos y datos por defecto en el rendimiento de políticas VLA, y por su evaluación estandarizada sobre 1000 episodios con semillas fijas. No obstante, se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05), en formato LeRobot; detalles internos no disponibles |
| Parámetros totales | 4.143.404.816 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 9,4 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de π0.5 (pi05) empaquetado en formato LeRobot, con pipeline declarado como robotics y etiquetas vla, pi05 y robotwin. La model card no detalla la arquitectura interna (composición del codificador visual, del modelo de lenguaje ni del cabezal de acciones), por lo que no se puede confirmar si emplea atención completa, mezcla de expertos u otro esquema. El tokenizador referenciado en `policy_preprocessor.json` es `google/paligemma-3b-pt-224`, lo que vincula el componente de lenguaje y visión a la familia PaliGemma.

El entrenamiento corresponde a la ronda 2 de la "default-demo chain": el modelo parte de la ronda 1 (entrenada desde el modelo base) y se ajusta sobre 500 nuevas demos de escenas limpias (50 por tarea) más las 500 demos base limpias, con 3000 pasos y batch global de 32. Todas las 500 demos de esta cadena son demostraciones ordinarias; constituye el control emparejado de la cadena correctiva. No se especifica el número total de tokens, la composición completa del dataset ni si se aplicaron RLHF o DPO. Los pesos del modelo son los resultantes del entrenamiento, sin modificaciones posteriores; en los JSON se sustituyeron las rutas locales de entrenamiento (`pretrained_path` es null en `config.json` y `tokenizer_name` apunta al id de hub `google/paligemma-3b-pt-224`), y `train_config.json` no está incluido.

## Capacidades

- Control robótico guiado por lenguaje: genera acciones de manipulación a partir de instrucciones en lenguaje natural y observaciones visuales, en el marco de las 10 tareas de RoboTwin 2.0.
- Percepción visual: integra un codificador visual asociado a PaliGemma-3B (224 píxeles) para interpretar la escena.
- Ejecución de políticas multi-paso: produce secuencias de acción para completar tareas de manipulación.
- Especialización en escenas limpias: el entrenamiento utiliza exclusivamente demos de escenas limpias, lo que condiciona su comportamiento en entornos aleatorizados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso en texto: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Investigación en políticas VLA: servir como línea base de control (cadena de demos por defecto) para comparar contra variantes con datos correctivos en el mismo benchmark y con las mismas semillas.
- Evaluación reproducible en RoboTwin 2.0: emplear la lista fija de 1000 episodios (10 tareas × limpio/aleatorizado × 50 semillas fijas) para medir éxito de forma comparable entre rondas de entrenamiento.
- Estudio del efecto de datos de escenas limpias: analizar la brecha de rendimiento entre escenas limpias (74,4 %) y aleatorizadas (18,2 %) para cuantificar la sensibilidad al dominio visual.
- Prototipado de manipulación en simulación: probar políticas de manipulación bimanual o de objetos en entornos simulados antes de transferir a hardware real.
- Ablación de estrategias de fine-tuning: comparar el ajuste incremental por rondas (3000 pasos, batch 32) frente a entrenamientos desde el modelo base.
- Docencia y divulgación: ilustrar el flujo completo de LeRobot, desde el empaquetado de pesos hasta la evaluación estandarizada en robótica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la lista fija de 1000 episodios (10 tareas × limpio/aleatorizado × 50 semillas fijas, una semilla de entrenamiento):

| Escenas | Tasa de éxito |
|---|---|
| Limpias | 74,4 % |
| Aleatorizadas | 18,2 % |
| Todas | 46,3 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,14 mil millones de parámetros, los pesos en fp16 ocupan aproximadamente 8,3 GB, a lo que hay que sumar memoria para activaciones y buffers visuales.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar viabilidad en GPU de 16 GB o más en fp16, pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de pesos en fp16 (unos 8,3 GB) es compatible con tarjetas de 12-16 GB, pero la memoria total requerida no está documentada.
- Opciones de despliegue: LeRobot (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-default-round2 | 4.143.404.816 | no disponible | 74,4 % limpio / 18,2 % aleatorizado / 46,3 % global (RoboTwin 2.0) | no disponible | Hugging Face (0 descargas) |
| π0.5 (pi05) base | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otras variantes de la cadena (rondas previas) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Brecha de dominio severa: el éxito cae del 74,4 % en escenas limpias al 18,2 % en escenas aleatorizadas, lo que indica una generalización muy limitada fuera de la distribución de entrenamiento.
- Entrenamiento exclusivamente con escenas limpias: no se han usado datos de escenas aleatorizadas ni correctivos en esta cadena.
- Resultados con una sola semilla de entrenamiento: la variabilidad entre semillas no está cuantificada.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idiomas no declarados: no hay información sobre el idioma de las instrucciones de entrenamiento.
- Artefacto de investigación: cero descargas y cero likes en el momento de la consulta; sin `train_config.json` y con rutas locales sustituidas, lo que dificulta la reproducción exacta.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en el contexto de políticas VLA; el riesgo se traslada a acciones incorrectas en manipulación.
- Limitaciones de contexto: longitud de contexto no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-default-round2
- LeRobot (librería): https://github.com/huggingface/lerobot
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- RoboTwin 2.0: no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
