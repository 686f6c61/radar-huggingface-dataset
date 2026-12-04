# s1ghhh/robotwin-corrective-pi05-random-corrective-judge

## Resumen

robotwin-corrective-pi05-random-corrective-judge es un modelo de visión-lenguaje-acción (VLA) publicado por el usuario s1ghhh en Hugging Face, derivado de la arquitectura π0.5 (pi05) y empaquetado en formato LeRobot. Está entrenado para ejecutar 10 tareas del benchmark de manipulación robótica RoboTwin 2.0, un conjunto de escenarios de robot bimanual en simulación con variantes de escena limpia y aleatorizada. El modelo parte de un checkpoint base de π0.5 y se afina con 500 demostraciones propias (50 por tarea, hasta 25 de ellas correctivas) más 500 demostraciones limpias oficiales del conjunto clean_50, durante 3000 pasos.

La innovación metodológica del autor no está en la arquitectura sino en el pipeline de generación de datos correctivos: los fallos se recogen ejecutando el modelo base en escenas aleatorizadas, y un juez basado en un VLM selecciona el punto de rebobinado (rewind point) a partir del cual un experto continúa la trayectoria fallida. Solo se conserva la porción posterior al rebobinado como demostración correctiva. Este enfoque de "corrección de fallos" busca mejorar la robustez del modelo en condiciones de distribución desplazada sin necesidad de demostraciones humanas nuevas.

El modelo tiene 4.143.404.816 parámetros (aproximadamente 4,1 mil millones, coherente con un VLM tipo PaliGemma de 3B más un experto de acción), un repositorio de 9,4 GB en safetensors y se distribuye sin licencia declarada ni idiomas especificados. Está pensado exclusivamente para investigación en robótica y evaluación en RoboTwin 2.0, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05) con backbone VLM PaliGemma-3B y cabeza de acciones, formato LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto libre) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,4 GB), con ficheros JSON de configuración LeRobot |
| Libreria | lerobot |
| Pipeline | robotics |
| Tareas entrenadas | 10 tareas de RoboTwin 2.0 |
| Pasos de entrenamiento | 3000 |
| Datos de entrenamiento | 500 demos propias (50/tarea) + 500 demos clean_50 oficiales |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5, un VLA que combina un modelo de visión-lenguaje preentrenado (PaliGemma-3B, según el `tokenizer_name` configurado como `google/paligemma-3b-pt-224`) con un módulo de generación de acciones. El total de 4.143.404.816 parámetros es consistente con un backbone de aproximadamente 3 mil millones de parámetros más un experto de acción y proyecciones. El modelo se distribuye en formato LeRobot, con `config.json`, `policy_preprocessor.json` y pesos safetensors; el autor indica que los pesos no se han modificado respecto al entrenamiento y que solo se sustituyeron rutas locales de entrenamiento por valores nulos o por el ID del hub de PaliGemma.

El entrenamiento parte del modelo base π0.5 y se afina durante 3000 pasos sobre una mezcla de 500 demostraciones propias (50 por tarea, de las cuales hasta 25 son correctivas) y 500 demostraciones limpias oficiales del conjunto clean_50 (50 por tarea). Las demostraciones correctivas se generan ejecutando el modelo base en escenas aleatorizadas, detectando fallos y usando un juez VLM para elegir el punto de rebobinado; el experto continúa desde ese punto y solo se conserva la parte posterior al rebobinado. No se especifica en la información disponible si hubo RLHF, DPO ni el número total de tokens vistos, aunque por el número de pasos y el tamaño del dataset el régimen es de ajuste fino supervisado de comportamiento (behavior cloning). No se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Control robótico bimanual en simulación para 10 tareas específicas de RoboTwin 2.0.
- Generación de acciones a partir de observaciones visuales e instrucciones de tarea (visión-lenguaje-acción).
- Ejecución en escenas limpias y aleatorizadas, con robustez medida en ambas condiciones.
- Aprendizaje por corrección de fallos: el modelo incorpora demostraciones correctivas generadas a partir de rollouts fallidos del modelo base.
- Integración con el ecosistema LeRobot para carga, evaluación y despliegue en pipelines de robótica.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento textual libre ni multilingüismo; el modelo está especializado en acción robótica.

## Casos de uso

