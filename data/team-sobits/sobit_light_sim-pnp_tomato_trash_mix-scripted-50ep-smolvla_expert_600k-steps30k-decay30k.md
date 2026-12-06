# team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-50ep-smolvla_expert_600k-steps30k-decay30k

## Resumen

SOBIT Light es una política visión-lenguaje-acción (VLA) compacta derivada de SmolVLA y afinada por el equipo team-sobits para una tarea robótica concreta: depositar una lata de tomate en una papelera. El modelo parte del checkpoint base `lerobot/smolvla_base` y se ha entrenado mediante imitación sobre un conjunto de datos simulado de 50 episodios (18.718 fotogramas a 10 FPS) recogidos con un manipulador móvil equipado con cámara de cabeza y cámara de mano. Es, por tanto, una política especializada y no un modelo de propósito general.

La relevancia de esta ficha es doble. Por un lado, ejemplifica el flujo de trabajo completo de LeRobot para el ajuste fino de políticas VLA sobre hardware de consumo: el modelo pesa unos 450 millones de parámetros y el repositorio ocupa 4,8 GB en formato safetensors. Por otro, ilustra las limitaciones típicas de un ajuste fino con pocos datos y sin evaluación publicada: la política está atada a la morfología del robot, a la disposición de las cámaras y a la distribución visual del simulador de entrenamiento.

La arquitectura subyacente, SmolVLA, combina un codificador visual y lingüístico con un decodificador de acciones, y está descrita en el artículo arXiv 2506.01844. El nombre del repositorio sugiere un entrenamiento de 30.000 pasos con decaimiento de la tasa de aprendizaje en los últimos 30.000 pasos, coherente con la configuración declarada en la model card (30.000 pasos, batch 20, AdamW, lr 1e-4, semilla 1000, LeRobot 0.6.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer multimodal con decodificador de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en texto; el dataset usa la tarea "Throw the tomato can into the trash bin") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |
| Tipo de robot | mobile_manipulator |
| Camaras de entrada | head_camera (3, 480, 640) y hand_camera (3, 480, 848) |
| Estado de observacion | vector de 11 dimensiones |
| Salida de accion | vector de 11 dimensiones |
| Dataset de entrenamiento | team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-50ep (50 episodios, 18.718 fotogramas, 10 FPS) |
| Pasos de entrenamiento | 30.000 |
| Batch size | 20 |
| Optimizador | AdamW |
| Learning rate | 1e-4 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.1 |
| Tamano del repositorio | 4,8 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo visión-lenguaje-acción que procesa observaciones multimodales (imágenes de cámara y estado proprioceptivo del robot) junto con una instrucción en lenguaje natural, y genera directamente un vector de acciones de control. La variante aquí publicada consume dos flujos visuales (cabeza y mano) y un estado de 11 dimensiones, y emite 11 dimensiones de acción, lo que corresponde a la cinemática del manipulador móvil SOBIT Light. El modelo base `lerobot/smolvla_base` aporta el preentrenamiento general; este checkpoint es un ajuste fino supervisado por imitación sobre demostraciones scriptadas en simulación.

El entrenamiento se realizó con LeRobot 0.6.1 durante 30.000 pasos, con batch de 20, AdamW y tasa de aprendizaje 1e-4, sobre 50 episodios (18.718 fotogramas a 10 FPS) de una única tarea: lanzar una lata de tomate a una papelera. No se documenta en la model card el uso de RLHF, DPO ni de aumentación de datos, ni se especifica el número de tokens de entrenamiento del modelo base. El nombre del repositorio menciona "600k" y "decay30k", lo que sugiere un presupuesto mayor de pasos con decaimiento final, pero la model card solo confirma 30.000 pasos efectivos.

## Capacidades

