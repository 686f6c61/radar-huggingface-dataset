# therarelab/act_medication_kitting_602

## Resumen

ACT (Action Chunking with Transformers) es una política de imitación visomotora entrenada para controlar un brazo robótico SO-101 en una tarea de kitting de medicamentos: coger un frasco rojo de la izquierda y un frasco verde de la derecha y colocarlos en una caja de paciente. El checkpoint lo publica el laboratorio TheRARELab y se corresponde con la condición "Human-ACT" del estudio de usuario presentado en el artículo *Human-Robot Collaboration Performance and Failure Taxonomy in Generative Visuomotor Models* (HRI 2027), en el que 32 participantes realizaron la tarea junto al robot.

El modelo tiene 51,7 millones de parámetros y combina un backbone visual ResNet-18 compartido entre dos cámaras (vista cenital y vista de muñeca, RGB 480×640) con un transformer de 512 dimensiones que predice trozos de acción de 100 pasos. Se entrenó con LeRobot 0.3.4 durante 100.000 pasos sobre 50 episodios teleoperados del dataset `therarelab/bottles_red_green`.

Es relevante ahora porque ejemplifica el ecosistema actual de robótica open source basada en LeRobot: políticas ligeras, reproducibles y desplegables en hardware de bajo coste (SO-101), publicadas junto a datasets y taxonomías de fallos que permiten estudiar la fiabilidad de los modelos generativos visomotores en escenarios de colaboración humano-robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): ResNet-18 compartido para visión + transformer de 512 dimensiones para predicción de acciones |
| Parametros totales | 51.668.662 (incluye el codificador VAE de ~17,3 M usado solo en entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; predice chunks de 100 pasos de acción) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot 0.3.4) |

## Arquitectura y entrenamiento

ACT es una política de imitación que mapea observaciones (estado articular de 6 posiciones y dos imágenes RGB de 480×640) a objetivos de posición articular de 6 grados de libertad. El backbone visual es una ResNet-18 inicializada con pesos de ImageNet y compartida por las cámaras `overhead` y `wrist`; las características resultantes se pasan a un transformer de 512 dimensiones que genera chunks de 100 acciones, técnica que reduce el error de composición típico de las políticas paso a paso. El codificador VAE (~17,3 M de parámetros) solo interviene durante el entrenamiento como parte del objetivo de modelado de acciones.

El entrenamiento se realizó con LeRobot 0.3.4 durante 100.000 pasos, con tamaño de lote 8 y semilla 1000, sobre 50 episodios teleoperados del dataset `therarelab/bottles_red_green` con la instrucción "Grab the left red bottle and the right green bottle". No se documentan en la información disponible fases de RLHF, DPO ni aumentos de datos adicionales. El conjunto completo de demostraciones del laboratorio (602 episodios en brazos SO100 y SO101) se publica por separado en `therarelab/medication_kitting_so100_so101_602`.

## Capacidades

- Control visomotor de un brazo SO-101 mediante imitación: genera trayectorias articulares de 6 grados de libertad a partir de dos vistas RGB.
- Ejecución de una tarea concreta de manipulación: trasladar dos frascos (rojo izquierdo y verde derecho) desde estanterías a una caja de paciente.
- Predicción de chunks de acción de 100 pasos, lo que aporta suavidad y consistencia temporal en la ejecución.
- Fusión multimodal de estado propioceptivo (posiciones articulares) e imágenes de dos cámaras.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades lingüísticas: es una política robótica, no un modelo de lenguaje.
- Diseñado para escenarios de colaboración humano-robot (HRI), evaluado en un estudio con 32 participantes.

## Casos de uso

