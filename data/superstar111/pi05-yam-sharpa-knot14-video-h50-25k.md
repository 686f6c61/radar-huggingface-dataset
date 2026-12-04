# Superstar111/pi05-yam-sharpa-knot14-video-h50-25k

## Resumen

Este repositorio contiene un checkpoint de política π0.5 (pi0.5) ajustado con la librería openpi de Physical Intelligence para una tarea robótica de manipulación bimanual: atar un nudo de as de guía (overhand knot) en una cuerda que parte de una posición en arco sobre la mesa. El sistema controla dos brazos YAM, cada uno equipado con una mano Sharpa Wave, sumando 56 articulaciones en total. El modelo se entrenó y evaluó exclusivamente en simulación (MuJoCo-Warp) y no se ha ejecutado en un robot real.

Se trata de un modelo visión-lenguaje-acción (VLA) derivado de π0.5, con horizonte de acción de 50 pasos a 10 Hz y una anchura de acción de 56 dimensiones, ampliada desde las 32 originales del modelo base. El checkpoint corresponde al paso 25.000 de entrenamiento, repartido en cuatro tramos con recocido coseno del learning rate. El autor es Superstar111, un usuario independiente, y el repositorio no declara licencia ni idiomas soportados.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta, sin resultados de nudos reales publicados todavía (marcados como "being evaluated"). Sirve como referencia para quienes trabajan en políticas VLA bimanuales, en el ajuste fino de π0.5 con openpi o en la generación de datos sintéticos mediante agentes autónomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5 (openpi), transformer con entrada de estado discreta |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (estado discreto limitado a 512 tokens; horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompt de tarea en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible |
| Formato de pesos | parámetros de openpi (checkpoint/params), sin indicar safetensors ni GGUF explícitamente |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se ajusta con la configuración `pi05_knot_h50`, que añade una política específica para el nudo bimanual y amplía las proyecciones de acción de 32 a 56 dimensiones conservando los valores originales. La entrada de estado es discreta (máximo 512 tokens) y la salida es un chunk de 50 filas de 56 objetivos articulares a 10 Hz. La anchura de acción corresponde a 28 articulaciones por brazo (6 de brazo y 22 de mano), ordenadas como robot derecho y luego izquierdo. Las columnas de brazo (0-5 y 28-33) son offsets respecto a `previous_command_rad`, mientras que las de mano son objetivos absolutos en radianes.

El entrenamiento usó 300 trayectorias simuladas exitosas generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase; para los datos "video", el agente trabajó con vídeos humanos de atado de nudos. Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas, con path tracing sobre fotografías del banco de laboratorio, en tres vistas (cámara de cabeza y una por muñeca) a 284x160 píxeles y JPEG calidad 95. En total, 259.001 filas de entrenamiento. Se usó AdamW con clipping de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64. El entrenamiento se dividió en cuatro tramos (6.000 + 4.000 + 5.000 + 10.000 pasos) con recocido coseno y warm-up reiniciados en cada tramo, sobre 2 o 4 GPUs H200 según el tramo.

## Capacidades

- Generación de acciones motoras bimanuales: produce chunks de 50x56 objetivos articulares a 10 Hz para dos brazos YAM con manos Sharpa Wave.
- Percepción visual multi-vista: consume tres imágenes RGB (cabeza y dos muñecas) de 160x284x3 en uint8.
- Condicionamiento por prompt de tarea: acepta la instrucción "tie an overhand knot in the rope" como único comando para todo el episodio.
- Entrada de estado propioceptivo: 56 ángulos articulares medidos en radianes y el comando previo enviado.
- Control en bucle cerrado: la política se consulta cada 50 pasos y ejecuta las 50 filas predichas sin recorte.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación bimanual con cuerdas: el modelo sirve como punto de partida para estudiar el atado de nudos con dos brazos y manos de 22 articulaciones, gracias a su salida de 56 dimensiones y horizonte de 50 pasos.
- Ajuste fino de π0.5 con openpi: el checkpoint y la configuración `pi05_knot_h50` permiten reproducir el pipeline de entrenamiento y la ampliación de proyecciones de acción de 32 a 56.
- Generación de datos sintéticos con agentes autónomos: el método de 300 trayectorias generadas por un agente de código a partir de una frase de tarea es replicable para otras tareas de manipulación.
- Evaluación en simulación MuJoCo-Warp: el protocolo de 50 arranques fijos, consulta cada 50 pasos y criterios de nudo real (3 cruces vistos desde arriba, sin agarre al final) sirve como banco de pruebas para políticas VLA.
- Estudio de renderizado fotorrealista para entrenamiento: las tres vistas path-traced sobre fotografías de banco son un caso concreto de aumento visual para políticas robóticas.
- Comparación de datos con y sin vídeo humano: los checkpoints "video" y "clean" permiten analizar el efecto de incorporar vídeos humanos en la generación de trayectorias.

## Benchmarks y rendimiento

Resultados en simulación publicados en la model card (a 4 de diciembre de 2026):

| Checkpoint | Pasos | Nudos reales en simulación |
|---|---|---|
| video 6k | 6.000 | 0 de 8 |
| video 10k | 10.000 | 2 de 50 (1 de los primeros 16) |
| video 15k | 15.000 | 4 de 16 (los otros 34 en evaluación) |
| video 20k | 20.000 | en evaluación |
| video 25k (este repo) | 25.000 | en evaluación |
| clean 6k | 6.000 | 0 de 8 |
| clean 10k | 10.000 | no disponible en la información proporcionada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior del tamaño del checkpoint.
- GPU de entrenamiento documentadas: 4x H200 en los tramos 1, 3 y 4; 2x H200 en el tramo 2.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, se requiere al menos una GPU con memoria suficiente para cargar los parámetros de π0.5, sin dato concreto.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: openpi (commit `cf1fba9`, no incluido en el repositorio) con la configuración `pi05_knot_h50`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la política se consulta cada 50 pasos a 10 Hz en el protocolo de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 base (openpi) | no disponible | no disponible | no disponible | no disponible | openpi |
| pi05-yam-sharpa-knot14-video-h50-25k (este) | no disponible | estado discreto 512 tokens, horizonte 50 | 4 de 16 nudos en el checkpoint 15k; 25k en evaluación | no disponible | Hugging Face |
| pi05-yam-sharpa-knot14-clean-h50-* | no disponible | estado discreto 512 tokens, horizonte 50 | 0 de 8 en 6k; 10k no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulación (MuJoCo-Warp); no se ha ejecutado en un robot real.
- El rendimiento en nudos reales del checkpoint de 25.000 pasos está marcado como "being evaluated"; no hay cifra publicada.
- El mejor resultado publicado hasta la fecha es 4 de 16 en el checkpoint de 15.000 pasos, con 34 arranques aún en evaluación.
- La licencia no está declarada, lo que impide determinar si se permite uso comercial.
- No se declaran idiomas soportados; el prompt de tarea está en inglés y es único para todo el episodio.
- El repositorio no incluye el código de openpi modificado (commit `cf1fba9`), necesario para cargar la política y los transforms.
- Las cámaras de muñeca son sintéticas y la izquierda está en la posición espejo de la derecha, sin medir en un robot real.
- Riesgo de sobreajuste a los 50 arranques de evaluación y a los 300 episodios de entrenamiento; el propio autor advierte que ninguno de los arranques de evaluación coincide con uno de entrenamiento.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de la tarea de atado de nudos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- Checkpoint 6k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Checkpoint 10k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Checkpoint 15k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Checkpoint 20k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Checkpoint 6k (clean): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
