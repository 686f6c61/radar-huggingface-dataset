# s1ghhh/robotwin-corrective-pi05-corrective-round1

## Resumen

`robotwin-corrective-pi05-corrective-round1` es un modelo de vision-lenguaje-accion (VLA) publicado por el usuario `s1ghhh` en Hugging Face, derivado de π0.5 (pi05) y empaquetado en formato LeRobot. Está afinado para 10 tareas del benchmark de manipulación robótica RoboTwin 2.0, entrenado únicamente con escenas limpias (clean scenes) y evaluado sobre una lista fija de 1000 episodios. Con 4.143.404.816 parámetros (aproximadamente 4,14 mil millones), se sitúa en la gama de VLA de tamaño medio, apoyado en el backbone de visión-lenguaje PaliGemma 3B según indica el `tokenizer_name` del preprocesador.

El modelo forma parte de una cadena de demostraciones correctivas (corrective-demo chain): en esta primera ronda, 195 de las 500 nuevas demostraciones son correctivas, es decir, continuaciones de experto a partir de un rollout fallido rebobinado, conservando solo el tramo posterior al punto de rebobinado. El resto son demostraciones ordinarias. Se parte del modelo base y se afina con 500 demostraciones nuevas de escenas limpias (50 por tarea) más las 500 demostraciones base, durante 3000 pasos con batch global de 32.

Su relevancia es acotada pero concreta: documenta con cifras un protocolo de mejora iterativa mediante demostraciones correctivas en robótica, con un resultado de 81,0 % de éxito en escenas limpias y 18,0 % en escenas aleatorizadas (49,5 % global), lo que evidencia una brecha notable de generalización fuera de distribución. Es un artefacto de investigación, sin licencia declarada ni idiomas especificados, y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en π0.5 (pi05); backbone de visión-lenguaje PaliGemma 3B según `tokenizer_name` (`google/paligemma-3b-pt-224`) |
| Parametros totales | 4.143.404.816 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot; repo de 9,4 GB) |

## Arquitectura y entrenamiento

El modelo es un VLA derivado de π0.5 en formato LeRobot, con pesos de `pretrained_model` tal como se entrenaron. La arquitectura subyacente es la de π0.5, un modelo que combina un backbone de visión-lenguaje con una cabeza de política que emite acciones; el `tokenizer_name` del preprocesador apunta a `google/paligemma-3b-pt-224`, lo que sitúa el componente de visión-lenguaje en la familia PaliGemma de 3B con resolución de entrada de 224 píxeles. No se detalla en la información disponible la composición exacta de capas, el mecanismo de atención ni la cabeza de acción.

El entrenamiento corresponde a la ronda 1 de una cadena de demostraciones correctivas. Se parte del modelo base y se afina sobre 500 demostraciones nuevas de escenas limpias (50 por tarea, de las cuales 195 son correctivas) más las 500 demostraciones base limpias, con 3000 pasos y batch global de 32. Las demostraciones correctivas consisten en la continuación de un experto desde un rollout fallido rebobinado, usando solo la parte posterior al punto de rebobinado. No se especifica en la información disponible si hubo RLHF, DPO ni otras fases de alineamiento, ni el número total de tokens o episodios vistos más allá de los pasos indicados. Los pesos no se modificaron respecto al entrenamiento; en los JSON se sustituyeron las rutas locales de entrenamiento (`pretrained_path` a null en `config.json` y `tokenizer_name` al id del hub en `policy_preprocessor.json`), y no se incluye `train_config.json`.

## Capacidades

- Control robótico por imitación: genera acciones a partir de observaciones visuales e instrucciones, orientado a manipulación en 10 tareas de RoboTwin 2.0.
- Ejecución de tareas en escenas limpias con una tasa de éxito del 81,0 % sobre la lista fija de evaluación.
- Aprendizaje a partir de demostraciones correctivas: el pipeline incorpora continuaciones de experto tras rollouts fallidos.
- Integración con el ecosistema LeRobot: pesos y configuración en el formato de la librería `lerobot`, con `pipeline_tag: robotics`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): se apoya en un backbone de visión-lenguaje PaliGemma 3B; no se documentan modos adicionales.

