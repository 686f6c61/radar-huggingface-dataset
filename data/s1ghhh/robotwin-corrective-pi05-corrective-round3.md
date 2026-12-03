# s1ghhh/robotwin-corrective-pi05-corrective-round3

## Resumen

El modelo `robotwin-corrective-pi05-corrective-round3`, publicado por el usuario s1ghhh en Hugging Face, es un ajuste fino de π0.5 (pi05), un modelo de vision-language-action (VLA) orientado a robótica manipulativa, empaquetado en formato LeRobot. El autor lo ha entrenado para 10 tareas del benchmark RoboTwin 2.0 utilizando únicamente escenas limpias (clean scenes) durante el entrenamiento, y lo presenta como la tercera ronda de una cadena de "demos correctivas": 166 de las 500 demos nuevas son continuaciones expertas a partir de un rollout fallido rebobinado, mientras que el resto son demos ordinarias.

Se trata de un modelo de 4.143.404.816 parámetros (aproximadamente 4,1 mil millones) con pesos en safetensors y un repositorio de 9,4 GB. La relevancia de esta ficha es acotada: no es un modelo de propósito general ni un LLM conversacional, sino un checkpoint de investigación en robótica con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin información sobre idiomas. Su interés técnico reside en la metodología de entrenamiento con demos correctivas y en los resultados de éxito reportados sobre un conjunto fijo de 1000 episodios de evaluación.

El modelo parte de la familia π0.5 de Physical Intelligence, cuya arquitectura combina un backbone de visión-lenguaje con un cabezal de acción, pero la model card no detalla la arquitectura interna ni los datos de preentrenamiento originales. Toda la información disponible proviene de la model card del autor y de los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en π0.5; arquitectura interna no detallada en la información disponible |
| Parámetros totales | 4.143.404.816 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |
| Librería | lerobot |
| Pipeline | robotics |
| Tamaño del repositorio | 9,4 GB |
| Tokenizer declarado | `google/paligemma-3b-pt-224` (referenciado en `policy_preprocessor.json`) |
| Fecha de creación | 2026-12-03 |
| Fecha de actualización | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π0.5 en formato LeRobot, con los pesos "pretrained_model" tal como se entrenaron. La model card no describe la arquitectura interna más allá de la etiqueta VLA y la referencia al tokenizer de PaliGemma 3B (224 px), lo que sugiere un backbone de visión-lenguaje de tipo PaliGemma con un cabezal de predicción de acciones, aunque este extremo no se confirma explícitamente en la información disponible. No se detallan mecanismos de atención, tipo de transformer, ni innovaciones como decodificación especulativa o atención lineal.

El entrenamiento se realizó sobre 10 tareas de RoboTwin 2.0 con escenas limpias exclusivamente. La ronda 3 forma parte de una cadena de demos correctivas: se parte del modelo de la ronda anterior (la ronda 1 partió del modelo base) y se ajusta con 500 demos nuevas de escena limpia (50 por tarea) más 500 demos base limpias, durante 3000 pasos con batch global de 32. De las 500 demos nuevas, 166 son correctivas, es decir, continuaciones expertas desde un punto de rebobinado de un rollout fallido, que solo incluyen la parte posterior al punto de rebobinado. No se indica el número de tokens de entrenamiento, la composición completa del dataset más allá de lo descrito, ni si hubo RLHF o DPO.

Los archivos JSON del repositorio han sido modificados respecto al entrenamiento: `pretrained_path` en `config.json` es null y `tokenizer_name` en `policy_preprocessor.json` apunta al hub id `google/paligemma-3b-pt-224`. `train_config.json` no está incluido.

## Capacidades

- Control robótico de manipulación: el modelo genera acciones para 10 tareas de RoboTwin 2.0, un benchmark de manipulación bimanual en simulación.
- Ejecución de políticas VLA a partir de observaciones visuales e instrucciones de tarea, en el formato de política de LeRobot.
- Aprendizaje por imitación con demos correctivas: la metodología de la cadena de rondas permite refinar el comportamiento tras fallos mediante continuaciones expertas.
- Generalización limitada a escenas aleatorizadas: los resultados de evaluación muestran un rendimiento notablemente inferior en escenas randomized frente a clean.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de lenguaje general; el modelo está especializado en acción robótica.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio como capacidades generales: no documentadas; la entrada visual se infiere del pipeline robotics y del tokenizer PaliGemma, pero no se detalla.

