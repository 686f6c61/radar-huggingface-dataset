# s1ghhh/robotwin-corrective-pi05-default-round3

## Resumen

robotwin-corrective-pi05-default-round3 es un modelo de vision-lenguaje-accion (VLA) para robótica, publicado por el usuario s1ghhh en Hugging Face y empaquetado en formato LeRobot. Se trata de un ajuste fino de π0.5 (pi05) sobre el conjunto de tareas RoboTwin 2.0, concretamente sobre 10 tareas manipulativas entrenadas únicamente con escenas limpias. Forma parte de una cadena de entrenamiento por rondas denominada "default-demo chain", y esta es su tercera iteración, que sirve como control emparejado de la cadena "corrective".

El modelo resuelve el problema de la generalización de políticas robóticas ante variaciones del entorno: se entrena con demostraciones de escenas limpias y se evalúa tanto en escenas limpias como aleatorizadas. Con 4.143.404.816 parámetros (aproximadamente 4,14 mil millones) y un repositorio de 9,4 GB, es un modelo de tamaño medio que requiere GPU de gama alta para inferencia en tiempo real.

Su relevancia es acotada pero específica: documenta con precisión el comportamiento de una política VLA ante distribución desplazada (de escenas limpias a aleatorizadas) y proporciona un punto de referencia reproducible con una lista fija de 1000 episodios de test. La model card no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en π0.5 (pi05), formato LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio LeRobot, 9,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es π0.5 (pi05) en formato LeRobot, un modelo de vision-lenguaje-accion que combina un codificador visual y un modelo de lenguaje para producir acciones motoras a partir de observaciones e instrucciones. El tokenizador asociado es `google/paligemma-3b-pt-224`, lo que sitúa la base lingüística-visual en la familia PaliGemma de 3B, coherente con el recuento total de 4,14 mil millones de parámetros. No se detalla en la información disponible la composición exacta del backbone, la longitud de contexto ni la estrategia de atención.

El entrenamiento se realizó en rondas sobre 10 tareas de RoboTwin 2.0. Esta tercera ronda parte del modelo de la ronda anterior (la ronda 1 partió del modelo base) y se ajusta con 500 nuevas demostraciones de escenas limpias (50 por tarea) más las 500 demostraciones base limpias, durante 3000 pasos con batch global de 32. No se documenta el uso de RLHF, DPO ni de técnicas de decodificación especulativa. Los pesos del modelo son los resultantes del entrenamiento sin modificaciones posteriores; en los ficheros JSON se sustituyeron las rutas locales de entrenamiento (`pretrained_path` a null en `config.json` y `tokenizer_name` al id de hub `google/paligemma-3b-pt-224` en `policy_preprocessor.json`), y `train_config.json` no se incluye.

## Capacidades

- Control robótico por imitación: genera acciones motoras a partir de observaciones visuales e instrucciones de tarea en 10 tareas de manipulación de RoboTwin 2.0.
- Percepción visual integrada: procesa imágenes de escena mediante el codificador de PaliGemma-3B.
- Ejecución de políticas multi-paso: produce secuencias de acción para completar tareas manipulativas.
- Generalización limitada a escenas aleatorizadas: mantiene un 22,6% de éxito fuera de la distribución de entrenamiento (escenas limpias).
- Integración con LeRobot: compatible con el ecosistema de entrenamiento e inferencia de LeRobot.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-agente, multilingüismo ni modos de pensamiento.

## Casos de uso

- Investigación en generalización de políticas VLA: el modelo sirve como referencia control para medir la caída de rendimiento al pasar de escenas limpias (79,6%) a aleatorizadas (22,6%) en RoboTwin 2.0.
- Reproducción de experimentos de robótica: la lista fija de 1000 episodios (10 tareas × limpio/aleatorizado × 50 semillas fijas) permite replicar exactamente la evaluación publicada.
- Estudio de cadenas de ajuste incremental: al ser la ronda 3 de la cadena "default-demo", permite analizar el efecto de acumular demostraciones limpias ronda a ronda frente a la cadena "corrective".
- Base para ajuste fino en tareas manipulativas concretas: sus 4,14 mil millones de parámetros y su formato LeRobot facilitan el fine-tuning sobre nuevos conjuntos de demostraciones.
- Evaluación de robustez ante distribución desplazada: útil para cuantificar el coste de entrenar solo con escenas limpias antes de invertir en datos aleatorizados.
- Docencia y divulgación en VLA: ejemplo reproducible de pipeline completo de entrenamiento por rondas con métricas de éxito por tipo de escena.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la lista fija de 1000 episodios (10 tareas × limpio/aleatorizado × 50 semillas fijas, una semilla de entrenamiento):

| Escenas | Tasa de exito |
|---|---|
| Limpias | 79,6% |
| Aleatorizadas | 22,6% |
| Todas | 51,1% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,14 mil millones de parámetros en safetensors, los pesos ocupan aproximadamente 8,3 GB en FP16/BF16, a lo que hay que sumar el estado del codificador visual, buffers de inferencia y memoria del entorno de simulación.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16 GB o más de VRAM (RTX 4090, A100, H100) es el rango razonable para FP16.
- GPU de consumo: cabe en tarjetas con 16 GB o más en FP16; en 8 GB requeriría cuantización, no publicada.
- Opciones de despliegue: LeRobot (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son el entorno natural para un modelo VLA de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-default-round3 | 4.143.404.816 | no disponible | 79,6% limpio / 22,6% aleatorizado / 51,1% global en RoboTwin 2.0 | no disponible | Hugging Face (LeRobot) |
| π0.5 base (pi05) | no disponible en la informacion | no disponible | no disponible | no disponible | referenciado como modelo base de la ronda 1 |
| Otras rondas de la cadena default-demo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros VLA como OpenVLA, RT-2 o similares) en la información proporcionada.

## Limitaciones y advertencias

- Generalización limitada: el éxito cae del 79,6% en escenas limpias al 22,6% en escenas aleatorizadas, lo que refleja un sobreajuste al dominio de entrenamiento.
- Entrenamiento solo con escenas limpias: el modelo no ha visto variaciones de iluminación, posición de objetos u oclusiones durante el ajuste fino.
- Alcance restringido: cubre únicamente 10 tareas de RoboTwin 2.0; no es un modelo de propósito general.
- Evaluación con una sola semilla de entrenamiento: los resultados pueden no reflejar la varianza entre ejecuciones.
- Licencia no declarada: no hay información sobre uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: no se especifica el idioma de las instrucciones ni su cobertura multilingüe.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Ficheros de configuración alterados: `pretrained_path` a null y `train_config.json` ausente, lo que dificulta la reproducción exacta del entrenamiento.
- Riesgo de alucinación en instrucciones fuera de distribución: al ser un modelo VLA, instrucciones no vistas pueden producir acciones erráticas o inseguras en un robot real.

## Enlaces

- Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-default-round3
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- LeRobot (librería declarada): no se proporciona enlace en la información disponible
- RoboTwin 2.0 (conjunto de tareas): no se proporciona enlace en la información disponible
- Paper de π0.5: no se proporciona enlace en la información disponible
