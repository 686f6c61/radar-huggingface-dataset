# Superstar111/pi05-yam-sharpa-knot14-video-h50-6k

## Resumen

π0.5 two-arm knot student ("video", 6.000 pasos) es un checkpoint de política robótica vision-language-action (VLA) derivado de π0.5, el modelo base de Physical Intelligence, y afinado con la librería openpi. Lo publica el usuario Superstar111 y resuelve una tarea muy concreta: atar un nudo corredizo simple (overhand knot) en una cuerda que empieza en forma de arco sobre la mesa, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave, con 56 articulaciones en total. Toda la formulación del episodio se reduce a una única instrucción en lenguaje natural: "tie an overhand knot in the rope".

El modelo se ha entrenado y evaluado exclusivamente en simulación (MuJoCo-Warp) y no se ha probado en un robot real. Este repositorio concreto contiene el checkpoint tras 6.000 pasos de entrenamiento, correspondiente al final de la primera etapa de entrenamiento con la tasa de aprendizaje ya decaída. Forma parte de una familia de checkpoints (6k, 10k, 15k, 20k, 25k) publicados por el mismo autor para la misma tarea con dos variantes de datos ("video" y "clean").

Su relevancia es acotada pero interesante para investigación en manipulación diestra: demuestra el flujo de trabajo de afinar π0.5 con openpi para tareas de destreza bimanual con manos de muchos grados de libertad, y publica resultados de evaluación en simulación con un protocolo detallado. Hay que subrayar que, a fecha de la model card, el resultado en simulación es de 0 nudos reales de 8 intentos, por lo que se trata de un artefacto de investigación en fase temprana y no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5; transformer con entrada de estado discreta (máx. 512 tokens) y cabezas de acción |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la entrada de estado se discretiza con un máximo de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instrucción de entrenamiento está en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible |
| Formato de pesos | parámetros de openpi en `checkpoint/params/` (formato nativo de openpi, no safetensors ni GGUF declarados); estadísticas de normalización en JSON; sumas SHA256 incluidas |

Otros datos técnicos relevantes: horizonte de acción 50 a 10 Hz, anchura de acción 56 (proyecciones de acción del modelo base ensanchadas de 32 a 56 conservando sus valores), imágenes de entrada de 284 x 160 píxeles en tres vistas (cámara de cabeza y dos cámaras de muñeca), estado de 56 ángulos articulares en radianes y comando previo de 56 objetivos articulares.

## Arquitectura y entrenamiento

El modelo es un fine-tuning de π0.5 sobre la configuración `pi05_knot_h50` de una versión modificada de openpi (commit `cf1fba9`, no incluido en el repositorio). La modificación añade una política específica para el nudo bimanual y ensancha las proyecciones de acción de 32 a 56 dimensiones, manteniendo los valores originales. La entrada combina tres imágenes RGB (cabeza y dos muñecas), el estado medido de 56 articulaciones (28 del robot derecho —6 de brazo y 22 de mano— seguidas de las 28 del izquierdo), el comando previo enviado y un prompt de texto fijo. La salida son 50 filas de 56 acciones a 10 Hz, donde las columnas de brazo (0-5 y 28-33) son desplazamientos respecto al comando previo y las columnas de mano son objetivos absolutos en radianes.

El entrenamiento usó 300 trayectorias simuladas exitosas generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase; para la variante "video" el agente trabajó con vídeos humanos de atado de nudos. Cada trayectoria se re-renderizó con path tracing de ambos robots y la cuerda sobre fotografías del banco del laboratorio, en tres vistas, con imágenes de 284 x 160 en JPEG calidad 95, produciendo 259.001 filas de entrenamiento (una por instante de consulta) con fragmentos de 50 filas de objetivos articulares. Se usó AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch 64. La etapa registrada en este repositorio son 6.000 pasos en 4 GPU H200, con tasa de aprendizaje coseno de 5e-5 a 5e-6 y 500 pasos de warm-up, partiendo de `pi05_base`. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de acciones motoras de manipulación bimanual diestra: 50 pasos de acción a 10 Hz sobre 56 articulaciones (dos brazos de 6 grados de libertad y dos manos de 22 grados cada una).
- Percepción visual multi-vista: procesa simultáneamente cámara de cabeza y cámaras de muñeca izquierda y derecha.
- Condicionamiento por lenguaje natural: acepta una instrucción textual ("tie an overhand knot in the rope") como objetivo del episodio.
- Control en bucle cerrado: consulta periódica de la política (cada 50 pasos en la evaluación) con ejecución de los 50 pasos predichos.
- Seguimiento de comando previo: las columnas de brazo se interpretan como desplazamientos respecto al último comando enviado, lo que permite control incremental.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso genérico, capacidades multilingües, visión general, audio ni modo de pensamiento; sus capacidades están acotadas a la tarea de manipulación para la que fue entrenado.

## Casos de uso

