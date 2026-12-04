# Superstar111/pi05-yam-sharpa-knot14-clean-h50-15k

## Resumen

Este repositorio contiene un checkpoint de política π0.5 (pi0.5) ajustado con la librería openpi de Physical Intelligence para una tarea de manipulación bimanual: atar un nudo de as de guía (overhand knot) en una cuerda que parte como arco sobre la mesa. El sistema controla dos brazos YAM, cada uno equipado con una mano Sharpa Wave, sumando 56 articulaciones en total. El modelo se entrenó y evaluó exclusivamente en simulación (MuJoCo-Warp), no en un robot real, y el resultado declarado es de 0 nudos reales de 16 intentos, lo que indica que la política no ha aprendido todavía la tarea de forma fiable.

Se trata de un modelo visión-lenguaje-acción (VLA) derivado de π0.5, con una única instrucción fija durante todo el episodio ("tie an overhand knot in the rope") y un horizonte de acción de 50 pasos a 10 Hz. El checkpoint corresponde al paso 15.000 de entrenamiento total, final de la tercera etapa, con la tasa de aprendizaje ya decaída. El interés de este repositorio es documental y de investigación: muestra el estado intermedio de un pipeline de fine-tuning de VLA para tareas de deformación de cuerdas con manos antropomórficas, más que un modelo listo para producción.

El tamaño del repositorio (12,4 GB) corresponde a los pesos del modelo base π0.5 junto con las estadísticas de normalización y los ficheros de verificación. No se especifican parámetros totales ni longitud de contexto en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5, transformer con entrada de estado discreta y proyección de acciones ampliada de 32 a 56 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreta limitada a 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en formato openpi, presumiblemente sin cuantizar) |
| Idiomas soportados | no disponible (instrucción fija en inglés) |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (checkpoint/params), estadísticas de normalización en JSON |

## Arquitectura y entrenamiento

El modelo es una política π0.5 ajustada mediante openpi (commit `cf1fba9`, una versión modificada no incluida en el repositorio) que añade una política de nudo bimanual y una proyección de acciones ampliada. La configuración `pi05_knot_h50` usa π0.5 con entrada de estado discreta (máximo 512 tokens), horizonte de acción de 50 pasos a 10 Hz y anchura de acción de 56 (las 28 articulaciones de cada brazo YAM con mano Sharpa Wave: 6 de brazo y 22 de mano por lado). Las proyecciones de acción del modelo base se ampliaron de 32 a 56 manteniendo sus valores. El entrenamiento usó AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64.

Los datos de entrenamiento son 300 trayectorias simuladas exitosas de la tarea, generadas por un agente de programación autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, sin vídeos humanos (variante "clean"). Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas: ambos robots y la cuerda con path tracing sobre fotografías de la mesa del laboratorio, en tres vistas (cámara de cabeza y una cámara por muñeca), con imágenes de 284 x 160 píxeles en JPEG calidad 95. En total, 290.180 filas de entrenamiento, cada una con un bloque de 50 filas de objetivos articulares. El entrenamiento se realizó en tres etapas sobre 4 GPU H200: 6.000 pasos desde `pi05_base` (5e-5 a 5e-6, warm-up 500), 4.000 pasos (3e-5 a 3e-6, warm-up 200) y 5.000 pasos (2e-5 a 2e-6, warm-up 100), con reinicio del warm-up y decaimiento coseno en cada etapa.

## Capacidades

- Generación de acciones motoras de 56 dimensiones (50 pasos a 10 Hz) para dos brazos YAM con manos Sharpa Wave, a partir de tres vistas de cámara y el estado articular medido.
- Condicionamiento por instrucción de texto, aunque en la práctica fija a la frase "tie an overhand knot in the rope".
- Percepción visual multimodal: cámara de cabeza y dos cámaras de muñeca (izquierda y derecha) como entrada.
- Entrada de estado discreta (máximo 512 tokens) y de comando previo (`previous_command_rad`) para acciones de brazo expresadas como offsets.
- Manipulación bimanual coordinada de objetos deformables (cuerda) en simulación.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación de deformables: sirve como punto de partida para estudiar por qué una política VLA entrenada con datos simulados no logra atar un nudo real, analizando el desajuste entre el controlador generador de datos y la política aprendida.
- Reproducción de pipelines de fine-tuning openpi: el repositorio incluye `RUN_INFO.txt` y estadísticas de normalización, lo que permite reproducir la configuración `pi05_knot_h50` y comparar etapas de entrenamiento.
- Estudio de transferencia sim-a-real: al no haberse probado en robot físico, es un caso de referencia para medir la brecha entre éxito en MuJoCo-Warp y ejecución real.
- Benchmarking de políticas bimanuales con manos antropomórficas: las 56 articulaciones y las tres vistas lo hacen útil para comparar arquitecturas VLA en tareas de alta dimensionalidad.
- Análisis de datos sintéticos generados por agentes: permite evaluar si 300 trayectorias de un controlador autónomo bastan para aprender una tarea de nudos, y contrastarlo con la variante "video" entrenada con vídeos humanos.
- Docencia y divulgación: ejemplo concreto de cómo se estructura un checkpoint openpi (parámetros EMA, norm_stats, SHA256SUMS) para quienes aprenden el ecosistema.

