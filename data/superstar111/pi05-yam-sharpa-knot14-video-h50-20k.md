# Superstar111/pi05-yam-sharpa-knot14-video-h50-20k

## Resumen

π0.5 YAM-Sharpa knot14 video h50 20k es un checkpoint de política robótica basada en el modelo vision-language-action π0.5, desarrollado por el usuario Superstar111 y publicado en Hugging Face. El modelo ha sido ajustado con la librería openpi de Physical Intelligence para controlar dos brazos robóticos YAM, cada uno equipado con una mano Sharpa Wave, sumando 56 articulaciones en total. La tarea concreta es atar un nudo corredizo (overhand knot) en una cuerda que parte como un arco sobre la mesa, bajo una única instrucción en lenguaje natural: "tie an overhand knot in the rope".

El checkpoint corresponde a unos 20.000 pasos de entrenamiento acumulados, concretamente el paso 5.000 de la cuarta etapa de entrenamiento de 10.000 pasos, antes de completar la decaída del learning rate de esa etapa. Se trata de un modelo entrenado y evaluado exclusivamente en simulación (MuJoCo-Warp), sin validación en robot real. La relevancia radica en que ejemplifica el uso de modelos VLA de gran escala para manipulación diestra multi-dedo y bimanual en tareas de deformación de cuerdas, un dominio especialmente difícil por la dinámica del objeto y la coordinación entre manos.

La variante "video" se distingue de la "clean" en que el agente autónomo que generó los datos de entrenamiento trabajó con vídeos humanos de atado de nudos, mientras que los modelos "clean" se entrenaron sin esas referencias visuales. El sufijo `knot14` identifica la versión de la descripción de tarea y `h50` el horizonte de acción de 50 pasos a 10 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action, transformer multimodal con entrada de estado discreta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens maximos para la entrada de estado discreta |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instruccion de tarea en ingles) |
| Licencia | no disponible |
| Formato de pesos | parametros openpi (formato nativo de openpi, no safetensors ni GGUF) |
| Tamano del repositorio | 12,4 GB |
| Horizonte de accion | 50 pasos a 10 Hz |
| Dimension de accion | 56 articulaciones (28 por brazo: 6 de brazo + 22 de mano) |
| Resolucion de imagen | 284 x 160, RGB uint8, tres vistas (cabeza y dos munecas) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se ajusta con la configuración `pi05_knot_h50`, que introduce una política específica para atar nudos con dos brazos y ensancha las proyecciones de acción de 32 a 56 dimensiones conservando los valores originales. La entrada de estado es discreta con un máximo de 512 tokens. El entrenamiento usa AdamW con recorte de gradiente a 1.0, EMA de 0.999, aumento de imagen por defecto de openpi y batch de 64. Se ejecutó en etapas sobre GPUs H200: 6.000 pasos con 4 GPUs (learning rate 5e-5 a 5e-6, warm-up 500), 4.000 pasos con 2 GPUs (3e-5 a 3e-6, warm-up 200), 5.000 pasos con 4 GPUs (2e-5 a 2e-6, warm-up 100) y una cuarta etapa de 10.000 pasos con 4 GPUs (2e-5 a 2e-6, warm-up 200), de la cual este checkpoint es el paso 5.000.

Los datos de entrenamiento consisten en 300 trayectorias simuladas exitosas de la tarea, generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase. Para la variante "video", el agente trabajó con vídeos humanos de atado de nudos. Cada trayectoria se re-renderizó a partir de las articulaciones y la cuerda registradas: ambos robots y la trayectoria de la cuerda se renderizaron con path tracing y se superpusieron a fotografías de la mesa del laboratorio, en tres vistas (cámara de cabeza y una por muñeca). El conjunto resultante tiene 259.001 filas de entrenamiento, una por instante de consulta, cada una con un bloque de 50 filas de objetivos articulares.

## Capacidades

- Generación de acciones motoras de 56 articulaciones a 10 Hz para dos brazos YAM con manos Sharpa Wave.
- Percepción visual multimodal a partir de tres cámaras simultáneas (cabeza y dos muñecas) con imágenes de 284 x 160.
- Condicionamiento por instrucción en lenguaje natural (una única frase de tarea en el entrenamiento).
- Control bimanual coordinado con manipulación diestra multi-dedo (22 articulaciones por mano).
- Razonamiento visomotor de horizonte largo: predice bloques de 50 acciones y los ejecuta en bucle cerrado con reconsultas cada 50 pasos.
- Manejo de objetos deformables (cuerda) con dinámica compleja en simulación.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación de cuerdas y nudos: sirve como punto de partida para estudiar políticas VLA en tareas de deformación de objetos, comparando las variantes "video" y "clean" y distintas duraciones de entrenamiento.
- Control bimanual con manos diestras: el modelo demuestra cómo mapear 56 articulaciones desde tres vistas, útil para proyectos que necesiten coordinar dos brazos con manos de varios dedos.
- Aprendizaje a partir de vídeos humanos: la variante "video" permite evaluar si la inclusión de demostraciones humanas mejora la adquisición de habilidades frente a datos puramente sintéticos.
- Generación de datos sintéticos para robótica: el pipeline de re-renderizado con path tracing sobre fotografías reales es reutilizable para aumentar datasets de manipulación.
- Benchmark de políticas VLA en simulación: el protocolo de evaluación (50 arranques fijos, criterios estrictos de nudo real) sirve como referencia reproducible para comparar checkpoints.
- Estudio de escalado de entrenamiento: la serie de checkpoints a 6k, 10k, 15k, 20k y 25k permite analizar la curva de aprendizaje de una política VLA en una tarea difícil.
- Base para ajuste fino en robot real: aunque no validado en hardware, el checkpoint puede servir como inicialización para transferencia a un sistema físico YAM-Sharpa.