- Control robótico de manipulación móvil: genera comandos de acción de 11 dimensiones a partir de observaciones visuales y propioceptivas.
- Ejecución de una tarea específica de pick-and-place: "Throw the tomato can into the trash bin".
- Condicionamiento por instrucción en lenguaje natural: la tarea se pasa como texto al invocar la política.
- Fusión de dos vistas de cámara (cabeza y mano) para guiar la aproximación y el agarre.
- Inferencia en hardware de consumo, según las afirmaciones del artículo de SmolVLA sobre despliegue en equipos de gama consumer.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, razonamiento multi-paso simbólico, visión general, audio ni modo de pensamiento; es una política de acción, no un asistente conversacional.

## Casos de uso

- Investigación en imitación robótica: servir como referencia reproducible de ajuste fino de SmolVLA sobre un dataset pequeño, permitiendo comparar hiperparámetros y curvas de entrenamiento con LeRobot 0.6.1.
- Prototipado de tareas de recogida y depósito en simulación: la política puede ejecutarse en el simulador o en un robot SOBIT Light para validar el pipeline antes de escalar a datos reales.
- Benchmark de políticas VLA compactas: con 450 millones de parámetros, es un candidato para medir latencia y throughput en GPUs de consumo frente a políticas de mayor tamaño.
- Docencia y formación en robótica de aprendizaje: el par dataset-política permite mostrar el ciclo completo de grabación, entrenamiento y despliegue con la CLI de LeRobot.
- Base para ajuste fino en tareas similares: al compartir morfología y cámaras, puede reentrenarse con nuevos objetos o contenedores partiendo de este checkpoint en lugar del base.
- Validación de infraestructura de despliegue: útil para probar `lerobot-rollout`, calibración de cámaras y puertos de robot en un entorno controlado antes de pasar a producción.
- Estudio de robustez y sim-to-real: permite analizar la brecha entre el dominio simulado de entrenamiento y el mundo real en una tarea acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja una plantilla de tabla de éxito por tarea sin rellenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 450 millones de parámetros, los pesos en fp32 ocupan aproximadamente 1,8 GB y en fp16 unos 0,9 GB, a lo que hay que sumar activaciones y buffers de las dos cámaras de entrada.
- GPU recomendadas: no disponibles en la documentación. El artículo de SmolVLA afirma despliegue en hardware de consumo; por tamaño, una RTX 4090, RTX 3090 o superior debería ser suficiente en fp16, aunque no se confirma en la model card.
- Cabe en GPU de consumo: probable por el recuento de parámetros, pero no confirmado oficialmente para esta política concreta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), y entrenamiento con `lerobot-train`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de acción.
- Latencia y throughput estimados: no disponibles. La model card no reporta frecuencia de control efectiva; el dataset se grabó a 10 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOBIT Light (este modelo) | 450 M | no disponible | Depósito de lata en papelera (SOBIT Light) | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Política VLA general preentrenada | no disponible en la informacion | Hugging Face (modelo base) |
| Otras políticas LeRobot del Hub | no disponible | no disponible | Tareas diversas de imitación | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: entrenada para una única tarea y un único robot; no generaliza a otros objetos, contenedores ni morfologías sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real, por lo que se desconoce su fiabilidad fuera del simulador.
- Dependencia del dominio simulado: los 50 episodios scriptados en simulación pueden no cubrir variaciones de iluminación, texturas, oclusiones o posiciones iniciales del mundo real.
- Atada a la configuración de cámaras: los nombres y resoluciones de `head_camera` (480x640) y `hand_camera` (480x848) deben coincidir exactamente con los de entrenamiento.
- Atada a la morfología: el estado y la acción son vectores de 11 dimensiones específicos del SOBIT Light; no es portable a otros robots sin adaptación.
- Riesgo de sobreajuste: 50 episodios y 30.000 pasos con batch 20 pueden producir sobreajuste al dataset; no se documenta validación.
- Idiomas: no se especifican; la instrucción de tarea está en inglés y no hay evidencia de robustez multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el comportamiento físico del robot recae en el integrador; no hay garantías de seguridad.
- Sin datos de sesgos, alucinación o robustez adversarial; al ser una política de control, el fallo se manifiesta como acción incorrecta, no como texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-50ep-smolvla_expert_600k-steps30k-decay30k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-50ep
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_light_sim-pnp_tomato_trash_mix-scripted-50ep
- Artículo de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