## Benchmarks y rendimiento

El autor reporta un único resultado en simulación, con protocolo cerrado sobre 50 arranques de cuerda fijos (ninguno igual a los de entrenamiento), consultando la política cada 50 pasos y ejecutando las 50 filas predichas sin recorte, hasta 2.000 pasos (200 s).

| Metrica | Resultado |
|---|---|
| Nudos reales en simulacion (16 arranques) | 0 de 16 (ningun nudo real) |
| Nudos reales en simulacion (50 arranques) | no disponible (en evaluacion) |
| Evaluacion en robot real | no realizada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio necesario para cargar los pesos.
- GPU de entrenamiento documentadas: 4 x NVIDIA H200 por etapa.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, se requiere al menos una GPU con memoria suficiente para cargar los pesos completos, previsiblemente de gama profesional (A100/H100) o consumer de gama alta con suficiente VRAM.
- ¿Cabe en GPU consumer? No confirmado; el tamaño de 12,4 GB sugiere que podría intentarse en GPUs de 16-24 GB, pero no hay datos de consumo real ni de viabilidad.
- Opciones de despliegue: openpi (commit modificado `cf1fba9`), con inferencia en MuJoCo-Warp para la simulación. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VLA de este tipo.
- Latencia y throughput: no disponibles; la política se consulta cada 50 pasos de simulación a 10 Hz, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-yam-sharpa-knot14-clean-h50-15k (este) | no disponible | no disponible | 0 de 16 nudos reales en simulacion | no disponible | Hugging Face, 0 descargas |
| pi05-yam-sharpa-knot14-video-h50-10k | no disponible | no disponible | 2 de 50 nudos reales en simulacion | no disponible | Hugging Face |
| pi05-yam-sharpa-knot14-video-h50-15k | no disponible | no disponible | 4 de 16 nudos reales en simulacion | no disponible | Hugging Face |
| π0.5 base (openpi) | no disponible | no disponible | no disponible | no disponible | openpi |

La comparación se limita a los checkpoints del mismo autor y al modelo base π0.5, ya que no se dispone de datos de otros VLA comparables en la información proporcionada. Destaca que la variante "video" supera a la "clean" en los pasos evaluados (4 de 16 frente a 0 de 16), lo que sugiere que los vídeos humanos aportan señal útil para esta tarea.

## Limitaciones y advertencias

- El modelo no ha sido probado en un robot real; todos los resultados son de simulación MuJoCo-Warp.
- Rendimiento declarado nulo en la evaluación de 16 arranques: 0 nudos reales, por lo que no es utilizable para la tarea sin más entrenamiento o ajuste.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no declarados; la instrucción está fija en inglés y no se documenta soporte multilingüe.
- Dependencia de una versión modificada de openpi (commit `cf1fba9`) no incluida en el repositorio, lo que complica la reproducción exacta.
- Datos de entrenamiento generados por un agente autónomo sin vídeos humanos en la variante "clean", lo que puede limitar la generalización frente a la variante "video".
- Riesgo de sobreajuste a los 50 arranques de evaluación y a la distribución de la simulación; no hay datos de robustez ante perturbaciones.
- Sin información sobre sesgos, alucinación (en el sentido de generación de acciones no válidas) ni comportamiento fuera de distribución.
- Repositorio con 0 descargas y 0 likes, sin validación externa por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-15k
- Checkpoint variante video 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Checkpoint variante video 10k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Checkpoint variante video 15k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Checkpoint variante video 20k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Checkpoint variante video 25k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- Checkpoint variante clean 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