## Benchmarks y rendimiento

Resultados en simulación MuJoCo-Warp con el protocolo descrito (50 arranques de cuerda, ninguno igual a los de entrenamiento; se considera nudo real si la cuerda mantiene un nudo corredizo en los últimos 10 pasos, al menos 3 cruces vistos desde arriba, ninguna mano sujeta la cuerda al final y el arranque no era ya un nudo).

| Checkpoint | Datos | Pasos | Nudos reales en simulacion (4 dic 2026) |
|---|---|---|---|
| video 6k | video | 6.000 | 0 de 8 |
| video 10k | video | 10.000 | 2 de 50 (1 de los primeros 16) |
| video 15k | video | 15.000 | 4 de 16 (los otros 34 en evaluacion) |
| video 20k (este) | video | 20.000 | en evaluacion |
| video 25k | video | 25.000 | en evaluacion |
| clean 6k | clean | 6.000 | 0 de 8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de robótica y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario.
- GPUs empleadas en entrenamiento: NVIDIA H200 (4 GPUs en las etapas 1, 3 y 4; 2 GPUs en la etapa 2).
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, se requiere al menos una GPU con memoria suficiente para cargar los parámetros completos, previsiblemente en el rango de A100/H100 o superior.
- ¿Cabe en GPU de consumo? No disponible; no se documenta cuantización ni despliegue en GPUs consumer.
- Opciones de despliegue: openpi (commit `cf1fba9`, no incluido en el repositorio) con la configuración `pi05_knot_h50`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la política se consulta cada 50 pasos y ejecuta 50 acciones a 10 Hz, es decir, una consulta cada 5 segundos de tiempo simulado; no se proporcionan cifras de latencia real por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 YAM-Sharpa knot14 video h50 20k (este) | no disponible | 512 tokens de estado | Atar nudo corredizo bimanual en simulacion | no disponible | Hugging Face, 0 descargas |
| π0.5 YAM-Sharpa knot14 clean h50 6k | no disponible | 512 tokens de estado | Misma tarea, datos sin videos humanos | no disponible | Hugging Face (checkpoint de la misma serie) |
| π0.5 base (openpi) | no disponible | no disponible | Politica VLA generalista | no disponible | openpi / Physical Intelligence |
| Otras variantes de la serie knot14 (10k, 15k, 25k) | no disponible | 512 tokens de estado | Misma tarea, distintos pasos de entrenamiento | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos externos a la serie; la comparación más informativa es interna, entre los checkpoints de 6k, 10k, 15k, 20k y 25k y entre las variantes "video" y "clean".

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulación; no se ha ejecutado en un robot real.
- El resultado de este checkpoint (20k) está aún en evaluación; no hay cifras de nudos reales para él.
- El rendimiento observado en checkpoints previos es bajo: 0 de 8 a 6k, 2 de 50 a 10k y 4 de 16 a 15k.
- Entrenado con una única instrucción de tarea ("tie an overhand knot in the rope"); no generaliza a otras tareas ni instrucciones.
- Solo se documenta el inglés para la instrucción; no se declaran idiomas soportados.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Requiere una versión modificada de openpi (commit `cf1fba9`) no incluida en el repositorio, lo que complica la reproducibilidad.
- La cámara de muñeca izquierda se sitúa en la imagen especular de la derecha y no se ha medido en un robot real.
- Riesgo de alucinación motora: al ser una política generativa, puede producir acciones no físicamente válidas o inseguras fuera de la distribución de entrenamiento.
- Dataset pequeño (300 trayectorias) y generado por un agente autónomo, con posible sesgo hacia las estrategias del controlador que las produjo.
- No se documentan sesgos demográficos, pero la superposición de fotografías de laboratorio concreto puede limitar la generalización visual.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Checkpoint video 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Checkpoint video 10k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Checkpoint video 15k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Checkpoint video 25k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- Checkpoint clean 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