## Casos de uso

- Evaluación de políticas VLA en RoboTwin 2.0: usar el modelo como referencia de la ronda 1 de la cadena correctiva para medir el efecto de las demostraciones correctivas frente al modelo base sobre la lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas).
- Investigación en aprendizaje por imitación con datos correctivos: reproducir el protocolo de mezcla de 195 demostraciones correctivas y 305 ordinarias sobre 500 nuevas, más 500 base, para estudiar cómo afecta a la tasa de éxito en escenas limpias.
- Punto de partida para rondas posteriores de la cadena: el modelo sirve como inicialización para la siguiente ronda de afinado con nuevas demostraciones correctivas, tal como se hizo en esta ronda respecto al modelo base.
- Análisis de la brecha clean/randomized: emplear el modelo para cuantificar la caída de rendimiento de 81,0 % a 18,0 % al pasar de escenas limpias a aleatorizadas y diseñar experimentos de aumento de datos o domain randomization.
- Prototipado de pipelines de robótica con LeRobot: cargar los pesos safetensors y la configuración del repo (9,4 GB) en un entorno LeRobot para validar la integración de políticas π0.5 en flujos de entrenamiento y evaluación propios.
- Estudio de robustez ante fallos: aprovechar el origen correctivo de parte de los datos para analizar el comportamiento del modelo en trayectorias que parten de estados de recuperación tras un fallo.

## Benchmarks y rendimiento

Evaluación sobre una lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escenas | Tasa de éxito |
|---|---|
| Clean | 81,0 % |
| Randomized | 18,0 % |
| Todas | 49,5 % |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje o código (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.143.404.816 parámetros, en precisión completa (FP32) los pesos ocuparían aproximadamente 16,6 GB; en BF16/FP16, unos 8,3 GB; en cuantización de 8 bits, unos 4,1 GB (estimaciones a partir del recuento de parámetros, sin confirmación del autor).
- GPU recomendadas: no disponible. Por tamaño, un modelo de ~4,1B en BF16 encaja en GPUs de 16 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100); no hay confirmación del fabricante ni del autor.
- ¿Cabe en GPU de consumo? Probablemente sí en BF16 en GPUs con 16 GB o más de VRAM, y en cuantizaciones de 8 bits en GPUs de 8 GB, según las estimaciones anteriores; no verificado.
- Opciones de despliegue: la librería declarada es `lerobot`; no se documentan opciones de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos VLA comparables (parámetros, contexto, rendimiento, licencia o disponibilidad) para construir una comparativa fiable. El propio modelo base π0.5 se menciona como origen del afinado, pero sin cifras de rendimiento asociadas en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-corrective-round1 | 4.143.404.816 | no disponible | 81,0 % clean / 18,0 % randomized / 49,5 % global (RoboTwin 2.0) | no disponible | Hugging Face |
| π0.5 (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible en esta información |
| Alternativas VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Brecha de generalización severa: 18,0 % de éxito en escenas aleatorizadas frente a 81,0 % en limpias; el modelo se entrenó solo con escenas limpias.
- Entrenamiento limitado a 10 tareas de RoboTwin 2.0; no hay evidencia de transferencia a otras tareas, entornos o morfologías de robot.
- Evaluación con una única semilla de entrenamiento y una lista fija de 50 semillas por condición; la variabilidad entre semillas de entrenamiento no está caracterizada.
- Licencia no declarada: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados; no se documentan capacidades lingüísticas generales más allá del backbone PaliGemma 3B.
- Riesgo de alucinación y de acciones incorrectas inherente a los modelos de política entrenados por imitación; no se documentan salvaguardas ni mecanismos de parada segura.
- Sesgos: no disponibles; no se describe la composición demográfica, visual ni de objetos de los datos de entrenamiento.
- Artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; sin `train_config.json` en el repo, lo que dificulta la reproducción exacta del entrenamiento.
- No se especifican requisitos de hardware ni latencias, lo que complica la planificación de despliegues en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-corrective-round1
- Tokenizer/backbone referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- Librería LeRobot: no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
- Paper o repositorio de RoboTwin 2.0: no disponible en la información proporcionada
