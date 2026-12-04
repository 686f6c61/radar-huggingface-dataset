# s1ghhh/robotwin-corrective-pi05-corrective-round3-balanced

## Resumen

robotwin-corrective-pi05-corrective-round3-balanced es un modelo de visión-lenguaje-acción (VLA) derivado de π0.5 (pi05) y empaquetado en formato LeRobot, publicado por el usuario s1ghhh. Está entrenado para resolver 10 tareas del benchmark de manipulación robótica RoboTwin 2.0 y se distribuye como pesos en safetensors con 4.143.404.816 parámetros (aproximadamente 4,14 mil millones) y un repositorio de 9,4 GB. No es un modelo de lenguaje general: su salida es una política de control que mapea observaciones visuales y consignas de tarea a acciones de robot.

El modelo forma parte de una cadena de entrenamiento iterativa denominada "corrective-demo chain". Esta es la ronda 3, entrenada a partir del modelo de la ronda 2 sobre 500 nuevas demostraciones de escena limpia más las 500 demostraciones oficiales clean_50 (50 por tarea), durante 3000 pasos, con un muestreo equilibrado: la mitad de las muestras provienen de clean_50 y la otra mitad de las nuevas demostraciones, con un 5 % del total asignado a cada una de las 10 tareas. Las demostraciones correctivas son continuaciones del experto desde el punto de rebobinado de un rollout fallido, es decir, solo el fragmento posterior al rebobinado.

Su relevancia es acotada pero concreta: documenta una receta de mejora de políticas robóticas mediante demostraciones correctivas y ofrece métricas de éxito sobre una lista fija de 1000 episodios de test (10 tareas × escenas limpias y aleatorizadas × 50 semillas fijas). El resultado es un 79,8 % de éxito en escenas limpias, un 22,6 % en escenas aleatorizadas y un 51,2 % agregado, lo que evidencia una brecha notable de generalización ante cambios de escena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05), empaquetada con la librería LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el tokenizador apunta a google/paligemma-3b-pt-224) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo es una política VLA derivada de π0.5, con un backbone de visión-lenguaje PaliGemma (el campo `tokenizer_name` del preprocesador apunta a `google/paligemma-3b-pt-224`), lo que explica el orden de magnitud de los 4,14 mil millones de parámetros. La model card no detalla la arquitectura interna más allá de la referencia a pi05 y al formato LeRobot; no se especifican mecanismos de atención, decodificación de acciones ni esquemas de difusión o flujo, por lo que esos detalles deben considerarse no disponibles en la información proporcionada.

El entrenamiento siguió una cadena de rondas correctivas: la ronda 3 parte del modelo de la ronda 2 y se entrena durante 3000 pasos sobre 500 demostraciones nuevas de escena limpia más las 500 oficiales clean_50, con un sampler equilibrado que asigna la mitad de las muestras a clean_50 y la mitad a las nuevas, un 5 % por tarea y, dentro de cada tarea, un peso de 0,5 × (número de demostraciones correctivas) / 25 para las correctivas. No se documentan en la información disponible el número total de tokens, la composición completa del dataset, ni si hubo RLHF o DPO; en robótica VLA estos habitualmente no aplican, pero no se confirma.

## Capacidades

- Control robótico de manipulación: genera acciones para 10 tareas de RoboTwin 2.0 a partir de observaciones visuales y consignas de tarea.
- Percepción visual y comprensión de instrucciones: al estar basado en un backbone visión-lenguaje, procesa imágenes y texto de consigna.
- Ejecución de políticas entrenadas con demostraciones correctivas: incorpora comportamiento de recuperación derivado de continuaciones del experto tras fallos.
- Aprendizaje por imitación multi-tarea: una sola política cubre 10 tareas con reparto de muestreo por tarea.
- Generalización limitada a escenas aleatorizadas: el propio autor reporta un 22,6 % de éxito en esa condición.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de lenguaje general.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión general, audio: no disponible (solo visión como entrada de política).

## Casos de uso

- Evaluación de recetas de entrenamiento correctivo: usar el modelo como referencia para medir cuánto mejora una política al añadir demostraciones de recuperación tras fallos, comparando con las rondas 1 y 2 de la misma cadena.
- Reproducción de resultados en RoboTwin 2.0: ejecutar la lista fija de 1000 episodios (50 semillas por tarea y condición) para verificar el 79,8 % en limpio y el 22,6 % en aleatorizado reportados.
- Baseline para investigación en generalización de escena: emplear la brecha limpio/aleatorizado como punto de partida para estudiar técnicas de aumento de datos o domain randomization.
- Prototipado de políticas multi-tarea en simulación: integrar los pesos en LeRobot para lanzar rollouts en las 10 tareas antes de transferir a un entorno real.
- Estudio de samplers y balanceo de datos: la configuración con pesos por tarea y por tipo de demostración sirve como caso práctico para analizar el efecto del muestreo en el éxito final.
- Comparación de políticas VLA de tamaño similar: usar los 4,14 mil millones de parámetros y las métricas por escena como referencia frente a otras políticas VLA empaquetadas en LeRobot.
- Docencia y divulgación: ilustrar el ciclo fallo-rebobinado-demostración correctiva con un modelo reproducible y métricas públicas.

## Benchmarks y rendimiento

| Escena | Éxito |
|---|---|
| Clean | 79,8 % |
| Randomizada | 22,6 % |
| Todas | 51,2 % |

Datos sobre una lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento). No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,14 mil millones de parámetros en safetensors, los pesos ocupan en torno a 8,3 GB en fp16/bf16; se necesita margen adicional para el backbone visual, buffers de observación y el runtime de LeRobot.
- GPU recomendadas: A100 o H100 para evaluación a escala de los 1000 episodios; RTX 4090 (24 GB) es suficiente para inferencia en fp16 con holgura.
- GPU de consumo: cabe en RTX 4090 y previsiblemente en GPUs de 16 GB en fp16 si se reduce el batch; en 12 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: LeRobot (librería declarada), con posibles exportaciones a otros runtimes no especificadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-corrective-round3-balanced | 4,14 mil millones | no disponible | 79,8 % clean / 22,6 % random / 51,2 % total en RoboTwin 2.0 | no disponible | Hugging Face |
| π0.5 (pi05) base | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Otras políticas VLA en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparables de parámetros, contexto o rendimiento de alternativas, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Brecha de generalización severa: el éxito cae del 79,8 % en escenas limpias al 22,6 % en aleatorizadas, lo que desaconseja su uso directo fuera de condiciones controladas.
- Entrenado solo para 10 tareas de RoboTwin 2.0: no es un modelo de propósito general ni un modelo de lenguaje utilizable fuera de su pipeline de política.
- Métricas sobre una única semilla de entrenamiento: los resultados pueden no ser estables entre semillas.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sin información sobre sesgos: no se documentan sesgos de percepción ni de comportamiento de la política.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones incorrectas o inseguras en entornos reales.
- Pesos sin cuantizaciones publicadas: el despliegue en hardware limitado requiere trabajo adicional de conversión.
- Repositorio con rutas de entrenamiento sustituidas: `pretrained_path` es null y `train_config.json` no se incluye, lo que dificulta la reproducibilidad exacta del entrenamiento.
- Sin garantías de transferencia sim-a-real: no hay evidencia en la información disponible de pruebas en robot físico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-corrective-round3-balanced
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- LeRobot (librería): https://github.com/huggingface/lerobot
- RoboTwin 2.0 (benchmark): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