- Investigación en manipulación diestra bimanual: sirve como punto de partida para estudiar cómo políticas VLA tipo π0.5 manejan espacios de acción de 56 dimensiones con manos de muchos grados de libertad, reutilizando el checkpoint y las estadísticas de normalización publicadas.
- Reproducción de experimentos de fine-tuning con openpi: el repositorio incluye `RUN_INFO.txt`, sumas SHA256 y estadísticas de normalización, lo que facilita reproducir la etapa de entrenamiento y comparar con los checkpoints de 10k a 25k del mismo autor.
- Estudio de escalado de pasos de entrenamiento: la familia de checkpoints (6k, 10k, 15k, 20k, 25k) permite analizar la evolución de la tasa de éxito en simulación con el número de pasos (de 0/8 a 6k hasta 4/16 a 15k en la variante "video").
- Comparación de datos "video" frente a "clean": al existir ambas variantes con el mismo protocolo, se puede evaluar el efecto de incorporar vídeos humanos en la generación de trayectorias simuladas.
- Base para evaluación en simulación MuJoCo-Warp: útil para montar pipelines de evaluación con criterios objetivos (nudo sostenido en los últimos 10 pasos, al menos 3 cruces vistos desde arriba, ninguna mano sujetando la cuerda al final).
- Docencia y divulgación sobre VLA: ejemplo didáctico de cómo se define una tarea, se generan datos y se evalúa una política robótica con un protocolo explícito, aunque con resultados aún muy limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación en simulación MuJoCo-Warp, a 4 de diciembre de 2026):

| Modelo | Datos | Pasos | Nudos reales en simulacion |
|---|---|---|---|
| Este repositorio | video | 6.000 | 0 de 8 (ningún nudo real) |
| pi05-yam-sharpa-knot14-video-h50-10k | video | 10.000 | 2 de 50 (1 de los primeros 16) |
| pi05-yam-sharpa-knot14-video-h50-15k | video | 15.000 | 4 de 16 (los otros 34 inicios en evaluación) |
| pi05-yam-sharpa-knot14-video-h50-20k | video | 20.000 | en evaluación |
| pi05-yam-sharpa-knot14-video-h50-25k | video | 25.000 | en evaluación |
| pi05-yam-sharpa-knot14-clean-h50-6k | clean | 6.000 | 0 de 8 (ningún nudo real) |
| pi05-yam-sharpa-knot14-clean-h50-10k | clean | 10.000 | 0 de 16 (ningún nudo real) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable en un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos; la VRAM dependerá del framework de inferencia y del tamaño real de los parámetros de π0.5, que no se detalla.
- GPU recomendadas: el entrenamiento se realizó en 4 GPU H200; para inferencia se puede usar cualquier GPU compatible con el stack de openpi (JAX o PyTorch, según la configuración), aunque no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. No se documenta una variante cuantizada ni requisitos mínimos.
- Opciones de despliegue: openpi (commit `cf1fba9` con la configuración `pi05_knot_h50` y las transformaciones de política); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política se consulta a 10 Hz con 50 pasos de acción por consulta en la evaluación, pero no se publican medidas de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (π0.5 knot student, video 6k) | no disponible | no disponible | 0 nudos reales de 8 en simulación | no disponible | Hugging Face, 0 descargas |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible para esta tarea | no disponible | vía openpi |
| Checkpoints "clean" del mismo autor (6k, 10k) | no disponible | no disponible | 0 de 8 y 0 de 16 en simulación | no disponible | Hugging Face |
| Checkpoints "video" 15k del mismo autor | no disponible | no disponible | 4 de 16 en simulación | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otras políticas VLA de manipulación diestra (por ejemplo, variantes de π0 o RT-2) en parámetros, contexto o rendimiento; se indica "no disponible".

## Limitaciones y advertencias

- Resultado en simulación muy limitado: 0 nudos reales de 8 intentos con este checkpoint; el modelo no logra completar la tarea de forma fiable.
- Entrenado y evaluado solo en simulación: no se ha ejecutado en un robot real, por lo que el gap sim-to-real es completamente desconocido.
- Tarea extremadamente estrecha: una única instrucción fija y una única tarea (nudo corredizo); no generaliza a otras tareas de manipulación.
- Dependencia de un fork no incluido de openpi (commit `cf1fba9`): sin ese código no se puede cargar la configuración `pi05_knot_h50` ni las transformaciones de política.
- Cámara de muñeca izquierda no medida en un robot real: su posición es la imagen especular del asiento de la derecha, lo que introduce incertidumbre en la correspondencia visual.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: la única instrucción documentada está en inglés; no hay evidencia de soporte multilingüe.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de acción, el riesgo relevante es la ejecución de acciones incorrectas o inseguras, no la generación de texto.
- Sin datos de benchmarks estándar ni de latencia: difícil estimar su comportamiento en producción.
- Repositorio con 0 descargas y 0 likes: sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Checkpoint "video" 10k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Checkpoint "video" 15k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Checkpoint "video" 20k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Checkpoint "video" 25k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- Checkpoint "clean" 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k
- Checkpoint "clean" 10k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-10k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