## Casos de uso

- Evaluación de metodologías de demos correctivas en robótica: el modelo sirve como checkpoint de referencia para investigar si las continuaciones expertas tras fallos mejoran la política frente a entrenar solo con demos ordinarias, comparando las rondas de la cadena.
- Reproducción de experimentos en RoboTwin 2.0: con 10 tareas y un conjunto fijo de 1000 episodios de evaluación (10 tareas × clean/randomized × 50 semillas fijas), permite replicar la comparación de tasas de éxito reportadas.
- Investigación en manipulación bimanual simulada: adecuado para estudiar el comportamiento de una política VLA de 4,1 mil millones de parámetros en escenas limpias, donde alcanza un 82,6% de éxito.
- Análisis de la brecha sim-to-real y de robustez: el contraste entre 82,6% en clean y 18,8% en randomized lo convierte en un caso de estudio útil para medir la sensibilidad de la política a la aleatorización de escenas.
- Punto de partida para ajustes finos posteriores: al estar en formato LeRobot y con los pesos sin modificar, puede reutilizarse como inicialización para nuevas rondas de entrenamiento con demos adicionales.
- Docencia y divulgación sobre VLA: sirve para ilustrar el flujo completo de entrenamiento con LeRobot, desde la configuración del tokenizer hasta la evaluación por semillas fijas, aunque su licencia no declarada limita su uso en materiales con requisitos de licencia claros.
- Integración en pipelines de evaluación automatizada: el conjunto fijo de semillas y tareas permite incorporarlo como baseline en herramientas de evaluación de políticas robóticas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un conjunto fijo de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escenas | Tasa de éxito |
|---|---|
| Clean | 82,6% |
| Randomized | 18,8% |
| Todas | 50,7% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.143.404.816 parámetros, en precisión de 16 bits los pesos ocuparían aproximadamente 8,3 GB, y en 8 bits unos 4,1 GB; estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un checkpoint de ~4,1 mil millones de parámetros en FP16 podría caber en GPUs de consumo con 12-16 GB de VRAM, pero no se confirma ni se detalla el consumo real de la política ni el de las entradas visuales.
- ¿Cabe en GPU de consumo? Probablemente sí en FP16 según el recuento de parámetros, pero no hay confirmación oficial ni requisitos publicados.
- Opciones de despliegue: la librería declarada es LeRobot; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son el entorno natural para una política VLA de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables (por ejemplo, otras rondas de la cadena corrective-demo, el modelo base π0.5 original u otras políticas VLA para RoboTwin 2.0) en la información proporcionada. La model card solo menciona la ronda 1 (entrenada desde el modelo base) y la ronda anterior, sin cifras comparativas publicadas.

| Modelo | Parámetros | Contexto | Éxito (clean) | Éxito (randomized) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| robotwin-corrective-pi05-corrective-round3 | 4.143.404.816 | no disponible | 82,6% | 18,8% | no disponible | Hugging Face (0 descargas) |
| Rondas anteriores de la cadena | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| π0.5 base | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con escenas limpias: la tasa de éxito cae del 82,6% en clean al 18,8% en randomized, lo que indica una generalización muy limitada a variaciones de escena.
- Ámbito restringido a 10 tareas de RoboTwin 2.0 en simulación; no hay evidencia de transferencia a robots reales ni a otras tareas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; en producción esto es un bloqueo potencial.
- Idiomas no disponibles: no se documenta el soporte multilingüe de las instrucciones de tarea.
- Riesgo de alucinación en el sentido de lenguaje general no evaluado; al ser una política de acción, el riesgo relevante es la ejecución de acciones incorrectas, especialmente en escenas no vistas.
- Metadatos incompletos: `pretrained_path` es null y `train_config.json` no está incluido, lo que dificulta la reproducibilidad exacta del entrenamiento.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- La model card no documenta sesgos, composición del dataset de preentrenamiento ni evaluaciones de seguridad.
- El tokenizer apunta a `google/paligemma-3b-pt-224`, lo que implica una dependencia externa del hub para la preprocesado; conviene verificar su disponibilidad y licencia por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-corrective-round3
- Tokenizer referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- Librería LeRobot: no se proporciona enlace en la información disponible
- Paper de π0.5 / Physical Intelligence: no se proporciona enlace en la información disponible
- Benchmark RoboTwin 2.0: no se proporciona enlace en la información disponible
