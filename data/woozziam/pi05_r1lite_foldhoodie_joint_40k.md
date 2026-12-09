# woozziam/pi05_r1lite_foldhoodie_joint_40k

## Resumen

pi05_r1lite_foldhoodie_joint_40k es un checkpoint de robótica resultante del ajuste fino del modelo base lerobot/pi05_base (la implementación de pi 0.5 en LeRobot v0.7.0) sobre un conjunto de datos propio de manipulación con el robot Galaxea R1 Lite. El autor, woozziam, ha entrenado el modelo para ejecutar la tarea de doblar una sudadera con capucha (FoldHoodie) a partir de demostraciones teleoperadas. Es, por tanto, un modelo de política visuomotora de tipo vision-language-action (VLA), no un modelo de lenguaje general.

El modelo recibe tres flujos de cámara (cabeza a 720x1280 y dos muñecas a 360x640), un vector de estado articular de 14 dimensiones y una instrucción de tarea en lenguaje natural, y devuelve secuencias de acciones en el espacio articular (30 pasos de acción, 14 dimensiones). El checkpoint corresponde al paso 40.000 de un entrenamiento planificado de 120.000 pasos, con unos 17,7 épocas sobre 50 episodios y 72.474 fotogramas grabados a 31 fps.

Su relevancia es acotada pero clara para quien trabaja en imitación robótica con LeRobot: es un ejemplo reproducible de ajuste fino de pi 0.5 sobre hardware real (R1 Lite), con evaluación en bucle abierto publicada y comparación frente a un ajuste de GR00T N1.6 sobre los mismos datos. El autor advierte de que todavía no se ha probado en el robot físico y de que la primera predicción puede desviarse unos 5 grados de la postura actual, por lo que recomienda activar límites de velocidad articular durante la ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi 0.5, implementación LeRobot v0.7.0 (transformer multimodal con cabecera de acciones; detalles internos no disponibles) |
| Parametros totales | 4.143.404.816 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (las instrucciones de tarea del dataset están en inglés: "fold hoodie in half", "fold hood inward", "fold bottom inward") |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot); tokenizador incluido en la carpeta `tokenizer/` |
| Dimension de estado y accion | 14 (brazo izquierdo 6, brazo derecho 6, pinza izquierda 1, pinza derecha 1) |
| Entradas visuales | `observation.images.head_rgb` (720x1280), `observation.images.left_wrist_rgb` y `observation.images.right_wrist_rgb` (360x640), float 0-1 en formato CHW |
| Horizonte de accion | 30 pasos por chunk; salida como objetivos articulares absolutos |
| Tamano del repositorio | 9,4 GB |
| Modelo base | lerobot/pi05_base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del pi 0.5 de LeRobot, una política VLA que combina percepción visual multi-cámara, estado propioceptivo y una instrucción textual para predecir chunks de acciones. La arquitectura interna concreta (número de capas, dimensión oculta, mecanismo de atención) no se detalla en la información disponible; lo que sí se especifica es la interfaz: tres imágenes, un vector de estado de 14 dimensiones y un texto de tarea, con salida de 30x14 acciones absolutas en espacio articular.

El entrenamiento se realizó sobre el dataset R1 Lite FoldHoodie del 13 de abril de 2026: 50 episodios, 72.474 fotogramas a 31 fps, con instrucciones de subtarea por fotograma ("fold hoodie in half", "fold hood inward", "fold bottom inward"). La configuración fue batch de 32, precisión bfloat16, action chunking de 30 pasos y acciones relativas (excepto las pinzas). El checkpoint publicado corresponde al paso 40.000 de un total previsto de 120.000, lo que equivale a unas 17,7 épocas. No se documenta el uso de RLHF, DPO ni otras fases de alineación; se trata de aprendizaje por imitación supervisado.

## Capacidades

- Manipulación robótica bimanual: control de dos brazos de 6 grados de libertad más dos pinzas, con salidas articulares absolutas.
- Percepción visual multi-cámara: integra una vista de cabeza y dos vistas de muñeca para el control visuomotor.
- Condicionamiento por lenguaje: acepta instrucciones de tarea en inglés para guiar la ejecución y las subtareas del plegado.
- Predicción de chunks de acción: genera 30 pasos de acción por inferencia, lo que permite ejecutar a mayor frecuencia que la de recálculo.
- Ejecución de una tarea especializada: doblar una sudadera con capucha (FoldHoodie) sobre el robot Galaxea R1 Lite.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión general, audio ni modo de pensamiento; es un modelo de política, no un asistente conversacional.

## Casos de uso