- Evaluación de investigación en manipulación bimanual: usar el modelo como baseline afinado en las 10 tareas de RoboTwin 2.0 para comparar métodos de generación de datos correctivos frente a demostraciones limpias.
- Estudio de robustez ante distribución desplazada: comparar el rendimiento en escenas limpias (75,4 %) y aleatorizadas (54,4 %) para analizar la brecha de generalización y el efecto de las demos correctivas.
- Generación de datos correctivos automática: reutilizar el pipeline descrito (rollout del modelo base, detección de fallo, juez VLM para rewind point, continuación del experto) en otras tareas de RoboTwin o en nuevos entornos simulados.
- Ajuste fino con LeRobot: cargar los pesos en LeRobot y continuar el entrenamiento con demos propias para adaptar el modelo a tareas adicionales o a variaciones de escena.
- Análisis de políticas VLA en robótica: usar el checkpoint como referencia de π0.5 afinado para estudiar el comportamiento de políticas VLA en tareas de pick-and-place y manipulación de objetos.
- Prototipado de pipelines de evaluación reproducible: emplear la lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas) como protocolo de evaluación estandarizado en experimentos comparativos.
- Investigación sobre jueces VLM: evaluar el impacto de distintos criterios de selección de rewind point en la calidad de las demostraciones correctivas y en el éxito final del modelo.

## Benchmarks y rendimiento

El autor publica resultados sobre una lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escenario | Éxito |
|---|---|
| Clean | 75,4 % |
| Randomized | 54,4 % |
| Todos | 64,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4,14 mil millones de parámetros en precisión completa (fp32) se necesitarían aproximadamente 16,6 GB solo para pesos; en bf16/fp16, unos 8,3 GB; en int8, unos 4,1 GB; en int4, unos 2,1 GB. Estas cifras son estimaciones por tamaño de parámetros y no están confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs consumer de 12-24 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) en bf16 o cuantizado, y en A100/H100 para entrenamiento o evaluación a mayor escala.
- Cabe en GPU consumer: probablemente sí en bf16 con 16 GB o más, y en cuantización int8/int4 en GPUs de 8-12 GB, aunque no está verificado por el autor.
- Opciones de despliegue: LeRobot (librería declarada), con posibilidad de usar PyTorch estándar; no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-random-corrective-judge | 4,14 B | no disponible | 10 tareas RoboTwin 2.0 | no disponible | Hugging Face (0 descargas, 0 likes) |
| π0.5 base (pi05) | no disponible en la información | no disponible | VLA generalista | no disponible | Referenciado como modelo base |
| Otros checkpoints RoboTwin 2.0 | no disponible | no disponible | Tareas RoboTwin 2.0 | no disponible | no disponible |

No se dispone de datos numéricos de modelos comparables en la información proporcionada para establecer una comparación de rendimiento rigurosa. La comparativa se limita a la relación con el modelo base π0.5 del que deriva.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- Modelo de investigación: entrenado exclusivamente para 10 tareas de RoboTwin 2.0 en simulación; no se ha validado en robots reales ni en tareas fuera de ese conjunto.
- Brecha clean/randomized significativa: 75,4 % frente a 54,4 %, lo que indica una degradación notable en escenas aleatorizadas y un riesgo alto de fallo fuera de la distribución de entrenamiento.
- Entrenamiento corto (3000 pasos) y dataset pequeño (1000 demos en total): riesgo de sobreajuste a las tareas y semillas de evaluación; los resultados provienen de una única semilla de entrenamiento.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo visual puede heredar sesgos del backbone PaliGemma y de los datos de simulación.
- Riesgo de alucinación de acciones: como política VLA, puede generar secuencias de acción plausibles pero incorrectas en estados no vistos.
- Sin soporte documentado de tool calling, agentes ni multilingüismo; no debe usarse como modelo de lenguaje general.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad; el `train_config.json` no se incluye, lo que dificulta la reproducibilidad exacta del entrenamiento.
- El autor indica que los pesos son los del entrenamiento sin modificar, pero las rutas locales se sustituyeron por valores nulos; conviene verificar la carga en LeRobot antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-random-corrective-judge
- Backbone VLM referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- Librería LeRobot: https://github.com/huggingface/lerobot
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales del autor.
