# Samisaliveagain/piper-hexbolt-smolvla-bs64-step20000

## Resumen

SmolVLA es una política de visión-lenguaje-acción (VLA) compacta orientada a control robótico por imitación. Este repositorio concreto contiene un checkpoint de 450 millones de parámetros entrenado por el usuario Samisaliveagain para una tarea única y muy específica: la inserción de un tornillo hexagonal en su alojamiento correspondiente con un brazo robótico AgileX Piper. No es un modelo de propósito general, sino un artefacto de investigación reproducible que encapsula una habilidad motora concreta aprendida de 100 demostraciones teleoperadas.

El modelo parte de la arquitectura SmolVLA publicada por Hugging Face (familia LeRobot) y se ha afinado mediante aprendizaje por imitación sobre el dataset `piper-hexagonal-bolt-insertion-100-demos-v1`. El checkpoint corresponde al paso 20.000 de optimización con un tamaño de lote de 64, y su procedencia está verificada mediante hashes SHA-256 y ficheros de estado de entrenamiento incluidos en el repositorio. Su relevancia radica en que ejemplifica el flujo completo de entrenamiento y publicación de políticas VLA ligeras para robótica de manipulación, un área donde los modelos de menos de 500 millones de parámetros empiezan a ser viables en hardware de consumo.

La ficha que sigue describe exclusivamente lo que la model card y los metadatos del repositorio permiten afirmar. Muchos campos habituales (idiomas, licencia, benchmarks) no están disponibles, y se indica explícitamente en cada caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción sobre LeRobot; detalles internos de capas no disponibles) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo orientado a acciones, no a texto libre) |
| Licencia | no disponible (la model card indica que esta subida no asigna licencia nueva) |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, pre/postprocesadores y tensores de normalización |
| Entradas | 7 valores de articulación/pinza más dos cámaras RGB (cenital y en ángulo) |
| Salidas | 7 objetivos absolutos del seguidor; articulaciones en grados, pinza en milímetros |
| Chunk de acciones | 50 acciones |
| Dataset de entrenamiento | `Samisaliveagain/piper-hexagonal-bolt-insertion-100-demos-v1` (revisión `1ec623d8...`) |
| Paso de entrenamiento | 20.000 actualizaciones del optimizador |
| Tamaño de lote | 64 |
| Procesos de entrenamiento | 1 |
| SHA-256 de pesos | `e44ae6a12a82893626edfde0e81c3ae17d7d81b29ccf125c9c6e2efc06815d41` |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

SmolVLA es una política de la familia LeRobot que combina un codificador visual y de lenguaje con un cabezal de acciones, pensada para mapear observaciones multimodales (imágenes de cámaras e instrucción de tarea) a comandos motores de baja dimensión. En este caso, la observación incluye siete valores de articulación y pinza junto con dos cámaras RGB (una cenital y otra en ángulo), y la salida son siete objetivos absolutos del brazo AgileX Piper, con un chunk de 50 acciones por inferencia. La model card no detalla el número de capas, la dimensión oculta ni la composición exacta del codificador, por lo que esos datos figuran como no disponibles.

El entrenamiento se realizó por aprendizaje por imitación sobre 100 demostraciones teleoperadas de la tarea de inserción de tornillo hexagonal, con un objetivo de 20.000 actualizaciones y lote de 64 en un único proceso. El checkpoint exportado corresponde al paso 20.000, verificado a partir de `training_state/training_step.json` y de los hashes de los siete ficheros de política y procesadores. La model card aclara que los pesos se entrenaron con el dataset de 100 demostraciones y que el dataset posterior de 80 demostraciones con origen cero no se utilizó. No se menciona RLHF, DPO ni decodificación especulativa; el proceso es puramente supervisado sobre demostraciones.

## Capacidades

- Control robótico de manipulación: ejecuta la tarea de coger un tornillo hexagonal y colocarlo en la abertura correspondiente con un brazo AgileX Piper.
- Política visomotora multimodal: consume dos cámaras RGB (cenital y en ángulo) además del estado de articulaciones y pinza.
- Predicción de chunks de acción: emite 50 acciones por paso de inferencia, lo que reduce la frecuencia de consulta al modelo durante la ejecución.
- Salida en unidades físicas: articulaciones en grados y pinza en milímetros, con objetivos absolutos del seguidor.
- Integración con LeRobot: se carga mediante `SmolVLAPolicy.from_pretrained` y usa los pre/postprocesadores y tensores de normalización incluidos.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual, matemáticas, visión general, audio ni multilingüismo.