- Investigación en imitación robótica: sirve como referencia reproducible de ajuste fino de pi 0.5 con LeRobot sobre un robot concreto, útil para comparar configuraciones de entrenamiento (pasos, épocas, action chunking).
- Punto de partida para ajuste fino adicional: al ser un checkpoint intermedio (40k de 120k) con menor memorización del dataset, puede emplearse como inicialización para nuevos datasets de plegado o manipulación textil.
- Evaluación de políticas en bucle abierto: el protocolo del autor (recalcular cada 16 fotogramas y medir error absoluto medio frente a la verdad) es directamente reutilizable para validar variantes antes de tocar hardware.
- Despliegue experimental en el R1 Lite: con límites de velocidad articular activados, permite probar la política en el robot físico y comparar con la línea base de mantener la postura actual.
- Benchmarking interno frente a otros VLA: la comparación publicada con GR00T N1.6 ajustado sobre los mismos datos (2,06° frente a 2,97° de error de brazo en datos no vistos) ofrece una referencia para elegir arquitectura en tareas de plegado.
- Docencia y prototipado con LeRobot: el código de ejemplo (`PI05Policy.from_pretrained`, `make_pre_post_processors`, `predict_action_chunk`) permite integrar el modelo en pipelines de evaluación sin infraestructura adicional.

## Benchmarks y rendimiento

Evaluación en bucle abierto del autor: recálculo cada 16 fotogramas y concatenación, midiendo error absoluto medio frente a la referencia. Brazos en grados, pinzas en escala 0-100.

| Condición | Brazos (grados) | Pinzas |
|---|---|---|
| Datos no vistos (2026-07-08, 5 episodios) | 2,06 | 1,88 |
| Datos de entrenamiento (2026-04-13, 10 episodios) | 0,52 | 0,54 |
| GR00T N1.6 entrenado 120k con los mismos datos, datos no vistos | 2,97 | 9,18 |
| Línea base de mantener la postura actual, datos no vistos | 3,41 | 8,45 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni evaluación en robot físico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4.143 millones de parámetros, en bfloat16 los pesos ocupan unos 8,3 GB, por lo que se necesita al menos una GPU con 12-16 GB de VRAM para cargar el modelo junto con las imágenes de entrada; no se documentan cuantizaciones que reduzcan este requisito.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o una A100/H100 son opciones razonables; una GPU consumer de 16 GB podría ser suficiente en bfloat16 si el resto del pipeline es ligero.
- Cabe en GPU consumer: probablemente sí en modelos de 16 GB o más, aunque no está verificado en la información disponible.
- Opciones de despliegue: la única vía documentada es LeRobot (`lerobot.policies.pi05.modeling_pi05.PI05Policy`), con `predict_action_chunk` para inferencia. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de política.
- Latencia y throughput: no disponibles. El autor recalcula cada 16 fotogramas en la evaluación en bucle abierto, pero no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_r1lite_foldhoodie_joint_40k | 4.143 M | no disponible | 2,06° / 1,88 en datos no vistos | no disponible | Hugging Face (woozziam) |
| GR00T N1.6 ajustado 120k con los mismos datos | no disponible | no disponible | 2,97° / 9,18 en datos no vistos | no disponible | Referenciado en la model card del autor |
| Línea base de postura constante | no aplica | no aplica | 3,41° / 8,45 en datos no vistos | no aplica | Referenciada en la model card del autor |
| lerobot/pi05_base (modelo base) | no disponible | no disponible | no evaluado en esta tarea | no disponible | Hugging Face (lerobot) |

La comparación se limita a los datos publicados por el autor; no hay cifras de otros VLA comparables (OpenVLA, pi 0, RDT, etc.) en la información disponible.

## Limitaciones y advertencias

- No se ha probado en el robot físico: todas las métricas son de bucle abierto, que no captura errores de acumulación ni de contacto.
- La primera predicción puede desviarse unos 5 grados de la postura actual; el autor recomienda activar límites de velocidad articular al ejecutar.
- Especialización estrecha: entrenado solo para plegar una sudadera con capucha sobre el R1 Lite; no generaliza a otras tareas, objetos ni robots sin nuevo ajuste fino.
- Checkpoint intermedio (40k de 120k): el autor lo describe como menos memorizado del dataset, lo que puede implicar mayor varianza en la ejecución.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Idiomas: las instrucciones de tarea del dataset están en inglés; no se documenta soporte multilingüe.
- Sesgos y alucinación: no se documentan sesgos específicos, pero al ser un modelo de imitación puede reproducir sesgos de las demostraciones (posición de la sudadera, iluminación, configuración de cámaras).
- Dependencia de la configuración hardware: las posiciones de cámara, el robot y la resolución de entrada deben coincidir con las del dataset para que el modelo funcione.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woozziam/pi05_r1lite_foldhoodie_joint_40k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- LeRobot (librería): https://github.com/huggingface/lerobot
