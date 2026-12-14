# VivekSai07/xvla-franka-vla-inputs-m2-force-88830

## Resumen

X-VLA (M2, paso 88.830) es un checkpoint de un modelo de vision-lenguaje-accion (VLA) para robótica, desarrollado por VivekSai07 y publicado en Hugging Face bajo la librería LeRobot. Se trata de un ajuste fino del checkpoint base de X-VLA sobre el conjunto de datos `franka-panda-props-p2-540`, compuesto por 540 episodios sellados de simulación con el manipulador Franka Panda en robosuite, tras 126.900 actualizaciones de entrenamiento.

La particularidad de esta variante es que la entrada de estado del robot se amplía de 9 a 17 valores añadiendo el par de torsión de la muñeca (6 valores) y las fuerzas de los dedos (2 valores), con 3 ceros de relleno. El checkpoint seleccionado corresponde al paso 88.830, elegido como ganador de la selección del run, no al último paso. En el programa de generalización se identifica como brazo A2 y reporta un 91,3 % en el nivel de comparación de 573 diseños de M0.

El modelo está pensado exclusivamente para simulación, con una única semilla, y no constituye una afirmación sobre robots reales. Los pesos ocupan 3,5 GB en el repositorio y suman 879.738.545 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA (vision-lenguaje-accion), política LeRobot |
| Parametros totales | 879.738.545 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (licencias upstream aplicables: modelo base y activos del simulador) |
| Formato de pesos | safetensors (model.safetensors, config.json, policy_*) |

## Arquitectura y entrenamiento

El modelo sigue la familia X-VLA, una política de visión-lenguaje-acción integrada en el ecosistema LeRobot. El checkpoint parte del modelo base X-VLA y se ajusta sobre 540 episodios sellados del conjunto `franka-panda-props-p2-540` durante 126.900 actualizaciones. La entrada de estado se modifica respecto a la configuración base: pasa de 9 a 17 valores al incorporar el par de torsión de la muñeca (6 valores) y las fuerzas de los dedos (2 valores), con 3 ceros adicionales. Las constantes de fuerza se derivan de las filas de entrenamiento mediante `experiments/xvla_p2_force/forces.py` del repositorio de investigación.

El checkpoint archivado es el paso 88.830, seleccionado como ganador de la selección del run (su `model_sha256` figura en `checkpoint_result.json`), no el último paso de entrenamiento. En el programa de generalización se designa como brazo A2: obtiene un 91,3 % en el nivel de comparación de 573 diseños de M0 y actúa como control de G1. No se dispone de más detalles sobre la composición del dataset de preentrenamiento del modelo base ni sobre si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Control robótico simulado de un manipulador Franka Panda en robosuite, con entrada de estado aumentada con par de torsión de muñeca y fuerzas de los dedos.
- Política de visión-lenguaje-acción (VLA) que combina observaciones visuales, instrucciones en lenguaje natural y estado proprioceptivo.
- Integración con el ecosistema LeRobot para carga de políticas y ejecución de episodios.
- Evaluación en el nivel de comparación de 573 diseños de M0 (91,3 % reportado).
- Soporte de idioma inglés únicamente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general fuera del entorno robótico, audio ni modo de pensamiento.

## Casos de uso

- Investigación en manipulación robótica simulada: el modelo permite reproducir episodios de Franka Panda en robosuite con observaciones visuales y estado de fuerza/par, útil para comparar políticas VLA bajo condiciones controladas.
- Estudios de generalización: al ser el brazo A2 del programa de generalización y control de G1, sirve para medir la transferencia a diseños no vistos dentro del nivel de comparación de 573 diseños de M0.
- Evaluación de la incorporación de señales de fuerza: permite analizar el impacto de añadir par de torsión de muñeca y fuerzas de dedos al estado de 9 valores frente a configuraciones sin esas señales.
- Reproducción de experimentos: el archivo incluye `checkpoint_result.json`, `result.json` y `training_stats.json`, lo que facilita auditar la selección del paso 88.830 y las constantes de fuerza.
- Línea base para ajuste fino: al estar en formato LeRobot con `policy_*` y `config.json`, puede usarse como punto de partida para nuevos ajustes sobre datasets propios de simulación.
- Docencia y formación en VLA: el modelo ilustra cómo se construye una política VLA con estado aumentado y cómo se integra en LeRobot, con un caso concreto de robosuite y Franka Panda.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Nivel de comparación M0 (573 diseños) | 91,3 % |
| Pasos de entrenamiento | 126.900 actualizaciones |
| Checkpoint seleccionado | paso 88.830 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 879,7 M de parámetros en fp16 requiere del orden de 1,8 GB solo para pesos, más memoria para observaciones y buffers.
- GPU recomendadas: no disponibles; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de pesos (3,5 GB de repositorio) sugiere que podría caber en GPU de consumo con suficiente VRAM, pero no hay datos que lo verifiquen.
- Opciones de despliegue: LeRobot (librería declarada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el archivo indica que no existe un punto de entrada de reevaluación exclusivo del bundle.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos VLA ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo simulación: el modelo está entrenado y evaluado en robosuite con Franka Panda; no debe interpretarse como validado en robots reales.
- Una única semilla: los resultados proceden de un solo seed, lo que limita la estimación de varianza.
- Licencia "other": las licencias upstream del modelo base y de los activos del simulador siguen siendo aplicables; es necesario revisarlas antes de cualquier uso comercial.
- Idioma: solo inglés.
- No hay punto de entrada de reevaluación exclusivo del bundle; las constantes de fuerza dependen de `experiments/xvla_p2_force/forces.py` del repositorio de investigación.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto y cuantizaciones: no disponibles, lo que dificulta planificar despliegues en producción.
- El checkpoint es el paso 88.830 seleccionado, no el último; no debe asumirse que representa el estado final del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/VivekSai07/xvla-franka-vla-inputs-m2-force-88830
- Dataset de entrenamiento: https://huggingface.co/datasets/VivekSai07/franka-panda-props-p2-540