## Casos de uso

- Automatización de ensamblaje de precisión: el modelo ejecuta la inserción de tornillo hexagonal en una celda de montaje con brazo AgileX Piper, usando las dos cámaras para alinear el tornillo con la abertura y emitiendo chunks de 50 acciones para un control fluido.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline completo (dataset de 100 demos, entrenamiento de 20.000 pasos, exportación con hashes verificados) para comparar metodologías de VLA ligera.
- Prototipado rápido de habilidades motoras: un laboratorio puede recoger demostraciones teleoperadas de una tarea nueva, reentrenar SmolVLA con el mismo esquema y desplegar el checkpoint en el mismo brazo sin cambiar la pila de software.
- Benchmark de políticas VLA en robótica de manipulación: al ser un checkpoint con procedencia verificada, permite medir tasas de éxito de inserción y compararlas con otras políticas sobre el mismo robot y dataset.
- Educación y formación en robótica: el repositorio incluye configuración, procesadores y manifiesto de publicación, lo que facilita usarlo como ejemplo didáctico de entrenamiento y despliegue de políticas VLA.
- Evaluación de robustez visomotora: al depender de una configuración de cámaras concreta (cenital y en ángulo), permite estudiar cómo afectan cambios de iluminación, posición de cámara o límites articulares al éxito de la inserción.
- Integración en pipelines LeRobot: el modelo se puede cargar con la API de LeRobot y encadenar con utilidades de grabación, evaluación y control del brazo Piper dentro del ecosistema de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la publicación no establece éxito físico de inserción ni robustez, solo verifica el paso de entrenamiento y la integridad de los ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parámetros en safetensors (aproximadamente 1,8 GB en fp32 o 0,9 GB en fp16), la huella de pesos es inferior a 2 GB; el consumo real depende de los codificadores visuales y del tamaño de lote, no disponible en la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería poder cargar los pesos en fp16; para entrenamiento o inferencia con lotes mayores se recomiendan GPUs de 16-24 GB o superiores (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque no se documenta un requisito oficial.
- Opciones de despliegue: la vía documentada es LeRobot (`lerobot.policies.smolvla.modeling_smolvla.SmolVLAPolicy`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de política de acciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SmolVLA Piper hex-bolt) | 450 M | no disponible | Inserción de tornillo hexagonal con AgileX Piper | no disponible | Hugging Face, 21 descargas |
| SmolVLA base (Hugging Face) | no disponible en la información proporcionada | no disponible | Política VLA generalista de LeRobot | no disponible | Hugging Face |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible en la información proporcionada | no disponible | Manipulación por imitación | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- La model card no asigna licencia nueva; el uso comercial queda sin definir y requiere consultar al autor.
- El modelo está entrenado para una única tarea y un único robot (AgileX Piper); no generaliza a otras tareas, objetos o brazos sin reentrenamiento.
- Depende de una configuración concreta de cámaras (cenital y en ángulo), de las unidades documentadas (grados y milímetros), del bloqueo de la articulación 4 y de los límites del robot; usarlo fuera de esa configuración puede producir acciones inválidas.
- La publicación verifica el paso de entrenamiento y la integridad de los ficheros, pero no demuestra éxito físico de inserción ni robustez ante variaciones de iluminación, posición o fricción.
- Riesgo de alucinación motora: al ser una política de imitación, puede generar trayectorias plausibles pero incorrectas fuera de la distribución de las 100 demostraciones.
- El dataset de entrenamiento tiene solo 100 demostraciones, lo que limita la diversidad de condiciones cubiertas.
- No se documentan sesgos demográficos ni lingüísticos porque el modelo no procesa texto libre ni datos personales.
- No se incluyen optimizer, scheduler ni estado RNG en la exportación, por lo que no es reanudable para entrenamiento tal cual.
- El repositorio tiene 21 descargas y 0 likes, sin validación comunitaria adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samisaliveagain/piper-hexbolt-smolvla-bs64-step20000
- Dataset de entrenamiento: https://huggingface.co/datasets/Samisaliveagain/piper-hexagonal-bolt-insertion-100-demos-v1
- Ficheros de procedencia citados en la model card: `model_identity.json`, `training_step.json`, `checkpoint_info.json`, `publication_manifest.json`, `train_config.json` (incluidos en el repositorio)
- LeRobot (librería de carga): no se proporciona URL en la información disponible