- Investigación en interacción humano-robot: replicar la condición Human-ACT del estudio HRI 2027 para analizar el rendimiento y los modos de fallo de políticas visomotoras generativas en tareas colaborativas.
- Automatización de kitting farmacéutico en laboratorio: el modelo prepara pedidos de dos frascos sobre una caja de paciente, adecuado para entornos controlados con objetos y posiciones predefinidos.
- Benchmark de referencia para políticas de imitación: sirve como línea base reproducible (LeRobot 0.3.4, semilla 1000, 50 episodios) frente a la que comparar nuevas políticas ACT o de difusión.
- Docencia y formación en robótica de imitación: el tamaño reducido (51,7 M de parámetros, repo de 0,2 GB) y el hardware SO-101 permiten montar prácticas de extremo a extremo con LeRobot.
- Estudio de taxonomía de fallos: combinado con el codebook de fallos del laboratorio, permite etiquetar y analizar errores de agarre, colisión o posicionamiento en producción.
- Prototipado rápido de tareas pick-and-place: la arquitectura ACT y el flujo `lerobot-record` facilitan adaptar la política a nuevas instrucciones con datasets pequeños de teleoperación.
- Evaluación de robustez ante variaciones de iluminación y disposición de objetos en entornos de laboratorio antes de escalar a entornos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (tasa de éxito, precisión de agarre, tiempos de ejecución) ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 51,7 M de parámetros; en la práctica, el cuello de botella es el procesamiento de las dos cámaras RGB de 480×640.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se ha validado con el flujo estándar de LeRobot, que funciona en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en placas integradas con soporte CUDA, dado el reducido tamaño del modelo.
- Opciones de despliegue: LeRobot 0.3.4 mediante `lerobot-record` con `--policy.path=therarelab/act_medication_kitting_602`; no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisitos adicionales: brazo SO-101 follower y cámaras nombradas exactamente `overhead` y `wrist`, tal como en los datos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| therarelab/act_medication_kitting_602 | 51,7 M | chunks de 100 pasos | Kitting de medicamentos con SO-101 | Apache 2.0 | Hugging Face, LeRobot |
| Políticas ACT genéricas de LeRobot | variable (decenas de millones) | chunks configurables | Manipulación diversa | Apache 2.0 | Hugging Face, LeRobot |
| Políticas de difusión (Diffusion Policy) | variable | horizontes configurables | Manipulación visomotora | habitualmente MIT/Apache | Repositorios de investigación |

No se dispone de datos numéricos de rendimiento que permitan una comparación cuantitativa con estas alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado en una única tarea y un único robot (SO-101): no generaliza a otras instrucciones, objetos o morfologías sin reentrenamiento.
- Dependencia estricta de la configuración de cámaras: los nombres `overhead` y `wrist` y la resolución 480×640 deben respetarse; cambios en la disposición invalidan la política.
- Compatibilidad de versión: el checkpoint se guardó con LeRobot 0.3.4 y versiones más recientes pueden requerir migración de la configuración.
- Riesgo de fallo en agarre y posicionamiento documentado por el propio laboratorio en su taxonomía de fallos; no debe usarse en entornos clínicos reales sin supervisión.
- Sesgos de los datos de entrenamiento: 50 episodios teleoperados con condiciones concretas de iluminación, fondo y disposición; la variabilidad no cubierta puede provocar comportamientos erráticos.
- Sin métricas publicadas de tasa de éxito ni de robustez, lo que dificulta estimar su fiabilidad en producción.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de validación clínica hace inadecuado su despliegue en contextos sanitarios reales.
- No es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones; la instrucción de tarea es fija.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/therarelab/act_medication_kitting_602
- Dataset de entrenamiento: https://huggingface.co/datasets/therarelab/bottles_red_green
- Dataset completo de kitting (602 episodios): https://huggingface.co/datasets/therarelab/medication_kitting_so100_so101_602
- Página del proyecto: https://amanuelergogo.github.io/act-diffusion-failures/
- Artículo (HRI 2027): https://amanuelergogo.github.io/act-diffusion-failures/paper.pdf
- Código: https://github.com/TheRARELab/robot-learning-error-analysis
- Codebook de fallos: https://huggingface.co/spaces/therarelab/hrc-failures
- Colección HRI 2027: https://huggingface.co/collections/therarelab/hr-failure-taxonomy-in-visuomotor-models-hri-2027-6b171997607c3c0b24aa9fb2
- Paper original de ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
